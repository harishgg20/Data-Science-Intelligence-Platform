import streamlit as st
from src.ui_components import card, metric_card

def show():
    st.markdown("<h1>📊 Dataset Overview</h1>", unsafe_allow_html=True)
    
    if 'dataset' not in st.session_state:
        st.warning("No dataset found. Please upload one first.")
        if st.button("Go to Upload"):
            st.session_state["current_page"] = "Upload Dataset"
            st.rerun()
        return

    df = st.session_state['dataset']
    name = st.session_state.get('dataset_name', 'Unknown')
    summary = st.session_state.get('data_summary', 'No summary available.')

    # Header Card
    card(f"File: {name}", f"**AI Summary:** {summary}", "📁")

    # Metrics
    c1, c2, c3, c4 = st.columns(4)
    with c1: metric_card("Rows", df.shape[0])
    with c2: metric_card("Columns", df.shape[1])
    with c3: metric_card("Missing Values", df.isnull().sum().sum())
    with c4: metric_card("Duplicates", df.duplicated().sum())

    # Phase 17: Cross-Dataset Intelligence
    if 'dataset_archive' in st.session_state and st.session_state['dataset_archive']:
        st.markdown("### 🆚 Cross-Dataset Comparison")
        latest_archive = st.session_state['dataset_archive'][-1]
        
        diff_rows = df.shape[0] - latest_archive['rows']
        diff_cols = df.shape[1] - latest_archive['cols']
        
        c1, c2 = st.columns(2)
        with c1:
            st.info(f"Vs Archived '{latest_archive['name']}'")
        with c2:
            st.metric("Row Difference", df.shape[0], delta=diff_rows)

    st.markdown("### Preview")
    st.dataframe(df, use_container_width=True, height=600)
    
    st.markdown("### Columns & Types")
    st.json(df.dtypes.astype(str).to_dict())
