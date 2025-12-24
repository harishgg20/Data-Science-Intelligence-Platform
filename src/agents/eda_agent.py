from src.agents.base_agent import BaseAgent

class EdaAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="EDA Agent",
            role="Senior Exploratory Data Analyst"
        )

    def _build_prompt(self, context):
        """
        Expects context['summary'] (from DataUnderstandingAgent) and context['columns'].
        """
        data_summary = context.get('summary', 'No summary provided')
        columns = context.get('columns', [])

        return f"""
        Given the following dataset overview: "{data_summary}"
        And columns: {columns}
        
        PERFORM A "GOOGLE-STYLE" COMPREHENSIVE EDA.
        Plan visualizations covering these 7 categories where applicable:
        1. Dataset Overview (Missing/Shape) - *Agent provides summary text*
        2. Univariate (Histograms/Boxplots for numerical, Counts for categorical)
        3. Bivariate (Scatter, Box vs Category)
        4. Multivariate (Heatmaps, Pairplots)
        5. Target Analysis (if target is detectable or specified)
        6. Time Series (if date column exists)
        7. Anomalies (Outliers)
        
        RETURN JSON ONLY with keys: 
           - 'summary': High-level strategic overview.
           - 'plots': List of objects in logical order (Univariate -> Bivariate -> Multi):
             - 'title': Clear, descriptive title (e.g., "Age Distribution (Univariate)")
             - 'type': 'histogram', 'box', 'bar', 'scatter', 'line', 'heatmap', 'correlation', 'count'
             - 'x': column name
             - 'y': column name (optional)
             - 'color': column name (optional)
             - 'explanation': Detailed EDA-style insight. Explain WHAT the graph shows (e.g., "Left-skewed distribution") and WHY it matters (e.g., "Suggests log transformation neeeded").
           - 'confidence_score': Int (0-100)
        
        Example JSON:
        {{
            "summary": "Full analysis covering distribution and correlations.",
            "plots": [
                {{"title": "Distribution of Age", "type": "histogram", "x": "Age", "explanation": "The histogram shows a right-skewed distribution with a long tail. This indicates most users are young, but there are significant outliers in the older age range. We should check for data entry errors > 100."}},
                {{"title": "Income vs Education", "type": "box", "x": "Education", "y": "Income", "explanation": "The box plot reveals that higher education levels correlate with higher median income, as expected. However, the 'PhD' category has high variance, suggesting other factors are at play."}},
                {{"title": "Correlation Heatmap", "type": "correlation", "explanation": "Strong positive correlation (0.85) observed between 'bill_length' and 'flipper_length'. This suggests multicollinearity, meaning we might only need one of these features for modeling."}}
            ],
            "confidence_score": 98
        }}
        """
