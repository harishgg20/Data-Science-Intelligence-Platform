import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()
url = os.getenv("DATABASE_URL")

try:
    conn = psycopg2.connect(url)
    cur = conn.cursor()
    
    # Set email = username for anyone who has a NULL email (e.g. admin -> admin@platform.com)
    # This prevents uniqueness violations if multiple users have no email.
    cur.execute("SELECT id, username FROM users WHERE email IS NULL")
    users = cur.fetchall()
    
    for uid, uname in users:
        fake_email = f"{uname}@platform.com"
        print(f"Backfilling {uname} -> {fake_email}")
        cur.execute("UPDATE users SET email = %s WHERE id = %s", (fake_email, uid))
        
    conn.commit()
    print("✅ Backfill Complete.")
    conn.close()
except Exception as e:
    print(f"❌ Error: {e}")
