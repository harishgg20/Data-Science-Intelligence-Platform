from src.agents.base_agent import BaseAgent

class CleaningAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Cleaning Agent",
            role="Data Quality Specialist"
        )

    def _build_prompt(self, context):
        """
        Expects context['missing_stats'] (dict), context['duplicates'] (int)
        """
        missing_stats = context.get('missing_stats', {})
        duplicates = context.get('duplicates', 0)

        return f"""
        Analyze the following data quality metrics:
        
        Missing Values per Column: {missing_stats}
        Duplicate Rows: {duplicates}
        
        1. Access the severity of data quality issues.
        2. RETURN JSON ONLY with keys:
           - 'summary': Assessment.
           - 'actions': List of objects in recommended order:
             - 'type': 'drop_duplicates', 'drop_na', 'fill_mean', 'fill_median', 'fill_mode'
             - 'column': column name (or 'all' for duplicates)
             - 'reason': Short explanation.
        
        Example JSON:
        {{
            "summary": "Found duplicates and missing ages.",
            "actions": [
                {{"type": "drop_duplicates", "column": "all", "reason": "5 identical rows found"}},
                {{"type": "fill_median", "column": "Age", "reason": "Skewed distribution, median is safer"}}
            ],
            "confidence_score": 90
        }}
        """
