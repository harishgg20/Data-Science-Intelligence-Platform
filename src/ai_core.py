import os
import google.generativeai as genai
import time
import json
from dotenv import load_dotenv

load_dotenv()

print("--- AI Core: Initializing (Gemini) ---")

class GeminiClient:
    """
    Wrapper for Google Gemini API.
    Handles authentication, model selection, and quota management.
    """
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            print("❌ GEMINI_API_KEY not found in environment variables.")
            self.configured = False
            return

        try:
            # Lazy configuration to avoid connection issues on import
            genai.configure(api_key=self.api_key)
            self.configured = True
            
            # Valid Free Tier Models (Ranked by Reliability)
            self.candidate_models = [
                'gemini-2.0-flash-exp',   # New experimental (fast) - Prioritized due to 1.5-flash 404
                'gemini-1.5-flash',       # Fallback
                'gemini-1.5-pro'          # Fallback (slower, lower quota)
            ]
            self.active_model_name = self.candidate_models[0]
            print(f"--- GeminiClient: Configured. Defaulting to {self.active_model_name} ---")
            
        except Exception as e:
            print(f"❌ Gemini Configuration Failed: {e}")
            self.configured = False

    def generate_content(self, prompt, model_type='flash', system_instruction=None):
        """
        Generates content using Gemini API with robust Fallback Rotation.
        If one model hits a quota limit, it automatically rotates to the next one.
        """
        if not self.configured:
            return json.dumps({"error": "Gemini API Key missing or invalid."})

        # Define Fallback Chains (Order matters: Prefer fastest/newest first)
        if model_type == 'pro':
            model_chain = [
                'gemini-2.0-flash-exp',          # Use 2.0 Flash as "Pro" equivalent for now (smarter than 1.5 Flash)
                'gemini-exp-1206',               # Experimental model
                'gemini-1.5-pro',                # Standard Pro
                'gemini-1.5-pro-latest'          # Latest alias
            ]
        else:
            model_chain = [
                'gemini-2.0-flash-exp',          # Primary Flash
                'gemini-1.5-flash',              # Standard Flash (might 404 but try anyway)
                'gemini-1.5-flash-8b',           # Tiny Flash
                'gemini-1.5-flash-latest'        # Latest alias
            ]

        # Configuration for generation
        generation_config = {
            "temperature": 0.7,
            "top_p": 0.95,
            "top_k": 40,
            "max_output_tokens": 8192,
        }

        # Try each model in the chain
        last_error = None
        
        for model_name in model_chain:
            try:
                # Instantiate model (some might 404 instantly)
                model = genai.GenerativeModel(
                    model_name=model_name,
                    generation_config=generation_config,
                    system_instruction=system_instruction
                )
                
                # Try to generate
                # print(f"Trying Model: {model_name}...") 
                response = model.generate_content(prompt)
                return response.text
                
            except Exception as e:
                error_str = str(e)
                last_error = error_str
                
                # Analyze Error Type
                is_quota = "429" in error_str or "quota" in error_str.lower() or "503" in error_str
                is_not_found = "404" in error_str or "not found" in error_str.lower()
                
                if is_quota:
                    print(f"⚠️ Quota Hit on {model_name}. Rotating to next model...")
                    time.sleep(1) # Brief pause before rotation
                    continue # Try next model
                elif is_not_found:
                    print(f"⚠️ Model {model_name} Not Found (404). Rotating...")
                    continue
                else:
                    # If it's a random 500 or unknown error, try next mode anyway to be safe
                    print(f"⚠️ Unexpected Error on {model_name}: {e}. Rotating...")
                    continue

        # If we exit loop, all models failed
        return json.dumps({
            "error": "All Gemini Models Failed (Quota or 404)", 
            "details": f"Tried {len(model_chain)} models. Last error: {last_error}"
        })

    def get_embedding(self, text):
        """
        Generates vector embedding using 'text-embedding-004'.
        """
        if not self.configured: return []
        
        try:
            # Brief sleep to avoid hitting embedding rate limits immediately after generation
            time.sleep(1) 
            result = genai.embed_content(
                model="models/text-embedding-004",
                content=text,
                task_type="retrieval_document",
                title="Embedding"
            )
            return result['embedding']
        except Exception as e:
            print(f"Embedding Error: {e}")
            return []

    def count_tokens(self, text):
        return len(text) // 4 # Rough approximation

# Singleton instance
try:
    gemini_client = GeminiClient()
except Exception as e:
    gemini_client = None
    print(f"AI Client Init Failed: {e}")
