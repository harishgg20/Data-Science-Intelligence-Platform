import streamlit as st
from src.ui_components import card

def show():
    st.markdown("<h1>📂 Upload Dataset</h1>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style='background: rgba(0, 173, 181, 0.1); padding: 20px; border-radius: 10px; border: 1px dashed #00ADB5; text-align: center; margin-bottom: 20px;'>
        <p>Supported formats: <b>CSV, Excel, JSON, Parquet</b></p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["📂 File Upload", "🗄️ SQL Query"])
    
    with tab1:
        uploaded_file = st.file_uploader("Drag and drop your file here", type=['csv', 'xlsx', 'json', 'parquet'])

        if uploaded_file is not None:
            card("File Detected", f"**Name:** {uploaded_file.name} <br> **Size:** {uploaded_file.size / 1024:.2f} KB", "✅")
            
            if st.button("🚀 Process & Analyze", type="primary"):
                st.info("Reading file and initializing AI Agents...")
                
                try:
                    # Basic reading (pandas)
                    import pandas as pd
                    if uploaded_file.name.endswith('.csv'):
                        df = pd.read_csv(uploaded_file)
                    elif uploaded_file.name.endswith('.xlsx'):
                        df = pd.read_excel(uploaded_file)
                    else:
                        st.error("Unsupported format for auto-analysis.")
                        return

                    # Persist to Session State
                    st.session_state['dataset'] = df
                    st.session_state['dataset_name'] = uploaded_file.name
                    
                    # Invoke Data Understanding Agent
                    from src.agents.data_agent import DataUnderstandingAgent
                    from src.ui_components import agent_response_card
                    
                    agent = DataUnderstandingAgent()
                    
                    with st.spinner("🤖 Data Agent is analyzing structure..."):
                        context = {
                            "columns": list(df.columns),
                            "columns": list(df.columns),
                            "head": df.head(3).to_string(), # Truncate to 3 rows for speed
                            "dtypes": str(df.dtypes.to_dict())
                        }
                        response = agent.run(context)
                        
                        # Handle API Errors gracefully
                        if 'error' in response:
                            st.warning(f"⚠️ Agent could not run fully due to API limits: {response['error']}")
                            st.caption(f"Details: {response.get('details', '')}")
                            # Provide a fallback summary so other pages don't break
                            st.session_state['data_summary'] = f"Dataset with {df.shape[0]} rows and {df.shape[1]} columns. (AI Summary Skipped)"
                        else:
                            # Save summary for other agents to use
                            st.session_state['data_summary'] = response.get('summary', '')

                    if 'error' not in response:
                        agent_response_card("Data Understanding Agent", response)
                    
                    st.success("Analysis Complete! Dataset saved to session.")
                    st.balloons()
                except Exception as e:
                    st.error(f"Analysis failed: {str(e)}")

    with tab2:
        st.info("Query your Internal Database or provide a connection string.")
        
        # Simple SQL Executor for demo
        sql_query = st.text_area("Enter SQL Query", "SELECT * FROM users LIMIT 5;")
        
        if st.button("Run SQL Command"):
            from src.db_ops import get_db_connection
            import pandas as pd
            
            conn = get_db_connection()
            if conn:
                try:
                    df = pd.read_sql(sql_query, conn)
                    st.dataframe(df)
                    
                    if st.button("💾 Save URL Result as Dataset"):
                        st.session_state['dataset'] = df
                        st.session_state['dataset_name'] = "SQL_Result"
                        st.success("SQL Result saved as current dataset!")
                except Exception as e:
                    st.error(f"SQL Error: {e}")
                finally:
                    conn.close()

        # Phase 17: Archive Feature
        if 'dataset' in st.session_state:
            st.divider()
            if st.button("📦 Archive Current Dataset (For Comparison)"):
                if 'dataset_archive' not in st.session_state:
                    st.session_state['dataset_archive'] = []
                
                st.session_state['dataset_archive'].append({
                    "name": st.session_state['dataset_name'],
                    "rows": st.session_state['dataset'].shape[0],
                    "cols": st.session_state['dataset'].shape[1],
                    "timestamp": "Just now"
                })
                st.success(f"Archived {st.session_state['dataset_name']}")
