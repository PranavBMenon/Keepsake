import sqlite3 as sql
import json
connection = sql.connect("Keepsake.db")
cursor=connection.cursor()


user_search = input("what are you looking for:")
cursor.execute("SELECT id, image_path FROM photos WHERE description LIKE ?", (f"%{user_search}%",))
result= cursor.fetchall()
for photos in result:
    print(photos)