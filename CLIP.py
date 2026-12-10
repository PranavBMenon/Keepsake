import torch
import open_clip
from PIL import Image
import os
import sqlite3 as sql
import numpy as np
import faiss
import time
start = time.perf_counter()
conn = sql.connect("CLIP.db")
cursor=conn.cursor()
if os.path.exists("images.faiss"):
    index=faiss.read_index("images.faiss")
else:
    base_index = faiss.IndexFlatIP(512)
    index=faiss.IndexIDMap2(base_index)
cursor.execute("CREATE TABLE IF NOT EXISTS mapping (id INTEGER PRIMARY KEY,path TEXT UNIQUE NOT NULL)")
conn.commit()
image_list=os.listdir("test_db")
cursor.execute("SELECT path FROM mapping")
t=cursor.fetchall()
pre_img_list={x[0] for x in t}
new_img_list=[x for x in image_list if x not in pre_img_list]
image_no=len(new_img_list)
print(image_no,new_img_list)
model_start=time.perf_counter()
device = "cuda" if torch.cuda.is_available() else "cpu"
model, _, preprocess = open_clip.create_model_and_transforms("ViT-B-32",pretrained="laion2b_s34b_b79k")
tokenizer = open_clip.get_tokenizer("ViT-B-32")
model = model.to(device).eval()
model_load_time = time.perf_counter() - model_start
batch_size=32
def embeddings(images):
    processed_images=[]
    for i in images:
        image = Image.open(f"Images/{i}").convert("RGB")
        image = preprocess(image)
        processed_images.append(image)
        cursor.execute("INSERT INTO mapping (path) VALUES (?)",(i,))
    conn.commit()
    batch = torch.stack(processed_images).to(device)
    with torch.no_grad():
        image_vector=model.encode_image(batch)
        image_vec = image_vector/image_vector.norm(dim=-1, keepdim=True)
        image_vec=image_vec.cpu()
    cursor.execute("SELECT id FROM (SELECT id FROM mapping ORDER BY id DESC LIMIT ?) ORDER BY id ASC",(len(images),))
    rows = cursor.fetchall()
    ids=[row[0] for row in rows]
    vectors_faiss = image_vec.numpy().astype("float32")
    ids_faiss = np.array(ids, dtype=np.int64)
    index.add_with_ids(vectors_faiss,ids_faiss)
    faiss.write_index(index,"images.faiss")


for i in range(0,image_no,batch_size):
    batch_image_list=new_img_list[i:i+batch_size]
    embeddings(batch_image_list)
    print(i+batch_size,image_no)

end = time.perf_counter()
print(end-start)
print(model_load_time)
