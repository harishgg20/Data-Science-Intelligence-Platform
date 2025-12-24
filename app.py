import streamlit as st
import time
from src.auth import AuthService
from src.ui_components import load_css
import src.pages.home as home_page
import src.pages.upload as upload_page
import src.pages.overview as overview_page
import src.pages.eda as eda_page
import src.pages.cleaning as cleaning_page
import src.pages.features as features_page
import src.pages.modeling as modeling_page
import src.pages.explanation as explanation_page
import src.pages.history as history_page
import src.pages.memory as memory_page
import src.pages.preferences as preferences_page
import src.pages.admin as admin_page

# Page Config
st.set_page_config(
    page_title="Data Science Intelligence Platform",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Custom Premium CSS
load_css()

# Initialize Session State
# Initialize Session State
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False
if "user" not in st.session_state:
    st.session_state["user"] = None
if "role" not in st.session_state:
    st.session_state["role"] = None
    
if "current_page" not in st.session_state:
    st.session_state["current_page"] = "Home"

print("--- App Startup: Begin ---")
try:
    auth_service = AuthService()
    print("--- AuthService Initialized ---")
except Exception as e:
    st.error(f"Critical System Failure: {e}")
    print(f"--- AuthService Failed: {e} ---")
    auth_service = None

# --- Authentication Logic ---
def login_page():
    st.markdown("<h1 style='text-align: center; margin-bottom: 30px;'>🧠 Data Science Intelligence Platform</h1>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div class="css-card">
            <h3 style="text-align: center;">Welcome Back</h3>
            <p style="text-align: center; color: #888;">Secure Login to SaaS Platform</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Initialize auth_mode in session state if not present
        if "auth_mode" not in st.session_state:
            st.session_state["auth_mode"] = "Login"

        # helper to update mode
        def update_auth_mode():
            st.session_state["auth_mode"] = st.session_state["auth_radio"]

        auth_mode = st.radio(
            "Choose Option", 
            ["Login", "Register"], 
            horizontal=True, 
            label_visibility="collapsed",
            key="auth_radio",
            index=0 if st.session_state["auth_mode"] == "Login" else 1,
            on_change=update_auth_mode
        )
        
        if st.session_state["auth_mode"] == "Login":
            st.subheader("🔐 Login")
            email = st.text_input("Email Address", key="login_email")
            password = st.text_input("Password", type="password", key="login_pass")
            
            if st.button("Login", type="primary", use_container_width=True):
                if email and password:
                    user, msg = auth_service.login_user(email, password)
                    if user:
                        st.balloons()
                        st.session_state["authenticated"] = True
                        st.session_state["user"] = user["username"] # This will be the email now (or name if we want?)
                        st.session_state["role"] = user["role"]
                        st.session_state["user_id"] = user["id"]
                        st.rerun()
                    else:
                        st.error(msg)
                else:
                    st.warning("Please enter credentials.")

        else:
            st.subheader("📝 Register")
            
            with st.form("register_form"):
                new_fullname = st.text_input("Full Name")
                new_email = st.text_input("Email")
                # Username removed
                col_p1, col_p2 = st.columns(2)
                with col_p1:
                    new_pass = st.text_input("Password", type="password")
                with col_p2:
                    confirm_pass = st.text_input("Confirm Password", type="password")
                
                submitted = st.form_submit_button("Create Account", use_container_width=True)
                
                if submitted:
                    if not (new_fullname and new_email and new_pass and confirm_pass):
                        st.warning("All fields are required.")
                    elif new_pass != confirm_pass:
                        st.error("Passwords do not match!")
                    else:
                        # removed new_user argument
                        success, msg = auth_service.register_user(new_pass, new_email, new_fullname)
                        if success:
                            st.success("Account Created! Redirecting to Login...")
                            time.sleep(1)
                            st.session_state["auth_mode"] = "Login" # Switch back to login
                            st.rerun() 
                        else:
                            st.error(msg)

# --- Navigation & Layout ---
def main_layout():
    # Sidebar Navigation
    with st.sidebar:
        st.image("https://cdn-icons-png.flaticon.com/512/2103/2103633.png", width=50)
        st.markdown(f"### Hello, {st.session_state['user']}")
        st.caption("Pro Member")
        st.markdown("---")
        
        menu = {
            "Home": "🏠",
            "Upload Dataset": "📂",
            "Dataset Overview": "📊",
            "Automated EDA": "📈",
            "Data Cleaning": "🧹",
            "Feature Engineering": "🛠️",
            "Model Training": "🧠",
            "AI Explanation": "🔮",
            "My History": "📜",
            "Memory Search": "🧠",
            "Preferences": "⚙️",
            "Admin Dashboard": "🛡️"
        }
        
        # Phase 13: Activity Tracking
        from src.db_ops import log_activity
        
        for name, icon in menu.items():
            if st.button(f"{icon}  {name}", use_container_width=True, key=name):
                st.session_state["current_page"] = name
                
                # Log only if user is logged in
                if st.session_state.get("user_id"):
                    log_activity(st.session_state["user_id"], "VIEW_PAGE", name)
                    
                st.rerun()
        
        st.markdown("---")
        if st.button("Logout", type="secondary"):
            st.session_state.clear()
            st.rerun()

    # Route Content
    page = st.session_state["current_page"]
    
    if page == "Home":
        home_page.show()
    elif page == "Upload Dataset":
        upload_page.show()
    elif page == "Dataset Overview":
        overview_page.show()
    elif page == "Automated EDA":
        eda_page.show()
    elif page == "Data Cleaning":
        cleaning_page.show()
    elif page == "Feature Engineering":
        features_page.show()
    elif page == "Model Training":
        modeling_page.show()
    elif page == "AI Explanation":
        explanation_page.show()
    elif page == "My History":
        history_page.show()
    elif page == "Memory Search":
        memory_page.show()
    elif page == "Preferences":
        preferences_page.show()
    elif page == "Admin Dashboard":
        admin_page.show()
    else:
        st.title(f"{page}")
        st.info("🚧 Module under construction in Phases 8-19.")

# --- App Entry ---
if not st.session_state["authenticated"]:
    login_page()
else:
    main_layout()
