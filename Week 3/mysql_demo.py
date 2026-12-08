import mysql.connector

conn = mysql.connector.connect(host="localhost", user="root", password="Rehat@@331")
cursor = conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS python_demo")
cursor.execute("use python_demo")

cursor.execute("""Create table if not exists users(id int auto_increment primary key, name varchar(100)not null)""")
conn.commit()
print("database and users table created successfully")
cursor.close()
conn.close()