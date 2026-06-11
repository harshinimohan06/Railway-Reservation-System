import streamlit as st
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
    text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
    margin-bottom: 1rem;
}

p, span, label {
    color: #e0e0e0;
    font-size: 16px;
    line-height: 1.8;
}

.about-header {
    background: linear-gradient(135deg, rgba(255, 152, 0, 0.1), rgba(255, 193, 7, 0.1));
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(255, 193, 7, 0.2);
    margin-bottom: 2rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}

.feature-list {
    list-style: none;
    padding: 0;
}

.feature-list li {
    padding: 0.8rem;
    margin: 0.5rem 0;
    background: rgba(76, 175, 80, 0.1);
    border-left: 4px solid #4caf50;
    border-radius: 4px;
    color: #e0e0e0;
}

.tech-stack {
    background: rgba(33, 150, 243, 0.1);
    border: 1px solid rgba(33, 150, 243, 0.2);
    padding: 1.5rem;
    border-radius: 12px;
    margin: 1.5rem 0;
}

.demo-info {
    background: rgba(156, 39, 176, 0.1);
    border: 1px solid rgba(156, 39, 176, 0.2);
    padding: 1.5rem;
    border-radius: 12px;
    margin-top: 2rem;
}

.highlight {
    background: linear-gradient(120deg, rgba(255, 193, 7, 0.3), transparent);
    padding: 0 0.5rem;
    border-radius: 4px;
    color: #ffc107;
    font-weight: 600;
}

hr {
    border: none;
    height: 2px;
    background: linear-gradient(90deg, transparent, rgba(255, 193, 7, 0.3), transparent);
    margin: 2rem 0;
}
</style>
""", unsafe_allow_html=True)



st.title("ℹ️ About Railway Reservation System")
st.markdown("""
# 🚂 **Railway Reservation System** 🇮🇳

## ✨ **Built by Harshini Mohan & Harini R**

**A complete AI-powered train booking platform with:**
- ✅ Real-time train search & booking
- ✅ PNR status tracking  
- ✅ Instant cancellations
- ✅ Smart AI assistant
- ✅ Harshini Super Admin panel

**Tech Stack:**
Streamlit - SQLite3 - Python

Session Management - Live Metrics

Responsive Design - AI Chatbot

            
**Live Demo Features:**
- Instant PNR generation
- Seat selection & booking
- Admin train management
- Multi-page navigation
- Mobile responsive

**👑 Admin Login:** `harshini@test.com` / `123456`
""")

st.markdown("---")
st.subheader("🎯 Key Features")
col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    - **🚂 Train Search** - Smart filtering
    - **💳 Instant Booking** - PNR generated
    - **📱 Mobile Friendly** - Perfect UX
    - **🤖 AI Assistant** - Natural queries
    """)
with col2:
    st.markdown("""
    - **👑 Admin Panel** - Train CRUD
    - **🗑️ Easy Cancel** - One-click
    - **📊 Live Metrics** - Real-time stats
    - **🔒 Secure Login** - Session mgmt
    """)

st.markdown("---")
st.caption("✨ **Production Ready • Conference Demo • 100% Functional**")
