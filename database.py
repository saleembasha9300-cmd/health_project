
import sqlite3

def create_db():
    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        symptoms TEXT,
        disease TEXT,
        treatment TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_data(name, age, symptoms, disease, treatment):
    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO patients (name, age, symptoms, disease, treatment)
    VALUES (?, ?, ?, ?, ?)
    """, (name, age, symptoms, disease, treatment))

    conn.commit()
    conn.close()


def get_all_patients():
    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients")
    data = cursor.fetchall()

    conn.close()
    return data