import sqlite3 as sql
conn = sql.connect("CLIP.db")
cursor=conn.cursor()
cursor.execute("SELECT path FROM mapping")
t=cursor.fetchall()
f=[x[0] for x in t]
print(f)