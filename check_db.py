import os
import psycopg2
from dotenv import load_dotenv

print("--- DB CHECK START ---")
load_dotenv()

candidates = ["postgre", "postgres", "password", "admin", "12345", "root"]

url_base = "postgresql://postgres:{password}@localhost:5432/datascience_platform"

for pwd in candidates:
    print(f"Testing password: '{pwd}' ...")
    try:
        conn = psycopg2.connect(url_base.format(password=pwd))
        print(f"✅ SUCCESS! The correct password is: '{pwd}'")
        conn.close()
        # Update .env programmatically if found? Maybe just print for now.
        exit(0)
    except psycopg2.OperationalError as e:
        print(f"❌ Failed: {e.pgcode} - {str(e).strip().splitlines()[0]}")
    except Exception as e:
        print(f"❌ Failed: {e}")

print("❌ All password candidates failed.")

print("--- DB CHECK END ---")
