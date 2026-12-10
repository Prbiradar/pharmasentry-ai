import streamlit as st
import pandas as pd
import streamlit.components.v1 as components
import os 
from datetime import date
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

@st.cache_data(ttl=60)
def load_drugs():
    file_path = "Drug_Master.csv"

    if os.path.exists(file_path):
        df = pd.read_csv(
            file_path,
            encoding="utf-8-sig"
        ).fillna("")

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

/* Main pharmaceutical background */
.stApp {
    background:
        radial-gradient(circle at 15% 15%, rgba(0,229,255,0.13), transparent 28%),
        radial-gradient(circle at 85% 80%, rgba(0,166,166,0.16), transparent 30%),
        linear-gradient(135deg, #071A35, #123E68, #087E8B);
}

/* General text */
.stApp h1, .stApp h2, .stApp h3,
.stApp p, .stApp label {
    color: #FFFFFF !important;
}

/* Login title */
.ps-login-title {
    text-align: center;
    font-size: clamp(30px, 5vw, 44px);
    font-weight: 900;
    letter-spacing: 1.3px;
    background: linear-gradient(100deg, #00E5FF, #FFFFFF, #FFD166);
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 5px 0;
}

/* Login subtitle */
.ps-login-subtitle {
    color: #BCECF0 !important;
    text-align: center;
    font-size: 14px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

/* Pharmaceutical illustration panel */
.ps-login-science {
    width: 100%;
    max-width: 700px;
    margin: 18px auto 22px auto;
    padding: 15px 12px;
    border-radius: 20px;
    text-align: center;
    background: linear-gradient(
        135deg,
        rgba(7,26,53,0.78),
        rgba(18,62,104,0.72),
        rgba(8,126,139,0.55)
    );
    border: 1px solid rgba(72,198,207,0.65);
    box-shadow: 0 10px 30px rgba(0,0,0,0.22);
}

.ps-login-science svg {
    width: 100%;
    max-width: 620px;
    height: auto;
    display: block;
    margin: auto;
}

.ps-login-caption {
    color: #8DECF0 !important;
    font-size: 12px !important;
    font-weight: 800 !important;
    letter-spacing: 2px;
    text-align: center;
    margin: 4px 0 !important;
}

.ps-login-tagline {
    color: #FFFFFF !important;
    font-size: 13px !important;
    text-align: center;
    margin: 5px 0 !important;
}

/* Authentication headings */
.stApp h2, .stApp h3 {
    font-weight: 800 !important;
}

/* Input fields */
.stTextInput input {
    background-color: #FFFFFF !important;
    color: #111827 !important;
    border: 2px solid #38BDF8 !important;
    border-radius: 9px !important;
    min-height: 43px;
}

.stTextInput input:focus {
    border: 2px solid #FFD166 !important;
    box-shadow: 0 0 0 2px rgba(0,229,255,0.18) !important;
}

/* Input labels */
.stTextInput label {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

/* Authentication option labels */
.stRadio label {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

.stRadio [role="radiogroup"] {
    background: rgba(7,26,53,0.38);
    padding: 12px;
    border: 1px solid rgba(72,198,207,0.4);
    border-radius: 12px;
}

/* Main buttons */
.stButton button,
.stLinkButton a {
    background: linear-gradient(135deg, #00A6A6, #087E8B) !important;
    color: #FFFFFF !important;
    border: 1px solid #48C6CF !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
    min-height: 46px !important;
    text-decoration: none !important;
}

.stButton button:hover,
.stLinkButton a:hover {
    background: linear-gradient(135deg, #087E8B, #075B78) !important;
    border: 1px solid #FFD166 !important;
    color: #FFFFFF !important;
}

/* Form submit buttons */
.stFormSubmitButton button {
    background: linear-gradient(135deg, #1565C0, #087E8B) !important;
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

/* Login separators */
.stApp hr {
    border-color: rgba(141,236,240,0.35) !important;
}

/* Mobile adjustments */
@media (max-width: 600px) {
    .ps-login-science {
        padding: 10px 5px;
        margin-top: 12px;
    }

    .ps-login-caption {
        font-size: 10px !important;
        letter-spacing: 1px;
    }

    .ps-login-tagline {
        font-size: 11px !important;
    }
}
/* QUIZ RESULT VISIBILITY FIX */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] div,
div[data-testid="stAlert"] span {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

div[data-testid="stMarkdownContainer"] h3 {
    color: #FFD166 !important;
}

div[data-testid="stMarkdownContainer"] p {
    color: #FFFFFF !important;
}

div[data-testid="stMarkdownContainer"] strong {
    color: #FFD166 !important;
}
/* PRACTICE BADGE HEADING VISIBILITY */
div[data-testid="stMarkdownContainer"] h1,
div[data-testid="stMarkdownContainer"] h2,
div[data-testid="stMarkdownContainer"] h3,
div[data-testid="stMarkdownContainer"] h4 {
    color: #FFD166 !important;
    -webkit-text-fill-color: #FFD166 !important;
    opacity: 1 !important;
}
/* BRONZE ACHIEVEMENT BADGE VISIBILITY */
div[data-testid="stMarkdownContainer"] h1,
div[data-testid="stMarkdownContainer"] h2,
div[data-testid="stMarkdownContainer"] h3,
div[data-testid="stMarkdownContainer"] h4 {
    color: #CD7F32 !important;
    -webkit-text-fill-color: #CD7F32 !important;
    opacity: 1 !important;
}
/* =====================================
   QUIZ RESULT - COMPLETE TEXT VISIBILITY
   ===================================== */

/* Bronze Achievement Badge */
div[data-testid="stMarkdownContainer"] h1,
div[data-testid="stMarkdownContainer"] h2,
div[data-testid="stMarkdownContainer"] h3,
div[data-testid="stMarkdownContainer"] h4 {
    color: #FFD166 !important;
    -webkit-text-fill-color: #FFD166 !important;
    opacity: 1 !important;
}

/* All quiz result paragraphs and text */
div[data-testid="stMarkdownContainer"] p,
div[data-testid="stMarkdownContainer"] span,
div[data-testid="stMarkdownContainer"] li {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
}

/* Bold score details */
div[data-testid="stMarkdownContainer"] strong,
div[data-testid="stMarkdownContainer"] b {
    color: #00E5FF !important;
    -webkit-text-fill-color: #00E5FF !important;
    opacity: 1 !important;
}

/* Answer Review heading */
div[data-testid="stMarkdownContainer"] h3 {
    color: #FFD166 !important;
}

/* Success notification */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
}

/* Ensure text remains visible */
div[data-testid="stMarkdownContainer"] {
    opacity: 1 !important;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# PHARMASENTRY AI - PROFESSIONAL APP THEME
# ==========================================

st.markdown("""
<style>

/* MAIN APPLICATION BACKGROUND */
.stApp {
    background: linear-gradient(
        135deg,
        #071A2F 0%,
        #0B2945 50%,
        #064B59 100%
    ) !important;
    color: #EAF6FF !important;
}

/* MAIN HEADINGS */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #FFFFFF !important;
    font-weight: 750 !important;
}

/* NORMAL TEXT */
.stApp p,
.stApp li,
.stApp label {
    color: #EAF6FF;
}

/* SIDEBAR BACKGROUND */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #09233D,
        #123B55
    ) !important;
}

section[data-testid="stSidebar"] * {
    color: #EAF6FF !important;
}

/* METRIC CARDS */
div[data-testid="stMetric"] {
    background: #123653 !important;
    border: 1px solid #087E8B !important;
    border-radius: 12px !important;
    padding: 12px !important;
}

/* EXPANDER */
div[data-testid="stExpander"] {
    background: #123653 !important;
    border: 1px solid #28758A !important;
    border-radius: 10px !important;
}

/* INPUT FIELDS */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background-color: #E8F4FA !important;
    color: #102A43 !important;
    border: 1px solid #36D6E4 !important;
    border-radius: 8px !important;
}

/* SELECT BOX */
.stSelectbox div[data-baseweb="select"] {
    background-color: #E8F4FA !important;
    color: #102A43 !important;
}

/* BUTTONS */
.stButton button,
.stDownloadButton button {
    background: linear-gradient(
        90deg,
        #087E8B,
        #126D9B
    ) !important;
    color: #FFFFFF !important;
    border: 1px solid #36D6E4 !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
}

/* BUTTON HOVER */
.stButton button:hover,
.stDownloadButton button:hover {
    background: #0B91A5 !important;
    color: #FFFFFF !important;
    border: 1px solid #FFFFFF !important;
}

/* TABLE BACKGROUND */
[data-testid="stDataFrame"] {
    background: #123653 !important;
    border-radius: 10px !important;
}

/* CAPTIONS */
[data-testid="stCaptionContainer"] {
    color: #B8D8E8 !important;
}

/* DIVIDERS */
hr {
    border-color: #28758A !important;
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
# PHARMASENTRY AI - REDESIGNED LOGIN HEADER
# ==========================================

    st.components.v1.html(
        """
        <!DOCTYPE html>
        <html>
        <head>
        <style>
            body {
                margin: 0;
                padding: 10px;
                background: transparent;
                font-family: Arial, sans-serif;
                text-align: center;
            }

            .brand {
                display: inline-flex;
                align-items: center;
                justify-content: center;
                width: 65px;
                height: 65px;
                border-radius: 19px;
                background: linear-gradient(145deg, #073B5C, #087E8B);
                border: 2px solid #FFD166;
                box-shadow: 0 0 20px rgba(0,229,255,0.4);
                font-size: 37px;
            }

            h1 {
                color: #FFFFFF;
                font-size: 32px;
                margin: 12px 0 5px;
                font-weight: 800;
            }

            .subtitle {
                color: #8DECF0;
                font-size: 12px;
                font-weight: bold;
                letter-spacing: 2px;
            }

            svg {
                width: 100%;
                max-width: 650px;
                height: 170px;
                margin-top: 12px;
            }

            .caption {
                color: #FFD166;
                font-size: 12px;
                font-weight: bold;
                letter-spacing: 1px;
            }

            .tagline {
                color: #FFFFFF;
                font-size: 13px;
                margin-top: 8px;
            }
        </style>
        </head>

        <body>

            <div class="brand">🛡️</div>

            <h1>PharmaSentry AI</h1>

            <div class="subtitle">
                INTELLIGENT PHARMACY & DRUG SAFETY PLATFORM
            </div>

            <svg viewBox="0 0 700 210"
                 xmlns="http://www.w3.org/2000/svg">

                <defs>
                    <linearGradient id="capsule"
                        x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" stop-color="#FFFFFF"/>
                        <stop offset="50%" stop-color="#8DECF0"/>
                        <stop offset="100%" stop-color="#00A6A6"/>
                    </linearGradient>
                </defs>

                <!-- Left capsule -->
                <g transform="translate(105 75) rotate(-32)">
                    <rect x="-48" y="-16" width="96" height="32"
                        rx="16" fill="url(#capsule)"
                        stroke="#FFFFFF" stroke-width="2"/>
                    <path d="M0 -16 V16"
                        stroke="#075B78" stroke-width="2"/>
                </g>

                <!-- Lower capsule -->
                <g transform="translate(195 145) rotate(22)">
                    <rect x="-39" y="-14" width="78" height="28"
                        rx="14" fill="#FFD166"
                        stroke="#FFFFFF" stroke-width="2"/>
                    <path d="M0 -14 V14"
                        stroke="#087E8B" stroke-width="2"/>
                </g>

                <!-- Benzene ring -->
                <g transform="translate(350 91)"
                    fill="none" stroke="#8DECF0"
                    stroke-width="3" stroke-linecap="round">

                    <path d="M0 -49 L42 -25 L42 25
                             L0 49 L-42 25 L-42 -25 Z"/>

                    <path d="M-27 -24 L-5 -37"/>
                    <path d="M29 -13 L29 13"/>
                    <path d="M-27 24 L-5 37"/>

                    <circle cx="0" cy="0" r="3"
                        fill="#FFD166" stroke="none"/>
                </g>

                <!-- Molecular connections -->
                <g stroke="#48C6CF" stroke-width="2.5" fill="none">
                    <path d="M392 91 L445 91 L470 55"/>
                    <path d="M308 91 L265 91 L245 55"/>
                    <path d="M350 140 L350 165 L390 185"/>
                </g>

                <g fill="#FFD166">
                    <circle cx="445" cy="91" r="5"/>
                    <circle cx="470" cy="55" r="5"/>
                    <circle cx="265" cy="91" r="5"/>
                    <circle cx="245" cy="55" r="5"/>
                    <circle cx="390" cy="185" r="4"/>
                </g>

                <!-- Right capsule -->
                <g transform="translate(570 75) rotate(32)">
                    <rect x="-48" y="-16" width="96" height="32"
                        rx="16" fill="url(#capsule)"
                        stroke="#FFFFFF" stroke-width="2"/>
                    <path d="M0 -16 V16"
                        stroke="#075B78" stroke-width="2"/>
                </g>

            </svg>

            <div class="tagline">
                💊 Medicines &nbsp; • &nbsp;
                🧬 Molecules &nbsp; • &nbsp;
                🛡️ Patient Safety
            </div>

            <div style="
                margin-top:18px;
                padding:12px 10px;
                border-top:1px solid rgba(141,236,240,0.30);
                text-align:center;
                font-family:Arial,sans-serif;
            ">
                <div style="
                    color:#8DECF0;
                    font-size:11px;
                    letter-spacing:2px;
                    margin-bottom:7px;
                ">
                    DEVELOPED BY
                </div>

                <div style="
                    color:#FFD166;
                    font-size:17px;
                    font-weight:800;
                    letter-spacing:0.5px;
                ">
                    Dr. Praveen R Biradar
                </div>

                <div style="
                    color:#FFFFFF;
                    font-size:11px;
                    letter-spacing:1px;
                    margin-top:8px;
                ">
                    PharmaSentry AI
                </div>

                <div style="
                    color:#8DECF0;
                    font-size:10px;
                    margin-top:4px;
                    letter-spacing:0.7px;
                ">
                    EDUCATIONAL PHARMACOVIGILANCE PLATFORM
                </div>
            </div>

        </body>
        </html>
        """,
        height=340,
        scrolling=False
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

                    st.success(
                        "Registration request submitted successfully."
                    )

                    st.info(
                        "Please check your email and verify your "
                        "account before signing in."
                    )

                except Exception:
                    st.error("Registration failed. Please try again.")

    # ======================================
    # FORGOT PASSWORD
    # ======================================

    elif auth_option == "Forgot Password":

        st.subheader("Reset Your Password")
        st.write(
            "Open the secure PharmaSentry AI recovery page "
            "to request a password reset email and create a new password."
        )

        st.link_button(
            "Open Secure Password Recovery",
            "https://prbiradar.github.io/pharmasentry-ai/reset-password.html",
            use_container_width=True
        )

        st.info(
            "Enter your registered email address on the recovery page. "
            "Check your inbox for the password reset link."
        )

    # ======================================
    # LOGIN FOOTER
    # ======================================

    st.markdown("---")

    st.markdown(
        "<center>Developed by <b>Dr. Praveen R Biradar</b>"
        "<br>PharmaSentry AI | Educational Pharmacovigilance Platform"
        "</center>",
        unsafe_allow_html=True
    )

    # STOP ONLY WHEN USER IS NOT AUTHENTICATED

    st.stop()

# ==========================================
# LOGGED-IN USER SECTION
# ==========================================

else:

    st.sidebar.markdown(
    f"""
    <div style="
        color: white;
        background-color: #17324d;
        padding: 12px;
        border-radius: 10px;
        border: 1px solid #48c6cf;
        font-weight: 600;
        overflow-wrap: anywhere;">
        Signed in:<br>
        {st.session_state.authenticated_user.email}
    </div>
    """,
    unsafe_allow_html=True
    )

    if st.sidebar.button("Logout", use_container_width=True):

        try:
            supabase.auth.sign_out()
        except Exception:
            pass

        st.session_state.authenticated_user = None
        st.rerun()

# ==========================================
# EXISTING APP NAVIGATION STARTS BELOW
# ==========================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Home",
        "Drug Safety Assistant",
        "Drug-ADR Safety Screening",
        "Drug Interaction Checker",
        "ADR Completeness Checker",
        "Pharmacovigilance Learning Centre",
        "🧬 ADR Signal Explorer",
        "Research Dashboard",
        "About"
    ]
)

def adr_signal_explorer(drugs):

    import streamlit as st
    import pandas as pd

    st.markdown("## 🧬 ADR Signal Explorer")

    st.markdown("""
    <div style="
        background:linear-gradient(135deg,#123B5D,#075B78);
        padding:15px;
        border-radius:12px;
        border:1px solid #00D5FF;
        color:#FFFFFF;
        margin-bottom:15px;
    ">
        Explore adverse drug reaction patterns, identify associated
        medicines, classify ADR categories and examine drug classes
        using the PharmaSentry AI drug database.
    </div>
    """, unsafe_allow_html=True)

    if drugs is None or drugs.empty:
        st.error("Drug database is not available.")
        return

    if "ps_adr_signal_results" not in st.session_state:
        st.session_state["ps_adr_signal_results"] = None

    with st.form("ps_adr_signal_search_form"):

        reaction = st.text_input(
            "Enter Adverse Drug Reaction",
            placeholder="Example: Nephrotoxicity, hepatotoxicity, nausea"
        )

        submitted = st.form_submit_button(
            "🔍 Explore ADR Signals",
            use_container_width=True
        )

    if submitted:

        st.session_state["ps_adr_signal_results"] = None

        if not reaction.strip():

            st.error("Please enter an adverse drug reaction.")

        else:

            search_term = reaction.strip().lower()

            results = []

            for _, record in drugs.iterrows():

                common_raw = record.get("Common_ADR", "")
                serious_raw = record.get("Serious_ADR", "")

                common = (
                    ""
                    if pd.isna(common_raw)
                    else str(common_raw).lower()
                )

                serious = (
                    ""
                    if pd.isna(serious_raw)
                    else str(serious_raw).lower()
                )

                common_match = search_term in common
                serious_match = search_term in serious

                if common_match or serious_match:

                    if common_match and serious_match:
                        category = "Common and Serious ADR"

                    elif serious_match:
                        category = "Serious ADR"

                    else:
                        category = "Common ADR"

                    results.append({
                        "Drug Name": record.get("Drug_Name", ""),
                        "Drug Class": record.get("Drug_Class", ""),
                        "ADR Category": category,
                        "Common ADR Details": (
                            record.get("Common_ADR", "")
                            if common_match else ""
                        ),
                        "Serious ADR Details": (
                            record.get("Serious_ADR", "")
                            if serious_match else ""
                        )
                    })

            if results:

                result_df = pd.DataFrame(results)

                st.session_state["ps_adr_signal_results"] = {
                    "reaction": reaction.strip(),
                    "data": result_df
                }

            else:

                st.session_state["ps_adr_signal_results"] = {
                    "reaction": reaction.strip(),
                    "data": pd.DataFrame()
                }

    signal_data = st.session_state.get(
        "ps_adr_signal_results"
    )

    if signal_data is not None:

        result_df = signal_data["data"]
        searched_reaction = signal_data["reaction"]

        st.markdown("---")
        st.markdown("### 📊 ADR Signal Summary")

        if not result_df.empty:

            total_matches = len(result_df)

            serious_count = result_df[
                result_df["ADR Category"].isin([
                    "Serious ADR",
                    "Common and Serious ADR"
                ])
            ].shape[0]

            common_count = result_df[
                result_df["ADR Category"].isin([
                    "Common ADR",
                    "Common and Serious ADR"
                ])
            ].shape[0]

            drug_class_count = result_df[
                "Drug Class"
            ].replace("", pd.NA).dropna().nunique()

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Matching Medicines",
                total_matches
            )

            col2.metric(
                "Common ADR Matches",
                common_count
            )

            col3.metric(
                "Serious ADR Matches",
                serious_count
            )

            col4.metric(
                "Drug Classes",
                drug_class_count
            )

            st.markdown("### 💊 Drug Association Results")

            st.dataframe(
                result_df,
                use_container_width=True,
                hide_index=True
            )

            st.markdown("### 🚨 ADR Severity Classification")

            category_counts = (
                result_df["ADR Category"]
                .value_counts()
                .reset_index()
            )

            category_counts.columns = [
                "ADR Category",
                "Number of Medicines"
            ]

            st.dataframe(
                category_counts,
                use_container_width=True,
                hide_index=True
            )

            st.markdown("### 🧪 Drug Class Analysis")

            class_data = (
                result_df["Drug Class"]
                .replace("", "Not Specified")
                .fillna("Not Specified")
                .value_counts()
                .reset_index()
            )

            class_data.columns = [
                "Drug Class",
                "Matching Medicines"
            ]

            st.bar_chart(
                class_data.set_index("Drug Class")
            )

            st.markdown("### 📄 Download ADR Signal Report")

            report_lines = [
                "PHARMASENTRY AI",
                "ADR SIGNAL EXPLORER REPORT",
                "=" * 55,
                "",
                f"Searched ADR: {searched_reaction}",
                f"Total Matching Medicines: {total_matches}",
                f"Common ADR Matches: {common_count}",
                f"Serious ADR Matches: {serious_count}",
                f"Drug Classes Identified: {drug_class_count}",
                "",
                "DRUG ASSOCIATION DETAILS",
                "=" * 55
            ]

            for i, item in enumerate(
                result_df.to_dict("records"),
                start=1
            ):

                report_lines.extend([
                    "",
                    f"Record {i}",
                    f"Drug Name: {item['Drug Name']}",
                    f"Drug Class: {item['Drug Class']}",
                    f"ADR Category: {item['ADR Category']}",
                    f"Common ADR Details: {item['Common ADR Details']}",
                    f"Serious ADR Details: {item['Serious ADR Details']}"
                ])

            report_lines.extend([
                "",
                "=" * 55,
                "IMPORTANT INTERPRETATION",
                "These results represent keyword matches in the available",
                "PharmaSentry AI drug database.",
                "They do not establish a causal relationship between a",
                "medicine and an adverse drug reaction.",
                "This analysis is not a validated pharmacovigilance",
                "signal detection or disproportionality analysis.",
                "Clinical and pharmacovigilance expert review is required.",
                "",
                "Generated by PharmaSentry AI"
            ])

            adr_report = "\n".join(report_lines)
   
            st.markdown("""
                <style>
                div.stDownloadButton > button {
                    background-color: #006B8F !important;
                    color: #FFFFFF !important;
                    border: 2px solid #00D9FF !important;
                    border-radius: 10px !important;
                    font-size: 16px !important;
                    font-weight: 800 !important;
                    min-height: 50px !important;
                    width: 100% !important;
                }

                div.stDownloadButton > button p {
                    color: #FFFFFF !important;
                    font-weight: 800 !important;
                }

                div.stDownloadButton > button:hover {
                    background-color: #0086A8 !important;
                    color: #FFFFFF !important;
                    border-color: #FFD166 !important;
                }

                div.stDownloadButton > button:focus {
                    color: #FFFFFF !important;
                    border: 2px solid #FFD166 !important;
                }
                </style>
            """, unsafe_allow_html=True)

            st.download_button(
                label="⬇️ DOWNLOAD ADR SIGNAL REPORT",
                data=adr_report,
                file_name="PharmaSentry_ADR_Signal_Report.txt",
                mime="text/plain",
                key="ps_download_adr_signal_report",
                use_container_width=True
            )

        else:

            st.markdown("""
            <div style="
                background:#713B16;
                color:#FFFFFF;
                padding:15px;
                border-radius:10px;
                border:1px solid #FFD166;
                font-weight:700;
            ">
                No direct keyword match found in the available drug database.
                Try another ADR keyword or spelling.
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")

    st.caption(
        "PharmaSentry AI | ADR keyword-based database exploration. "
        "Database matches are not confirmed clinical safety signals."
    )

if page == "Home":

    # HOME PAGE MEDICAL THEME
    st.markdown(
        """
        <style>
        .ps-home-hero {
            background: linear-gradient(125deg, #06172F 0%, #103F65 55%, #087E8B 100%);
            padding: 38px 24px;
            border-radius: 20px;
            border: 1px solid #21C5D5;
            text-align: center;
            margin-bottom: 25px;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.25);
        }

        .ps-home-logo {
            font-size: 55px;
            margin-bottom: 8px;
        }

        .ps-home-title {
            color: #FFFFFF !important;
            font-size: 38px !important;
            font-weight: 900 !important;
            margin: 5px 0 !important;
            letter-spacing: 1px;
        }

        .ps-home-subtitle {
            color: #8DECF0 !important;
            font-size: 16px !important;
            font-weight: 800 !important;
            letter-spacing: 1.5px;
        }

        .ps-home-tagline {
            color: #FFFFFF !important;
            font-size: 16px !important;
            font-weight: 600 !important;
            margin-top: 15px;
        }

        .ps-home-card {
            background: linear-gradient(145deg, #102D49, #164B68);
            border: 1px solid #168DA5;
            border-radius: 15px;
            padding: 20px 17px;
            min-height: 175px;
            margin-bottom: 15px;
            box-shadow: 0 5px 14px rgba(0,0,0,0.16);
        }

        .ps-home-card-icon {
            font-size: 34px;
            margin-bottom: 9px;
        }

        .ps-home-card-title {
            color: #FFFFFF !important;
            font-size: 17px !important;
            font-weight: 800 !important;
            margin-bottom: 8px !important;
        }

        .ps-home-card-desc {
            color: #D5EAF4 !important;
            font-size: 13px !important;
            line-height: 1.6 !important;
        }

        .ps-home-section {
            color: #22C6D5 !important;
            font-size: 23px !important;
            font-weight: 800 !important;
            margin-top: 22px !important;
            margin-bottom: 15px !important;
        }

        .ps-home-mini-card {
            background: linear-gradient(135deg, #102D49, #075B78);
            border: 1px solid #1CA9BD;
            border-radius: 12px;
            padding: 16px;
            min-height: 115px;
            text-align: center;
            margin-bottom: 12px;
        }

        .ps-home-mini-icon {
            font-size: 29px;
        }

        .ps-home-mini-title {
            color: #FFFFFF !important;
            font-weight: 800 !important;
            font-size: 14px !important;
            margin-top: 8px;
        }

        .ps-home-spotlight {
            background: linear-gradient(120deg, #173B5C, #075B78);
            padding: 22px;
            border-radius: 15px;
            border-left: 5px solid #FFD166;
            margin-top: 12px;
            margin-bottom: 20px;
        }

        .ps-home-spotlight-title {
            color: #FFD166 !important;
            font-size: 18px !important;
            font-weight: 800 !important;
        }

        .ps-home-spotlight-text {
            color: #FFFFFF !important;
            font-size: 15px !important;
            line-height: 1.7 !important;
        }

        .ps-home-footer {
            background: linear-gradient(135deg, #071A35, #123E5C);
            padding: 24px 16px;
            border-radius: 15px;
            border: 1px solid #21C5D5;
            text-align: center;
            margin-top: 25px;
        }

        .ps-home-footer p {
            color: #D7F0F5 !important;
            font-size: 13px !important;
            line-height: 1.7 !important;
        }

        .ps-home-footer h3 {
            color: #FFFFFF !important;
            font-size: 22px !important;
        }

        .ps-home-footer .ps-author {
            color: #FFD166 !important;
            font-size: 15px !important;
            font-weight: 800 !important;
        }
        </style>

        <div class="ps-home-hero">
            <div class="ps-home-logo">🛡️ 💊 🧬</div>
            <h1 class="ps-home-title">PharmaSentry AI</h1>
            <p class="ps-home-subtitle">
                INTELLIGENT PHARMACY & DRUG SAFETY PLATFORM
            </p>
            <p class="ps-home-tagline">
                Smarter Screening | Safer Medicines | Better Learning
            </p>
            <p style="color:#BCECF0;font-size:14px;font-weight:600;">
                Advancing Pharmacy Through Technology
            </p>
            <div style="font-size:25px;margin-top:12px;">
                🩺 🧪 💉 🏥
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # PHARMACY INTELLIGENCE HUB
    st.markdown(
        '<p class="ps-home-section">🧬 Pharmacy Intelligence Hub</p>',
        unsafe_allow_html=True
    )

    def render_home_card(icon, title, description):
        st.markdown(
            f"""
            <div class="ps-home-card">
                <div class="ps-home-card-icon">{icon}</div>
                <div class="ps-home-card-title">{title}</div>
                <div class="ps-home-card-desc">{description}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    col1, col2, col3 = st.columns(3)

    with col1:
        render_home_card(
            "💊",
            "Drug Safety Assistant",
            "Explore medicine information, drug classes, indications, "
            "adverse reactions and documented safety information."
        )

    with col2:
        render_home_card(
            "🛡️",
            "Drug-ADR Safety Screening",
            "Screen documented adverse drug reaction information "
            "and identify potential safety concerns."
        )

    with col3:
        render_home_card(
            "⚠️",
            "Drug Interaction Checker",
            "Explore documented drug-drug and drug-food interactions "
            "and their potential clinical significance."
        )

    col4, col5, col6 = st.columns(3)

    with col4:
        render_home_card(
            "📋",
            "ADR Completeness Checker",
            "Review essential information required for "
            "structured adverse drug reaction documentation."
        )

    with col5:
        render_home_card(
            "🎓",
            "Pharmacovigilance Learning Centre",
            "Strengthen knowledge of pharmacovigilance, "
            "ADR reporting and medicine safety."
        )

    with col6:
        render_home_card(
            "📊",
            "Research Dashboard",
            "Explore pharmacy research, drug safety information "
            "and academic innovation."
        )

    st.markdown("---")

    # ADDITIONAL PHARMACY TOOLS
    st.markdown(
        '<p class="ps-home-section">🏥 Advanced Pharmacy Tools</p>',
        unsafe_allow_html=True
    )

    tool1, tool2, tool3, tool4 = st.columns(4)

    with tool1:
        st.markdown(
            """
            <div class="ps-home-mini-card">
                <div class="ps-home-mini-icon">📝</div>
                <div class="ps-home-mini-title">
                    Clinical Case Reports
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with tool2:
        st.markdown(
            """
            <div class="ps-home-mini-card">
                <div class="ps-home-mini-icon">👨‍⚕️</div>
                <div class="ps-home-mini-title">
                    Patient Counselling
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with tool3:
        st.markdown(
            """
            <div class="ps-home-mini-card">
                <div class="ps-home-mini-icon">🦠</div>
                <div class="ps-home-mini-title">
                    Antimicrobial Stewardship
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with tool4:
        st.markdown(
            """
            <div class="ps-home-mini-card">
                <div class="ps-home-mini-icon">🔬</div>
                <div class="ps-home-mini-title">
                    Medication Safety
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("---")

    # EMERGING TRENDS
    st.markdown(
        '<p class="ps-home-section">🚀 Emerging Trends in Pharmacy</p>',
        unsafe_allow_html=True
    )

    with st.expander("🤖 Artificial Intelligence in Drug Discovery"):
        st.write(
            "Artificial intelligence can support molecular screening, "
            "drug design, prediction of drug properties and pharmaceutical "
            "research."
        )

    with st.expander("📱 Digital Pharmacovigilance"):
        st.write(
            "Digital reporting platforms, electronic safety databases "
            "and automated monitoring can support the identification "
            "and assessment of adverse drug reactions."
        )

    with st.expander("🧬 Precision Medicine"):
        st.write(
            "Genetic, biological and patient-specific factors can "
            "influence medicine response and treatment outcomes."
        )

    with st.expander("💉 Advanced Drug Delivery Systems"):
        st.write(
            "Nanotechnology, targeted delivery systems and innovative "
            "formulations are advancing pharmaceutical sciences."
        )

    with st.expander("🩺 Digital Therapeutics"):
        st.write(
            "Evidence-based software interventions can support "
            "healthcare management and patient care."
        )

    with st.expander("🧪 Clinical Pharmacy and Medication Safety"):
        st.write(
            "Clinical pharmacists contribute to medication review, "
            "patient counselling, medication reconciliation and "
            "the prevention of medication-related problems."
        )

    st.markdown("---")

    # PHARMACY LEARNING SPOTLIGHT
    st.markdown(
        '<p class="ps-home-section">🧠 Pharmacy Learning Spotlight</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="ps-home-spotlight">
            <p class="ps-home-spotlight-title">
                📘 Today's Learning Question
            </p>
            <p class="ps-home-spotlight-text">
                Why is pharmacovigilance important even after a
                medicine receives regulatory approval?
            </p>
            <hr style="border-color:#4B829B;">
            <p class="ps-home-spotlight-title">
                💡 Remember
            </p>
            <p class="ps-home-spotlight-text">
                Continuous monitoring helps identify previously
                unrecognized adverse drug reactions, evaluate
                medicine safety and improve patient protection.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # MEDICAL SAFETY MESSAGE
    st.markdown(
        """
        <div style="
            background:linear-gradient(120deg,#123B5D,#075B78);
            border:1px solid #21C5D5;
            border-radius:13px;
            padding:17px;
            text-align:center;
            margin-top:15px;
        ">
            <div style="font-size:30px;">❤️ 🛡️ 💊</div>
            <p style="
                color:#FFFFFF;
                font-size:16px;
                font-weight:800;
                margin-top:8px;
            ">
                PATIENT SAFETY IS OUR PRIORITY
            </p>
            <p style="
                color:#D5EAF4;
                font-size:13px;
                line-height:1.6;
            ">
                Promoting medicine safety, responsible pharmacy practice
                and evidence-informed healthcare education.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # FOOTER
    st.markdown(
        """
        <div class="ps-home-footer">
            <div style="font-size:35px;">🛡️ 💊</div>
            <h3>PharmaSentry AI</h3>
            <p class="ps-author">
                Developed by Dr. Praveen R Biradar
            </p>
            <p>
                Empowering pharmacy education through intelligent
                drug information, safety screening and
                pharmacovigilance innovation.
            </p>
            <p>
                Pharmacy Innovation | Drug Safety | Digital Healthcare
            </p>
            <p>
                Educational and research prototype.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

elif page == "Drug Safety Assistant":

    st.header("💊 Drug Safety Assistant")

    if drugs.empty:
        st.error("Drug database not found. Please check Drug_Master.csv.")
    elif "Drug_Name" not in drugs.columns:
        st.error("Drug_Name column is missing from the database.")
    else:
        drug_names = sorted(
            drugs["Drug_Name"].astype(str).unique().tolist()
        )

        selected_drug = st.selectbox(
            "Search and select a medicine",
            drug_names
        )

        result = drugs[
            drugs["Drug_Name"].astype(str) == selected_drug
        ].iloc[0]

        st.subheader(str(result.get("Drug_Name", "")))
        st.write("**Drug Class:**", result.get("Drug_Class", "Not available"))

        st.divider()

        fields = {
            "Indication": "Indications",
            "Common_ADR": "Common Adverse Drug Reactions",
            "Serious_ADR": "Serious Adverse Drug Reactions",
            "Warnings": "Warnings",
            "Contraindications": "Contraindications",
            "Monitoring": "Monitoring Recommendations",
            "Source": "Information Source",
            "Source_Date": "Source Date",
            "Verification_Status": "Verification Status"
        }

        for column, heading in fields.items():
            value = str(result.get(column, "")).strip()

            st.markdown("### " + heading)

            if value and value.lower() != "nan":
                st.write(value)
            else:
                st.warning("Information not yet entered or verified.")

        st.divider()
        st.caption(
            "Drug information is preliminary and requires verification "
            "against authoritative product labels and expert review."
        )

elif page == "Drug-ADR Safety Screening":

    st.header("💊 Drug-ADR Safety Screening")
    st.write("Compare reported reactions with the available drug database.")

    if drugs.empty:
        st.error("Drug database is not available.")

    else:
        selected_drug = st.selectbox(
            "Select suspected medicine",
            sorted(drugs["Drug_Name"].astype(str).unique()),
            key="screening_drug"
        )

        reaction = st.text_input(
            "Enter reported adverse reaction",
            placeholder="Example: Liver damage",
            key="reported_adr"
        )

        if st.button("Screen Drug-ADR Record", key="screen_adr"):

            if not reaction.strip():
                st.warning("Please enter an adverse reaction.")

            else:
                selected_record = drugs[
                    drugs["Drug_Name"].astype(str) == selected_drug
                ].iloc[0]

                import re

                def normalize_adr(value):
                    value = str(value).lower()
                    value = value.replace("/", " ")
                    value = value.replace("-", " ")
                    value = re.sub(r"[^a-z0-9 ]", " ", value)
                    return " ".join(value.split())

                
                aliases = {
                    "liver damage": ["hepatotoxicity", "liver injury"],
                    "hepatotoxicity": ["liver damage", "liver injury"],
                    "vomiting": ["emesis"],
                    "diarrhea": ["loose stools"],
                    "loose stools": ["diarrhea"],
                    "stomach pain": ["abdominal pain"],
                    "abdominal pain": ["stomach pain"],
                    "skin rash": ["rash"],
                    "rash": ["skin rash"],

                    "kidney damage": [
                        "nephrotoxicity",
                        "kidney injury",
                        "renal injury",
                        "renal toxicity"
                    ],
                    "nephrotoxicity": [
                        "kidney damage",
                        "kidney injury",
                        "renal injury",
                        "renal toxicity"
                    ],
                    "kidney injury": [
                        "nephrotoxicity",
                        "kidney damage",
                        "renal injury"
                    ],
                    "renal injury": [
                        "nephrotoxicity",
                        "kidney damage",
                        "kidney injury"
                    ],
                    "renal toxicity": [
                        "nephrotoxicity",
                        "kidney damage"
                    ],

                    "muscle pain": ["myalgia"],
                    "myalgia": ["muscle pain"]
                }

                def split_terms(value):
                    return [
                        normalize_adr(term)
                        for term in re.split(r"[,;]", str(value))
                        if normalize_adr(term)
                    ]

                reported_terms = split_terms(reaction)

                common_terms = split_terms(
                    selected_record.get("Common_ADR", "")
                )

                serious_terms = split_terms(
                    selected_record.get("Serious_ADR", "")
                )

                def find_matches(reported, database_terms):
                    matches = []

                    for term in reported:
                        possible_terms = [term] + aliases.get(term, [])

                        for db_term in database_terms:
                            if any(
                                possible == db_term
                                or possible in db_term
                                or db_term in possible
                                for possible in possible_terms
                            ):
                                matches.append((term, db_term))
                                break

                    return matches

                serious_matches = find_matches(
                    reported_terms, serious_terms
                )

                common_matches = find_matches(
                    reported_terms, common_terms
                )

                st.divider()
                st.subheader("Screening Result")

                st.write("Suspected Medicine:", selected_drug)
                st.write("Reported Reaction:", reaction)

                if serious_matches:
                      st.markdown(
                          """
                          <div style="
                              background-color: #FEE2E2;
                              color: #7F1D1D !important;
                              padding: 12px;
                              border-radius: 8px;
                              font-size: 16px;
                              font-weight: 800;
                              text-align: left;
                              border: 1px solid #DC2626;
                          ">
                              ⚠️ Potential Serious ADR Match
                          </div>
                          """,
                          unsafe_allow_html=True
                      )

                      for reported, matched in serious_matches:
                          st.write(f"{reported} → {matched}")

                if common_matches:
                    st.markdown(
                        '<div style="background-color:#DCFCE7;'
                        'color:#166534 !important;padding:12px;'
                        'border-radius:8px;font-size:16px;font-weight:800;">'
                        '✓ Potential Common ADR Match</div>',
                        unsafe_allow_html=True
                    )

                    for reported, matched in common_matches:
                        st.write(f"{reported} → {matched}")

                if not serious_matches and not common_matches:
                    st.markdown(
                        '<div style="background-color:#DBEAFE;'
                        'color:#1E40AF !important;padding:12px;'
                        'border-radius:8px;font-size:15px;font-weight:800;">'
                        'ℹ️ No direct ADR match found in the available database.</div>',
                        unsafe_allow_html=True
                    ) 

                st.caption(
                    "Educational keyword matching only. These database "
                    "categories do not determine individual patient severity "
                    "or establish ADR causality. Professional review is required."
                )

elif page == "Drug Interaction Checker":

    st.header("💊 Drug Interaction Checker")

    st.write(
        "Screen medicines for documented Drug-Drug "
        "and Drug-Food interactions."
    )

    if interactions.empty:

        st.error(
            "Interaction database is not available. "
            "Please check Interaction_Master.csv."
        )

    else:

        interaction_type = st.radio(
            "Select Interaction Type",
            ["Drug-Drug", "Drug-Food"],
            horizontal=True,
            key="interaction_type"
        )

        if interaction_type == "Drug-Drug":

            st.subheader("Drug-Drug Interaction Checker")

            dd_data = interactions[
                interactions["Interaction_Type"].astype(str).str.strip()
                == "Drug-Drug"
            ]

            if dd_data.empty:

                st.warning("No Drug-Drug records available.")

            else:

                drug_options = sorted(
                    set(dd_data["Item_A"].dropna().astype(str).str.strip())
                    | set(dd_data["Item_B"].dropna().astype(str).str.strip())
                )

                drug1 = st.selectbox(
                    "Select First Medicine",
                    ["Select"] + drug_options,
                    key="dd_drug1"
                )

                drug2 = st.selectbox(
                    "Select Second Medicine",
                    ["Select"] + drug_options,
                    key="dd_drug2"
                )

                if drug1 != "Select" and drug2 != "Select":

                    if drug1 == drug2:

                        st.info("Please select two different medicines.")

                    else:

                        matches = dd_data[
                            (
                                (dd_data["Item_A"].astype(str).str.strip() == drug1)
                                & (dd_data["Item_B"].astype(str).str.strip() == drug2)
                            )
                            |
                            (
                                (dd_data["Item_A"].astype(str).str.strip() == drug2)
                                & (dd_data["Item_B"].astype(str).str.strip() == drug1)
                            )
                        ]

                        if matches.empty:

                            st.success(
                                "No documented interaction found in the "
                                "current database. This does not rule out "
                                "an interaction."
                            )

                        else:

                            for _, record in matches.iterrows():

                                severity = str(
                                    record["Interaction_Level"]
                                ).strip().lower()
                                if severity == "major":

                                    st.markdown(
                                        """
                                        <div style="
                                            background-color:#B71C1C;
                                            color:white;
                                            padding:14px;
                                            border-radius:8px;
                                            font-weight:bold;
                                            font-size:18px;
                                            text-align:center;">
                                            🔴 MAJOR DRUG-DRUG INTERACTION
                                        </div>
                                        """,
                                        unsafe_allow_html=True
                                    )

                                elif severity == "moderate":

                                    st.markdown(
                                        """
                                        <div style="
                                            background-color:#E65100;
                                            color:white;
                                            padding:14px;
                                            border-radius:8px;
                                            font-weight:bold;
                                            font-size:18px;
                                            text-align:center;">
                                            🟠 MODERATE DRUG-DRUG INTERACTION
                                        </div>
                                        """,
                                        unsafe_allow_html=True
                                    )

                                elif severity == "minor":

                                    st.markdown(
                                        """
                                        <div style="
                                            background-color:#1B5E20;
                                            color:white;
                                            padding:14px;
                                            border-radius:8px;
                                            font-weight:bold;
                                            font-size:18px;
                                            text-align:center;">
                                            🟢 MINOR DRUG-DRUG INTERACTION
                                        </div>
                                        """,
                                        unsafe_allow_html=True
                                    )

                                else:

                                    st.markdown(
                                        """
                                        <div style="
                                            background-color:#455A64;
                                            color:white;
                                            padding:14px;
                                            border-radius:8px;
                                            font-weight:bold;
                                            font-size:18px;
                                            text-align:center;">
                                            ⚪ DRUG-DRUG INTERACTION
                                        </div>
                                        """,
                                        unsafe_allow_html=True
                                    )

                                st.write("**Interaction Level:**", record["Interaction_Level"])
                                st.write("**Mechanism:**", record["Mechanism"])
                                st.write("**Potential Effect:**", record["Potential_Effect"])
                                st.write("**Management:**", record["Management"])
                                st.write("**Source:**", record["Source"])
                                st.write("**Verification Status:**", record["Verification_Status"])

                                st.divider()

        elif interaction_type == "Drug-Food":

            st.subheader("Drug-Food Interaction Checker")

            df_data = interactions[
                interactions["Interaction_Type"].astype(str).str.strip()
                == "Drug-Food"
            ]

            if df_data.empty:

                st.warning("No Drug-Food records available.")

            else:

                medicine_options = sorted(
                    set(df_data["Item_A"].dropna().astype(str).str.strip())
                )

                food_options = sorted(
                    set(df_data["Item_B"].dropna().astype(str).str.strip())
                )

                medicine = st.selectbox(
                    "Select Medicine",
                    ["Select"] + medicine_options,
                    key="food_medicine"
                )

                food = st.selectbox(
                    "Select Food or Beverage",
                    ["Select"] + food_options,
                    key="food_item"
                )

                if medicine != "Select" and food != "Select":

                    matches = df_data[
                        (df_data["Item_A"].astype(str).str.strip() == medicine)
                        & (df_data["Item_B"].astype(str).str.strip() == food)
                    ]

                    if matches.empty:

                        st.success(
                            "No documented interaction found in the "
                            "current database. This does not rule out "
                            "an interaction."
                        )

                    else:

                        for _, record in matches.iterrows():

                            severity = str(
                                record["Interaction_Level"]
                            ).strip().lower()
                            if severity == "major":

                                st.markdown(
                                    """
                                    <div style="
                                        background-color:#B71C1C;
                                        color:white;
                                        padding:14px;
                                        border-radius:8px;
                                        font-weight:bold;
                                        font-size:18px;
                                        text-align:center;">
                                        🔴 MAJOR DRUG-FOOD INTERACTION
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )

                            elif severity == "moderate":

                                st.markdown(
                                    """
                                    <div style="
                                        background-color:#E65100;
                                        color:white;
                                        padding:14px;
                                        border-radius:8px;
                                        font-weight:bold;
                                        font-size:18px;
                                        text-align:center;">
                                        🟠 MODERATE DRUG-FOOD INTERACTION
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )

                            elif severity == "minor":

                                st.markdown(
                                    """
                                    <div style="
                                        background-color:#1B5E20;
                                        color:white;
                                        padding:14px;
                                        border-radius:8px;
                                        font-weight:bold;
                                        font-size:18px;
                                        text-align:center;">
                                        🟢 MINOR DRUG-FOOD INTERACTION
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )

                            else:

                                st.markdown(
                                    """
                                    <div style="
                                        background-color:#455A64;
                                        color:white;
                                        padding:14px;
                                        border-radius:8px;
                                        font-weight:bold;
                                        font-size:18px;
                                        text-align:center;">
                                        ⚪ DRUG-FOOD INTERACTION
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )

                            st.write("**Interaction Level:**", record["Interaction_Level"])
                            st.write("**Mechanism:**", record["Mechanism"])
                            st.write("**Potential Effect:**", record["Potential_Effect"])
                            st.write("**Management:**", record["Management"])
                            st.write("**Source:**", record["Source"])
                            st.write("**Verification Status:**", record["Verification_Status"])

                            st.divider()

elif page == "ADR Completeness Checker":

    st.header("ADR Case Completeness Checker")
    st.write("Enter a fictitious ADR case for educational completeness assessment.")

    age = st.text_input("Patient Age")
    sex = st.selectbox("Patient Sex", ["Select", "Male", "Female", "Other"])
    drug = st.text_input("Suspected Drug")
    reaction = st.text_input("Adverse Reaction")
    onset = st.text_input("Reaction Onset Date")
    history = st.text_area("Relevant Medical History")
    concomitant = st.text_area("Concomitant Medicines")
    seriousness = st.selectbox(
        "Seriousness",
        ["Select", "Serious", "Non-serious", "Not assessed"]
    )

    if st.button("Check Completeness"):
        missing = []

        if not age.strip():
            missing.append("Patient Age")
        if sex == "Select":
            missing.append("Patient Sex")
        if not drug.strip():
            missing.append("Suspected Drug")
        if not reaction.strip():
            missing.append("Adverse Reaction")
        if not onset.strip():
            missing.append("Reaction Onset Date")
        if not history.strip():
            missing.append("Medical History")
        if not concomitant.strip():
            missing.append("Concomitant Medicines")
        if seriousness == "Select":
            missing.append("Seriousness")

        if missing:
            st.warning("Missing information:")
            for item in missing:
                st.write("- " + item)
        else:
            st.success("All selected basic fields are completed.")

        st.info("This is a basic educational completeness check, not an official ADR reporting assessment.")

elif page == "Pharmacovigilance Learning Centre":
    st.header("Pharmacovigilance Learning Centre")
    st.write(
        "An educational resource covering the principles, "
        "processes and regulatory framework of pharmacovigilance."
    )

    topics = {

        "1. About Pharmacovigilance": """
### Definition

Pharmacovigilance (PV) is the science and activities relating to the
detection, assessment, understanding and prevention of adverse effects
or any other drug-related problems.

**Main objectives**
- Improve patient safety.
- Detect previously unknown adverse drug reactions.
- Identify changes in the frequency or severity of known reactions.
- Evaluate the benefit-risk balance of medicines.
- Promote rational and safe use of medicines.
- Support regulatory decision-making.

### Scope of Pharmacovigilance

Pharmacovigilance covers:
- Prescription medicines.
- Over-the-counter medicines.
- Vaccines and biological products.
- Herbal and traditional medicines.
- Medical devices (through relevant safety-monitoring programmes).
- Medication errors and medication-related problems.

### Important Activities

1. ADR reporting and collection.
2. Case processing and assessment.
3. Signal detection and evaluation.
4. Risk assessment and risk minimisation.
5. Safety communication.
6. Post-marketing surveillance.

### Pharmacovigilance Cycle

Detection → Reporting → Assessment → Signal Evaluation →
Regulatory Action → Risk Communication.

**Remember:** Pharmacovigilance continues throughout the life cycle
of a medicine, including after marketing approval.

**Reference:** [WHO – Pharmacovigilance](https://www.who.int/teams/regulation-prequalification/regulation-and-safety/pharmacovigilance)
""",

        "2. ADR and Its Types": """
### Definition of ADR

An adverse drug reaction (ADR) is a harmful and unintended response
to a medicinal product.

An adverse event is any unfavourable medical occurrence following
medicine use; it does not necessarily have a causal relationship
with the medicine.

### Classification of ADRs

The Rawlins and Thompson classification describes six types.

**Type A – Augmented**
- Dose-related and predictable.
- Related to the known pharmacological action.
- Usually more common.
- Example: Hypoglycaemia caused by insulin.

**Type B – Bizarre**
- Not dose-related in the usual way.
- Unpredictable and often uncommon.
- Example: Anaphylaxis associated with penicillin.

**Type C – Chronic**
- Related to prolonged medicine use.
- Example: Adrenal suppression following prolonged
  glucocorticoid therapy.

**Type D – Delayed**
- Appears after a time interval.
- Example: Certain cancers developing years after exposure
  to a causative medicine.

**Type E – End-of-use**
- Associated with withdrawal or discontinuation.
- Example: Rebound hypertension after abrupt withdrawal
  of certain antihypertensive medicines.

**Type F – Failure**
- Unexpected failure of therapy.
- Example: Reduced contraceptive effectiveness due to
  a clinically significant drug interaction.

### Other Classifications

**According to seriousness**
- Serious ADR
- Non-serious ADR

**According to severity**
- Mild
- Moderate
- Severe

**Important distinction:**
Seriousness is a regulatory classification based on outcomes,
whereas severity describes the clinical intensity of a reaction.

### Criteria for a Serious Adverse Event

- Death.
- Life-threatening condition.
- Hospitalisation or prolongation of hospitalisation.
- Persistent or significant disability.
- Congenital anomaly or birth defect.
- Other medically important events requiring intervention
  to prevent serious outcomes.

**Remember:** A severe headache is not automatically a
serious adverse event. Severity and seriousness are different concepts.
""",

        "3. Individual Case Safety Report (ICSR)": """
### Definition

An Individual Case Safety Report (ICSR) is a structured report
containing information about one individual who experienced one
or more suspected adverse events associated with one or more
medicinal products.

### Four Minimum Elements of a Valid ICSR

1. An identifiable patient.
2. An identifiable reporter.
3. A suspected medicinal product.
4. A suspected adverse reaction.

All four elements are necessary for a valid individual case report.

### Important Components of an ICSR

**A. Patient Information**
- Patient identification code.
- Age or date of birth.
- Sex.
- Relevant medical history.

**B. Reporter Information**
- Reporter qualification.
- Contact details.
- Country of report.

**C. Suspected Medicine Information**
- Generic and brand name.
- Dose and dosage form.
- Route of administration.
- Therapy start and stop dates.
- Indication for use.
- Batch number, where relevant.

**D. Adverse Reaction Information**
- Description of reaction.
- Date of onset.
- Seriousness criteria.
- Outcome.
- Relevant investigations.

**E. Additional Information**
- Concomitant medicines.
- Dechallenge information.
- Rechallenge information.
- Medical history.
- Laboratory findings.

### ICSR Processing Workflow

1. Receipt of the safety report.
2. Validation of minimum case information.
3. Duplicate case detection.
4. Data entry and medical coding.
5. Seriousness and expectedness assessment.
6. Causality assessment.
7. Follow-up for missing information.
8. Regulatory reporting, where applicable.
9. Case storage and signal evaluation.

### Important Terminology

- Dechallenge: Observation of the reaction after stopping
  or reducing the suspected medicine.
- Rechallenge: Observation after reintroducing the medicine.
- Concomitant medicine: Another medicine used during the
  relevant treatment period.
- Follow-up: Additional information collected after the  
  initial case report.

### ICSR Example

A patient develops a skin rash after taking a suspected medicine.

The reporter provides patient details, medicine information,
reaction description and relevant dates.

This information can form the basis of an ICSR if all four
minimum elements are present.

**Remember:** An ICSR documents a suspected association;
it does not automatically prove causality.

Reference: [WHO Programme for International Drug Monitoring](https://www.who.int/teams/regulation-prequalification/regulation-and-safety/pharmacovigilance/networks/pidm)
""",

        "4. Signal Detection": """
### Definition

A safety signal is information from one or more sources that
suggests a new potentially causal association, or a new aspect
of a known association, between an intervention and an adverse event
that warrants further investigation.

### Objectives of Signal Detection

- Identify previously unrecognised ADRs.
- Detect changes in known ADR patterns.
- Identify vulnerable patient populations.
- Detect potential drug interactions.
- Support benefit-risk evaluation.
- Initiate further safety investigations when necessary.

### Sources of Safety Signals

1. Spontaneous ADR reports.
2. Clinical trials.
3. Published medical literature.
4. Observational studies.
5. Electronic health records.
6. Prescription and healthcare databases.
7. Patient and healthcare professional reports.

### Methods of Signal Detection

**1. Qualitative Methods**
- Clinical review of individual reports.
- Medical literature review.
- Expert evaluation.
- Review of case series.

**2. Quantitative Methods**
- Proportional Reporting Ratio (PRR).
- Reporting Odds Ratio (ROR).
- Information Component (IC).
- Empirical Bayes methods.

These statistical methods identify disproportionate reporting
patterns. They do not independently establish causality.

### Signal Management Process

1. Signal detection.
2. Signal validation.
3. Signal prioritisation.
4. Signal assessment.
5. Recommendation and regulatory action.
6. Communication and monitoring.

### Example

Suppose multiple reports describe a previously unrecognised
serious reaction associated with a particular medicine.

The reports are reviewed for duplicates, clinical consistency,
alternative explanations and supporting evidence.

If the association warrants investigation, it may be treated
as a safety signal.

### Important Point

A signal is a hypothesis that requires evaluation.
It is not proof that a medicine causes the reported reaction.

**Remember:** Signal detection is an essential activity in
post-marketing pharmacovigilance.
""",

        "5. Establishment and Development of PvPI": """
### What is PvPI?

The Pharmacovigilance Programme of India (PvPI) is the
Government of India's national programme for monitoring
the safety of medicines.

### Establishment

- July 2010: PvPI was launched by the Ministry of Health
  and Family Welfare, Government of India.
- Initially, AIIMS, New Delhi, served as the National
  Coordination Centre (NCC).
- The programme initially included 22 ADR Monitoring Centres.
- 15 April 2011: The National Coordination Centre was shifted
  from AIIMS to the Indian Pharmacopoeia Commission (IPC),
  Ghaziabad.
- 30 October 2017: IPC-NCC PvPI was launched as a WHO
  Collaborating Centre for Pharmacovigilance in Public Health
  Programmes and Regulatory Services.

### Objectives of PvPI

1. Establish a nationwide medicine-safety reporting system.
2. Collect and evaluate suspected ADR reports.
3. Detect and analyse safety signals.
4. Assess the benefit-risk balance of medicines.
5. Support evidence-based regulatory decisions.
6. Communicate medicine-safety information.
7. Promote awareness among healthcare professionals
   and the public.

### Organisational Structure

**Ministry of Health and Family Welfare**
↓
**Indian Pharmacopoeia Commission (IPC)**
↓
**National Coordination Centre – PvPI**
↓
**ADR Monitoring Centres (AMCs)**
↓
**Healthcare professionals and consumers reporting
suspected adverse reactions**

### Role of ADR Monitoring Centres

- Receive suspected ADR reports.
- Review and process case information.
- Follow up for missing details.
- Forward reports through the programme's reporting system.
- Promote ADR-reporting awareness.

### How to Report an ADR in India

Healthcare professionals and consumers can report suspected
adverse reactions through the official PvPI reporting channels
and ADR Monitoring Centres.

**Remember:** Reporting a suspected ADR does not require
the reporter to establish definite causality.

Official reference:
[Pharmacovigilance Programme of India – IPC](https://www.ipc.gov.in/PvPI/about.html)
""",

        "6. CDSCO – Functions and Role in Pharmacovigilance": """
### What is CDSCO?

The Central Drugs Standard Control Organisation (CDSCO) is
India's central drug regulatory authority under the Ministry
of Health and Family Welfare.

It is headed by the Drugs Controller General (India), commonly
known as DCGI.

### Major Functions of CDSCO

1. Approval of new drugs.
2. Regulation of clinical trials.
3. Regulation of imported drugs.
4. Coordination of drug regulatory activities.
5. Setting and enforcement of applicable regulatory standards.
6. Regulation of specified categories of drugs and medical devices.
7. Regulatory action concerning unsafe or non-compliant products.
8. Pharmacovigilance-related regulatory activities.

### Role of CDSCO in Drug Safety

- Supports the regulatory framework for medicine safety.
- Receives and considers safety recommendations and evidence.
- Takes appropriate regulatory decisions within its authority.
- May require safety-related labelling changes.
- May restrict or suspend the use of medicines when justified.
- Coordinates with relevant national safety-monitoring programmes.

### Relationship Between CDSCO and PvPI

**PvPI**
- Collects suspected ADR reports.
- Evaluates and analyses safety information.
- Identifies potential safety signals.
- Provides safety recommendations.

**CDSCO**
- Acts as the central drug regulatory authority.
- Considers scientific and safety evidence.
- Makes appropriate regulatory decisions.
- Implements regulatory measures within its authority.

### Difference Between PvPI and CDSCO

| Parameter | PvPI | CDSCO |
|---|---|---|
| Full form | Pharmacovigilance Programme of India | Central Drugs Standard Control Organisation |
| Main role | Medicine safety monitoring | Drug regulation |
| Main activity | ADR collection and evaluation | Regulatory oversight |
| National structure | NCC and AMCs | Central regulatory organisation |
| Outcome | Safety recommendations | Regulatory decisions |

**Remember:** PvPI and CDSCO have complementary roles
in protecting public health through medicine safety monitoring
and regulation.

Official reference:
[CDSCO – Government of India](https://cdsco.gov.in/)
"""
    }

    topic = st.selectbox(
        "Select a learning topic",
        list(topics.keys())
    )

    st.divider()

    st.subheader(topic)
    st.markdown(topics[topic])

    st.divider()
    st.header("📝 Interactive Pharmacovigilance Quiz")
    st.write("Test your knowledge of the selected topic.")

    quiz_data = {

        "1. About Pharmacovigilance": [
            ("What is the primary objective of pharmacovigilance?",
             ["Increasing drug sales", "Improving patient safety",
              "Reducing medicine prices", "Manufacturing medicines"],
             1, "Pharmacovigilance aims to improve patient safety through medicine safety monitoring."),
            ("Which organisation launched the WHO Programme for International Drug Monitoring?",
             ["WHO", "UNICEF", "UNESCO", "World Bank"],
             0, "WHO established the international programme to promote global ADR monitoring."),
            ("When was the WHO international monitoring programme established?",
             ["1950", "1968", "1985", "2000"],
             1, "The WHO Programme for International Drug Monitoring was established in 1968."),
            ("Pharmacovigilance mainly deals with:",
             ["Only drug manufacturing", "Detection and prevention of medicine-related problems",
              "Only drug marketing", "Only prescription writing"],
             1, "It covers detection, assessment, understanding and prevention of adverse effects and other drug-related problems."),
            ("Which activity is part of pharmacovigilance?",
             ["Signal detection", "Drug packaging design", "Tablet coating only",
              "Pharmaceutical advertising"],
             0, "Signal detection is an important pharmacovigilance activity."),
            ("Pharmacovigilance is important during:",
             ["Only clinical trials", "Only drug development",
              "The entire medicine life cycle", "Only drug manufacturing"],
             2, "Medicine safety must be monitored throughout its life cycle."),
            ("Who can report a suspected ADR?",
             ["Only doctors", "Only pharmacists", "Only nurses",
              "Healthcare professionals and consumers"],
             3, "Suspected ADRs can be reported by healthcare professionals and consumers."),
            ("Which is a source of pharmacovigilance information?",
             ["Spontaneous ADR reports", "Clinical studies",
              "Medical literature", "All of the above"],
             3, "All these sources contribute to medicine safety monitoring."),
            ("What does benefit-risk assessment evaluate?",
             ["Medicine colour", "Balance between therapeutic benefits and risks",
              "Tablet size", "Packaging cost"],
             1, "Benefit-risk assessment considers the medicine's benefits in relation to its risks."),
            ("Which term describes monitoring medicine safety after marketing?",
             ["Post-marketing surveillance", "Preclinical formulation",
              "Drug packaging", "Inventory management"],
             0, "Post-marketing surveillance monitors medicine safety after approval and marketing.")
        ],

        "2. ADR and Its Types": [
            ("What does ADR stand for?",
             ["Adverse Drug Reaction", "Approved Drug Regulation",
              "Active Drug Research", "Adverse Dose Requirement"],
             0, "ADR means Adverse Drug Reaction."),
            ("Type A ADRs are generally:",
             ["Unpredictable", "Dose-related and predictable",
              "Always delayed", "Withdrawal reactions"],
             1, "Type A reactions are augmented pharmacological effects and are generally dose-related."),
            ("Anaphylaxis due to penicillin is an example of:",
             ["Type A", "Type B", "Type C", "Type E"],
             1, "Type B reactions are bizarre and generally unpredictable."),
            ("Type C ADRs are associated with:",
             ["Chronic use", "Drug withdrawal",
              "Immediate allergy", "Treatment failure"],
             0, "Type C reactions are associated with prolonged or chronic medicine use."),
            ("Type D ADRs are:",
             ["Dose-related", "Delayed", "Withdrawal-related",
              "Treatment failures"],
             1, "Type D reactions appear after a time interval."),
            ("Type E ADRs occur due to:",
             ["Drug withdrawal", "Drug overdose",
              "Chronic exposure", "Drug allergy"],
             0, "Type E refers to reactions associated with the end of treatment or withdrawal."),
            ("Type F ADRs refer to:",
             ["Treatment failure", "Delayed reactions",
              "Chronic reactions", "Bizarre reactions"],
             0, "Type F describes unexpected failure of therapy."),
            ("Which is a criterion for a serious adverse event?",
             ["Mild headache only", "Hospitalisation",
              "Temporary unpleasant taste", "Mild nausea only"],
             1, "Hospitalisation is one of the regulatory seriousness criteria."),
            ("Severity and seriousness are:",
             ["Always identical", "Different concepts",
              "Unrelated to ADRs", "Synonyms"],
             1, "Severity describes intensity; seriousness is based on regulatory outcome criteria."),
            ("An adverse event necessarily proves drug causality:",
             ["True", "False", "Only in adults", "Only in clinical trials"],
             1, "An adverse event does not automatically establish a causal relationship with a medicine.")
        ],

        "3. Individual Case Safety Report (ICSR)": [
            ("What is the full form of ICSR?",
             ["Individual Case Safety Report", "International Clinical Safety Review",
              "Individual Clinical Study Record", "Internal Case Summary Report"],
             0, "ICSR stands for Individual Case Safety Report."),
            ("How many minimum elements are needed for a valid ICSR?",
             ["Two", "Three", "Four", "Six"],
             2, "Four elements are required: identifiable patient, reporter, suspected product and suspected reaction."),
            ("Which is NOT one of the four minimum ICSR elements?",
             ["Identifiable patient", "Identifiable reporter",
              "Suspected medicinal product", "Laboratory investigation"],
             3, "A laboratory investigation may support a case but is not one of the four minimum elements."),
            ("What is dechallenge?",
             ["Stopping or reducing the suspected medicine and observing the reaction",
              "Increasing the dose", "Changing the brand",
              "Starting another medicine"],
             0, "Dechallenge assesses what happens after withdrawal or reduction of the suspected medicine."),
            ("What is rechallenge?",
             ["Stopping treatment permanently", "Reintroducing the suspected medicine and observing the reaction",
              "Changing the dosage form", "Reporting a new patient"],
             1, "Rechallenge involves re-exposure to the suspected medicine."),
            ("Which information belongs to patient details?",
             ["Age and sex", "Medicine price", "Manufacturer profit",
              "Hospital building details"],
             0, "Patient demographics such as age and sex are relevant ICSR information."),
            ("What is duplicate case detection?",
             ["Identifying repeated reports of the same case",
              "Deleting all serious cases", "Changing the patient identity",
              "Ignoring follow-up reports"],
             0, "Duplicate detection prevents the same case from being counted more than once."),
            ("Which is an example of concomitant medication information?",
             ["Other medicines used by the patient",
              "The patient's occupation only", "Medicine packaging",
              "Hospital location"],
             0, "Concomitant medicines are other medicines used during the relevant period."),
            ("Does a valid ICSR automatically prove causality?",
             ["Yes", "No", "Only for serious cases", "Only for new drugs"],
             1, "An ICSR records a suspected association; causality requires further assessment."),
            ("What is the purpose of follow-up in ICSR processing?",
             ["To obtain missing or additional case information",
              "To increase medicine sales", "To change the reporter",
              "To remove the suspected reaction"],
             0, "Follow-up improves the completeness and quality of case information.")
        ],

        "4. Signal Detection": [
            ("What is a safety signal?",
             ["A hypothesis suggesting a potentially new or changed safety association",
              "Proof of drug toxicity", "A prescription order",
              "A manufacturing licence"],
             0, "A signal suggests a potential association that warrants further investigation."),
            ("Which is a source of safety signals?",
             ["Spontaneous reports", "Medical literature",
              "Clinical studies", "All of the above"],
             3, "Safety signals can arise from multiple data sources."),
            ("What is PRR?",
             ["Proportional Reporting Ratio", "Patient Reaction Record",
              "Pharmaceutical Risk Review", "Product Registration Report"],
             0, "PRR is a statistical method used in signal detection."),
            ("What does ROR stand for?",
             ["Reporting Odds Ratio", "Reaction Outcome Record",
              "Risk Observation Review", "Regulatory Order Report"],
             0, "ROR is Reporting Odds Ratio, a disproportionality measure."),
            ("Which stage follows signal detection in signal management?",
             ["Signal validation", "Drug advertising",
              "Product packaging", "Prescription renewal"],
             0, "Potential signals are validated before further assessment."),
            ("Does a statistical signal prove causality?",
             ["Yes, always", "No, it requires further evaluation",
              "Only in children", "Only for vaccines"],
             1, "Disproportionality methods identify reporting patterns, not proof of causation."),
            ("Which method is used for quantitative signal detection?",
             ["ROR", "Tablet hardness test", "Friability test",
              "Dissolution test"],
             0, "ROR is a quantitative pharmacovigilance signal detection method."),
            ("What is signal prioritisation?",
             ["Ranking signals according to their potential importance",
              "Deleting all signals", "Changing medicine names",
              "Stopping all clinical trials"],
             0, "Prioritisation helps focus assessment on important potential safety concerns."),
            ("What may follow confirmation of an important safety concern?",
             ["Further investigation and regulatory action where appropriate",

                  "Automatic approval of the drug", "Ignoring the reports",
              "Deleting the database"],
             0, "Evidence may support additional investigation and appropriate safety measures."),
            ("Which is an important source of spontaneous safety information?",
             ["Healthcare professional reports", "Product advertisements",
              "Packaging artwork", "Sales invoices"],
             0, "Healthcare professionals can submit suspected ADR reports.")
        ],

        "5. Establishment and Development of PvPI": [
            ("What is the full form of PvPI?",
             ["Pharmacovigilance Programme of India", "Pharmaceutical Vaccine Programme of India",
              "Patient Verification Programme of India", "Pharmacy Validation Programme of India"],
             0, "PvPI stands for Pharmacovigilance Programme of India."),
            ("In which year was PvPI launched?",
             ["2005", "2010", "2015", "2020"],
             1, "PvPI was launched in July 2010."),
            ("Which ministry launched PvPI?",
             ["Ministry of Health and Family Welfare",
              "Ministry of Education", "Ministry of Finance",
              "Ministry of Commerce"],
             0, "PvPI was launched under the Ministry of Health and Family Welfare."),
            ("Which institution is the current National Coordination Centre of PvPI?",
             ["Indian Pharmacopoeia Commission",
              "AIIMS Mumbai", "ICMR New Delhi", "NIPER Mohali"],
             0, "IPC in Ghaziabad is the National Coordination Centre of PvPI."),
            ("Where was the initial National Coordination Centre located?",
             ["AIIMS New Delhi", "IPC Ghaziabad",
              "CDSCO Mumbai", "NIPER Hyderabad"],
             0, "AIIMS New Delhi initially served as the National Coordination Centre."),
            ("In which year was the NCC shifted to IPC?",
             ["2010", "2011", "2015", "2018"],
             1, "The National Coordination Centre shifted to IPC on 15 April 2011."),
            ("What does AMC stand for in PvPI?",
             ["ADR Monitoring Centre", "Approved Medicine Committee",
              "Adverse Medicine Council", "Annual Monitoring Cell"],
             0, "AMCs are ADR Monitoring Centres participating in the programme."),
            ("What is a major function of PvPI?",
             ["Collection and evaluation of suspected ADR reports",
              "Manufacturing all medicines", "Issuing driving licences",
              "Conducting pharmacy admissions"],
             0, "PvPI collects and evaluates suspected adverse drug reaction reports."),
            ("Who can submit suspected ADR reports to PvPI?",
             ["Only physicians", "Only pharmacists",
              "Healthcare professionals and consumers", "Only manufacturers"],
             2, "Healthcare professionals and consumers can report suspected ADRs."),
            ("What is the main purpose of PvPI?",
             ["Improving medicine safety in India",
              "Increasing drug advertisements", "Controlling pharmacy fees",
              "Manufacturing vaccines"],
             0, "PvPI supports patient safety through medicine safety monitoring.")
        ],

        "6. CDSCO – Functions and Role in Pharmacovigilance": [
            ("What is the full form of CDSCO?",
             ["Central Drugs Standard Control Organisation",
              "Central Drug Safety Coordination Office",
              "Council for Drug Standards and Clinical Operations",
              "Central Department of Scientific Clinical Oversight"],
             0, "CDSCO stands for Central Drugs Standard Control Organisation."),
            ("CDSCO functions under which ministry?",
             ["Ministry of Health and Family Welfare",
              "Ministry of Education", "Ministry of Finance",
              "Ministry of Agriculture"],
             0, "CDSCO functions under the Ministry of Health and Family Welfare."),
            ("Who heads CDSCO?",
             ["Drugs Controller General (India)",
              "Director of WHO", "President of PCI",
              "Director of AICTE"],
             0, "The Drugs Controller General (India), or DCGI, heads CDSCO."),
            ("Which is a major function of CDSCO?",
             ["Regulation of new drugs and clinical trials",
              "Conducting university examinations", "Teaching pharmacology",
              "Manufacturing all generic medicines"],
             0, "CDSCO performs regulatory functions relating to new drugs and clinical trials."),
            ("What is the relationship between PvPI and CDSCO?",
             ["They have complementary roles in medicine safety",
              "They are the same organisation", "They are unrelated to drug safety",
              "Both are pharmaceutical manufacturers"],
             0, "PvPI monitors medicine safety and CDSCO performs regulatory functions."),
            ("Which organisation is the National Coordination Centre of PvPI?",
             ["IPC", "CDSCO headquarters", "AICTE", "UGC"],
             0, "Indian Pharmacopoeia Commission is the National Coordination Centre."),
            ("Which activity falls within CDSCO regulatory functions?",
             ["Regulation of imported drugs",
              "Conducting college sports", "Awarding university degrees",
              "Issuing driving licences"],
             0, "CDSCO has regulatory responsibilities concerning imported drugs."),
            ("What may be an outcome of a regulatory safety review?",
             ["Appropriate labelling changes or other regulatory measures",
              "Automatic withdrawal of every medicine",
              "No action under any circumstances", "Changing the patient's diagnosis"],
             0, "Regulatory decisions depend on evidence and may include appropriate safety measures."),
            ("Which is the correct distinction?",
             ["PvPI monitors and evaluates safety information; CDSCO performs regulatory oversight",
              "CDSCO collects all prescriptions; PvPI manufactures drugs",
              "Both only conduct clinical examinations",
              "Neither has a medicine safety role"],
             0, "PvPI and CDSCO have complementary medicine-safety and regulatory roles."),
            ("What does DCGI stand for?",
             ["Drugs Controller General (India)",
              "Drug Clinical Guidance Institute",
              "Director of Clinical Government Inspection",
              "Drug Coordination Group of India"],
             0, "DCGI stands for Drugs Controller General (India).")
        ]
    }
   
    # ------------------------------------------
    # PHARMACOVIGILANCE LEARNING CENTRE QUIZ
    # ------------------------------------------
    
    today = pd.Timestamp.now(
        tz="Asia/Kolkata"
    ).date().isoformat()
    
    if topic in quiz_data:
    
        questions = quiz_data[topic]
    
        if not questions:
            st.warning("No questions are currently available for this topic.")
    
        else:
            st.write(f"**Number of questions:** {len(questions)}")
            st.write(f"**Maximum marks:** {len(questions)}")
    
            # Unique attempt key for retaking the quiz
            attempt_key = f"pv_quiz_attempt_{topic}"
            quiz_attempt = st.session_state.get(attempt_key, 0)
    
            with st.form("pv_quiz_form"):
    
                student_name = st.text_input(
                    "Enter Your Name",
                    max_chars=80,
                    placeholder="Enter your full name"
                )
    
                st.divider()
    
                answers = []
    
                for i, q in enumerate(questions):
    
                    st.markdown(f"**Q{i + 1}. {q[0]}**")
    
                    selected = st.radio(
                        "Choose your answer:",
                        q[1],
                        index=None,
                        key=f"pv_{topic}_{quiz_attempt}_{i}",
                        label_visibility="collapsed"
                    )
    
                    answers.append(selected)
                    st.divider()
    
                submitted = st.form_submit_button(
                    "Submit Quiz",
                    use_container_width=True
                )
    
            if submitted:
    
                if not student_name.strip():
    
                    st.warning(
                        "Please enter your name before submitting the quiz."
                    )
    
                elif any(answer is None for answer in answers):
    
                    st.warning(
                        f"Please answer all {len(questions)} questions."
                    )
    
                else:
    
                    # Calculate score
                    score = sum(
                        answers[i] == q[1][q[2]]
                        for i, q in enumerate(questions)
                    )
    
                    total_questions = len(questions)
    
                    percentage = (
                        score / total_questions
                    ) * 100
    
                    # Performance grade
                    if percentage >= 90:
                        grade = "A+"
                    elif percentage >= 80:
                        grade = "A"
                    elif percentage >= 70:
                        grade = "B"
                    elif percentage >= 60:
                        grade = "C"
                    else:
                        grade = "Needs Improvement"
    
                    # Achievement
                    if percentage >= 90:
                        achievement = "Gold"
                    elif percentage >= 75:
                        achievement = "Silver"
                    elif percentage >= 60:
                        achievement = "Bronze"
                    else:
                        achievement = "Practice"
    
                    # Display results
                    st.subheader("Your Quiz Result")
    
                    col1, col2 = st.columns(2)
    
                    with col1:
                        st.metric(
                            "Score",
                            f"{score}/{total_questions}"
                        )
    
                    with col2:
                        st.metric(
                            "Percentage",
                            f"{percentage:.0f}%"
                        )
    
                    st.metric(
                        "Performance Grade",
                        grade
                    )
    
                    st.progress(int(percentage))
    
                    # Achievement badge
                    if achievement == "Gold":
                        st.success("🥇 Gold Achievement Badge")
    
                    elif achievement == "Silver":
                        st.info("🥈 Silver Achievement Badge")
    
                    elif achievement == "Bronze":
                        st.success("🥉 Bronze Achievement Badge")
    
                    else:
                        st.warning(
                            "🎯 Practice Badge - Keep Improving!"
                        )
    
                                       # Save score to Supabase
                    try:
                        auth_response = supabase.auth.get_user()

                        if (
                            not auth_response
                            or not auth_response.user
                            or not auth_response.user.id
                        ):
                            st.error(
                                "Your login session has expired. "
                                "Please sign in again before saving your score."
                            )

                        else:
                            user_id = auth_response.user.id

                            supabase.table(
                                "daily_quiz_scores"
                            ).insert({
                                "user_id": user_id,
                                "student_name": student_name.strip(),
                                "topic": topic,
                                "score": score,
                                "percentage": round(percentage, 2),
                                "achievement": achievement,
                                "quiz_date": today
                            }).execute()

                            st.success(
                                "Your quiz score has been saved successfully!"
                            )

                    except Exception as e:
                        st.error(
                            "Unable to save your quiz score."
                        )

                        st.code(
                            str(e),
                            language="text"
                        )
    
                    # Correct and incorrect answers
                    st.write(
                        f"**Correct answers:** {score}/{total_questions}"
                    )
    
                    st.write(
                        f"**Incorrect answers:** "
                        f"{total_questions - score}"
                    )
    
                    # Performance message
                    if percentage == 100:
    
                        message = (
                            "🏆 Perfect Score! You have mastered this topic."
                        )
                        st.success(message)
    
                    elif percentage >= 80:
    
                        message = (
                            "🌟 Excellent! Outstanding knowledge. "
                            "Keep up the great work!"
                        )
                        st.info(message)
    
                    elif percentage >= 60:
    
                        message = (
                            "👍 Good effort! Revise the incorrect answers "
                            "to improve."
                        )
                        st.success(message)
    
                    else:
    
                        message = (
                            "📚 More practice is needed. Review the "
                            "explanations and try again."
                        )
                        st.warning(message)
    
                    # Answer review
                    st.subheader("Answer Review")
    
                    st.info(
                        f"📖 Keep practising and revise this topic: {topic}."
                    )
    
                    for i, q in enumerate(questions):
    
                        correct_answer = q[1][q[2]]
    
                        st.markdown(
                            f"**Question {i + 1}: {q[0]}**"
                        )
    
                        with st.expander(
                            "View Answer and Explanation"
                        ):
    
                            st.write(
                                f"**Your answer:** {answers[i]}"
                            )
    
                            st.write(
                                f"**Correct answer:** {correct_answer}"
                            )
    
                            st.info(
                                f"**Explanation:** {q[3]}"
                            )
    
                            if answers[i] == correct_answer:
    
                                st.success(
                                    "✓ Correct answer"
                                )
    
                            else:
    
                                st.error(
                                    "✗ Incorrect answer"
                                )
    
                    # Retake quiz
                    if st.button(
                        "Retake Quiz",
                        use_container_width=True
                    ):
    
                        st.session_state[attempt_key] = (
                            quiz_attempt + 1
                        )
    
                        st.rerun()
    
    # ------------------------------------------
    # EDUCATIONAL DISCLAIMER
    # ------------------------------------------
    
    st.markdown(
        '<div style="background-color:#E3F2FD;color:#0D47A1;'
        'padding:12px 16px;border-radius:8px;font-size:14px;'
        'font-weight:600;border-left:4px solid #1565C0;">'
        'Educational content for pharmacy students and healthcare professionals. '
        'Refer to current official guidelines and regulatory documents for professional practice.'
        '</div>',
        unsafe_allow_html=True
    )
    
    # ------------------------------------------
    # DAILY STUDENT LEADERBOARD
    # ------------------------------------------
    
    st.divider()
    
    st.subheader("🏆 Daily Student Leaderboard")
    
    st.caption(
        f"Leaderboard date: {today} (Indian Standard Time)"
    )
    
    try:
    
        response = (
            supabase.table("daily_quiz_scores")
            .select(
                "user_id, student_name, score, percentage, "
                "achievement, created_at"
            )
            .eq("quiz_date", today)
            .order("score", desc=True)
            .order("created_at")
            .execute()
        )
    
        leaderboard_data = response.data or []
    
        top_students = []
        seen_students = set()
    
        for student in leaderboard_data:
    
            student_id = student.get("user_id")
    
            # Use authenticated user ID for identifying students
            if student_id:
                student_key = str(student_id)
            else:
                student_key = (
                    student.get("student_name", "")
                    .strip()
                    .casefold()
                )
    
            if not student_key:
                continue
    
            if student_key not in seen_students:
    
                seen_students.add(student_key)
                top_students.append(student)
    
            if len(top_students) >= 10:
                break
    
        if top_students:
    
            leaderboard_df = pd.DataFrame(top_students)
    
            leaderboard_df.insert(
                0,
                "Rank",
                range(1, len(leaderboard_df) + 1)
            )
    
            leaderboard_df = leaderboard_df.rename(
                columns={
                    "student_name": "Student Name",
                    "score": "Score",
                    "percentage": "Percentage",
                    "achievement": "Achievement"
                }
            )
    
            leaderboard_df["Percentage"] = (
                leaderboard_df["Percentage"].map(
                    lambda x: f"{float(x):.1f}%"
                )
            )
    
            st.dataframe(
                leaderboard_df[
                    [
                        "Rank",
                        "Student Name",
                        "Score",
                        "Percentage",
                        "Achievement"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )
    
        else:
    
            st.info(
                "No quiz scores submitted today. "
                "Be the first to participate!"
            )
    
    except Exception:
    
        st.warning(
            "Leaderboard is temporarily unavailable. "
            "Please try again later."
        )

elif page == "🧬 ADR Signal Explorer":
    adr_signal_explorer(drugs)
    
elif page == "Research Dashboard":

    st.header("📊 Research Dashboard")

    if not drugs.empty:
        st.metric("Total Medicines in Database", len(drugs))

        if "Drug_Class" in drugs.columns:
            st.metric(
                "Different Drug Classes",
                drugs["Drug_Class"].nunique()
            )

        st.subheader("Drug Master Database")
        st.dataframe(drugs, use_container_width=True)

        st.download_button(
            "Download Drug Database",
            data=drugs.to_csv(index=False).encode("utf-8"),
            file_name="PharmaSentry_Drug_Master.csv",
            mime="text/csv"
        )
    else:
        st.warning("Drug database is not available.")

elif page == "About":

    st.title("🛡️ About PharmaSentry AI")

    st.subheader("Application Overview")

    st.write(
        "PharmaSentry AI is an academic, research-oriented and "
        "educational digital initiative designed to integrate "
        "pharmaceutical sciences with artificial intelligence "
        "concepts and digital technology."
    )

    st.write(
        "The application focuses on pharmacovigilance, adverse "
        "drug reaction (ADR) awareness, medicine safety information, "
        "ADR documentation and rational medicine use."
    )

    st.write(
        "Its primary objective is to provide an educational platform "
        "for pharmacy students, academicians, researchers and "
        "healthcare professionals to explore fundamental concepts "
        "related to medication safety and pharmacovigilance."
    )

    st.divider()

    st.subheader("💊 Application Features and Uses")

    st.markdown("""
    **1. Drug Safety Assistant**

    Provides access to available drug information, including drug
    classification, indications, common adverse reactions, serious
    adverse reactions, warnings, contraindications and monitoring.

    **2. Drug–ADR Safety Screening**

    Compares user-entered adverse reactions with the available
    medicine database using preliminary keyword-matching logic.

    **3. ADR Completeness Checker**

    Supports educational understanding of essential information
    required for documenting an Individual Case Safety Report (ICSR).

    **4. Pharmacovigilance Learning Centre**

    Provides learning material covering:
    - Introduction to Pharmacovigilance
    - Adverse Drug Reactions and their classification
    - Individual Case Safety Reports (ICSR)
    - Signal Detection
    - Pharmacovigilance Programme of India (PvPI)
    - Central Drugs Standard Control Organisation (CDSCO)

    **5. Research Dashboard**

    Provides an overview of the application's research,
    development and evaluation activities.

    **6. Educational and Awareness Platform**

    Encourages awareness of medication safety, adverse drug
    reaction reporting and rational medicine use.
    """)

    st.divider()

    st.subheader("⚙️ How the Application Works")

    st.write(
        "PharmaSentry AI currently uses a structured drug database "
        "and rule-based keyword-matching techniques to demonstrate "
        "basic drug–ADR screening concepts."
    )

    st.write(
        "The screening output depends on the information available "
        "in the database. The present prototype does not use an "
        "integrated AI language model or independently establish "
        "clinical causality."
    )
   
    # ==========================================
    # ABOUT PAGE - AUTHOR PROFILES
    # ==========================================

    st.divider()
    st.subheader("👨‍⚕️ About the Authors")

    st.markdown("""
    <div style="text-align:center;">
        <h3 style="color:#00BFFF;">Our Authors & Contributors</h3>
        <p>Academic expertise supporting safer medication practices
        and pharmacy education.</p>
    </div>
    """, unsafe_allow_html=True)

    author1, author2 = st.columns(2)

    # COMMON INSTITUTION
    institution = """
    **Shantha College of Pharmacy**  
    Peresandra, Chikkaballapura, Karnataka – 562104.
    """

    # AUTHOR 1
    with author1:
        with st.container(border=True):
            st.markdown(
                "<h3 style='text-align:center;color:#00BFFF;'>"
                "Dr. Praveen Kumar Revansiddappa Biradar"
                "</h3>",
                unsafe_allow_html=True
            )

            if os.path.exists("author_photo.jpg"):
                st.image("author_photo.jpg", use_container_width=True)
            else:
                st.warning("First author photograph not found.")

            st.markdown("""
    **Designation:** Assistant Professor & Research Scholar

    **Qualification:** Pharm.D

    **Department:** Pharmacology

    **Institution:**  
    Shantha College of Pharmacy, Peresandra, Chikkaballapura, Karnataka – 562104.

    **Research Interests:**  
    Pharmacovigilance, Clinical Pharmacy, Drug Safety and Therapeutics.

    **Contribution to PharmaSentry AI:**  
    Concept, development and academic guidance.
    """)

    # AUTHOR 2
    with author2:
        with st.container(border=True):
            st.markdown(
                "<h3 style='text-align:center;color:#00BFFF;'>"
                "Mr. Neela Madhav"
                "</h3>",
                unsafe_allow_html=True
            )

            if os.path.exists("neela_madhav.jpg"):
                st.image("neela_madhav.jpg", use_container_width=True)
            else:
                st.warning("Second author photograph not found.")

            st.markdown("""
    **Designation:** Assistant Professor & Research Scholar

    **Qualification:** M.Pharm (Pharmacology), MBA

    **Department:** Pharmacology

    **Institution:**  
    Shantha College of Pharmacy, Peresandra, Chikkaballapura, Karnataka – 562104.

    **Research Interests:**  
    Pharmacology and related areas of pharmaceutical research.

    **Contribution to PharmaSentry AI:**  
    Academic and research contributions.
    """)

    st.divider()

    st.markdown("""
    <div style="text-align:center; padding:15px;">
        <h3 style="color:#00BFFF;">
            Advancing Pharmacy Through Technology
        </h3>
        <p>PharmaSentry AI | Smarter Screening | Safer Medicines |
        Better Learning</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.subheader("🔬 Vision and Future Scope")

    st.write(
        "The vision of PharmaSentry AI is to encourage the integration "
        "of pharmaceutical sciences, pharmacovigilance and emerging "
        "digital technologies to promote awareness of safer medicine use."
    )

    st.write("Future development objectives include:")

    st.markdown("""
    - Expansion of the verified drug safety database.
    - Incorporation of authoritative Indian medicine safety information.
    - Improvement of ADR terminology recognition and matching.
    - Development of structured ADR documentation and evaluation tools.
    - Integration of evidence-based information retrieval.
    - Expert validation and systematic performance evaluation.
    - Advancement towards more comprehensive digital pharmacovigilance tools.
    """)

    st.divider()

    st.subheader("⚠️ Disclaimer")

    st.markdown(
        '<p style="color:#7DD3FC !important; font-size:15px; font-weight:600;">'
        'PharmaSentry AI is an academic and educational prototype developed for learning, research and pharmacovigilance awareness.'
        '</p>',
        unsafe_allow_html=True
    )

    st.write(
        "The medicine information displayed in this application is "
        "based on the currently available project database. Source "
        "verification status may vary, and Indian product-label "
        "verification is pending for some entries."
    )

    st.write(
        "The Drug–ADR Safety Screening module uses preliminary "
        "keyword matching. A database match does not establish "
        "a causal relationship between a medicine and an adverse "
        "reaction. Classification into common or serious database "
        "entries does not determine the actual clinical severity "
        "of an individual patient's reaction."
    )

    st.write(
        "A negative screening result does not exclude the possibility "
        "of an adverse drug reaction. The application must not be used "
        "as a substitute for professional medical judgement, clinical "
        "diagnosis, treatment decisions or prescribing decisions."
    )

    st.write(
        "The ADR Completeness Checker is intended for educational "
        "demonstration and does not replace official ICSR submission "
        "requirements or pharmacovigilance expert review."
    )

    st.write(
        "Users should consult current official guidance from WHO, "
        "CDSCO, PvPI, ICH and other relevant regulatory authorities "
        "before using information for professional purposes."
    )

    st.write(
        "Do not enter identifiable patient information or confidential "
        "medical records into this prototype."
    )

    st.divider()

    st.caption(
        "PharmaSentry AI | Conceptualised and Developed by "
        "Dr. Praveen R Biradar | Shantha College of Pharmacy, "
        "Peresandra, Chikkaballapura, Karnataka – 562104"
    ) 

# ==========================================
# PHARMASENTRY AI - ADR SIGNAL EXPLORER
# ==========================================

# ==========================================
# PHARMASENTRY AI - CLICKABLE QUICK ACCESS
# ==========================================

import streamlit as st

if "ps_floating_feature" not in st.session_state:
    st.session_state.ps_floating_feature = None

ps_features = {
    "🤖": "AI Pharmacy Assistant",
    "📋": "Prescription Audit Assistant",
    "📝": "Clinical Case Report Generator",
    "👨‍⚕️": "Patient Counselling Generator",
    "🛡️": "Drug Recall & Safety Tracker",
    "💊": "Medication Reconciliation",
    "🦠": "Antimicrobial Stewardship Assistant",
    "🧪": "Laboratory Monitoring Assistant",
    "📅": "Medication Adherence Planner",
    "📑": "Research Manuscript Assistant"
}

st.markdown("""
<style>
div.st-key-ps_floating_toolbar {
    position: fixed;
    right: 12px;
    top: 35%;
    z-index: 999999;
    width: 66px;
    background: #102c4a;
    border: 1px solid #00c8e8;
    border-radius: 16px;
    padding: 8px;
}
div.st-key-ps_floating_toolbar button {
    width: 100%;
    min-height: 42px;
    background: #194c78;
    color: white;
    border: 1px solid #2874a6;
    border-radius: 10px;
    font-size: 21px;
}
div.st-key-ps_floating_toolbar button:hover {
    background: #00a9c7;
    color: white;
    border-color: #00e5ff;
}
</style>
""", unsafe_allow_html=True)

with st.container(key="ps_floating_toolbar"):
    for icon, feature in ps_features.items():
        if st.button(
            icon,
            key="ps_btn_" + str(list(ps_features).index(icon)),
            help=feature,
            use_container_width=True
        ):
            st.session_state.ps_floating_feature = feature

# Feature display
if st.session_state.ps_floating_feature:
    st.markdown("---")

    selected_feature = st.session_state.ps_floating_feature

    st.subheader("✨ " + selected_feature)

    # LABORATORY MONITORING ASSISTANT
   
    if selected_feature == "Laboratory Monitoring Assistant":
        st.markdown("### 🧪 Laboratory Monitoring & Assessment")

        st.markdown("""
        <div style="
            background:linear-gradient(135deg,#123B5D,#075B78);
            padding:15px;
            border-radius:12px;
            border:1px solid #00D5FF;
            color:#FFFFFF;
            margin-bottom:15px;
        ">
            Enter multiple laboratory findings for one patient.
            Each result will be compared with its supplied reference range.
        </div>
        """, unsafe_allow_html=True)

        with st.form("ps_lab_monitoring_form"):

            st.markdown("#### 👤 Patient Information")

            patient_name = st.text_input("Patient Name")
            patient_age = st.text_input("Patient Age")
            patient_id = st.text_input("Patient ID (Optional)")
            clinical_condition = st.text_input("Clinical Condition / Diagnosis")

            st.markdown("#### 🔬 Laboratory Investigations")

            number_of_tests = st.number_input(
                "Number of Laboratory Tests",
                min_value=1,
                max_value=20,
                value=5,
                step=1
            )

            laboratory_options = [
                "Hemoglobin",
                "Total WBC Count",
                "Platelet Count",
                "RBC Count",
                "Fasting Blood Glucose",
                "Postprandial Blood Glucose",
                "Serum Creatinine",
                "Blood Urea",
                "ALT (SGPT)",
                "AST (SGOT)",
                "Total Bilirubin",
                "Serum Sodium",
                "Serum Potassium",
                "Other"
            ]

            lab_entries = []

            for i in range(int(number_of_tests)):

                st.markdown(f"**Investigation {i + 1}**")

                col1, col2 = st.columns(2)

                with col1:
                    test_name = st.selectbox(
                        f"Laboratory Test {i + 1}",
                        laboratory_options,
                        key=f"ps_lab_test_{i}"
                    )

                    if test_name == "Other":
                        test_name = st.text_input(
                            f"Enter Test Name {i + 1}",
                            key=f"ps_lab_other_{i}"
                        )

                    result_value = st.text_input(
                        f"Observed Result {i + 1}",
                        key=f"ps_lab_result_{i}"
                    )

                    result_unit = st.text_input(
                        f"Unit {i + 1}",
                        key=f"ps_lab_unit_{i}",
                        placeholder="e.g. mg/dL, g/dL"
                    )

                with col2:
                    lower_limit = st.text_input(
                        f"Lower Reference Limit {i + 1}",
                        key=f"ps_lab_lower_{i}"
                    )

                    upper_limit = st.text_input(
                        f"Upper Reference Limit {i + 1}",
                        key=f"ps_lab_upper_{i}"
                    )

                lab_entries.append({
                    "test": test_name,
                    "result": result_value,
                    "unit": result_unit,
                    "lower": lower_limit,
                    "upper": upper_limit
                })

                st.markdown("---")

            lab_date = st.date_input("Date of Investigation")

            additional_notes = st.text_area(
                "Additional Clinical / Monitoring Notes"
            )

            submitted = st.form_submit_button(
                "🔍 Analyse All Laboratory Results",
                use_container_width=True
            )

        if submitted:

            if not patient_name.strip():
                st.error("Please enter the patient name.")

            else:
                results = []
                errors = []

                for i, entry in enumerate(lab_entries):

                    test = entry["test"].strip()
                    result = entry["result"].strip()
                    unit = entry["unit"].strip()
                    lower = entry["lower"].strip()
                    upper = entry["upper"].strip()

                    if not test:
                        errors.append(
                            f"Investigation {i + 1}: Enter the test name."
                        )
                        continue

                    if not result or not lower or not upper:
                        errors.append(
                            f"Investigation {i + 1}: Enter result and both reference limits."
                        )
                        continue

                    try:
                        observed = float(result)
                        low = float(lower)
                        high = float(upper)

                        if low > high:
                            errors.append(
                                f"Investigation {i + 1}: Lower limit exceeds upper limit."
                            )
                            continue

                        if observed < low:
                            status = "LOW"
                        elif observed > high:
                            status = "HIGH"
                        else:
                            status = "WITHIN ENTERED REFERENCE RANGE"

                        results.append({
                            "test": test,
                            "observed": observed,
                            "unit": unit,
                            "lower": low,
                            "upper": high,
                            "status": status
                        })

                    except ValueError:
                        errors.append(
                            f"Investigation {i + 1}: Enter valid numerical values."
                        )

                if errors:
                    for error in errors:
                        st.error(error)

                elif not results:
                    st.error("Please enter at least one valid laboratory result.")

                else:
                    report_lines = [
                        "PHARMASENTRY AI",
                        "LABORATORY MONITORING REPORT",
                        "=" * 55,
                        "",
                        "PATIENT INFORMATION",
                        f"Patient Name: {patient_name}",
                        f"Age: {patient_age}",
                        f"Patient ID: {patient_id}",
                        f"Clinical Condition: {clinical_condition}",
                        f"Investigation Date: {lab_date}",
                        "",
                        "LABORATORY FINDINGS",
                        "=" * 55
                    ]

                    for i, item in enumerate(results, start=1):
                        report_lines.extend([
                            "",
                            f"Investigation {i}: {item['test']}",
                            f"Observed Result: {item['observed']} {item['unit']}",
                            f"Reference Range: {item['lower']} - {item['upper']} {item['unit']}",
                            f"Assessment: {item['status']}"
                        ])

                    report_lines.extend([
                        "",
                        "=" * 55,
                        "ADDITIONAL NOTES",
                        additional_notes,
                        "",
                        "SUMMARY",
                        f"Total Tests: {len(results)}",
                        f"High Results: {sum(x['status'] == 'HIGH' for x in results)}",
                        f"Low Results: {sum(x['status'] == 'LOW' for x in results)}",
                        f"Within Entered Range: {sum(x['status'] == 'WITHIN ENTERED REFERENCE RANGE' for x in results)}",
                        "",
                        "=" * 55,
                        "Generated by PharmaSentry AI",
                        "Educational Laboratory Monitoring Assistant",
                        "",
                        "DISCLAIMER:",
                        "This report compares entered results with reference limits",
                        "supplied by the user. Reference intervals vary by laboratory,",
                        "method, age and clinical context. This is not a diagnosis or",
                        "treatment recommendation. Clinical interpretation must be",
                        "performed by a qualified healthcare professional."
                    ])

                    report = "\n".join(report_lines)

                    st.session_state["ps_lab_monitoring_report"] = report
                    st.session_state["ps_lab_monitoring_results"] = results

        lab_report = st.session_state.get("ps_lab_monitoring_report")

        if lab_report:

            lab_results = st.session_state.get(
                "ps_lab_monitoring_results", []
            )

            st.markdown("""
                <style>
                .ps-lab-heading {
                    color: #00D9FF !important;
                    font-size: 21px;
                    font-weight: 800;
                    margin-top: 18px;
                    margin-bottom: 14px;
                }
                .ps-lab-result {
                    padding: 12px 16px;
                    margin: 8px 0;
                    border-radius: 9px;
                    font-size: 16px;
                    font-weight: 700;
                    color: #FFFFFF !important;
                    background-color: #17324D;
                    border: 1px solid #42617D;
                }
                .ps-lab-high {
                    color: #FFFFFF !important;
                    background-color: #8B2020;
                    border: 1px solid #FF7777;
                }
                .ps-lab-low {
                    color: #FFFFFF !important;
                    background-color: #805000;
                    border: 1px solid #FFD166;
                }
                .ps-lab-normal {
                    color: #FFFFFF !important;
                    background-color: #145C3A;
                    border: 1px solid #54D69A;
                }
                div.stDownloadButton > button {
                    background-color: #006B8F !important;
                    color: #FFFFFF !important;
                    border: 2px solid #00D9FF !important;
                    border-radius: 9px !important;
                    font-weight: 800 !important;
                    min-height: 48px !important;
                }
                div.stDownloadButton > button p {
                    color: #FFFFFF !important;
                    font-weight: 800 !important;
                }
                div.stDownloadButton > button:hover {
                    background-color: #0086A8 !important;
                    color: #FFFFFF !important;
                }
                </style>
            """, unsafe_allow_html=True)

            st.markdown(
                '<div class="ps-lab-heading">📊 Laboratory Assessment Summary</div>',
                unsafe_allow_html=True
            )

            for item in lab_results:

                if item["status"] == "HIGH":
                    result_class = "ps-lab-high"
                    status_text = "HIGH"

                elif item["status"] == "LOW":
                    result_class = "ps-lab-low"
                    status_text = "LOW"

                else:
                    result_class = "ps-lab-normal"
                    status_text = "Within entered range"

                st.markdown(
                    f"""
                    <div class="ps-lab-result {result_class}">
                        {item['test']}: {item['observed']} {item['unit']} — {status_text}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.markdown(
                '<div class="ps-lab-heading">📄 Generated Laboratory Report</div>',
                unsafe_allow_html=True
            )

            st.text_area(
                "Laboratory Monitoring Report",
                value=lab_report,
                height=400,
                disabled=True,
                key="ps_lab_report_display"
            )

            st.download_button(
                label="⬇️ Download Laboratory Monitoring Report",
                data=lab_report,
                file_name="PharmaSentry_Laboratory_Monitoring_Report.txt",
                mime="text/plain",
                key="ps_download_lab_monitoring",
                use_container_width=True
            )
           
    elif selected_feature == "Medication Adherence Planner":

        st.markdown("### 📅 Medication Adherence Planner")

        st.markdown("""
        <div style="
            background:linear-gradient(135deg,#123B5D,#075B78);
            padding:15px;
            border-radius:12px;
            border:1px solid #00D5FF;
            color:#FFFFFF;
            margin-bottom:15px;
        ">
            Prepare a patient-friendly medication schedule using
            the medication instructions supplied by the healthcare professional.
        </div>
        """, unsafe_allow_html=True)

        with st.form("ps_medication_adherence_form"):

            st.markdown("#### 👤 Patient Information")

            patient_name = st.text_input("Patient Name")
            patient_age = st.text_input("Patient Age")
            patient_id = st.text_input("Patient ID (Optional)")
            diagnosis = st.text_input("Clinical Condition / Diagnosis")

            st.markdown("#### 💊 Medication Schedule")

            number_of_medicines = st.number_input(
                "Number of Medicines",
                min_value=1,
                max_value=10,
                value=1,
                step=1
            )

            medication_entries = []

            for i in range(int(number_of_medicines)):

                st.markdown(f"**Medicine {i + 1}**")

                col1, col2 = st.columns(2)

                with col1:
                    medicine_name = st.text_input(
                        f"Medicine Name {i + 1}",
                        key=f"ps_adherence_name_{i}"
                    )

                    strength = st.text_input(
                        f"Strength {i + 1}",
                        key=f"ps_adherence_strength_{i}"
                    )

                    prescribed_dose = st.text_input(
                        f"Prescribed Dose {i + 1}",
                        key=f"ps_adherence_dose_{i}"
                    )

                    route = st.text_input(
                        f"Route {i + 1}",
                        key=f"ps_adherence_route_{i}",
                        placeholder="e.g. Oral"
                    )

                with col2:
                    frequency = st.text_input(
                        f"Frequency {i + 1}",
                        key=f"ps_adherence_frequency_{i}",
                        placeholder="e.g. Twice daily"
                    )

                    administration_time = st.text_input(
                        f"Administration Time {i + 1}",
                        key=f"ps_adherence_time_{i}",
                        placeholder="e.g. 8 AM and 8 PM"
                    )

                    duration = st.text_input(
                        f"Duration {i + 1}",
                        key=f"ps_adherence_duration_{i}",
                        placeholder="e.g. 5 days"
                    )

                    food_instructions = st.text_input(
                        f"Food Instructions {i + 1}",
                        key=f"ps_adherence_food_{i}",
                        placeholder="e.g. After food"
                    )

                missed_dose = st.text_area(
                    f"Missed-Dose Instructions {i + 1}",
                    key=f"ps_adherence_missed_{i}",
                    placeholder="Enter instructions verified by the prescriber or pharmacist."
                )

                medication_entries.append({
                    "name": medicine_name.strip(),
                    "strength": strength.strip(),
                    "dose": prescribed_dose.strip(),
                    "route": route.strip(),
                    "frequency": frequency.strip(),
                    "time": administration_time.strip(),
                    "duration": duration.strip(),
                    "food": food_instructions.strip(),
                    "missed": missed_dose.strip()
                })

                st.markdown("---")

            schedule_start_date = st.date_input(
                "Schedule Start Date",
                key="ps_adherence_start_date"
            )

            additional_notes = st.text_area(
                "Additional Adherence Instructions",
                key="ps_adherence_notes"
            )

            submitted = st.form_submit_button(
                "📅 Generate Medication Adherence Plan",
                use_container_width=True
            )

        if submitted:

            st.session_state.pop("ps_adherence_report", None)
            st.session_state.pop("ps_adherence_entries", None)

            errors = []

            if not patient_name.strip():
                errors.append("Please enter the patient name.")

            for i, item in enumerate(medication_entries):

                if not item["name"]:
                    errors.append(f"Medicine {i + 1}: Enter medicine name.")

                if not item["dose"]:
                    errors.append(f"Medicine {i + 1}: Enter prescribed dose.")

                if not item["frequency"]:
                    errors.append(f"Medicine {i + 1}: Enter frequency.")

                if not item["time"]:
                    errors.append(f"Medicine {i + 1}: Enter administration time.")

            if errors:

                for error in errors:
                    st.error(error)

            else:

                report_lines = [
                    "PHARMASENTRY AI",
                    "MEDICATION ADHERENCE PLAN",
                    "=" * 55,
                    "",
                    "PATIENT INFORMATION",
                    f"Patient Name: {patient_name}",
                    f"Age: {patient_age}",
                    f"Patient ID: {patient_id}",
                    f"Diagnosis: {diagnosis}",
                    f"Schedule Start Date: {schedule_start_date}",
                    "",
                    "MEDICATION SCHEDULE",
                    "=" * 55
                ]

                for i, item in enumerate(medication_entries, start=1):

                    report_lines.extend([
                        "",
                        f"MEDICINE {i}",
                        f"Medicine Name: {item['name']}",
                        f"Strength: {item['strength']}",
                        f"Prescribed Dose: {item['dose']}",
                        f"Route: {item['route']}",
                        f"Frequency: {item['frequency']}",
                        f"Administration Time: {item['time']}",
                        f"Duration: {item['duration']}",
                        f"Food Instructions: {item['food']}",
                        f"Missed-Dose Instructions: {item['missed']}"
                    ])

                report_lines.extend([
                    "",
                    "=" * 55,
                    "ADDITIONAL ADHERENCE INSTRUCTIONS",
                    additional_notes,
                    "",
                    "PATIENT ADHERENCE REMINDERS",
                    "1. Follow the prescribed medication schedule.",
                    "2. Maintain a medication-taking record.",
                    "3. Do not change doses independently.",
                    "4. Contact a healthcare professional if clarification is needed.",
                    "",
                    "=" * 55,
                    "Generated by PharmaSentry AI",
                    "Medication Adherence Planner",
                    "",
                    "DISCLAIMER:",
                    "This report organizes medication instructions entered by the user.",
                    "It does not prescribe medicines or independently verify dosing.",
                    "All medication instructions and missed-dose advice must be",
                    "confirmed by a qualified healthcare professional."
                ])

                adherence_report = "\n".join(report_lines)

                st.session_state["ps_adherence_report"] = adherence_report
                st.session_state["ps_adherence_entries"] = medication_entries

        adherence_report = st.session_state.get("ps_adherence_report")

        if adherence_report:

            st.markdown("""
                <style>
                .ps-adherence-heading {
                    color: #00D9FF !important;
                    font-size: 21px;
                    font-weight: 800;
                    margin-top: 18px;
                    margin-bottom: 12px;
                }
                div.stDownloadButton > button {
                    background-color: #006B8F !important;
                    color: #FFFFFF !important;
                    border: 2px solid #00D9FF !important;
                    border-radius: 9px !important;
                    font-weight: 800 !important;
                    min-height: 48px !important;
                }
                div.stDownloadButton > button p {
                    color: #FFFFFF !important;
                    font-weight: 800 !important;
                }
                </style>
            """, unsafe_allow_html=True)

            st.markdown(
                '<div class="ps-adherence-heading">📋 Generated Medication Schedule</div>',
                unsafe_allow_html=True
            )

            for i, item in enumerate(
                st.session_state["ps_adherence_entries"], start=1
            ):

                st.markdown(
                    f"**Medicine {i}: {item['name']}**"
                )

                st.write(
                    f"Strength: {item['strength']} | "
                    f"Dose: {item['dose']} | "
                    f"Route: {item['route']}"
                )

                st.write(
                    f"Frequency: {item['frequency']} | "
                    f"Time: {item['time']}"
                )

                st.write(
                    f"Duration: {item['duration']} | "
                    f"Food instructions: {item['food']}"
                )

                st.markdown("---")

            st.markdown(
                '<div class="ps-adherence-heading">📄 Downloadable Adherence Report</div>',
                unsafe_allow_html=True
            )

            st.text_area(
                "Medication Adherence Report",
                value=adherence_report,
                height=350,
                disabled=True,
                key="ps_adherence_report_display"
            )

            st.download_button(
                label="⬇️ Download Medication Adherence Report",
                data=adherence_report,
                file_name="PharmaSentry_Medication_Adherence_Plan.txt",
                mime="text/plain",
                key="ps_download_adherence",
                use_container_width=True
            )

    elif selected_feature == "Research Manuscript Assistant":

        st.markdown("### 📑 Research Manuscript Assistant")

        st.markdown("""
        <div style="
            background:linear-gradient(135deg,#123B5D,#075B78);
            padding:16px;
            border-radius:12px;
            border:1px solid #00D5FF;
            color:#FFFFFF;
            margin-bottom:15px;
        ">
            Prepare a structured pharmaceutical research manuscript
            using your study details, methodology and actual findings.
        </div>
        """, unsafe_allow_html=True)

        with st.form("ps_research_manuscript_form"):

            st.markdown("#### 📝 Research Information")

            research_title = st.text_input("Research Title")

            author_names = st.text_input(
                "Author Name(s)"
            )

            affiliation = st.text_input(
                "Institution / Department"
            )

            study_type = st.selectbox(
                "Type of Research",
                [
                    "Original Research",
                    "Review Article",
                    "Systematic Review",
                    "Case Report",
                    "Experimental Study",
                    "Observational Study",
                    "Pharmaceutical Formulation Study",
                    "Other"
                ]
            )

            research_field = st.text_input(
                "Research Area",
                placeholder="e.g. Pharmacology, Pharmacovigilance, Pharmaceutics"
            )

            st.markdown("#### 🎯 Aim and Objectives")

            research_aim = st.text_area(
                "Aim of the Study"
            )

            research_objectives = st.text_area(
                "Specific Objectives"
            )

            st.markdown("#### 📚 Abstract and Introduction")

            background = st.text_area(
                "Research Background / Introduction",
                height=150
            )

            research_gap = st.text_area(
                "Research Gap / Rationale",
                height=120
            )

            abstract = st.text_area(
                "Abstract / Study Summary",
                height=150
            )

            keywords = st.text_input(
                "Keywords",
                placeholder="Enter keywords separated by commas"
            )

            st.markdown("#### 🔬 Materials and Methods")

            study_design = st.text_area(
                "Study Design"
            )

            materials_methods = st.text_area(
                "Materials and Methods",
                height=180
            )

            ethical_approval = st.text_area(
                "Ethical Approval / Registration Details",
                placeholder="Enter approval details or state not applicable."
            )

            st.markdown("#### 📊 Results and Discussion")

            research_results = st.text_area(
                "Actual Research Results / Findings",
                height=180,
                placeholder="Enter only your observed or collected results."
            )

            research_discussion = st.text_area(
                "Discussion",
                height=180
            )

            limitations = st.text_area(
                "Study Limitations"
            )

            st.markdown("#### 📌 Conclusion and References")

            research_conclusion = st.text_area(
                "Conclusion",
                height=120
            )

            future_scope = st.text_area(
                "Future Scope"
            )

            references = st.text_area(
                "References",
                height=180,
                placeholder="Enter verified references with DOI or source details."
            )

            submitted = st.form_submit_button(
                "📑 Generate Research Manuscript",
                use_container_width=True
            )

        if submitted:

            st.session_state.pop(
                "ps_research_manuscript",
                None
            )

            required_fields = {
                "Research Title": research_title,
                "Author Name(s)": author_names,
                "Research Aim": research_aim,
                "Introduction": background,
                "Materials and Methods": materials_methods,
                "Research Results": research_results,
                "Discussion": research_discussion,
                "Conclusion": research_conclusion
            }

            missing_fields = [
                name for name, value in required_fields.items()
                if not value.strip()
            ]

            if missing_fields:

                st.markdown("""
                    <style>
                    .ps-research-error {
                        background-color: #7A1F1F;
                        color: #FFFFFF !important;
                        border: 2px solid #FF7777;
                        border-radius: 10px;
                        padding: 16px;
                        margin: 12px 0;
                        font-size: 16px;
                        font-weight: 700;
                    }
                    .ps-research-error p,
                    .ps-research-error li {
                        color: #FFFFFF !important;
                        font-weight: 700;
                    }
                    </style>
                """, unsafe_allow_html=True)

                missing_list = "".join(
                    f"<li>{field}</li>"
                    for field in missing_fields
                )

                st.markdown(
                    f"""
                    <div class="ps-research-error">
                        ⚠️ Please complete the following required sections:
                        <ul>
                            {missing_list}
                        </ul>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                manuscript_sections = [
                    "PHARMASENTRY AI",
                    "RESEARCH MANUSCRIPT DRAFT",
                    "=" * 65,
                    "",
                    f"TITLE: {research_title}",
                    "",
                    f"AUTHORS: {author_names}",
                    f"AFFILIATION: {affiliation}",
                    f"STUDY TYPE: {study_type}",
                    f"RESEARCH AREA: {research_field}",
                    "",
                    "ABSTRACT",
                    "-" * 40,
                    abstract if abstract.strip() else
                    "Abstract not provided. Draft this section before submission.",
                    "",
                    f"KEYWORDS: {keywords}",
                    "",
                    "1. INTRODUCTION",
                    "-" * 40,
                    background,
                    "",
                    "2. RESEARCH GAP / RATIONALE",
                    "-" * 40,
                    research_gap,
                    "",
                    "3. AIM AND OBJECTIVES",
                    "-" * 40,
                    "Aim:",
                    research_aim,
                    "",
                    "Objectives:",
                    research_objectives,
                    "",
                    "4. MATERIALS AND METHODS",
                    "-" * 40,
                    "Study Design:",
                    study_design,
                    "",
                    "Methods:",
                    materials_methods,
                    "",
                    "Ethical Approval / Registration:",
                    ethical_approval,
                    "",
                    "5. RESULTS",
                    "-" * 40,
                    research_results,
                    "",
                    "6. DISCUSSION",
                    "-" * 40,
                    research_discussion,
                    "",
                    "7. STUDY LIMITATIONS",
                    "-" * 40,
                    limitations,
                    "",
                    "8. CONCLUSION",
                    "-" * 40,
                    research_conclusion,
                    "",
                    "9. FUTURE SCOPE",
                    "-" * 40,
                    future_scope,
                    "",
                    "10. REFERENCES",
                    "-" * 40,
                    references,
                    "",
                    "=" * 65,
                    "END OF MANUSCRIPT DRAFT",
                    "",
                    "Generated by PharmaSentry AI",
                    "",
                    "IMPORTANT AUTHOR VERIFICATION:",
                    "1. Verify all scientific statements and references.",
                    "2. Confirm that results match original research data.",
                    "3. Do not submit fabricated or unverified information.",
                    "4. Check journal formatting and reporting guidelines.",
                    "5. Obtain appropriate ethical approval where required.",
                    "6. Review plagiarism, authorship and publication requirements.",
                    "",
                    "This is a structured manuscript draft, not a validated",
                    "scientific publication or independent literature review."
                ]

                manuscript = "\n".join(manuscript_sections)

                st.session_state[
                    "ps_research_manuscript"
                ] = manuscript

        manuscript = st.session_state.get(
            "ps_research_manuscript"
        )

        if manuscript:

            st.markdown("""
                <style>
                .ps-research-heading {
                    color: #00D9FF !important;
                    font-size: 21px;
                    font-weight: 800;
                    margin-top: 18px;
                    margin-bottom: 12px;
                }
                div.stDownloadButton > button {
                    background-color: #006B8F !important;
                    color: #FFFFFF !important;
                    border: 2px solid #00D9FF !important;
                    border-radius: 9px !important;
                    font-weight: 800 !important;
                    min-height: 48px !important;
                }
                div.stDownloadButton > button p {
                    color: #FFFFFF !important;
                    font-weight: 800 !important;
                }
                </style>
            """, unsafe_allow_html=True)

            st.markdown(
                '<div class="ps-research-heading">📄 Generated Research Manuscript</div>',
                unsafe_allow_html=True
            )

            st.text_area(
                "Research Manuscript Preview",
                value=manuscript,
                height=500,
                disabled=True,
                key="ps_research_manuscript_preview"
            )

            st.download_button(
                label="⬇️ Download Research Manuscript",
                data=manuscript,
                file_name="PharmaSentry_Research_Manuscript.txt",
                mime="text/plain",
                key="ps_download_research_manuscript",
                use_container_width=True
            )

    # PRESCRIPTION AUDIT ASSISTANT
    elif selected_feature == "Prescription Audit Assistant":

        st.markdown("### 📋 Prescription Completeness Audit")

        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #123B5D, #075B78);
                color: #FFFFFF;
                padding: 15px;
                border-radius: 10px;
                border: 1px solid #00D5FF;
                font-size: 15px;
                font-weight: 600;
                line-height: 1.7;
            ">
                <span style="color: #00E5FF;">
                    ℹ️ PRESCRIPTION AUDIT INFORMATION
                </span>
                <br>
                Enter prescription details below. This tool checks
                documentation completeness, not clinical appropriateness.
            </div>
            """,
            unsafe_allow_html=True
        )

        prescription_text = st.text_area(
            "Paste or enter prescription details:",
            placeholder=(
                "Patient Name:\n"
                "Age:\n"
                "Diagnosis:\n"
                "Allergies:\n"
                "Drug Name:\n"
                "Strength:\n"
                "Dose:\n"
                "Route:\n"
                "Frequency:\n"
                "Duration:\n"
                "Quantity:\n"
                "Prescriber:"
            ),
            height=250,
            key="ps_prescription_audit_input"
        )

        if st.button(
            "🔍 Audit Prescription",
            key="ps_run_prescription_audit"
        ):

            if not prescription_text.strip():

                st.warning("Please enter prescription details first.")

            else:

                prescription_lower = prescription_text.lower()

                required_fields = {
                    "Patient Name": ["patient name", "name:"],
                    "Age": ["age:", "years old"],
                    "Diagnosis": ["diagnosis:", "indication:"],
                    "Allergies": ["allergies:", "drug allergy:"],
                    "Drug Name": ["drug name:", "medicine:"],
                    "Strength": ["strength:", "mg", "mcg"],
                    "Dose": ["dose:", "dosage:"],
                    "Route": ["route:", "oral", "iv", "im"],
                    "Frequency": ["frequency:", "once daily", "twice daily", "bd", "tds"],
                    "Duration": ["duration:", "days"],
                    "Quantity": ["quantity:", "total quantity:"],
                    "Prescriber": ["prescriber:", "doctor:"]
                }

                missing_fields = []

                for field, keywords in required_fields.items():

                    if not any(
                        keyword in prescription_lower
                        for keyword in keywords
                    ):
                        missing_fields.append(field)

                st.markdown("### 📊 Prescription Audit Results")
 
                if missing_fields:

                    st.markdown(
                        f"""
                        <div style="
                            background-color: #4A2B12;
                            color: #FFFFFF;
                            border: 1px solid #FFB347;
                            border-radius: 10px;
                            padding: 14px;
                            font-size: 16px;
                            font-weight: 700;
                        ">
                            ⚠️ DOCUMENTATION GAPS IDENTIFIED: {len(missing_fields)}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.markdown("**Fields requiring verification:**")

                    for field in missing_fields:
                        st.markdown("- ⚠️ " + field)

                else:

                    st.markdown(
                        """
                        <div style="
                            background-color: #123B35;
                            color: #FFFFFF;
                            border: 1px solid #00E5A8;
                            border-radius: 10px;
                            padding: 14px;
                            font-size: 16px;
                            font-weight: 700;
                        ">
                            ✓ ALL SELECTED DOCUMENTATION FIELDS APPEAR TO BE PRESENT
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                st.caption(
                    "This is a preliminary text-based completeness check. "
                    "It does not verify dose appropriateness, interactions, "
                    "contraindications, or prescribing safety. A qualified "
                    "healthcare professional must review the prescription."
                )

    elif selected_feature == "Clinical Case Report Generator":

        st.markdown("### 📝 Pharmacovigilance Case Report Generator")

        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #123B5D, #075B78);
                color: #FFFFFF;
                padding: 15px;
                border-radius: 10px;
                border: 1px solid #00D5FF;
                font-size: 15px;
                line-height: 1.7;
            ">
                <b style="color:#00E5FF;">
                    CLINICAL CASE DOCUMENTATION
                </b>
                <br>
                Enter the available clinical information to generate
                a structured draft pharmacovigilance case report.
                Use de-identified patient information.
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("#### 1. Patient Information")

        case_id = st.text_input(
            "Case Reference ID",
            key="ps_case_id"
        )

        patient_age = st.text_input(
            "Patient Age",
            key="ps_case_age"
        )

        patient_sex = st.selectbox(
            "Patient Sex",
            ["Not specified", "Male", "Female", "Other"]
        )

        st.markdown("#### 2. Suspected Drug Information")

        suspected_drug = st.text_input(
            "Suspected Drug Name",
            key="ps_case_drug"
        )

        drug_dose = st.text_input(
            "Dose and Route",
            key="ps_case_dose"
        )

        drug_indication = st.text_input(
            "Indication for Drug Use",
            key="ps_case_indication"
        )

        treatment_dates = st.text_input(
            "Treatment Start and Stop Dates",
            key="ps_case_dates"
        )

        concomitant_drugs = st.text_area(
            "Concomitant Medications",
            key="ps_case_concomitant"
        )

        st.markdown("#### 3. Adverse Drug Reaction Details")

        reaction_description = st.text_area(
            "Description of Adverse Reaction",
            key="ps_case_reaction"
        )

        reaction_onset = st.text_input(
            "Reaction Onset Date / Time",
            key="ps_case_onset"
        )

        seriousness = st.multiselect(
            "Seriousness Criteria (if applicable)",
            [
                "Death",
                "Life-threatening",
                "Hospitalization",
                "Prolonged hospitalization",
                "Disability",
                "Congenital anomaly",
                "Other medically important event",
                "Not reported"
            ],
            key="ps_case_seriousness"
        )

        st.markdown("#### 4. Clinical Findings and Management")

        medical_history = st.text_area(
            "Relevant Medical History",
            key="ps_case_history"
        )

        laboratory_findings = st.text_area(
            "Laboratory and Diagnostic Findings",
            key="ps_case_labs"
        )

        management = st.text_area(
            "Management of Adverse Reaction",
            key="ps_case_management"
        )

        dechallenge = st.selectbox(
            "Dechallenge Information",
            [
                "Not reported",
                "Positive",
                "Negative",
                "Not applicable"
            ],
            key="ps_case_dechallenge"
        )

        rechallenge = st.selectbox(
            "Rechallenge Information",
            [
                "Not reported",
                "Positive",
                "Negative",
                "Not applicable"
            ],
            key="ps_case_rechallenge"
        )

        outcome = st.selectbox(
            "Patient Outcome",
            [
                "Not reported",
                "Recovered",
                "Recovering",
                "Not recovered",
                "Recovered with sequelae",
                "Fatal",
                "Unknown"
            ],
            key="ps_case_outcome"
        )

        reporter_details = st.text_input(
            "Reporter / Department (optional)",
            key="ps_case_reporter"
        )

        if st.button(
            "📄 Generate Clinical Case Report",
            key="ps_generate_case_report"
        ):

            if not suspected_drug.strip() or not reaction_description.strip():

                st.warning(
                    "Please enter at least the suspected drug name "
                    "and adverse reaction description."
                )

            else:

                case_report = f"""
PHARMACOSENTINEL AI
CLINICAL PHARMACOVIGILANCE CASE REPORT
==================================================

1. CASE IDENTIFICATION

Case Reference ID: {case_id or "Not reported"}

2. PATIENT DEMOGRAPHIC INFORMATION

Age: {patient_age or "Not reported"}
Sex: {patient_sex}

3. SUSPECTED DRUG INFORMATION

Suspected Drug: {suspected_drug}
Dose and Route: {drug_dose or "Not reported"}
Indication: {drug_indication or "Not reported"}
Treatment Start / Stop Dates: {treatment_dates or "Not reported"}

Concomitant Medications:
{concomitant_drugs or "Not reported"}

4. ADVERSE DRUG REACTION DESCRIPTION

Reaction Description:
{reaction_description}

Reaction Onset:
{reaction_onset or "Not reported"}

Seriousness Criteria:
{", ".join(seriousness) if seriousness else "Not reported"}

5. RELEVANT CLINICAL INFORMATION

Medical History:
{medical_history or "Not reported"}

Laboratory and Diagnostic Findings:
{laboratory_findings or "Not reported"}

6. MANAGEMENT AND OUTCOME

Management:
{management or "Not reported"}

Dechallenge: {dechallenge}
Rechallenge: {rechallenge}
Patient Outcome: {outcome}

7. REPORTER INFORMATION

Reporter / Department:
{reporter_details or "Not reported"}

8. CASE SUMMARY

The reported case concerns a patient of age
{patient_age or "not reported"} and sex {patient_sex},
who received {suspected_drug} for
{drug_indication or "an unreported indication"}.

Following drug exposure, the patient experienced
the following reported adverse reaction:

{reaction_description}

The reaction was reported with an onset of
{reaction_onset or "an unreported date"}.

The documented management was:
{management or "Not reported"}

The reported patient outcome was:
{outcome}.

==================================================

IMPORTANT:
This is an automatically structured draft based only on
the information entered by the user.

It does not establish drug-event causality, determine
ADR preventability, or replace clinical assessment.

The report must be reviewed and verified by a qualified
healthcare professional before submission.
"""

                st.session_state["ps_generated_case_report"] = case_report

        if st.session_state.get("ps_generated_case_report"):

            st.markdown("### 📑 Generated Case Report")

            st.text_area(
                "Review your generated report:",
                value=st.session_state["ps_generated_case_report"],
                height=450,
                key="ps_case_report_output"
            )
  
            st.markdown(
                """
                <style>
                div.stDownloadButton > button {
                    background: linear-gradient(135deg, #123B5D, #075B78) !important;
                    color: #FFFFFF !important;
                    border: 1px solid #00D5FF !important;
                    border-radius: 10px !important;
                    font-weight: 700 !important;
                    font-size: 15px !important;
                }

                div.stDownloadButton > button p {
                    color: #FFFFFF !important;
                }

                div.stDownloadButton > button:hover {
                    background: #087A9B !important;
                    color: #FFFFFF !important;
                    border: 1px solid #00E5FF !important;
                }
                </style>
                """,
                unsafe_allow_html=True
            )

            st.download_button(
                label="⬇️ DOWNLOAD CLINICAL CASE REPORT",
                data=st.session_state["ps_generated_case_report"],
                file_name="PharmaSentry_Clinical_Case_Report.txt",
                mime="text/plain",
                key="ps_download_case_report",
                use_container_width=True
            )

    elif selected_feature == "Patient Counselling Generator":

        st.markdown("### 👨‍⚕️ Patient Counselling Generator")

        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #123B5D, #075B78);
                color: #FFFFFF;
                padding: 15px;
                border-radius: 10px;
                border: 1px solid #00D5FF;
                line-height: 1.7;
            ">
                <b style="color:#00E5FF;">
                    PATIENT MEDICATION EDUCATION
                </b>
                <br>
                Generate a structured, patient-friendly counselling
                sheet using verified medication instructions.
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("#### 1. Medication Information")

        counsel_patient = st.text_input(
            "Patient Name (optional)",
            key="ps_counsel_patient"
        )

        counsel_drug = st.text_input(
            "Medicine Name",
            key="ps_counsel_drug"
        )

        counsel_strength = st.text_input(
            "Medicine Strength",
            key="ps_counsel_strength"
        )

        counsel_dose = st.text_input(
            "Prescribed Dose",
            key="ps_counsel_dose"
        )

        counsel_route = st.selectbox(
            "Route of Administration",
            ["Oral", "Topical", "Inhalation", "Injection", "Other"]
        )

        counsel_frequency = st.text_input(
            "Prescribed Frequency",
            key="ps_counsel_frequency"
        )

        counsel_duration = st.text_input(
            "Treatment Duration",
            key="ps_counsel_duration"
        )

        counsel_food = st.text_input(
            "Food Instructions (verified)",
            key="ps_counsel_food",
            placeholder="Example: Take after food"
        )

        st.markdown("#### 2. Counselling Points")

        counsel_side_effects = st.text_area(
            "Common Side Effects to Explain",
            key="ps_counsel_side_effects"
        )

        counsel_precautions = st.text_area(
            "Precautions and Important Warnings",
            key="ps_counsel_precautions"
        )

        counsel_missed_dose = st.text_area(
            "Missed Dose Instructions (verified)",
            key="ps_counsel_missed"
        )

        counsel_storage = st.text_area(
            "Storage Instructions (verified)",
            key="ps_counsel_storage"
        )

        counsel_additional = st.text_area(
            "Additional Counselling Advice",
            key="ps_counsel_additional"
        )

        if st.button(
            "📝 GENERATE PATIENT COUNSELLING SHEET",
            key="ps_generate_counselling"
        ):

            if not counsel_drug.strip() or not counsel_dose.strip():
                
                st.markdown(
                    """
                    <div style="
                        background: linear-gradient(135deg, #7A2020, #A83232);
                        color: #FFFFFF;
                        padding: 14px;
                        border-radius: 10px;
                        border: 1px solid #FF7777;
                        font-size: 15px;
                        font-weight: 700;
                        line-height: 1.6;
                    ">
                        ⚠️ Please enter at least the medicine name
                        and prescribed dose.
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                counselling_report = f"""
PHARMASENTRY AI
PATIENT MEDICATION COUNSELLING SHEET
==================================================

PATIENT INFORMATION

Patient Name: {counsel_patient or "Not provided"}

MEDICATION DETAILS

Medicine: {counsel_drug}
Strength: {counsel_strength or "Not provided"}
Prescribed Dose: {counsel_dose}
Route: {counsel_route}
Frequency: {counsel_frequency or "Not provided"}
Duration: {counsel_duration or "Not provided"}

FOOD AND ADMINISTRATION INSTRUCTIONS

{counsel_food or "Confirm administration instructions with the prescriber or pharmacist."}

POSSIBLE SIDE EFFECTS

{counsel_side_effects or "Refer to the approved patient information leaflet."}

PRECAUTIONS AND WARNINGS

{counsel_precautions or "Follow the prescriber's instructions and approved product information."}

MISSED DOSE GUIDANCE

{counsel_missed_dose or "Refer to the approved product information or consult a pharmacist. Do not double a dose unless specifically instructed."}

STORAGE INSTRUCTIONS

{counsel_storage or "Follow the storage instructions on the medicine packaging."}

ADDITIONAL COUNSELLING ADVICE

{counsel_additional or "Take the medicine exactly as prescribed. Do not change or discontinue treatment without appropriate medical advice."}

IMPORTANT SAFETY NOTE

Seek urgent medical attention for signs of a severe allergic
reaction, such as difficulty breathing or swelling of the face
or throat.

==================================================

DISCLAIMER

This counselling sheet is a structured educational draft
based on the information entered. Medication-specific
instructions must be verified against approved product
information and the prescriber's directions before use.
"""

                st.session_state["ps_counselling_report"] = counselling_report

        if st.session_state.get("ps_counselling_report"):

            st.markdown("### 📑 Generated Patient Counselling Sheet")

            st.text_area(
                "Review Counselling Sheet:",
                value=st.session_state["ps_counselling_report"],
                height=450,
                key="ps_counselling_output"
            )
     
            st.markdown(
                """
                <style>
                div.stDownloadButton > button {
                    background: linear-gradient(135deg, #123B5D, #075B78) !important;
                    color: #FFFFFF !important;
                    border: 1px solid #00D5FF !important;
                    border-radius: 10px !important;
                    font-weight: 700 !important;
                    font-size: 15px !important;
                }

                div.stDownloadButton > button p {
                    color: #FFFFFF !important;
                }

                div.stDownloadButton > button:hover {
                    background: #087A9B !important;
                    color: #FFFFFF !important;
                    border: 1px solid #00E5FF !important;
                }

                div.stDownloadButton > button:hover p {
                    color: #FFFFFF !important;
                }
                </style>
                """,
                unsafe_allow_html=True
            )
           
      
    elif selected_feature == "Drug Recall & Safety Tracker":

        st.markdown("### 🛡️ Drug Recall & Safety Tracker")

        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #123B5D, #075B78);
                color: #FFFFFF;
                padding: 15px;
                border-radius: 10px;
                border: 1px solid #00D5FF;
                line-height: 1.7;
            ">
                <b style="color:#00E5FF;">
                    MEDICINE RECALL AND SAFETY REGISTER
                </b>
                <br>
                Record, review and organize medicine recall notices
                and safety alerts using verified source information.
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #123B5D, #075B78);
                color: #FFFFFF;
                padding: 15px;
                border-radius: 10px;
                border: 1px solid #00D5FF;
                font-size: 15px;
                font-weight: 600;
                line-height: 1.7;
            ">
                <span style="color:#FFD166;font-weight:800;">
                    ⚠️ IMPORTANT NOTICE
                </span>
                <br>
                This is a manually maintained register. It does not
                provide live recall alerts or independently verify notices.
            </div>
            """,
            unsafe_allow_html=True
        )

        if "ps_recall_records" not in st.session_state:
            st.session_state["ps_recall_records"] = []

        st.markdown("#### 1. Medicine Information")

        recall_drug = st.text_input(
            "Medicine Name",
            key="ps_recall_drug"
        )

        recall_manufacturer = st.text_input(
            "Manufacturer",
            key="ps_recall_manufacturer"
        )

        recall_batch = st.text_input(
            "Batch / Lot Number",
            key="ps_recall_batch"
        )

        recall_type = st.selectbox(
            "Alert Type",
            [
                "Product Recall",
                "Batch Recall",
                "Quality Defect",
                "Safety Warning",
                "Market Withdrawal",
                "Other"
            ],
            key="ps_recall_type"
        )

        st.markdown("#### 2. Recall and Safety Alert Details")

        recall_date = st.text_input(
            "Alert Date",
            placeholder="DD-MM-YYYY",
            key="ps_recall_date"
        )

        recall_authority = st.selectbox(
            "Issuing Authority",
            [
                "CDSCO",
                "State Drug Control Department",
                "US FDA",
                "UK MHRA",
                "WHO",
                "Other"
            ],
            key="ps_recall_authority"
        )

        recall_reason = st.text_area(
            "Reason for Recall / Safety Concern",
            key="ps_recall_reason"
        )

        recall_action = st.text_area(
            "Recommended Action",
            key="ps_recall_action"
        )

        recall_source = st.text_input(
            "Official Source URL",
            key="ps_recall_source"
        )

        recall_verification = st.selectbox(
            "Source Verification Status",
            [
                "Not verified",
                "Official source reviewed",
                "Verification pending"
            ],
            key="ps_recall_verification"
        )

        if st.button(
            "➕ SAVE SAFETY ALERT",
            key="ps_save_recall"
        ):

            if not recall_drug.strip() or not recall_reason.strip():

                st.markdown(
                    """
                    <div style="
                        background: linear-gradient(135deg, #7A2020, #A83232);
                        color: #FFFFFF;
                        padding: 14px;
                        border-radius: 10px;
                        border: 1px solid #FF7777;
                        font-weight: 700;
                    ">
                        ⚠️ Please enter the medicine name and recall reason.
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                recall_record = {
                    "Medicine": recall_drug,
                    "Manufacturer": recall_manufacturer or "Not reported",
                    "Batch": recall_batch or "Not reported",
                    "Alert Type": recall_type,
                    "Alert Date": recall_date or "Not reported",
                    "Authority": recall_authority,
                    "Reason": recall_reason,
                    "Recommended Action": recall_action or "Not reported",
                    "Source URL": recall_source or "Not provided",
                    "Verification": recall_verification
                }

                st.session_state["ps_recall_records"].append(
                    recall_record
                )

                st.success(
                    "Safety alert added to the current session register."
                )

        st.markdown("#### 3. Saved Safety Alerts")

        if st.session_state["ps_recall_records"]:

            for index, record in enumerate(
                st.session_state["ps_recall_records"],
                start=1
            ):

                st.markdown(
                    f"""
                    **Alert {index}: {record["Medicine"]}**

                    - Manufacturer: {record["Manufacturer"]}
                    - Batch: {record["Batch"]}
                    - Alert type: {record["Alert Type"]}
                    - Alert date: {record["Alert Date"]}
                    - Authority: {record["Authority"]}
                    - Reason: {record["Reason"]}
                    - Recommended action: {record["Recommended Action"]}
                    - Verification: {record["Verification"]}
                    - Source: {record["Source URL"]}
                    """
                )

                st.divider()

            recall_report = (
                "PHARMASENTRY AI - DRUG RECALL REGISTER\n"
                + "=" * 55 + "\n\n"
            )

            for index, record in enumerate(
                st.session_state["ps_recall_records"],
                start=1
            ):

                recall_report += f"ALERT {index}\n"
                recall_report += "-" * 40 + "\n"

                for field, value in record.items():
                    recall_report += f"{field}: {value}\n"

                recall_report += "\n"

            st.markdown(
                """
                <style>
                .st-key-ps_download_recall_register button,
                .st-key-ps_download_recall_register button * {
                    color: #FFFFFF !important;
                    -webkit-text-fill-color: #FFFFFF !important;
                    opacity: 1 !important;
                    font-weight: 800 !important;
                }

                .st-key-ps_download_recall_register button {
                    background: linear-gradient(
                        135deg, #123B5D, #075B78
                    ) !important;
                    border: 2px solid #00D5FF !important;
                    border-radius: 10px !important;
                }
                </style>
                """,
                unsafe_allow_html=True
            )

            st.download_button(
                label="⬇️ DOWNLOAD SAFETY ALERT REGISTER",
                data=recall_report,
                file_name="PharmaSentry_Drug_Recall_Register.txt",
                mime="text/plain",
                key="ps_download_recall_register",
                use_container_width=True
            )

        else:

            st.markdown(
                """
                <div style="
                    background: linear-gradient(135deg, #123B5D, #075B78);
                    color: #FFFFFF;
                    padding: 15px;
                    border-radius: 10px;
                    border: 1px solid #00D5FF;
                    font-size: 15px;
                    font-weight: 700;
                    line-height: 1.7;
                ">
                    ℹ️ No safety alerts have been added to this session
                    register yet.
                </div>
                """,
                unsafe_allow_html=True
            )

        st.caption(
            "Storage limitation: records are held in the current Streamlit "
            "session and are not yet saved permanently to a database."
        )

    elif selected_feature == "Medication Reconciliation":

        st.markdown("### 💊 Medication Reconciliation Assistant")

        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #123B5D, #075B78);
                color: #FFFFFF;
                padding: 15px;
                border-radius: 10px;
                border: 1px solid #00D5FF;
                font-size: 15px;
                line-height: 1.7;
            ">
                <b style="color:#00E5FF;">
                    MEDICATION HISTORY COMPARISON
                </b>
                <br>
                Compare medication lists from different stages
                of patient care and identify differences.
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("#### 1. Patient Information")

        med_patient = st.text_input(
            "Patient Name / Reference ID",
            key="ps_medrec_patient"
        )

        med_date = st.date_input(
            "Reconciliation Date",
            key="ps_medrec_date"
        )

        st.markdown("#### 2. Enter Medication Lists")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("**Previous / Home Medication List**")

            previous_meds = st.text_area(
                "Enter one medicine per line",
                placeholder=(
                    "Example:\nParacetamol 500 mg\n"
                    "Metformin 500 mg\nAmlodipine 5 mg"
                ),
                height=200,
                key="ps_medrec_previous"
            )

        with col2:

            st.markdown("**Current / Hospital Medication List**")

            current_meds = st.text_area(
                "Enter one medicine per line",
                placeholder=(
                    "Example:\nParacetamol 500 mg\n"
                    "Metformin 500 mg\nAtorvastatin 10 mg"
                ),
                height=200,
                key="ps_medrec_current"
            )

        st.caption(
            "Enter each medicine on a separate line, including "
            "strength where available."
        )

        if st.button(
            "🔍 COMPARE MEDICATION LISTS",
            key="ps_medrec_compare",
            use_container_width=True
        ):

            previous_list = [
                item.strip()
                for item in previous_meds.splitlines()
                if item.strip()
            ]

            current_list = [
                item.strip()
                for item in current_meds.splitlines()
                if item.strip()
            ]

            if not previous_list or not current_list:

                st.session_state["ps_medrec_result"] = None

                st.markdown(
                    """
                    <div style="
                        background: #7A2020;
                        color: #FFFFFF;
                        padding: 14px;
                        border-radius: 10px;
                        font-weight: 700;
                    ">
                        ⚠️ Please enter medicines in both lists
                        before comparison.
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                previous_map = {
                    item.casefold(): item
                    for item in previous_list
                }

                current_map = {
                    item.casefold(): item
                    for item in current_list
                }

                common_meds = [
                    previous_map[key]
                    for key in previous_map
                    if key in current_map
                ]

                previous_only = [
                    previous_map[key]
                    for key in previous_map
                    if key not in current_map
                ]

                current_only = [
                    current_map[key]
                    for key in current_map
                    if key not in previous_map
                ]

                report = (
                    "PHARMASENTRY AI - MEDICATION RECONCILIATION\n"
                    + "=" * 55 + "\n\n"
                )

                report += f"Patient: {med_patient or 'Not provided'}\n"
                report += f"Date: {med_date}\n\n"

                report += "MEDICINES PRESENT IN BOTH LISTS:\n"
                report += "\n".join(common_meds) or "None"
                report += "\n\n"

                report += "ONLY IN PREVIOUS / HOME LIST:\n"
                report += "\n".join(previous_only) or "None"
                report += "\n\n"

                report += "ONLY IN CURRENT / HOSPITAL LIST:\n"
                report += "\n".join(current_only) or "None"
                report += "\n\n"

                report += (
                    "NOTE: This is a text-based comparison only. "
                    "Differences require verification by a qualified "
                    "healthcare professional. Similar medicines with "
                    "different names or strengths may not be matched."
                )

                st.session_state["ps_medrec_result"] = {
                    "common": common_meds,
                    "previous_only": previous_only,
                    "current_only": current_only,
                    "report": report
                }

        result = st.session_state.get("ps_medrec_result")

        if result:

            st.markdown("#### 3. Reconciliation Results")

            st.markdown("**Medicines present in both lists**")

            if result["common"]:

                for medicine in result["common"]:
                    st.write("✅", medicine)

            else:
                st.write("None")

            st.markdown("**Only in previous / home list**")

            if result["previous_only"]:

                for medicine in result["previous_only"]:
                    st.write("⚠️", medicine)

            else:
                st.write("None")

            st.markdown("**Only in current / hospital list**")

            if result["current_only"]:

                for medicine in result["current_only"]:
                    st.write("⚠️", medicine)

            else:
                st.write("None")

            st.markdown(
                """
                <div style="
                    background: linear-gradient(135deg, #123B5D, #075B78);
                    color: #FFFFFF;
                    padding: 14px;
                    border-radius: 10px;
                    border: 1px solid #00D5FF;
                    font-weight: 600;
                    line-height: 1.7;
                ">
                    IMPORTANT: Differences are not automatically
                    medication errors. Verify all medicines, doses,
                    strengths, routes and clinical instructions
                    with the responsible healthcare professional.
                </div>
                """,
                unsafe_allow_html=True
            )

            # DOWNLOAD BUTTON STYLE - MEDICATION RECONCILIATION

            st.markdown(
                """
                <style>
                .st-key-ps_download_medrec button {
                    background: linear-gradient(
                        135deg, #123B5D, #075B78
                    ) !important;
                    color: #FFFFFF !important;
                    border: 2px solid #00D5FF !important;
                    border-radius: 10px !important;
                    min-height: 48px !important;
                }

                .st-key-ps_download_medrec button,
                .st-key-ps_download_medrec button p,
                .st-key-ps_download_medrec button span,
                .st-key-ps_download_medrec button div {
                    color: #FFFFFF !important;
                    -webkit-text-fill-color: #FFFFFF !important;
                    opacity: 1 !important;
                    font-weight: 800 !important;
                }

                .st-key-ps_download_medrec button:hover {
                    background: linear-gradient(
                        135deg, #075B78, #123B5D
                    ) !important;
                    border: 2px solid #FFD166 !important;
                }
                </style>
                """,
                unsafe_allow_html=True
            )

            st.download_button(
                label="⬇️ DOWNLOAD RECONCILIATION REPORT",
                data=result["report"],
                file_name="PharmaSentry_Medication_Reconciliation.txt",
                mime="text/plain",
                key="ps_download_medrec",
                use_container_width=True
            )

        st.caption(
            "This tool performs a text-based medication-list comparison. "
            "It does not establish therapeutic equivalence or identify "
            "clinical medication errors."
        )

    elif selected_feature == "Antimicrobial Stewardship Assistant":

        st.markdown("### 🦠 Antimicrobial Stewardship Assistant")

        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #123B5D, #075B78);
                color: #FFFFFF;
                padding: 14px;
                border-radius: 10px;
                border: 1px solid #00D5FF;
                font-size: 15px;
                font-weight: 600;
                line-height: 1.6;
            ">
                Document antimicrobial use, microbiology findings,
                antibiotic review and stewardship activities.
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #123B5D, #075B78);
                color: #FFFFFF !important;
                padding: 16px;
                border-radius: 10px;
                border: 1px solid #00D5FF;
                font-size: 15px;
                font-weight: 700;
                line-height: 1.7;
            ">
                ⚠️ DOCUMENTATION SUPPORT ONLY

                Antibiotic selection, dose, duration and treatment
                changes must be decided by the responsible
                treating clinician.
            </div>
            """,
            unsafe_allow_html=True
        )

        with st.form("ps_antimicrobial_stewardship_form"):

            st.markdown("#### 1. Patient and Infection Details")

            col1, col2 = st.columns(2)

            with col1:
                patient_id = st.text_input(
                    "Patient ID / Reference",
                    key="ps_ast_patient_id"
                )

                patient_age = st.text_input(
                    "Patient Age",
                    key="ps_ast_patient_age"
                )

                ward_department = st.text_input(
                    "Ward / Department",
                    key="ps_ast_ward"
                )

            with col2:
                infection_site = st.text_input(
                    "Suspected / Confirmed Infection Site",
                    key="ps_ast_infection_site"
                )

                indication = st.text_input(
                    "Clinical Indication / Diagnosis",
                    key="ps_ast_indication"
                )

                review_date = st.date_input(
                    "Stewardship Review Date",
                    key="ps_ast_review_date"
                )

            st.markdown("#### 2. Antimicrobial Prescription Details")

            col3, col4 = st.columns(2)

            with col3:
                antimicrobial_name = st.text_input(
                    "Antimicrobial Name",
                    key="ps_ast_drug"
                )

                antimicrobial_strength = st.text_input(
                    "Strength / Dose",
                    key="ps_ast_strength"
                )

                antimicrobial_route = st.selectbox(
                    "Route",
                    [
                        "Select",
                        "Oral",
                        "Intravenous",
                        "Intramuscular",
                        "Other"
                    ],
                    key="ps_ast_route"
                )

            with col4:
                antimicrobial_frequency = st.text_input(
                    "Frequency",
                    key="ps_ast_frequency"
                )

                start_date = st.text_input(
                    "Treatment Start Date",
                    key="ps_ast_start_date"
                )

                planned_duration = st.text_input(
                    "Planned Duration",
                    key="ps_ast_duration"
                )

            st.markdown("#### 3. Microbiology and Investigation Details")

            culture_status = st.selectbox(
                "Culture / Sensitivity Status",
                [
                    "Not performed",
                    "Sample sent - results awaited",
                    "No growth reported",
                    "Organism identified",
                    "Other / Not documented"
                ],
                key="ps_ast_culture_status"
            )

            organism = st.text_input(
                "Identified Organism (if available)",
                key="ps_ast_organism"
            )

            sensitivity_result = st.text_area(
                "Culture and Sensitivity Findings",
                key="ps_ast_sensitivity"
            )

            relevant_tests = st.text_area(
                "Relevant Laboratory / Diagnostic Findings",
                key="ps_ast_tests"
            )

            st.markdown("#### 4. Antimicrobial Review")

            review_status = st.selectbox(
                "Documented Review Outcome",
                [
                    "Pending review",
                    "Continue as documented",
                    "Narrowing / de-escalation reviewed",
                    "Route change reviewed",
                    "Duration reviewed",
                    "Treatment modification documented",
                    "Other"
                ],
                key="ps_ast_review_outcome"
            )

            review_notes = st.text_area(
                "Stewardship Review Notes",
                key="ps_ast_review_notes"
            )

            modification_details = st.text_area(
                "Documented Treatment Changes (if any)",
                key="ps_ast_modifications"
            )

            reviewer = st.text_input(
                "Reviewed By / Designation",
                key="ps_ast_reviewer"
            )

            submitted = st.form_submit_button(
                "📄 GENERATE STEWARDSHIP REPORT",
                use_container_width=True
            )

        if submitted:

            if not antimicrobial_name.strip() or not indication.strip():

                st.markdown(
                    """
                    <div style="
                        background: linear-gradient(135deg, #7A2020, #A83232);
                        color: #FFFFFF;
                        padding: 14px;
                        border-radius: 10px;
                        border: 1px solid #FF7777;
                        font-weight: 700;
                    ">
                        ⚠️ Please enter the antimicrobial name
                        and clinical indication.
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                stewardship_report = f"""
PHARMASENTRY AI
ANTIMICROBIAL STEWARDSHIP REVIEW REPORT

1. PATIENT AND INFECTION DETAILS

Patient ID / Reference: {patient_id or "Not reported"}
Patient Age: {patient_age or "Not reported"}
Ward / Department: {ward_department or "Not reported"}
Infection Site: {infection_site or "Not reported"}
Clinical Indication: {indication}
Review Date: {review_date}

2. ANTIMICROBIAL PRESCRIPTION DETAILS

Antimicrobial Name: {antimicrobial_name}
Strength / Dose: {antimicrobial_strength or "Not reported"}
Route: {antimicrobial_route}
Frequency: {antimicrobial_frequency or "Not reported"}
Treatment Start Date: {start_date or "Not reported"}
Planned Duration: {planned_duration or "Not reported"}

3. MICROBIOLOGY AND INVESTIGATION DETAILS

Culture Status: {culture_status}
Identified Organism: {organism or "Not reported"}
Culture and Sensitivity Findings:
{sensitivity_result or "Not reported"}

Relevant Laboratory / Diagnostic Findings:
{relevant_tests or "Not reported"}

4. ANTIMICROBIAL REVIEW

Documented Review Outcome: {review_status}

Stewardship Review Notes:
{review_notes or "Not reported"}

Documented Treatment Changes:
{modification_details or "Not reported"}

Reviewed By: {reviewer or "Not reported"}

5. IMPORTANT NOTES

This report records information entered by the user.
It does not independently assess antibiotic appropriateness,
establish infection diagnosis, interpret susceptibility,
or recommend treatment changes.

All antimicrobial decisions must be reviewed by the
responsible treating clinician.

END OF REPORT
"""

                st.session_state["ps_ast_report"] = stewardship_report

                st.markdown(
                    """
                    <div style="
                        background: linear-gradient(135deg, #075B3E, #087F5B);
                        color: #FFFFFF;
                        padding: 14px 18px;
                        border-radius: 10px;
                        border: 1px solid #35E6A0;
                        font-size: 16px;
                        font-weight: 800;
                        line-height: 1.6;
                    ">
                        ✅ STEWARDSHIP REPORT GENERATED SUCCESSFULLY.
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        ast_report = st.session_state.get("ps_ast_report")

        if ast_report:

            st.markdown("#### Generated Stewardship Report")

            st.text_area(
                "Review the report before downloading",
                value=ast_report,
                height=420,
                key="ps_ast_report_output"
            )

            st.markdown(
                """
                <style>
                .st-key-ps_download_ast button {
                    background: linear-gradient(
                        135deg, #123B5D, #075B78
                    ) !important;
                    color: #FFFFFF !important;
                    border: 2px solid #00D5FF !important;
                    border-radius: 10px !important;
                    min-height: 48px !important;
                }

                .st-key-ps_download_ast button,
                .st-key-ps_download_ast button p,
                .st-key-ps_download_ast button span,
                .st-key-ps_download_ast button div {
                    color: #FFFFFF !important;
                    -webkit-text-fill-color: #FFFFFF !important;
                    opacity: 1 !important;
                    font-weight: 800 !important;
                }

                .st-key-ps_download_ast button:hover {
                    border: 2px solid #FFD166 !important;
                }
                </style>
                """,
                unsafe_allow_html=True
            )

            st.download_button(
                label="⬇️ DOWNLOAD STEWARDSHIP REPORT",
                data=ast_report,
                file_name="PharmaSentry_Antimicrobial_Stewardship_Report.txt",
                mime="text/plain",
                key="ps_download_ast",
                use_container_width=True
            )

            st.caption(
                "Verify all entered clinical information before using "
                "this report for documentation."
            )

    else:

        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #123B5D, #075B78);
                color: #FFFFFF;
                padding: 16px;
                border-radius: 12px;
                border: 1px solid #00D5FF;
                font-size: 15px;
                font-weight: 600;
                line-height: 1.7;
            ">
                <span style="color:#00E5FF; font-size:17px;">
                    ✓ QUICK ACCESS FEATURE SELECTED
                </span>
                <br>
                Dedicated functionality will be integrated next.
            </div>
            """,
            unsafe_allow_html=True
        )

    if st.button("✖ Close Feature", key="ps_close_floating"):
        st.session_state.ps_floating_feature = None
        st.rerun()

# ==========================================
# PHARMASENTRY AI - CONNECTED PHARMACY ASSISTANT
# Uses existing drugs DataFrame (140 records)
# ==========================================

if "ps_assistant_open" not in st.session_state:
    st.session_state.ps_assistant_open = False

if st.session_state.get("ps_floating_feature") == "AI Pharmacy Assistant":
    st.session_state.ps_assistant_open = True

st.markdown("""
<style>
/* Pharmacy Assistant text visibility */

div[data-testid="stExpander"] details summary,
div[data-testid="stExpander"] details summary p {
    color: #ffffff !important;
}

div[data-testid="stExpander"] details div[data-testid="stMarkdownContainer"],
div[data-testid="stExpander"] details div[data-testid="stMarkdownContainer"] p {
    color: #ffffff !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] div {
    color: #ffffff !important;
}

.ps-assistant-text {
    color: #ffffff !important;
    font-size: 15px !important;
}
</style>
""", unsafe_allow_html=True)

if st.session_state.ps_assistant_open:

    st.markdown("---")
    st.markdown("## 🤖 PharmaSentry AI Pharmacy Assistant")
    st.caption("Connected to the existing 140-drug database")

    question = st.text_input(
        "Ask your pharmacy question:",
        placeholder="Example: What are the ADRs of Paracetamol?",
        key="ps_assistant_question"
    )

    if st.button(
        "🔍 Search Pharmacy Database",
        key="ps_assistant_search"
    ):

        if question.strip():

            # Use the existing DataFrame
            if "drugs" in globals() and not drugs.empty:

                drug_names = (
                    drugs["Drug_Name"]
                    .fillna("")
                    .astype(str)
                    .str.strip()
                )

                search_text = question.strip().lower()

                # Identify drug names mentioned in the question
                matched_indices = [
                    index
                    for index, name in drug_names.items()
                    if name and name.lower() in search_text
                ]

                # Fallback for partial drug-name searches
                if not matched_indices:

                    search_words = [
                        word for word in search_text.split()
                        if len(word) >= 5
                    ]

                    matched_indices = [
                        index
                        for index, name in drug_names.items()
                        if name and any(
                            word in name.lower()
                            for word in search_words
                        )
                    ]
         
                if matched_indices:

                    st.markdown(
                        f"""
                        <div style="
                            background-color: #123D32;
                            color: #FFFFFF;
                            padding: 12px 16px;
                            border-radius: 10px;
                            font-size: 16px;
                            font-weight: 700;
                            margin: 10px 0;
                        ">
                            ✓ Found {len(matched_indices)} matching drug record(s).
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    for index in matched_indices:

                        drug = drugs.loc[index]

                        with st.expander(
                            "💊 " + str(drug["Drug_Name"]),
                            expanded=True
                        ):

                            st.markdown(
                                f"""
                                <h3 style="color:#00CFE8;">
                                    💊 {drug["Drug_Name"]}
                                </h3>
                                """,
                                unsafe_allow_html=True
                            )

                            st.write(
                                "**Drug ID:**",
                                drug.get("Drug_ID", "Not available")
                            )

                            st.write(
                                "**Drug Class:**",
                                drug.get("Drug_Class", "Not available")
                            )

                            st.write(
                                "**Indication:**",
                                drug.get("Indication", "Not available")
                            )

                            st.write(
                                "**Common ADRs:**",
                                drug.get("Common_ADR", "Not available")
                            )

                            st.write(
                                "**Serious ADRs:**",
                                drug.get("Serious_ADR", "Not available")
                            )

                            st.write(
                                "**Warnings:**",
                                drug.get("Warnings", "Not available")
                            )

                            st.write(
                                "**Contraindications:**",
                                drug.get("Contraindications", "Not available")
                            )

                            st.write(
                                "**Monitoring:**",
                                drug.get("Monitoring", "Not available")
                            )

                            st.write(
                                "**Verification Status:**",
                                drug.get("Verification_Status", "Not available")
                            )

                            st.write(
                                "**Source:**",
                                drug.get("Source", "Not available")
                            )

                else:

                    st.warning(
                        "No matching medicine found. "
                        "Try entering the exact drug name."
                    )

            else:

                st.error("Existing drugs database is unavailable.")

        else:

            st.warning("Please enter a drug name or pharmacy question.")

    st.markdown(
        """
        <div style="
            background-color: #163B59;
            color: #FFFFFF;
            padding: 15px 18px;
            border-left: 5px solid #00D5FF;
            border-radius: 10px;
            font-size: 14px;
            font-weight: 600;
            line-height: 1.7;
            margin-top: 15px;
        ">
            <span style="color:#00E5FF;">ℹ️ IMPORTANT INFORMATION</span>
            <br>
            Database-backed information only.
            This version does not yet generate AI clinical answers.
            Verify clinical decisions against authoritative references.
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("✖ Close Assistant", key="ps_assistant_close"):

        st.session_state.ps_assistant_open = False
        st.session_state.ps_floating_feature = None
        st.rerun()
