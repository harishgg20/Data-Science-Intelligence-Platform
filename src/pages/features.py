import streamlit as st
from src.ui_components import card, agent_response_card
from src.agents.feature_agent import FeatureAgent

def show():
    st.markdown("<h1>🛠️ Feature Engineering</h1>", unsafe_allow_html=True)
    
    if 'dataset' not in st.session_state:
        st.warning("No dataset found.")
        return

    df = st.session_state['dataset']
    
    if st.button("🤖 Suggest New Features", type="primary"):
        agent = FeatureAgent()
        with st.spinner("Brainstorming features..."):
            context = {
                "columns": list(df.columns),
                "data_summary": st.session_state.get('data_summary', '')
            }
            response = agent.run(context)
        
        agent_response_card("Feature Engineering Agent", response)
