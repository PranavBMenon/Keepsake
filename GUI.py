import customtkinter as ctk
from tkinter import filedialog
import sqlite3 as sql
import os
import threading
import open_clip
import torch
import faiss
from PIL import Image

conn = sql.connect("CLIP.db")
cursor=conn.cursor()
if os.path.exists("images.faiss"):
    index=faiss.read_index("images.faiss")
else:
    base_index = faiss.IndexFlatIP(512)
    index=faiss.IndexIDMap2(base_index)
app = ctk.CTk()
app.title("Keepsake")
app.geometry("1200x600")
device = "cuda" if torch.cuda.is_available() else "cpu"


def model_loaded():
    search_button.configure(text="search",state="normal")

def load_model():
    global model,tokenizer,preprocess,index
    model, _, preprocess = open_clip.create_model_and_transforms("ViT-B-32",pretrained="laion2b_s34b_b79k")
    tokenizer = open_clip.get_tokenizer("ViT-B-32")
    model = model.to(device).eval()
    print("threading done")
    app.after(0,model_loaded)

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
    text = tokenizer([query]).to(device)
    if not query or not os.path.exists("images.faiss"):
        return
    print(query)
    with torch.no_grad():
        text_vec=model.encode_text(text)
    text_vec = text_vec / text_vec.norm(dim=-1, keepdim=True)
    index=faiss.read_index("images.faiss")
    query = text_vec.cpu().numpy().astype("float32")
    scores, ids = index.search(query, 10)
    results=[]
    for i in ids[0]:
        cursor.execute("SELECT * FROM mapping WHERE id = ?",(int(i),))
        target=cursor.fetchone()
        location=os.path.join(target[2],target[1])
        results.append(location)
        print(target)
    display_image(results)
    

worker_thread=threading.Thread(target=load_model,daemon=True)
worker_thread.start()

"""sidebar"""
def add_folder_func():
    folder_path=filedialog.askdirectory(title="Select a folder")
    print(folder_path)
sidebar = ctk.CTkFrame(app,width=230,corner_radius=20)
sidebar.pack(side="left",fill="y")
sidebar.pack_propagate(False)
title = ctk.CTkLabel(sidebar,text="Keepsake",font=("Arial",24,"bold"))
title.pack(pady=15)
add_folder = ctk.CTkButton(sidebar,text="+ Add Folder",command=add_folder_func)
add_folder.pack(padx=15,pady=10,fill="x")
lib_title=ctk.CTkLabel(sidebar,text="Libraries",font=("Arial",18))
lib_title.pack(pady=5)
cursor.execute("SELECT DISTINCT library FROM mapping")
temp=cursor.fetchall()
libraries=[]
for lib in temp:
    path=lib[0]
    name=os.path.basename(path)
    libraries.append(name)
    label=ctk.CTkLabel(sidebar,text=name,anchor='w',fg_color="#272424",corner_radius=10,font=("Arial",14))
    label.pack(fill='x',padx=15,pady=5)
print(libraries)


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




app.mainloop()