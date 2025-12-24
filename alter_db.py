import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()
url = os.getenv("DATABASE_URL")

sql = """
ALTER TABLE users 
ADD COLUMN IF NOT EXISTS email VARCHAR(255) UNIQUE, 
ADD COLUMN IF NOT EXISTS full_name VARCHAR(255);
"""

try:
    conn = psycopg2.connect(url)
    cur = conn.cursor()
    cur.execute(sql)
    conn.commit()
    print("✅ Schema Updated: email and full_name columns added.")
    conn.close()
except Exception as e:
    print(f"❌ Migration Failed: {e}")
