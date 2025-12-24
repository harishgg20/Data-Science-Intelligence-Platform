import streamlit as st
from src.ui_components import card
from src.db_ops import search_user_memory
from src.ai_core import GeminiClient
import json

def show():
    st.markdown("<h1>🧠 Semantic Memory Search</h1>", unsafe_allow_html=True)
    
    user_id = st.session_state.get('user_id')
    if not user_id:
        st.error("Please login.")
        return
    
    query = st.text_input("Ask your knowledge base:", placeholder="e.g., What did we find about Age distribution?")
    
    if query:
        with st.spinner("Searching neural database..."):
            try:
                # 1. Embed query
                client = GeminiClient()
                query_embedding = client.get_embedding(query)
                
                # 2. Search DB
                results = search_user_memory(user_id, query_embedding)
                
                # 3. Display
                st.markdown("### 🔍 Top Matches")
                if not results:
                    st.info("No relevant memories found.")
                
                for res in results:
                    # Parse response content
                    content_preview = res['response'][:200] + "..."
                    try:
                        json_resp = json.loads(res['response'])
                        content_preview = json_resp.get('summary', content_preview)
                    except:
                        pass
                        
                    card(
                        f"Relevance: {res['score']:.2f}",
                        f"**Found in:** {res['agent']}<br>**Memory:** {content_preview}",
                        "💡"
                    )
                    with st.expander("View Full Detail"):
                        st.write(res['response'])
                        
            except Exception as e:
                st.error(f"Search failed: {e}")
