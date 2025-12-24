print("--- Testing Dependencies ---")

try:
    print("Importing numpy...")
    import numpy
    print("✅ numpy OK")
except Exception as e: print(f"❌ numpy: {e}")

try:
    print("Importing pandas...")
    import pandas
    print("✅ pandas OK")
except Exception as e: print(f"❌ pandas: {e}")

try:
    print("Importing protobuf...")
    import google.protobuf
    print("✅ protobuf OK")
except Exception as e: print(f"❌ protobuf: {e}")

try:
    print("Importing tornado...")
    import tornado
    print("✅ tornado OK")
except Exception as e: print(f"❌ tornado: {e}")

try:
    print("Importing pyarrow...")
    import pyarrow
    print("✅ pyarrow OK")
except Exception as e: print(f"❌ pyarrow: {e}")

try:
    print("Importing Altair...")
    import altair
    print("✅ altair OK")
except Exception as e: print(f"❌ altair: {e}")

print("--- Dependency Check Complete ---")
