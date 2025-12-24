import streamlit as st

def load_css():
    """Injects custom CSS from assets/style.css"""
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def card(title, content, icon="📄"):
    """Displays a styled card component."""
    st.markdown(f"""
    <div class="css-card">
        <h3 style="margin-top:0; color: #00ADB5;">{icon} {title}</h3>
        <p>{content}</p>
    </div>
    """, unsafe_allow_html=True)

def metric_card(label, value, delta=None):
    """Displays a custom metric card."""
    delta_html = f"<span style='color: #00ADB5; font-size: 0.8em;'>{delta}</span>" if delta else ""
    st.markdown(f"""
    <div class="css-card" style="text-align: center; padding: 15px;">
        <div style="font-size: 0.9em; color: #aaa;">{label}</div>
        <div style="font-size: 2em; font-weight: bold; color: white;">{value}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)

def agent_response_card(agent_name, response):
    """Displays a styled card for Agent output."""
    if "error" in response:
        st.error(f"**{agent_name} Error**: {response['error']}")
        return

    try:
        confidence = int(response.get('confidence_score', 0))
    except:
        confidence = 0
    conf_color = "#00ADB5" if confidence > 80 else "#FFC107" if confidence > 50 else "#F44336"

    st.markdown(f"""
    <div class="css-card" style="border-left: 5px solid {conf_color};">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <h3 style="margin:0; color: #00ADB5;">🤖 {agent_name}</h3>
            <div title="Confidence Score indicates how certain the AI is about its answer. Scores < 70% trigger auto-correction." 
                 style="background:{conf_color}22; color:{conf_color}; padding: 2px 8px; border-radius:10px; font-size:0.8em; border:1px solid {conf_color}; cursor: help;">
                Confidence: {confidence}%
            </div>
        </div>
        <hr style="margin: 10px 0; border-color: #444;">
        <p style="font-weight:bold; color:white;">{response.get('summary', 'No summary available.')}</p>
        <div style="margin-top:10px; color:#cccccc;">
            {''.join([f'<div style="margin-bottom:5px;">• {item}</div>' for item in response.get('details', [])])}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Phase 17: Explainability Trace
    if 'reasoning_trace' in response:
        with st.expander("🤔 How I thought about this (Reasoning Trace)"):
             st.info(response['reasoning_trace'])

    # Phase 12: Feedback Buttons
    summary_text = response.get('summary', 'na')
    button_key_base = f"{agent_name}_{len(summary_text)}_{int(confidence)}"
    
    col1, col2, col3 = st.columns([0.8, 0.1, 0.1])
    with col2:
        if st.button("👍", key=f"up_{button_key_base}", help="Helpful"):
            from src.db_ops import save_feedback
            save_feedback(st.session_state.get('user_id'), agent_name, 1)
            st.toast("Thanks for the positive feedback!", icon="✅")
            
    with col3:
        if st.button("👎", key=f"down_{button_key_base}", help="Not Helpful"):
            from src.db_ops import save_feedback
            save_feedback(st.session_state.get('user_id'), agent_name, 0)
            st.toast("We'll improve next time.", icon="📉")
