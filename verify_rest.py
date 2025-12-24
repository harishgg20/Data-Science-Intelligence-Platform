import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ API Key not found in environment.")
    exit(1)

print(f"🔑 Key found: {api_key[:5]}... ({len(api_key)} chars)")

url = f"https://generativelanguage.googleapis.com/v1/models/gemini-pro:generateContent?key={api_key}"
headers = {'Content-Type': 'application/json'}
data = {
    "contents": [{"parts": [{"text": "Hello, simply say 'OK'."}]}]
}

print(f"📡 Sending request to {url}...")
try:
    response = requests.post(url, headers=headers, json=data, timeout=10)
    print(f"Result Status: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code == 200:
        print("✅ SUCCESS: API Key is valid and working via REST.")
    else:
        print("❌ FAILURE: See response above.")
except Exception as e:
    print(f"❌ Network Error: {e}")
