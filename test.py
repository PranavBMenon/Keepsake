import sqlite3 as sql
conn = sql.connect("CLIP.db")
cursor=conn.cursor()
cursor.execute("INSERT INTO mapping VALUES (105,'car.jpg')")
conn.commit()