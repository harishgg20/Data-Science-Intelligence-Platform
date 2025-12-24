import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import os
from dotenv import load_dotenv

load_dotenv()

def create_database():
    target_url = os.getenv("DATABASE_URL")
    print(f"Target URL: {target_url}")
    
    # We want to connect to 'postgres' db first to create the new one.
    # We assume 'datascience_platform' is the target.
    # We simply replace the DB name in the URL string.
    
    if "datascience_platform" not in target_url:
        print("URL does not look like it points to datascience_platform. Aborting safety check.")
        return

    # Replace the *last* occurrence roughly, or just use string replace if unique
    maintenance_url = target_url.replace("datascience_platform", "postgres")
    
    print(f"Maintenance URL: {maintenance_url}")

    try:
        conn = psycopg2.connect(maintenance_url)
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cur = conn.cursor()
        
        # Check if exists
        cur.execute(f"SELECT 1 FROM pg_database WHERE datname='datascience_platform'")
        if cur.fetchone():
            print(f"Database datascience_platform already exists.")
        else:
            print(f"Creating datascience_platform...")
            cur.execute(f"CREATE DATABASE datascience_platform")
            print("Database created successfully.")
            
        cur.close()
        conn.close()
        
    except Exception as e:
        print(f"❌ Failed to create database: {e}")

if __name__ == "__main__":
    create_database()
