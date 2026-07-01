from database.db import get_connection

conn = get_connection()

cursor = conn.cursor()

cursor.execute("SELECT DATABASE()")

print(cursor.fetchone())

cursor.close()
conn.close()