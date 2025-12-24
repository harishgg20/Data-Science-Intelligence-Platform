import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()
url = os.getenv("DATABASE_URL")

try:
    conn = psycopg2.connect(url)
    cur = conn.cursor()
    cur.execute("SELECT column_name FROM information_schema.columns WHERE table_name = 'users';")
    cols = [row[0] for row in cur.fetchall()]
    print(f"User Columns: {cols}")
    conn.close()
except Exception as e:
    print(f"Error: {e}")
