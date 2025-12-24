import streamlit as st
from src.ui_components import card, agent_response_card
from src.agents.cleaning_agent import CleaningAgent

def show():
    st.markdown("<h1>🧹 Data Cleaning</h1>", unsafe_allow_html=True)
    
    if 'dataset' not in st.session_state:
        st.warning("No dataset found.")
        return

    df = st.session_state['dataset']
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown("### Quality Metrics")
        st.write(f"**Missing:** {df.isnull().sum().sum()}")
        st.write(f"**Duplicates:** {df.duplicated().sum()}")
        
        # Phase 16: Export Data
        from src.export_utils import convert_df_to_csv
        csv = convert_df_to_csv(df)
        st.download_button(
            label="📥 Download Cleaned CSV",
            data=csv,
            file_name="cleaned_dataset.csv",
            mime="text/csv"
        )
        
    with col2:
        if st.button("🤖 Analyze Quality Issues", type="primary"):
            agent = CleaningAgent()
            with st.spinner("Hunting for dirt..."):
                context = {
                    "missing_stats": df.isnull().sum().to_dict(),
                    "duplicates": int(df.duplicated().sum())
                }
                response = agent.run(context)
            
            agent_response_card("Cleaning Agent", response)
            
            # Actionable Cleaning
            actions = response.get('actions', [])
            if actions:
                st.markdown("### 🛠️ Recommended Fixes")
                import ast
                for i, action in enumerate(actions):
                    # Robustness: Handle if LLM returned stringified dicts
                    if isinstance(action, str):
                        try:
                            action = ast.literal_eval(action)
                        except:
                            pass # Keep as string if eval fails

                    col1, col2 = st.columns([3, 1])
                    with col1:
                        if isinstance(action, dict):
                            st.info(f"**{action.get('column', 'Unknown')}**: {action.get('type', 'Custom')} — *{action.get('reason', '')}*")
                        else:
                            st.write(action) # Fallback
                    with col2:
                        key = f"fix_{i}"
                        if st.button("Apply Fix", key=key):
                            try:
                                if action['type'] == 'drop_duplicates':
                                    df.drop_duplicates(inplace=True)
                                    st.success("Duplicates dropped!")
                                    
                                    # Phase 13: Log Activity
                                    from src.db_ops import log_activity
                                    if st.session_state.get('user_id'):
                                        log_activity(st.session_state['user_id'], "APPLY_FIX", f"Cleaning: {action['type']}")
                                elif action['type'] == 'drop_na':
                                    df.dropna(subset=[action['column']], inplace=True)
                                    st.success(f"Dropped NAs in {action['column']}")
                                elif action['type'] == 'fill_mean':
                                    val = df[action['column']].mean()
                                    df[action['column']].fillna(val, inplace=True)
                                    st.success(f"Filled {action['column']} with {val:.2f}")
                                elif action['type'] == 'fill_median':
                                    val = df[action['column']].median()
                                    df[action['column']].fillna(val, inplace=True)
                                    st.success(f"Filled {action['column']} with {val:.2f}")
                                elif action['type'] == 'fill_mode':
                                    val = df[action['column']].mode()[0]
                                    df[action['column']].fillna(val, inplace=True)
                                    st.success(f"Filled {action['column']} with {val}")
                                
                                # Update Session State
                                st.session_state['dataset'] = df
                                st.rerun()
                                
                            except Exception as e:
                                st.error(f"Fix failed: {e}")
            else:
                st.info("No automatic fixes recommended.")
