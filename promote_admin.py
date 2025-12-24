import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def promote_admin():
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        print("DATABASE_URL not found.")
        return

    try:
        conn = psycopg2.connect(db_url)
        cur = conn.cursor()
        
        email = "harishgouda52001@gmail.com"
        
        # Check if user exists
        cur.execute("SELECT id FROM users WHERE email = %s", (email,))
        user = cur.fetchone()
        
        if user:
            print(f"User {email} found. Promoting to Admin...")
            cur.execute("UPDATE users SET role = 'Admin' WHERE email = %s", (email,))
            conn.commit()
            print("Successfully promoted to Admin.")
        else:
            print(f"User {email} not found. They will get Admin automatically when they register.")
            
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    promote_admin()
