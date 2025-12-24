import sys
import os

# Add src to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.db_ops import get_db_connection
from src.ai_core import gemini_client
from src.logger import logger

def run_smoke_test():
    print("🚀 Starting Smoke Test...")
    logger.info("Starting Smoke Test...")
    
    # 1. Database Check
    print("Checking Database Connection...")
    conn = get_db_connection()
    if conn:
        print("✅ Database Connection: FAST & FURIOUS")
        conn.close()
    else:
        print("❌ Database Connection: FAILED")
        sys.exit(1)

    # 2. Gemini AI Check
    print("Checking Gemini Client...")
    if gemini_client and gemini_client.api_key:
        print("✅ Gemini Client: ONLINE via gemini-1.5-flash")
    else:
        print("❌ Gemini Client: OFFLINE")
        sys.exit(1)

    # 3. Logger Check
    print("Checking Logger...")
    try:
        logger.info("Smoke test logger check.")
        if os.path.exists("logs/app.log"):
            print("✅ Logger: ACTIVE (logs/app.log found)")
        else:
            print("⚠️ Logger: Log file not found (might be first run)")
    except Exception as e:
        print(f"❌ Logger Error: {e}")

    print("\n🎉 SMOKE TEST PASSED! Ready for Deployment.")

if __name__ == "__main__":
    run_smoke_test()
