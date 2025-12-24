from src.agents.base_agent import BaseAgent

class FeatureAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Feature Engineering Agent",
            role="Feature Engineering Expert"
        )

    def _build_prompt(self, context):
        columns = context.get('columns', [])
        data_summary = context.get('data_summary', '')

        return f"""
        Given the dataset columns: {columns}
        And overview: "{data_summary}"
        
        1. Suggest 3-5 new features that could be engineered to improve model performance.
        2. Examples: Binning continuous variables, One-hot encoding categorical ones, Interaction terms, or Date extraction.
        3. Explain WHY each feature would be useful.
        
        Return JSON with keys: 'summary', 'details' (list: "Feature: Reason"), 'confidence_score'.
        """
