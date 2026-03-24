import sqlite3

DATABASE = "your_database.db"  # Replace with your actual database name

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Allows accessing columns by name
    return conn
