import google.generativeai as genai
import os
import sys
from dotenv import load_dotenv

# Force unbuffered output
sys.stdout.reconfigure(line_buffering=True)

print("--- DIAGNOSTICS START ---")
try:
    import google.generativeai
    print(f"Library Version: {google.generativeai.__version__}")
except Exception as e:
    print(f"Library Error: {e}")

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ No API Key found.")
else:
    # Print partially masked key to verify it's loaded
    print(f"✅ Key loaded: {api_key[:4]}...{api_key[-4:]}")
    
    genai.configure(api_key=api_key)
    print("Attempting to list models...")
    
    try:
        models = list(genai.list_models())
        print(f"Found {len(models)} models.")
        for m in models:
            print(f"- {m.name} | Methods: {m.supported_generation_methods}")
    except Exception as e:
        print(f"❌ Error listing models: {e}")

print("--- DIAGNOSTICS END ---")
