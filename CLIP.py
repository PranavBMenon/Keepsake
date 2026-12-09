import torch
import open_clip
from PIL import Image
import os
import sqlite3 as sql
import numpy as np
import faiss
conn = sql.connect("CLIP.db")
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS mapping (id INTEGER PRIMARY KEY,path TEXT UNIQUE NOT NULL)")
conn.commit()
image_list=os.listdir("Images")
device = "cuda" if torch.cuda.is_available() else "cpu"
model, _, preprocess = open_clip.create_model_and_transforms("ViT-B-32",pretrained="laion2b_s34b_b79k")
tokenizer = open_clip.get_tokenizer("ViT-B-32")
model = model.to(device).eval()
images=[]
for i in image_list:
    image = Image.open(f"Images/{i}").convert("RGB")
    image = preprocess(image)
    images.append(image)
batch = torch.stack(images).to(device)
normalised_dat={}
with torch.no_grad():
    image_vector=model.encode_image(batch)
    image_vec = image_vector/image_vector.norm(dim=-1, keepdim=True)
image_vec=image_vec.cpu()
image_count=len(image_list)
for i in range(image_count):
    cursor.execute("INSERT INTO mapping (id,path) VALUES (?,?)",(i,image_list[i]))
    conn.commit()
    
cursor.execute("SELECT id FROM mapping")
rows = cursor.fetchall()
ids=[row[0] for row in rows]
vectors_faiss = image_vec.numpy().astype("float32")
base_index = faiss.IndexFlatIP(512)
index=faiss.IndexIDMap2(base_index)
ids_faiss = np.array(ids, dtype=np.int64)
index.add_with_ids(vectors_faiss,ids_faiss)
faiss.write_index(index,"images.faiss")


def text_embedding():
    global text_vec
    text = tokenizer(["a car"]).to(device)
    text_vec=model.encode_text(text)
    text_vec = text_vec / text_vec.norm(dim=-1, keepdim=True)
    print(text_vec)

