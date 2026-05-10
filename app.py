import streamlit as st
import pandas as pd
import plotly.express as px

# --- Page Config ---
st.set_page_config(page_title="CLV Pro Predictor", layout="wide", initial_sidebar_state="collapsed")

# --- Session States ---
if 'page' not in st.session_state: st.session_state.page = 'landing'
if 'reg_step' not in st.session_state: st.session_state.reg_step = 1
if 'records' not in st.session_state: st.session_state.records = []

# --- Function to Set Dynamic Styles ---
def set_style(bg_css, btn_color, btn_text):
    st.markdown(f"""
        <style>
        .stApp {{ {bg_css} }}
        .stButton>button {{
            background-color: {btn_color} !important;
            color: {btn_text} !important;
            border-radius: 20px;
            font-weight: bold;
            width: 100%;
        }}
        .main-title {{ font-size: 50px; color: white; text-align: center; font-weight: bold; text-shadow: 2px 2px 4px #000000; }}
        </style>
        """, unsafe_allow_html=True)

# --- 1. LANDING PAGE (Navy Blue & Yellow Buttons) ---
if st.session_state.page == 'landing':
    set_style("background-color: #001f3f;", "#FFDC00", "black")
    st.markdown("<h1 class='main-title'>💎 Customer Value & Salary AI</h1>", unsafe_allow_html=True)
    st.write("---")
    col1, col2, col3 = st.columns([1,1,1])
    with col2:
        if st.button("🚀 Access System / Login"):
            st.session_state.page = 'login'
            st.rerun()

# --- 2. LOGIN FORM (Purple Background & Gray Buttons) ---
elif st.session_state.page == 'login':
    set_style("background-color: #61309b;", "#A9A9A9", "white")
    st.markdown("<h2 class='main-title'>🔐 Authorized Login</h2>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1,1,1])
    with col2:
        u = st.text_input("Admin Username")
        p = st.text_input("Admin Password", type="password")
        if st.button("Login"):
            if u == "admin" and p == "123":
                st.session_state.page = 'dashboard'
                st.rerun()
            else: st.error("Access Denied!")

# --- 3. DASHBOARD (Background Image) ---
elif st.session_state.page == 'dashboard':
    # Professional Business Image Background
    bg_img = 'background: linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.6)), url("https://unsplash.com"); background-size: cover;'
    set_style(bg_img, "#1E3A8A", "white")

    st.markdown("<h1 class='main-title'>🚀 Global Dashboard</h1>", unsafe_allow_html=True)
    tab1, tab2, tab3 = st.tabs(["➕ Registration", "📊 Analytics", "📑 Records"])

    with tab1:
        if st.session_state.reg_step == 1:
            st.subheader("Step 1: Registration Profile")
            with st.form("reg"):
                name = st.text_input("Full Name")
                country = st.selectbox("Region", ["Pakistan", "India", "USA", "UK", "UAE"])
                contact = st.text_input("Contact")
                if st.form_submit_button("Next Step ➡️"):
                    st.session_state.temp = {"Name": name, "Country": country, "Contact": contact}
                    st.session_state.reg_step = 2
                    st.rerun()
        else:
            st.subheader("Step 2: Prediction")
            with st.form("pred"):
                income = st.number_input("Revenue ($)", min_value=1)
                if st.form_submit_button("Generate Prediction ✅"):
                    clv = income * 2.5
                    salary = income * 11.5
                    st.session_state.temp.update({"CLV": clv, "Salary": salary})
                    st.session_state.records.append(st.session_state.temp)
                    st.session_state.reg_step = 1
                    st.balloons()
                    st.rerun()

    with tab2:
        if st.session_state.records:
            df = pd.DataFrame(st.session_state.records)
            st.plotly_chart(px.bar(df, x="Name", y="CLV", color="Country", title="Customer Value Analysis"))
        else: st.info("No data.")

    if st.sidebar.button("Logout"):
        st.session_state.page = 'landing'
        st.rerun()
