import pyodbc
from config import DB_CONFIG

def connect_db():
    conn = pyodbc.connect(
        f"DRIVER={{SQL Server}};"
        f"SERVER={DB_CONFIG['server']};"
        f"DATABASE={DB_CONFIG['database']};"
        "Trusted_Connection=yes;"
    )
    return conn

def insert_data(speaker, text):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO SpeechData (Speaker, Text)
        VALUES (?, ?)
    """, speaker, text)

    conn.commit()
    conn.close()