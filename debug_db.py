print("Testing DB Ops Import...")
try:
    import src.db_ops
    print("✅ src.db_ops OK")
except Exception as e:
    print(f"❌ DB IMPORT FAIL: {e}")
