import streamlit as st
from src.ui_components import card

def show():
    st.markdown("<h1>⚙️ Preferences</h1>", unsafe_allow_html=True)
    
    st.subheader("AI Personality")
    tone = st.select_slider("Response Tone", options=["Strict", "Professional", "Casual", "Funny"], value="Professional")
    st.write(f"Current Tone: **{tone}**")
    
    st.subheader("AI Visual Settings")
    theme = st.radio("Theme Mode", ["Dark (Glassmorphism)", "Light (Classic)"], index=0)
    
    st.markdown("---")
    st.subheader("🧠 AI Perception Profile")
    st.info("The AI analyzes your history to adapt to your style.")
    
    # Explainability Mode (Phase 17 Final)
    explain_mode = st.toggle("Enable Explainability Mode (Show Reasoning)", 
                            value=st.session_state.get('explainability_mode', False),
                            help="If enabled, AI agents will show their step-by-step reasoning.")
    st.session_state['explainability_mode'] = explain_mode
    
    from src.db_ops import get_user_summary
    current_summary = get_user_summary(st.session_state.get('user_id'))
    
    if current_summary:
        st.success("Current Profile:")
        st.write(current_summary)
    else:
        st.warning("No profile generated yet.")
        
    if st.button("🔄 Analyze My Persona"):
        from src.agents.memory_agent import MemoryAgent
        agent = MemoryAgent()
        with st.spinner("Reading your mind..."):
            summary = agent.generate_summary(st.session_state.get('user_id'))
            st.rerun()
    
    if st.button("Save Preferences"):
        st.success("Preferences updated! (Persisted in Phase 11)")
