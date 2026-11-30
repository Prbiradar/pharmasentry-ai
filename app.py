import streamlit as st
import pandas as pd
import streamlit.components.v1 as components
import os
from supabase import create_client

st.set_page_config(
    page_title="PharmaSentry AI",
    page_icon="💊",
    layout="wide"
)

# SUPABASE AUTHENTICATION CONNECTION

SUPABASE_URL = st.secrets["SUPABASE_URL"]
SUPABASE_KEY = st.secrets["SUPABASE_KEY"]

if "supabase_client" not in st.session_state:
    st.session_state.supabase_client = create_client(
        SUPABASE_URL,
        SUPABASE_KEY
    )

supabase = st.session_state.supabase_client
@st.cache_data
def load_drugs():
    file_path = "Drug_Master.csv"

    if os.path.exists(file_path):
        df = pd.read_csv(file_path, encoding="utf-8-sig").fillna("")
        df.columns = df.columns.str.strip()
        return df

    return pd.DataFrame()

@st.cache_data
def load_interactions():
    file_path = "Interaction_Master.csv"

    if os.path.exists(file_path):
        df = pd.read_csv(file_path, encoding="utf-8-sig").fillna("")
        df.columns = df.columns.str.strip()
        return df

    return pd.DataFrame()

drugs = load_drugs()
interactions = load_interactions()

# ==========================================
# PHARMASENTRY AI - USER AUTHENTICATION
# ==========================================

if "authenticated_user" not in st.session_state:
    st.session_state.authenticated_user = None

# LOGIN PAGE DESIGN

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #071A35, #123E68, #087E8B);
}

/* Main headings */
.stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label, .stApp .stMarkdown {
    color: #FFFFFF !important;
}

/* Login title */
.login-title {
    text-align: center;
    color: #FFFFFF !important;
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 5px;
}

/* Subtitle */
.login-subtitle {
    text-align: center;
    color: #FFFFFF !important;
    font-size: 15px;
    margin-bottom: 25px;
}

/* Input fields */
.stTextInput input {
    background-color: #FFFFFF !important;
    color: #111827 !important;
    border: 2px solid #38BDF8 !important;
    border-radius: 8px !important;
}

/* Input labels */
.stTextInput label {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

/* Radio buttons */
.stRadio label {
    color: #FFFFFF !important;
}

/* Buttons */
.stButton button {
    background-color: #00A6A6 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    min-height: 45px;
}
/* Quiz Submit Button */
.stFormSubmitButton button {
    background-color: #1565C0 !important;
    color: #FFFFFF !important;
    border: 2px solid #90CAF9 !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
    min-height: 48px !important;
}
/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #071A35;
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# PASSWORD RECOVERY LINK HANDLING
# ==========================================

if "recovery_mode" not in st.session_state:
    st.session_state.recovery_mode = False

if "recovery_error" not in st.session_state:
    st.session_state.recovery_error = None

recovery_code = st.query_params.get("code")

if recovery_code and not st.session_state.recovery_mode:

    try:
        recovery_response = supabase.auth.exchange_code_for_session(
            {"auth_code": recovery_code}
        )

        st.session_state.authenticated_user = recovery_response.user
        st.session_state.recovery_mode = True

        st.query_params.clear()
        st.rerun()

    except Exception as e:
        st.session_state.recovery_error = str(e)
        st.query_params.clear()

# ==========================================
# SET NEW PASSWORD SCREEN
# ==========================================

if st.session_state.recovery_mode:

    st.title("🔐 Reset Your Password")

    st.write("Create a new password for your PharmaSentry AI account.")

    new_password = st.text_input(
        "New Password",
        type="password",
        key="new_password"
    )

    confirm_new_password = st.text_input(
        "Confirm New Password",
        type="password",
        key="confirm_new_password"
    )

    if st.button("Update Password", use_container_width=True):

        if len(new_password) < 8:
            st.warning("Password must contain at least 8 characters.")

        elif new_password != confirm_new_password:
            st.error("Passwords do not match.")

        else:
            try:
                supabase.auth.update_user({
                    "password": new_password
                })

                st.success("Your password has been updated successfully.")

                st.session_state.recovery_mode = False
                st.session_state.authenticated_user = None

                supabase.auth.sign_out()

                st.rerun()

            except Exception as e:
                st.error("Password update failed.")
                st.code(str(e))

    st.stop()

# ==========================================
# LOGIN SCREEN
# ==========================================

if st.session_state.authenticated_user is None:

    # ==========================================
    # PHARMASENTRY AI LOGIN HEADER
    # ==========================================

    st.markdown(
        """
        <div style="
            text-align:center;
            padding:24px 10px 20px;
        ">

            <div style="
                display:flex;
                align-items:center;
                justify-content:center;
                gap:14px;
                flex-wrap:wrap;
            ">

                <span style="
                    display:inline-flex;
                    align-items:center;
                    justify-content:center;
                    width:65px;
                    height:65px;
                    border-radius:18px;
                    background:linear-gradient(145deg,#073B5C,#087E8B);
                    border:2px solid #FFD166;
                    box-shadow:0 0 16px rgba(0,229,255,0.45);
                    font-size:37px;
                ">🛡️</span>

                <span style="
                    font-size:clamp(27px,5vw,43px);
                    font-weight:900;
                    letter-spacing:1.2px;
                    background:linear-gradient(100deg,#00E5FF,#FFFFFF,#FFD166);
                    -webkit-background-clip:text;
                    background-clip:text;
                    -webkit-text-fill-color:transparent;
                ">PharmaSentry AI</span>

            </div>

            <div style="
                width:180px;
                height:3px;
                margin:17px auto 0;
                border-radius:5px;
                background:linear-gradient(90deg,transparent,#00E5FF,#FFD166,transparent);
            "></div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    # AUTHENTICATION OPTIONS

    auth_option = st.radio(
        "Choose an option",
        ["Sign In", "Create Account", "Forgot Password"],
        horizontal=True,
        key="authentication_option"
    )

    st.markdown("---")

    # ======================================
    # SIGN IN
    # ======================================

    if auth_option == "Sign In":

        st.subheader("Welcome Back")

        email = st.text_input(
            "Email Address",
            key="login_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button(
            "Sign In",
            use_container_width=True,
            key="login_button"
        ):

            if not email.strip() or not password:
                st.warning("Please enter your email and password.")

            else:
                try:
                    response = supabase.auth.sign_in_with_password({
                        "email": email.strip(),
                        "password": password
                    })

                    if response.user is not None:
                        st.session_state.authenticated_user = response.user
                        st.success("Login successful!")
                        st.rerun()

                    else:
                        st.error("Unable to sign in. Please try again.")

                except Exception as e:
                    st.error("Login failed. Please check your credentials.")
                    st.code(str(e))

    # ======================================
    # CREATE ACCOUNT
    # ======================================

    elif auth_option == "Create Account":

        st.subheader("Create Your Account")

        name = st.text_input(
            "Full Name",
            key="register_name"
        )

        email = st.text_input(
            "Email Address",
            key="register_email"
        )

        password = st.text_input(
            "Create Password",
            type="password",
            key="register_password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            key="confirm_password"
        )

        if st.button(
            "Create Account",
            use_container_width=True,
            key="register_button"
        ):

            if not name.strip():
                st.warning("Please enter your full name.")

            elif not email.strip():
                st.warning("Please enter your email address.")

            elif len(password) < 8:
                st.warning("Password must contain at least 8 characters.")

            elif password != confirm_password:
                st.error("Passwords do not match.")

            else:
                try:
                    response = supabase.auth.sign_up({
                        "email": email.strip(),
                        "password": password,
                        "options": {
                            "data": {
                                "full_name": name.strip()
                            }
                        }
                    })
