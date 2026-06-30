import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Anshika@123",
    database="college"
)

cursor = conn.cursor()

cursor.execute("""
CREATE PROCEDURE GetStudents(IN dept VARCHAR(20))
BEGIN
SELECT * FROM students WHERE department = dept;
END
""")

cursor.callproc("GetStudents", ("CSE",))

for result in cursor.stored_results():
    for row in result.fetchall():
        print(row)

conn.close()