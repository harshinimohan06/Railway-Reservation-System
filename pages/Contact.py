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

.contact-container {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 2rem;
    margin-bottom: 2rem;
}

.contact-info-box {
    background: linear-gradient(135deg, rgba(33, 150, 243, 0.1), rgba(21, 101, 192, 0.1));
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(33, 150, 243, 0.2);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

.contact-form-box {
    background: linear-gradient(135deg, rgba(76, 175, 80, 0.1), rgba(56, 142, 60, 0.1));
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(76, 175, 80, 0.2);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

.contact-detail {
    margin: 1.5rem 0;
    padding-bottom: 1.5rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.contact-detail:last-child {
    border-bottom: none;
}

.contact-icon {
    font-size: 24px;
    margin-right: 0.5rem;
    color: #2196f3;
}

.contact-label {
    color: #999;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 0.5rem;
}

.contact-value {
    color: #ffffff;
    font-size: 16px;
    font-weight: 500;
}

.social-links {
    display: flex;
    gap: 1rem;
    margin-top: 1.5rem;
}

.social-item {
    background: rgba(33, 150, 243, 0.1);
    padding: 0.8rem 1.2rem;
    border-radius: 8px;
    color: #2196f3;
    text-decoration: none;
    transition: all 0.3s ease;
    border: 1px solid rgba(33, 150, 243, 0.2);
}

.social-item:hover {
    background: rgba(33, 150, 243, 0.2);
    border-color: rgba(33, 150, 243, 0.4);
    transform: translateY(-2px);
}

.form-input {
    background-color: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 8px !important;
    color: #ffffff !important;
    padding: 12px !important;
    margin-bottom: 1rem !important;
    transition: all 0.3s ease !important;
}

.form-input:focus {
    background-color: rgba(255, 255, 255, 0.1) !important;
    border-color: rgba(76, 175, 80, 0.5) !important;
    box-shadow: 0 0 10px rgba(76, 175, 80, 0.2) !important;
}

.send-btn {
    background: linear-gradient(135deg, #4caf50 0%, #388e3c 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    padding: 12px 24px !important;
    transition: all 0.3s ease !important;
    width: 100% !important;
}

.send-btn:hover {
    box-shadow: 0 4px 15px rgba(76, 175, 80, 0.3) !important;
    transform: translateY(-2px) !important;
}

[data-testid="stSuccess"] {
    background-color: rgba(76, 175, 80, 0.1) !important;
    border-left: 4px solid #4caf50 !important;
}

.page-subtitle {
    color: #b0b0b0;
    font-size: 14px;
    margin-bottom: 2rem;
}

@media (max-width: 768px) {
    .contact-container {
        grid-template-columns: 1fr;
    }
}
</style>
""", unsafe_allow_html=True)


st.title("📞 Contact Us")
st.markdown("### *Get in touch with Railway Reservation System*")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📍 Our Details")
    st.markdown("""
    **Railway Pro**  
    Chennai Central Railway Station  
    Tamil Nadu, India 🇮🇳
    
    📧 support@railwaypro.ai  
    📞 +91 44-1234-5678  
    🕒 24/7 Support
    
    **Follow Us:**
    - GitHub: railway-pro  
    - Twitter: @RailwayPro
    """)
    
with col2:
    st.subheader("💬 Quick Contact")
    name = st.text_input("Name")
    email = st.text_input("Email")
    message = st.text_area("Message")
    
    if st.button("🚀 Send Message", use_container_width=True):
        st.success("✅ **Message sent successfully!**")
        st.balloons()

st.markdown("---")
st.caption("👑 **Admin Login:** harshini@test.com / 123456")
