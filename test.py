import sqlite3 as sql
conn = sql.connect("CLIP.db")
cursor=conn.cursor()
cursor.execute("SELECT * FROM mapping")
t=cursor.fetchall()
print(t)