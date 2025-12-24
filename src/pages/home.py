import streamlit as st
print("--- home.py: imported streamlit ---")
from src.ui_components import card, metric_card
print("--- home.py: imported ui_components ---")
from src.ai_core import gemini_client
print("--- home.py: imported ai_core ---")
# gemini_client = None # Mock it for now

def show():
    st.markdown("<h1 style='text-align: center; margin-bottom: 2rem;'>🚀 Intelligence Dashboard</h1>", unsafe_allow_html=True)

    # Check AI Status
    ai_status = "Online" if gemini_client else "Offline"
    
    # Phase 14: Dynamic Dashboard
    user_id = st.session_state.get('user_id')
    stats = {}
    
    if user_id:
        from src.db_ops import get_user_dashboard_stats
        stats = get_user_dashboard_stats(user_id)
        
    # Gamification Stats
    level = stats.get('level', 1)
    xp = stats.get('xp', 0)
    next_xp = stats.get('next_level_xp', 1000)
    
    # Progress Bar
    progress = min(max((xp % 1000) / 1000, 0.0), 1.0) # Simple modulo logic for levels
    
    st.markdown(f"""
    <div style="background-color: #1E1E1E; padding: 15px; border-radius: 10px; margin-bottom: 20px; border: 1px solid #333;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom: 5px;">
            <span style="color: #00ADB5; font-weight: bold; font-size: 1.2em;">⭐ Lvl {level} Data Scientist</span>
            <span style="color: #aaa; font-size: 0.9em;">{xp} / {next_xp} XP</span>
        </div>
        <div style="width: 100%; background-color: #333; height: 10px; border-radius: 5px;">
            <div style="width: {progress*100}%; background-color: #00ADB5; height: 100%; border-radius: 5px; transition: width 0.5s;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Top Metrics Row
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("AI Interactions", str(stats.get('total_queries', 0)), "Lifetime")
    with c2:
        metric_card("Favorite Agent", stats.get('favorite_agent', 'N/A'), "Most Used")
    with c3:
        metric_card("Models Trained", str(stats.get('models_trained', 0)), "Experiments")
    with c4:
        metric_card("Gemini AI", ai_status, "API Connected")

    st.markdown("---")

    # Recent Activity & Quick Actions
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("📊 Weekly Activity")
        if stats.get('activity_trend'):
            import pandas as pd
            trend_data = stats['activity_trend']
            df_trend = pd.DataFrame(trend_data, columns=['Date', 'Actions'])
            st.bar_chart(df_trend.set_index('Date'))
        else:
            st.info("No activity recorded this week. Start exploring!")

    with col2:
        st.subheader("Quick Actions")
        if st.button("📂 Upload New Dataset", use_container_width=True):
            st.session_state['current_page'] = "Upload Dataset"
            st.rerun()
            
        if st.button("🤖 Launch AI Agent", use_container_width=True):
            st.session_state['current_page'] = "Automated EDA" 
            st.rerun()
            
        if st.button("⚙️ System Settings", use_container_width=True):
            st.session_state['current_page'] = "Preferences"
            st.rerun()
