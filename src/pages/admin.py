import streamlit as st
from src.ui_components import metric_card
from src.db_ops import get_admin_stats

def show():
    st.markdown("<h1>🛡️ Admin Dashboard</h1>", unsafe_allow_html=True)
    
    role = str(st.session_state.get('role', '')).lower()
    if role != 'admin':
        st.error("⛔ Access Denied. Admins only.")
        return

    # Phase 16: Export System Report
    if st.button("📥 Download System Report"):
        stats = get_admin_stats()
        report = f"""
        System Report
        Generated: {str(pd.Timestamp.now())}
        
        Total Users: {stats.get('total_users')}
        Active Users (24h): {stats.get('dau')}
        Total AI Queries: {stats.get('total_ai_interactions')}
        
        Agent Distribution:
        {stats.get('agent_usage')}
        """
        st.download_button("Click to Download", report, "system_report.txt")

    stats = get_admin_stats()
    
    # KPI Row
    c1, c2, c3 = st.columns(3)
    with c1: metric_card("Total Users", stats.get('total_users', 0))
    with c2: metric_card("Active Users (24h)", stats.get('dau', 0))
    with c3: metric_card("Total AI Queries", stats.get('total_ai_interactions', 0))

    st.markdown("---")
    
    c1, c2 = st.columns(2)
    
    with c1:
        st.subheader("🤖 Agent Popularity")
        if stats.get('agent_usage'):
            import pandas as pd
            agent_data = stats['agent_usage']
            df_ag = pd.DataFrame(agent_data, columns=['Agent', 'Calls'])
            st.bar_chart(df_ag.set_index('Agent'))
        else:
            st.info("No agent data yet.")
            
    with c2:
        st.subheader("🧪 A/B Test Groups")
        if stats.get('ab_distribution'):
            # Simple table for now, or pie chart if desired
            for variant, count in stats['ab_distribution']:
                st.write(f"**Variant {variant}**: {count} users")
                st.progress(min(count/max(stats.get('total_users', 1), 1), 1.0))
        else:
            st.info("No A/B experiments active.")

    st.markdown("### 📜 Recent System Activity")
    if stats.get('recent_logs'):
        for log in stats['recent_logs']:
            # Tuple: (username, action, page, timestamp)
            st.caption(f"{log[3].strftime('%Y-%m-%d %H:%M:%S')} - **{log[0]}** performed **{log[1]}** on {log[2]}")
    else:
        st.info("No activity logs found.")
