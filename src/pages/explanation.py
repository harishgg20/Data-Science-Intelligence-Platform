import streamlit as st
from src.ui_components import card, agent_response_card
from src.agents.explanation_agent import ExplanationAgent

def show():
    st.markdown("<h1>🔮 AI Explanation</h1>", unsafe_allow_html=True)
    
    # Mock data for demonstration until Training pipeline (Phase 7) is real
    st.info("Demonstration Mode: Explaining a hypothetical Random Forest model.")
    
    if st.button("🤖 Explain Model Decisions", type="primary"):
        agent = ExplanationAgent()
        with st.spinner("Interpreting weights..."):
            context = {
                "model_name": "RandomForestRegressor",
                "feature_importance": {"Age": 0.4, "Fare": 0.3, "Sex": 0.2}
            }
            response = agent.run(context)
        
        agent_response_card("Explanation Agent", response)
