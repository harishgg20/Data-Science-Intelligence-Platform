import streamlit as st
from src.ui_components import card, agent_response_card
from src.agents.ml_agent import MlAgent

def show():
    st.markdown("<h1>🧠 Model Training</h1>", unsafe_allow_html=True)
    
    if 'dataset' not in st.session_state:
        st.warning("No dataset found.")
        return

    df = st.session_state['dataset']
    
    target = st.selectbox("Select Target Variable", df.columns)
    
    if st.button("🤖 Recommend Models", type="primary"):
        agent = MlAgent()
        
        # Phase 13: Log Activity
        from src.db_ops import log_activity
        if st.session_state.get("user_id"):
            log_activity(st.session_state["user_id"], "START_TRAINING", "Model Training")

        with st.spinner("Designing architecture..."):
            context = {
                "target_col": target,
                "problem_type": "Auto-Detect",
                "columns": list(df.columns)
            }
            response = agent.run(context)
        
        agent_response_card("ML Architect Agent", response)
