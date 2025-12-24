import socket
import sys

print("Testing Socket Bind on 8082...")
try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(('0.0.0.0', 8082))
    s.listen(1)
    print("✅ Successfully bound to 0.0.0.0:8082")
    s.close()
except Exception as e:
    print(f"❌ Failed to bind 0.0.0.0:8082: {e}")

try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(('127.0.0.1', 8082))
    s.listen(1)
    print("✅ Successfully bound to 127.0.0.1:8082")
    s.close()
except Exception as e:
    print(f"❌ Failed to bind 127.0.0.1:8082: {e}")
