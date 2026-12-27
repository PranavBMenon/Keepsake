import customtkinter as ctk
from tkinter import filedialog
import sqlite3 as sql
import os
import threading
import open_clip
import torch
import faiss
from PIL import Image
import numpy as np
import queue
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

"""Initial setup"""

batch_size=16
gui_queue = queue.Queue()
app_data=os.path.join(os.environ["LOCALAPPDATA"],"Keepsake")
os.makedirs(app_data,exist_ok=True)
db_path=os.path.join(app_data,"CLIP.db")
faiss_path=os.path.join(app_data,"images.faiss")
conn = sql.connect(db_path)
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS mapping (id INTEGER PRIMARY KEY,image_name TEXT NOT NULL,library TEXT NOT NULL)")
conn.commit()
if os.path.exists(faiss_path):
    index=faiss.read_index(faiss_path)
else:
    base_index = faiss.IndexFlatIP(512)
    index=faiss.IndexIDMap2(base_index)
app = ctk.CTk()
app.title("Keepsake")
app.geometry("1200x600")
device = "cuda" if torch.cuda.is_available() else "cpu"


def process_gui_queue():
    try:
        while True:
            task=gui_queue.get_nowait()
            if task=="model_loaded":
                model_loaded()
            elif task=="refresh_library":
                refresh_library()
    except queue.Empty:
        pass
    app.after(100,process_gui_queue)

def refresh_library():
    for widget in sidebar.winfo_children():
        if getattr(widget, "is_library", False):
            widget.destroy()
    cursor.execute("SELECT DISTINCT library FROM mapping")
    libraries=cursor.fetchall()
    for lib in libraries:
        path=lib[0]
        name=os.path.basename(path)
        label=ctk.CTkLabel(sidebar,text=name,anchor='w',fg_color="#272424",corner_radius=10,font=("Arial",14))
        label.pack(fill='x',padx=15,pady=5,before=spacer)
        label.is_library=True

def embeddings(images,directory,bg_conn):
    bg_cursor=bg_conn.cursor()
    processed_images=[]
    for i in images:
        image = Image.open(f"{directory}/{i}").convert("RGB")
        image = preprocess(image)
        processed_images.append(image)
        bg_cursor.execute("INSERT INTO mapping (image_name,library) VALUES (?,?)",(i,directory))
    bg_conn.commit()
    batch = torch.stack(processed_images).to(device)
    with torch.no_grad():
        image_vector=model.encode_image(batch)
        image_vec = image_vector/image_vector.norm(dim=-1, keepdim=True)
        image_vec=image_vec.cpu()
    bg_cursor.execute("SELECT id FROM (SELECT id FROM mapping ORDER BY id DESC LIMIT ?) ORDER BY id ASC",(len(images),))
    rows = bg_cursor.fetchall()
    ids=[row[0] for row in rows]
    vectors_faiss = image_vec.numpy().astype("float32")
    ids_faiss = np.array(ids, dtype=np.int64)
    index.add_with_ids(vectors_faiss,ids_faiss)
    faiss.write_index(index,faiss_path)

def model_loaded():
    refresh_library()
    search_button.configure(text="search",state="normal")
    add_folder.configure(text="+ Add Files",state="normal")

def embeddings_sync(images,directory,worker_conn):
    processed_images=[]
    cur=worker_conn.cursor()
    for i in images:
        image = Image.open(f"{directory}/{i}").convert("RGB")
        image = preprocess(image)
        processed_images.append(image)
        cur.execute("INSERT INTO mapping (image_name,library) VALUES (?,?)",(i,directory))
    worker_conn.commit()
    batch = torch.stack(processed_images).to(device)
    with torch.no_grad():
        image_vector=model.encode_image(batch)
        image_vec = image_vector/image_vector.norm(dim=-1, keepdim=True)
        image_vec=image_vec.cpu()
    cur.execute("SELECT id FROM (SELECT id FROM mapping ORDER BY id DESC LIMIT ?) ORDER BY id ASC",(len(images),))
    rows = cur.fetchall()
    ids=[row[0] for row in rows]
    vectors_faiss = image_vec.numpy().astype("float32")
    ids_faiss = np.array(ids, dtype=np.int64)
    index.add_with_ids(vectors_faiss,ids_faiss)
    faiss.write_index(index,faiss_path)

def load_model():
    global model,tokenizer,preprocess,index
    model, _, preprocess = open_clip.create_model_and_transforms("ViT-B-32",pretrained="laion2b_s34b_b79k")
    tokenizer = open_clip.get_tokenizer("ViT-B-32")
    model = model.to(device).eval()
    worker_conn=sql.connect(db_path)
    worker_cursor=worker_conn.cursor()
    worker_cursor.execute("SELECT DISTINCT library FROM mapping")
    temp=worker_cursor.fetchall()
    for lib in temp:
        directory=lib[0]
        if not os.path.isdir(directory):
            worker_cursor.execute("SELECT id FROM mapping WHERE library = ?",(directory,))
            dlt_lib=worker_cursor.fetchall()
            ids=[]
            for row in dlt_lib:
                ids.append(row[0])
            id_np=np.array(ids,dtype=np.int64)
            index.remove_ids(id_np)
            worker_cursor.execute("DELETE FROM mapping WHERE library = ?",(directory,))
            faiss.write_index(index,faiss_path)
            worker_conn.commit()
            continue
        image_list=os.listdir(directory)
        image_set=set(image_list)
        worker_cursor.execute("SELECT image_name FROM mapping WHERE library = ?",(directory,))
        t=worker_cursor.fetchall()
        pre_img_list={x[0] for x in t}
        new_img_list=list(image_set-pre_img_list)
        dlt_image_list=list(pre_img_list-image_set)
        print(dlt_image_list)
        for i in dlt_image_list:
            worker_cursor.execute("SELECT id FROM mapping WHERE image_name = ? AND library = ?",(i,directory))
            id_to_dlt=worker_cursor.fetchall()
            if id_to_dlt:
                id_to_dlt=id_to_dlt[0][0]
                worker_cursor.execute("DELETE FROM mapping WHERE id = ?",(id_to_dlt,))
                id_formatted = np.array([id_to_dlt], dtype=np.int64)
                index.remove_ids(id_formatted)
        faiss.write_index(index, faiss_path)
        worker_conn.commit()
        image_no=len(new_img_list)
        print(image_no,new_img_list)
        for i in range(0,image_no,batch_size):
            batch_image_list=new_img_list[i:i+batch_size]
            embeddings_sync(batch_image_list,directory,worker_conn)
        
    
    print("threading done")
    gui_queue.put("model_loaded")

def display_image(image_path):
    for widget in photo_frame.winfo_children():
        widget.destroy()
    image=[]
    for i,path_img in enumerate(image_path):
        img=Image.open(path_img)
        img.thumbnail((180,180))
        photo=ctk.CTkImage(light_image=img,dark_image=img,size=img.size)
        label=ctk.CTkLabel(photo_frame,image=photo,text="")
        label.image=photo
        row=i//4
        column=i%4
        label.grid(row=row,column=column,padx=10,pady=10)
        image.append(photo)

def search():
    query=search_bar.get()
    if not query or not os.path.exists(faiss_path):
        return
    text = tokenizer([query]).to(device)
    print(query)
    with torch.no_grad():
        text_vec=model.encode_text(text)
    text_vec = text_vec / text_vec.norm(dim=-1, keepdim=True)
    index=faiss.read_index(faiss_path)
    query = text_vec.cpu().numpy().astype("float32")
    scores, ids = index.search(query, 20)
    results=[]
    for i in ids[0]:
        if i == -1:
            continue
        cursor.execute("SELECT * FROM mapping WHERE id = ?",(int(i),))
        target=cursor.fetchone()
        location=os.path.join(target[2],target[1])
        results.append(location)
        print(target)
    display_image(results)
    
worker_thread=threading.Thread(target=load_model,daemon=True)
worker_thread.start()

"""sidebar"""

def index_folder(folder_path):
    bg_conn=sql.connect(db_path)
    try:
        image_list=os.listdir(folder_path)
        image_no=len(image_list)
        for i in range(0,image_no,batch_size):
            batch_image_list=image_list[i:i+batch_size]
            embeddings(batch_image_list,folder_path,bg_conn)
            print(min(i+batch_size,image_no),image_no)
            app.after(0,lambda: add_folder.configure(text=f"Indexing {min(i + batch_size, image_no)}/{image_no}"))
    finally:
        bg_conn.close()
        gui_queue.put("refresh_library")
        app.after(0, lambda: add_folder.configure(text="+ Add Files", state="normal"))
        app.after(0, lambda: search_button.configure(text="search", state="normal"))

def add_folder_func():
    folder_path=filedialog.askdirectory(title="Select a folder")
    if not folder_path:
        return
    cursor.execute("SELECT 1 FROM mapping WHERE library = ? LIMIT 1",(folder_path,))
    if cursor.fetchone():
        print("folder already added")
        return
    add_folder.configure(state="disabled", text="Indexing...")
    search_button.configure(text="Wait", state="disabled")
    threading.Thread(target=index_folder, args=(folder_path,), daemon=True).start()
    
    print(folder_path)

def visual():
    vectors = index.index.reconstruct_n(0, index.ntotal)
    pca = PCA(n_components=3)
    points = pca.fit_transform(vectors)
    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")
    ax.scatter(points[:, 0],points[:, 1],points[:, 2],s=5)
    plt.show()


sidebar = ctk.CTkFrame(app,width=230,corner_radius=20)
sidebar.pack(side="left",fill="y")
sidebar.pack_propagate(False)
title = ctk.CTkLabel(sidebar,text="Keepsake",font=("Arial",24,"bold"))
title.pack(pady=15)
add_folder = ctk.CTkButton(sidebar,text="Loading..",command=add_folder_func,state="disabled")
add_folder.pack(padx=15,pady=10,fill="x")
lib_title=ctk.CTkLabel(sidebar,text="Libraries",font=("Arial",18))
lib_title.pack(pady=5)
spacer = ctk.CTkFrame(sidebar, fg_color="transparent")
spacer.pack(fill="both", expand=True)
refresh_library()
visualize_btn=ctk.CTkButton(sidebar,text="visualize",command=visual)
visualize_btn.pack(side="bottom", padx=15, pady=15, fill="x")

"""main content"""

main_content=ctk.CTkFrame(app,fg_color="#121111")
main_content.pack(side="right",fill="both",expand=True)
entry_frame=ctk.CTkFrame(main_content,fg_color="#121111")
entry_frame.pack(fill="x", padx=20, pady=10)
search_bar=ctk.CTkEntry(entry_frame,placeholder_text="Search for an image...",height=60,corner_radius=50)
search_bar.pack(side="left",padx=(20,5),pady=30,fill="x",expand=True)
search_button=ctk.CTkButton(entry_frame,text="Loading..",height=60,corner_radius=50,font=("Arial",18),command=search,state="disabled")
search_button.pack(side="right")
photo_frame=ctk.CTkScrollableFrame(main_content,fg_color="#121111")
photo_frame.pack(fill="both",expand=True,padx=20,pady=(0,20))

process_gui_queue()
app.mainloop()