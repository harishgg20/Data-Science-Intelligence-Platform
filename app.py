import streamlit as st

st.set_page_config(
    page_title="Data Science Intelligence Platform",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🧠 Data Science Intelligence Platform")
st.markdown("### Powered by Gemini 1.5 & PostgreSQL")

if "user" not in st.session_state:
    st.info("Please login to continue (Mock Login for Phase 1)")
    if st.button("Login as Admin"):
        st.session_state["user"] = "admin"
        st.rerun()
else:
    st.success(f"Welcome back, {st.session_state['user']}!")
    
    st.subheader("System Status")
    col1, col2, col3 = st.columns(3)
    col1.metric("Database", "Connecting...", delta_color="off")
    col2.metric("Gemini API", "Not Configured", delta_color="off")
    col3.metric("Storage", "Local", delta_color="off")

    st.write("Navigate using the sidebar to access different modules.")
