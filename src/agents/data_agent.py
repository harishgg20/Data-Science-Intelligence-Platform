from src.agents.base_agent import BaseAgent

class DataUnderstandingAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Data Understanding Agent",
            role="Expert Data Scientist and Data Engineer"
        )

    def _build_prompt(self, context):
        """
        Expects context['columns'] (list), context['head'] (str/csv), context['dtypes'] (dict)
        """
        columns = context.get('columns', [])
        head_data = context.get('head', 'No data sample provided')
        dtypes = context.get('dtypes', {})

        return f"""
        Analyze the following dataset structure and sample data.
        
        Columns: {columns}
        Data Types: {dtypes}
        Sample Data (First 5 rows):
        {head_data}
        
        1. Identify the likely domain/topic of this dataset.
        2. Assess the quality (potential missing values, weird formats).
        3. Suggest the target variable if this looks like a supervised learning problem.
        4. Provide a high-level summary of what this data represents.
        
        Return JSON with keys: 'summary', 'details' (list of strings), 'confidence_score'.
        """
