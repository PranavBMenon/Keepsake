from PIL import Image
import torch
from transformers import AutoProcessor,Florence2ForConditionalGeneration
MODEL = "florence-community/Florence-2-base"
processor = AutoProcessor.from_pretrained(MODEL)
model = Florence2ForConditionalGeneration.from_pretrained(MODEL, dtype=torch.float32)
model.eval()
image_path="images/DJ.JPG"
image = Image.open(image_path).convert("RGB")
def run_task(prompt):
    inputs= processor(text=prompt,images=image,return_tensors='pt')
    with torch.inference_mode():
        generated_ids = model.generate(**inputs,max_new_tokens=150,num_beams=2)
    result = processor.batch_decode(generated_ids,skip_special_tokens=False)
    output = processor.post_process_generation(result[0],task=prompt,image_size=(image.width,image.height))
    return output
description = run_task("<MORE_DETAILED_CAPTION>")
print(description)

"""Word Extraction"""
from keybert import KeyBERT
text = description["<MORE_DETAILED_CAPTION>"]
kw_model = KeyBERT()
items = kw_model.extract_keywords(text,keyphrase_ngram_range=(1,1),stop_words='english',top_n=15, use_mmr=True,diversity=0.7)
keywords = [item[0] for item in items]
print(items)

"""Storing and Indexing"""
import sqlite3 as sql
import json
keywords_json=json.dumps(keywords)
connection = sql.connect("Keepsake.db")
cursor=connection.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS photos (id INTEGER PRIMARY KEY AUTOINCREMENT,image_path TEXT NOT NULL,description TEXT,keywords TEXT)")
connection.commit()
cursor.execute("INSERT INTO photos(image_path,description,keywords) VALUES (?,?,?)",(image_path,description["<MORE_DETAILED_CAPTION>"],keywords_json))
connection.commit()

"""Searching"""
def search():
    user_search = input("what are you looking for:")
    cursor.execute("SELECT id, image_path, description FROM photos WHERE keywords LIKE ?", (f"%{user_search}%"))
    result= cursor.fetchall()
    for photos in result:
        print(photos)


