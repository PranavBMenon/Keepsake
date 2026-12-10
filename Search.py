import faiss
import numpy as np
import torch
import sqlite3 as sql
import open_clip
conn = sql.connect("CLIP.db")
cursor=conn.cursor()
device = "cuda" if torch.cuda.is_available() else "cpu"
model, _, preprocess = open_clip.create_model_and_transforms("ViT-B-32",pretrained="laion2b_s34b_b79k")
tokenizer = open_clip.get_tokenizer("ViT-B-32")
model = model.to(device).eval()
text = tokenizer(["a man wearing a green tshirt sitting next to a motorcycle"]).to(device)
with torch.no_grad():
    text_vec=model.encode_text(text)
text_vec = text_vec / text_vec.norm(dim=-1, keepdim=True)
index=faiss.read_index("images.faiss")
query = text_vec.cpu().numpy().astype("float32")
scores, ids = index.search(query, 10)
print(ids)
for i in ids[0]:
    cursor.execute("SELECT * FROM mapping WHERE id = ?",(int(i),))
    target=cursor.fetchall()
    print(target)