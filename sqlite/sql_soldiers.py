from conection import get_connection

def create_agent_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS soldiers(
    id INTEGER PRIMARY KEY,
    last_name VARCHAR(20),
    family VARCHAR(20),
    city VARCHAR(20),
    km INTEGER
    );""")
    conn.commit()
    cursor.close()