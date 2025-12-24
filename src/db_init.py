import os
import psycopg2
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def init_db():
    print("--- DB INIT STARTING ---")
    if not DATABASE_URL:
        print("ERROR: DATABASE_URL is not set in .env")
        return

    print(f"Target Database URL: {DATABASE_URL}")

    try:
        # Connect directly to the target database
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor()
        
        # Read schema file
        schema_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'schema.sql')
        print(f"Reading schema from {schema_path}...")
        
        with open(schema_path, 'r') as f:
            schema_sql = f.read()

        # Execute schema
        print("Executing schema...")
        cur.execute(schema_sql)
        
        conn.commit()
        cur.close()
        conn.close()
        print("Database initialized successfully!")
        print("   - Tables created (users, etc.)")
        print("   - Extensions ensured (pgvector)")

    except Exception as e:
        print(f"Error initializing database: {e}")
        print("\nTroubleshooting:")
        print("1. Did you run 'src/create_db.py' first?")
        print("2. Check credentials in .env")

if __name__ == "__main__":
    init_db()
