import streamlit as st
from database import init_db, login, signup
st.markdown("""
<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 100%);
    min-height: 100vh;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    padding-left: 2rem;
    padding-right: 2rem;
    background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 100%);
}

h1, h2, h3, h4, h5, h6 {
    color: #ffffff;
    font-weight: 700;
    letter-spacing: 0.5px;
}

p, span, label {
    color: #e0e0e0;
    font-size: 16px;
    line-height: 1.6;
}

.login-container {
    background-color: rgba(30, 30, 46, 0.9);
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    backdrop-filter: blur(10px);
}

.input-field {
    background-color: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 8px !important;
    color: #ffffff !important;
    padding: 12px !important;
    transition: all 0.3s ease;
}

.input-field:focus {
    background-color: rgba(255, 255, 255, 0.1) !important;
    border-color: rgba(255, 200, 0, 0.5) !important;
    box-shadow: 0 0 10px rgba(255, 200, 0, 0.2) !important;
}

.btn-primary {
    background: linear-gradient(135deg, #ffc800 0%, #ff8c00 100%) !important;
    color: #000 !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    padding: 12px 24px !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 15px rgba(255, 200, 0, 0.3) !important;
}

.btn-primary:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(255, 200, 0, 0.4) !important;
}

.auth-card {
    background: rgba(25, 118, 210, 0.1);
    border: 1px solid rgba(25, 118, 210, 0.2);
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1rem;
}

.divider-text {
    text-align: center;
    color: #999;
    margin: 2rem 0;
    font-size: 14px;
}

[data-testid="stSuccess"] {
    background-color: rgba(76, 175, 80, 0.1) !important;
    border-left: 4px solid #4caf50 !important;
    border-radius: 8px !important;
}

[data-testid="stError"] {
    background-color: rgba(244, 67, 54, 0.1) !important;
    border-left: 4px solid #f44336 !important;
    border-radius: 8px !important;
}

.success-message {
    background: linear-gradient(135deg, rgba(76, 175, 80, 0.2), rgba(76, 175, 80, 0.1));
    border-left: 4px solid #4caf50;
    color: #4caf50;
    padding: 1rem;
    border-radius: 8px;
    margin: 1rem 0;
}
</style>
""", unsafe_allow_html=True)



init_db()
st.title("🔐 Login & Signup")
st.markdown("*Access your Railway Reservation account*")

# CHECK IF ALREADY LOGGED IN
if st.session_state.get('logged_in', False):
    st.success(f"✅ Logged in as **{st.session_state.username}**")
    st.balloons()
    st.markdown("---")
    st.markdown("""
    ## 🎉 **SUCCESS!** 
    **Your dashboard loads automatically in the sidebar** 👈
    
    **OR use Navbar:** Home → Reservation
    """)
    st.stop()

# LOGIN FORM
col1, col2 = st.columns(2)

with col1:
    st.subheader("👤 Quick Login")
    login_email = st.text_input("Email", placeholder="harshini@test.com")
    login_password = st.text_input("Password", type="password", placeholder="123456")
    
    if st.button("🚀 **Login**", type="primary", use_container_width=True):
        if user := login(login_email, login_password):
            st.session_state.update({
                'logged_in': True, 
                'username': user[1], 
                'user_id': user[0], 
                'is_admin': user[1].lower().strip() == "harshini"
            })
            st.success(f"✅ **Welcome {user[1]}!** 🎉")
            st.balloons()
            st.rerun()
        else:
            st.error("❌ Invalid credentials!")

with col2:
    st.subheader("➕ New Account")
    username = st.text_input("Username")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    
    if st.button("✨ **Sign Up**", use_container_width=True):
        if signup(username, email, password):
            st.success("✅ Account created!")
        else:
            st.error("❌ Email already exists!")

st.markdown("---")
st.caption("👑 **Demo:** `harshini@test.com` / `123456`")
