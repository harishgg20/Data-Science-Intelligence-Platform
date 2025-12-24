import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

print(f"Checking API Key: {api_key[:5]}...{api_key[-5:] if api_key else 'None'}")

if not api_key:
    print("❌ NO API KEY FOUND")
    exit()

genai.configure(api_key=api_key)

print("--- Listing Models ---")
try:
    with open("valid_models.txt", "w") as f:
        count = 0
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(f"✅ Found Model: {m.name}")
                f.write(f"{m.name}\n")
                count += 1
        
        if count == 0:
            print("❌ valid API Key, but NO models found.")
        else:
            print(f"--- Found {count} usable models ---")

except Exception as e:
    print(f"❌ API Error: {e}")
