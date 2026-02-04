import mysql.connector

DB_NAME = "student_performance"

def init_db():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root"
    )
    cursor = conn.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
    conn.commit()
    conn.close()

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database=DB_NAME
    )
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255),
            age INT,
            subject VARCHAR(100),
            marks INT
        )
    """)
    conn.commit()
    conn.close()

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database=DB_NAME
    )
