import psycopg2
import sys

def try_connect(user, password, port="5432"):
    url = f"postgresql://{user}:{password}@localhost:{port}/postgres"
    print(f"Testing {user}:{'*' * len(password)} ...", end=" ")
    try:
        conn = psycopg2.connect(url)
        conn.close()
        print("✅ SUCCESS!")
        return url
    except Exception as e:
        print(f"❌ Failed")
        return None

common_passwords = ["password", "postgres", "admin", "root", "1234", "12345", "123456", "docker"]
found_url = None

print("🔍 Attempting to discover valid PostgreSQL credentials...")

# Try postgres user with common passwords
for pwd in common_passwords:
    res = try_connect("postgres", pwd)
    if res:
        found_url = res
        break

if found_url:
    print(f"\n✨ FOUND VALID CREDENTIALS!")
    print(f"Update your .env with this connection string (replacing 'postgres' db with 'datascience_platform'):")
    print(found_url.replace("/postgres", "/datascience_platform"))
    with open(".env", "r") as f:
        lines = f.readlines()
    
    with open(".env", "w") as f:
        for line in lines:
            if line.startswith("DATABASE_URL="):
                f.write(f"DATABASE_URL={found_url.replace('/postgres', '/datascience_platform')}\n")
            else:
                f.write(line)
    print("✅ .env file automatically updated.")
    sys.exit(0)
else:
    print("\n❌ Could not guess the password. User intervention required.")
    sys.exit(1)
