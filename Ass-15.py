import mysql.connector
import time

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Anshika@123",
    database="college"
)

cursor = conn.cursor()

start = time.time()

cursor.execute("SELECT * FROM students WHERE name='John'")
cursor.fetchall()

print("Before Index:", time.time() - start)

cursor.execute("CREATE INDEX idx_name ON students(name)")

start = time.time()

cursor.execute("SELECT * FROM students WHERE name='John'")
cursor.fetchall()

print("After Index:", time.time() - start)

conn.close()