%%writefile app.py
import streamlit as st
import pandas as pd
import plotly.express as px
import os

# --- 1. Page Config ---
st.set_page_config(page_title="AI CLV Predictor Pro", layout="wide")

# --- 2. Permanent Storage (Data Save karne ke liye) ---
DB_FILE = "client_database.csv"

def load_records():
    if os.path.exists(DB_FILE):
        return pd.read_csv(DB_FILE)
    return pd.DataFrame(columns=["Name", "Email", "Country", "Contact", "Items", "CLV", "Salary"])

def save_to_db(record):
    df = load_records()
    new_df = pd.DataFrame([record])
    df = pd.concat([df, new_df], ignore_index=True)
    df.to_csv(DB_FILE, index=False)

# --- 3. Dynamic Background Images Styling ---
def set_bg(image_url):
    st.markdown(f"""
    <style>
    .stApp {{
        background: linear-gradient(rgba(0,0,0,0.5), rgba(0,0,0,0.5)), url("{image_url}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    .main-title {{ 
        font-size: 50px; color: white; text-align: center; font-weight: bold; 
        text-shadow: 2px 2px 5px black; margin-bottom: 20px;
    }}
    label, p, h3, .stSubheader {{ color: white !important; font-weight: bold !important; }}
    .stTabs [data-baseweb="tab"] {{ 
        color: white !important; background: rgba(0,0,0,0.3); 
        border-radius: 5px; margin: 2px; padding: 10px;
    }}
    .stDataFrame {{ background-color: white; border-radius: 10px; }}
    </style>
    """, unsafe_allow_html=True)

# --- 4. Session States ---
if 'page' not in st.session_state: st.session_state.page = 'landing'
if 'reg_step' not in st.session_state: st.session_state.reg_step = 1

# --- 5. LANDING PAGE ---
if st.session_state.page == 'landing':
    # Professional Business Analytics Image
    set_bg("https://unsplash.com")
    st.markdown("<h1 class='main-title'>💎 Customer Lifetime Value AI</h1>", unsafe_allow_html=True)
    st.write("---")
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.markdown("<h3 style='text-align: center;'>Smart Analytics & Salary Prediction System</h3>", unsafe_allow_html=True)
        if st.button("🚀 Launch System / Login", use_container_width=True):
            st.session_state.page = 'login'
            st.rerun()

# --- 6. LOGIN PAGE ---
elif st.session_state.page == 'login':
    # Cyber Security / Login Image
    set_bg("https://unsplash.com")
    st.markdown("<h1 class='main-title'>🔐 Authorized Access Only</h1>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1,1,1])
    with col2:
        u = st.text_input("Admin ID")
        p = st.text_input("Secret Password", type="password")
        if st.button("Login", use_container_width=True):
            if u == "admin" and p == "123":
                st.session_state.page = 'dashboard'
                st.rerun()
            else: st.error("Access Denied! Use admin / 123")

# --- 7. DASHBOARD ---
elif st.session_state.page == 'dashboard':
    # Financial/Business Dashboard Image
    set_bg("https://unsplash.com")
    st.markdown("<h1 class='main-title'>🚀 Business Control Center</h1>", unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["➕ Registration & Predict", "📊 Market Analytics", "📑 Database Records"])

    with tab1:
        if st.session_state.reg_step == 1:
            st.subheader("Step 1: Client Profile")
            with st.form("reg"):
                name = st.text_input("Full Name")
                email = st.text_input("Business Email")
                country = st.selectbox("Market Region", ["Pakistan", "USA", "UK", "UAE", "Canada", "Germany"])
                contact = st.text_input("Phone Number")
                if st.form_submit_button("Next Step: Prediction ➡️"):
                    st.session_state.temp = {"Name": name, "Email": email, "Country": country, "Contact": contact}
                    st.session_state.reg_step = 2
                    st.rerun()
        else:
            st.subheader(f"Step 2: Value Intelligence for {st.session_state.temp['Name']}")
            with st.form("pred"):
                income = st.number_input("Monthly Contribution ($)", min_value=1, value=100)
                items = st.number_input("Total Products Sold", min_value=1, value=1)
                if st.form_submit_button("Finalize & Save Data ✅"):
                    clv = (income * items) / 3.5
                    salary = income * 12.2
                    st.session_state.temp.update({
                        "Items": items, 
                        "CLV": round(clv, 2), 
                        "Salary": round(salary, 2)
                    })
                    save_to_db(st.session_state.temp)
                    st.session_state.reg_step = 1
                    st.balloons()
                    st.success("Record Permanently Synchronized!")

    with tab2:
        df = load_records()
        if not df.empty:
            st.subheader("Visual Market Insights")
            fig = px.bar(df, x="Name", y="CLV", color="Country", title="Customer Value Comparison")
            st.plotly_chart(fig, use_container_width=True)
        else: st.info("Database is empty. Add customers to see analytics.")

    with tab3:
        df = load_records()
        if not df.empty:
            st.subheader("Final Business Ledger")
            st.dataframe(df, use_container_width=True)
            st.metric("Total Global Sales Units", f"{int(df['Items'].sum())} Units")
            st.download_button("📥 Export Database (CSV)", df.to_csv(index=False), "business_records.csv")
        else: st.info("No records found in the database.")

    if st.sidebar.button("Logout"):
        st.session_state.page = 'landing'
        st.rerun()
