import mysql.connector
password = input("Enter your MySQL root password: ")

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=password
)

cursor = conn.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS python_demo")
cursor.execute("USE python_demo")
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    address VARCHAR(255),
    age INT
)
""")

conn.commit()
print("Database and students table are ready!")
def add_student(name, address, age):
    sql = "INSERT INTO students (name, address, age) VALUES (%s, %s, %s)"
    values = (name, address, age)

    cursor.execute(sql, values)
    conn.commit()

    print("Student added successfully!")

def search_student(student_id):
    sql = "SELECT * FROM students WHERE id = %s"
    values = (student_id,)

    cursor.execute(sql, values)
    result = cursor.fetchone()

    if result:
        print("\nStudent details:")
        print("ID:", result[0])
        print("Name:", result[1])
        print("Address:", result[2])
        print("Age:", result[3])
    else:
        print("Student not found.")
def update_student(student_id, name, address, age):
    sql = """
    UPDATE students
    SET name = %s, address = %s, age = %s
    WHERE id = %s
    """
    values = (name, address, age, student_id)

    cursor.execute(sql, values)
    conn.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found.")

def delete_student(student_id):
    sql = "DELETE FROM students WHERE id = %s"
    values = (student_id,)

    cursor.execute(sql, values)
    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found.")
def show_all_students():
    cursor.execute("SELECT * FROM students ORDER BY id")
    results = cursor.fetchall()