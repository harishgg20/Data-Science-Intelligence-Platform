from src.agents.base_agent import BaseAgent

class ExplanationAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Explanation Agent",
            role="Explainable AI Consultant"
        )
        self.model_type = 'pro'

    def _build_prompt(self, context):
        model_name = context.get('model_name', 'Generic Model')
        feature_importance = context.get('feature_importance', {})
        
        return f"""
        Explain the behavior of trained model: {model_name}.
        Top Feature Importances: {feature_importance}
        
        1. Provide a natural language explanation of what drives the model's predictions.
        2. Explain `why` the top features might be important in this context.
        3. Translate technical metrics into business insights.
        
        Return JSON with keys: 'summary', 'details', 'confidence_score'.
        """
