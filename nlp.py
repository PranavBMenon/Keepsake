import sqlite3 as sql
import json
connection = sql.connect("CLIP.db")
cursor=connection.cursor()
cursor.execute("SELECT * FROM embeddings")
result= cursor.fetchall()
for photos in result:
    print(photos)