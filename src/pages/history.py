import streamlit as st
from src.ui_components import card
from src.db_ops import get_user_history

def show():
    st.markdown("<h1>📜 AI Interaction History</h1>", unsafe_allow_html=True)
    
    user_id = st.session_state.get('user_id')
    if not user_id:
        st.error("Please login to view history.")
        return

    history = get_user_history(user_id)
    
    history = get_user_history(user_id)
    
    if not history:
        st.info("No AI interactions recorded yet. Go use some agents!")
        return

    # Phase 16: Export History
    from src.export_utils import convert_history_to_markdown
    md_data = convert_history_to_markdown(history)
    
    st.download_button(
        label="📥 Export Chat Logs (Markdown)",
        data=md_data,
        file_name="ai_history_export.md",
        mime="text/markdown"
    )
    
    # Phase 17: Session Replay
    if st.button("▶️ Start Session Replay"):
        st.toast("Replaying session history...", icon="🎬")
        replay_container = st.empty()
        
        # Sort history by time ASC for replay
        replay_history = sorted(history, key=lambda x: x['created_at'])
        
        for item in replay_history:
            import time
            with replay_container.container():
                # User bubble
                with st.chat_message("user"):
                    st.write(item['prompt'])
                time.sleep(1.0) # Pause for effect
                
                # AI bubble
                with st.chat_message("assistant"):
                    try:
                        import json
                        resp = json.loads(item['response'])
                        st.write(f"**{item['agent']}**: {resp.get('summary', '')}")
                        if resp.get('details'):
                            st.write(resp['details'])
                    except:
                        st.write(f"**{item['agent']}**: {item['response']}")
                time.sleep(1.5) # Read time
                
        st.success("Replay Complete!")

    st.markdown("### Recent Timeline")
    import json
    
    # Phase 8: Session Grouping
    # Group by Date
    sessions = {}
    for item in history:
        date_key = item['created_at'].strftime('%Y-%m-%d')
        if date_key not in sessions:
            sessions[date_key] = []
        sessions[date_key].append(item)
        
    session_dates = sorted(sessions.keys(), reverse=True)
    selected_date = st.sidebar.selectbox("📅 Select Session Date", session_dates)
    
    # Filter View
    filtered_history = sessions[selected_date]
    st.caption(f"Showing {len(filtered_history)} interactions for {selected_date}")

    for item in filtered_history:
        with st.expander(f"{item['created_at'].strftime('%H:%M')} - {item['agent']}", expanded=True):
            st.markdown(f"**🗣️ You:** {item['prompt']}")
            
            # Try to parse JSON response
            try:
                resp_json = json.loads(item['response'])
                summary = resp_json.get('summary', 'No summary')
                details = resp_json.get('details', [])
                
                st.markdown(f"**🤖 AI:** {summary}")
                if details:
                    st.json(details)
            except:
                # Fallback for plain text or errors
                st.markdown(f"**🤖 AI:** {item['response']}")
