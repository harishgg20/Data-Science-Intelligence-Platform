from src.agents.base_agent import BaseAgent

class MlAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ML Agent",
            role="Machine Learning Architect"
        )

    def _build_prompt(self, context):
        target = context.get('target_col', 'Unknown')
        problem_type = context.get('problem_type', 'Unknown (Regression/Classification)')
        columns = context.get('columns', [])

        return f"""
        We are building a machine learning model.
        Target Variable: {target}
        Problem Type: {problem_type}
        Available Features: {columns}
        
        1. Recommend 3 suitable algorithms (e.g., Random Forest, XGBoost, Logistic Regression).
        2. For the top recommendation, suggest a starting hyperparameter search space.
        3. Mention any specific preprocessing needed for these models.
        
        Return JSON with keys: 'summary', 'details' (formatted list), 'confidence_score'.
        """
