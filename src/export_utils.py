import pandas as pd

def convert_history_to_markdown(history_data):
    """
    Converts a list of dictionary history items into a formatted Markdown string.
    Expected format: [{'agent': '...', 'prompt': '...', 'response': '...', 'created_at': '...'}, ...]
    """
    md_output = "# 📜 AI Interaction History Export\n\n"
    
    if not history_data:
        return md_output + "*No history found.*"

    for item in history_data:
        timestamp = item.get('created_at', 'Unknown Time')
        agent = item.get('agent', 'AI Agent')
        prompt = item.get('prompt', '')
        response = item.get('response', '')
        
        md_output += f"## 🗓️ {timestamp}\n"
        md_output += f"**User**: {prompt}\n\n"
        md_output += f"**{agent}**:\n{response}\n\n"
        md_output += "---\n\n"
        
    return md_output

def convert_df_to_csv(df):
    """
    Converts a Pandas DataFrame to a CSV string.
    """
    return df.to_csv(index=False).encode('utf-8')
