from db_conn import get_db_connection

try:
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT version();")
    db_version = cur.fetchone()
    print("✓ Connected to PostgreSQL successfully!")
    print(f"Database version: {db_version[0]}")
    cur.close()
    conn.close()
except Exception as e:
    print("✗ Connection failed!")
    print(f"Error: {e}")
