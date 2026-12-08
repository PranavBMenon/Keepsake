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
for p,v in zip(image_list,image_vec):
    #cursor.execute("INSERT OR REPLACE INTO embeddings (filename, vector) VALUES (?, ?)",(p,v.numpy().astype(np.float32).tobytes()))
    #conn.commit()
    normalised_dat[p]=v
index = faiss.IndexFlatIP(512)
vectors_faiss = image_vec.numpy().astype("float32")
index.add(vectors_faiss)
faiss.write_index(index,"images.faiss")


def text_embedding():
    global text_vec
    text = tokenizer(["a car"]).to(device)
    text_vec=model.encode_text(text)
    text_vec = text_vec / text_vec.norm(dim=-1, keepdim=True)
    print(text_vec)
def similarity():
    similarity = image_vec @ text_vec.T
    print("Similarity:", similarity.item())

