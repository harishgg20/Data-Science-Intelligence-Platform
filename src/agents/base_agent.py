import json
import time
import json_repair
from src.ai_core import gemini_client

class BaseAgent:
    def __init__(self, name, role):
        self.name = name
        self.role = role
        self.model_type = 'flash' # Default to faster model

    def run(self, context, model_type=None):
        """
        Executes the agent's main logic.
        Args:
            context (dict): Input data/context for the agent.
            model_type (str): Override default model ('flash' or 'pro').
        Returns:
            dict: Structured response including 'text', 'confidence', 'data'.
        """
        if not gemini_client:
            return {"error": "Gemini Client not initialized."}

        model = model_type if model_type else self.model_type
        prompt = self._build_prompt(context)
        
        # Phase 11: Personalization Injection
        import streamlit as st
        from src.db_ops import get_user_summary
        from src.ab_testing import get_or_assign_variant, get_variant_instruction
        
        user_id = st.session_state.get('user_id')
        
        # Profile
        user_profile = get_user_summary(user_id) if user_id else None
        profile_instruction = ""
        if user_profile:
            profile_instruction = f"\nADAPTATION INSTRUCTION: The user has the following profile: '{user_profile}'. Adapt your tone and complexity accordingly.\n"

        # Phase 12: A/B Testing Variant
        variant_instruction = ""
        if user_id:
            variant = get_or_assign_variant(user_id)
            variant_instruction = f"\n{get_variant_instruction(variant)}\n"

        # Phase 17: Explainability Mode
        explainability_instruction = ""
        if st.session_state.get('explainability_mode', False):
            explainability_instruction = "INCLUDE 'reasoning_trace' key in JSON with your step-by-step logical deduction."

        try:


            # Enforce structured output via system prompt or prompt engineering
            full_prompt = f"""
            Role: {self.role}
            {profile_instruction}
            {variant_instruction}
            Task: {prompt}
            
            IMPORTANT: Return response in valid JSON format with keys: 'summary', 'details', 'confidence_score' (0-100).
            DO NOT use markdown formatting (no ```json blocks).
            DO NOT add bullet points or conversational text. JUST THE JSON OBJECT.
            {explainability_instruction}
            """
            
            raw_response = gemini_client.generate_content(full_prompt, model_type=model)
            
            # Simple cleanup to ensure JSON parsing (Gemini can be chatty)
            clean_response = self._clean_json_string(raw_response)
            try:
                parsed_response = json.loads(clean_response)
            except json.JSONDecodeError:
                # Fallback: Try repairing the JSON (Handles Llama 3's extra brackets or missing quotes)
                try:
                    print(f"Standard JSON Parse failed. Attempting Repair on: {clean_response[:50]}...")
                    parsed_response = json_repair.repair_json(clean_response, return_objects=True)
                except Exception as e:
                    # Final Fail
                    print(f"JSON Repair Failed: {e}")
                    return {
                        "summary": "Agent Response (Non-JSON)",
                        "details": [clean_response],
                        "confidence_score": 0,
                        "debug_raw": clean_response
                    }
            
            # Phase 17: Self-Correction Loop
            # If confidence is low, we ask the model to critique and improve itself.
            # Ensure confidence is an integer
            try:
                confidence = int(parsed_response.get('confidence_score', 100))
            except (ValueError, TypeError):
                confidence = 0
                parsed_response['confidence_score'] = 0
            
            # Critical Fix: Update the dictionary with the integer value for the UI
            parsed_response['confidence_score'] = confidence
            
            if confidence < 70:
                print(f"Confidence {confidence}% is low using {model}. Triggering self-correction...")
                
                critique_prompt = f"""
                Original Task: {prompt}
                Original Response: {json.dumps(parsed_response)}
                
                CRITIQUE: The confidence score was low. Identify weak points in the response.
                IMPROVEMENT: Rewrite the response to be more accurate and helpful. 
                Maintain the same JSON structure keys: 'summary', 'details', 'confidence_score'.
                {explainability_instruction}
                """
                
                # Run correction (using same model for speed, could upgrade to 'pro' if needed)
                correction_raw = gemini_client.generate_content(critique_prompt, model_type=model)
                correction_clean = self._clean_json_string(correction_raw)
                parsed_response = json.loads(correction_clean)
                
                # Mark as corrected
                parsed_response['summary'] = "[Self-Corrected] " + parsed_response.get('summary', '')

            self.log_interaction(prompt, raw_response)
            return parsed_response

        except Exception as e:
            return {
                "error": f"Agent execution failed: {str(e)}", 
                "raw_response": locals().get("raw_response", "No response")
            }

    def _build_prompt(self, context):
        """Override this method to construct the specific prompt."""
        raise NotImplementedError

    def log_interaction(self, prompt, response):
        """Logs the interaction to DB."""
        import streamlit as st
        from src.db_ops import save_interaction
        
        user_id = st.session_state.get('user_id')
        if not user_id: return

        # Extract summary or use full JSON
        # For structured agents, response is a dict. Convert to string for storage.
        if isinstance(response, dict):
            import json
            response_text = json.dumps(response)
            confidence = response.get('confidence_score', 0)
        else:
            response_text = str(response)
            confidence = 0
        
        # Generate Embedding (Phase 9)
        embedding = None
        # try:
        #     # Embed the response details (or full text)
        #     embedding = self.client.get_embedding(response_text)
        # except Exception as e:
        #     print(f"Embedding generation failed: {e}")

        save_interaction(user_id, self.name, prompt, response_text, confidence, embedding)

    def _clean_json_string(self, text):
        """Heuristic to extract JSON from Markdown code blocks if present."""
        try:
            # Case 1: Triple Backticks
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            elif "```" in text:
                text = text.split("```")[1].split("```")[0]
            
            # Case 2: Brute force search for outermost {}
            start = text.find('{')
            end = text.rfind('}') + 1
            if start != -1 and end != -1:
                text = text[start:end]
                
            return text.strip()
        except Exception:
            return text # Return original if heuristic fails
