from src.agents.base_agent import BaseAgent
from src.db_ops import get_user_history, save_user_summary

class MemoryAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Memory Agent",
            role="Psychological Profiler and Memory System"
        )
        self.model_type = 'pro'

    def _build_prompt(self, context):
        """
        Expects context['transcript']
        """
        transcript = context.get('transcript', '')
        
        return f"""
        Analyze the following user interaction history:
        
        {transcript}
        
        Based on this, write a concise 3-paragraph profile of the user:
        1. Estimated Skill Level (and why).
        2. Technical Interests detected.
        3. Stylistic Preferences (how they ask questions).
        
        Return JSON with key 'summary', 'details' (list), 'confidence_score'.
        """

    def generate_summary(self, user_id):
        """Analyzes recent history to build a user profile."""
        from src.db_ops import get_user_history, save_user_summary
        
        history = get_user_history(user_id, limit=30)
        if not history:
            return "Not enough data to generate a profile."
            
        # Format history for the prompt
        transcript = "\n".join([f"User: {h['prompt']}\nAI: {h['response'][:100]}..." for h in history])
        
        # Run via BaseAgent standard flow
        response = self.run({"transcript": transcript})
        
        # Extract plain text summary for DB storage
        summary_text = response.get('summary', str(response))
        
        # Save to DB
        save_user_summary(user_id, summary_text)
        
        return summary_text
