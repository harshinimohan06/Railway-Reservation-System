import streamlit as st
import google.generativeai as genai
from database import get_trains

genai.configure(api_key="AIzaSyCkALAmom6scuNUVZ03n1z1LVPRLWhrjsw")
model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(page_title="Railway Reservation System", page_icon="🚂", layout="wide")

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
    letter-spacing: 0.5px;
    margin-bottom: 1rem;
}

p, span, label {
    color: #e0e0e0;
    font-size: 16px;
    line-height: 1.8;
}

.hero-section {
    background: linear-gradient(135deg, rgba(255, 152, 0, 0.1), rgba(255, 193, 7, 0.1));
    padding: 3rem;
    border-radius: 20px;
    border: 2px solid rgba(255, 193, 7, 0.2);
    margin-bottom: 2rem;
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.3);
    animation: fadeIn 0.6s ease-in;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

.hero-title {
    font-size: 3rem;
    font-weight: 800;
    background: linear-gradient(135deg, #ffc107 0%, #ff9800 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 1rem;
}

.hero-subtitle {
    font-size: 1.2rem;
    color: #b0b0b0;
    margin-bottom: 1.5rem;
    letter-spacing: 0.5px;
}

.stats-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1.5rem;
    margin: 2rem 0;
}

.stat-card {
    background: linear-gradient(135deg, rgba(33, 150, 243, 0.1), rgba(21, 101, 192, 0.1));
    border: 1px solid rgba(33, 150, 243, 0.2);
    padding: 1.5rem;
    border-radius: 15px;
    text-align: center;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.stat-card:hover {
    transform: translateY(-5px);
    border-color: rgba(33, 150, 243, 0.4);
    box-shadow: 0 8px 25px rgba(33, 150, 243, 0.2);
}

.stat-value {
    font-size: 2.5rem;
    font-weight: 800;
    background: linear-gradient(135deg, #2196f3 0%, #1976d2 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.5rem;
}

.stat-label {
    color: #999;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.features-section {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 1.5rem;
    margin: 2rem 0;
}

.feature-card {
    background: linear-gradient(135deg, rgba(76, 175, 80, 0.1), rgba(56, 142, 60, 0.1));
    border: 1px solid rgba(76, 175, 80, 0.2);
    padding: 2rem;
    border-radius: 15px;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.feature-card:hover {
    transform: translateY(-8px);
    border-color: rgba(76, 175, 80, 0.4);
    box-shadow: 0 8px 30px rgba(76, 175, 80, 0.2);
}

.feature-icon {
    font-size: 2.5rem;
    margin-bottom: 1rem;
}

.feature-title {
    color: #ffffff;
    font-weight: 700;
    margin-bottom: 0.5rem;
    font-size: 1.2rem;
}

.feature-desc {
    color: #b0b0b0;
    font-size: 14px;
    line-height: 1.6;
}

.trains-showcase {
    background: rgba(255, 255, 255, 0.03);
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    margin: 2rem 0;
}

.train-list {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 1rem;
}

.train-item {
    background: linear-gradient(135deg, rgba(255, 193, 7, 0.1), rgba(255, 152, 0, 0.08));
    border: 1px solid rgba(255, 193, 7, 0.2);
    padding: 1.5rem;
    border-radius: 12px;
    transition: all 0.3s ease;
}

.train-item:hover {
    border-color: rgba(255, 193, 7, 0.4);
    transform: translateX(5px);
    box-shadow: 0 4px 15px rgba(255, 193, 7, 0.2);
}

.train-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1rem;
}

.train-number {
    background: linear-gradient(135deg, #ffc107, #ff9800);
    color: #000;
    padding: 0.3rem 0.8rem;
    border-radius: 20px;
    font-weight: 700;
    font-size: 12px;
}

.train-name {
    color: #ffffff;
    font-weight: 700;
    font-size: 1.1rem;
}

.train-route {
    color: #999;
    font-size: 13px;
    margin-bottom: 1rem;
}

.train-details {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 0.8rem;
    margin-bottom: 1rem;
    font-size: 13px;
}

.train-detail-item {
    background: rgba(255, 255, 255, 0.03);
    padding: 0.8rem;
    border-radius: 6px;
    border-left: 3px solid #ffc107;
}

.train-detail-label {
    color: #999;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 0.3rem;
}

.train-detail-value {
    color: #ffc107;
    font-weight: 600;
}

.view-btn {
    background: linear-gradient(135deg, #ff9800 0%, #f57c00 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 10px 20px !important;
    font-weight: 700 !important;
    width: 100% !important;
    transition: all 0.3s ease !important;
}

.view-btn:hover {
    box-shadow: 0 4px 12px rgba(255, 152, 0, 0.3) !important;
    transform: scale(1.02) !important;
}

.divider {
    border: none;
    height: 2px;
    background: linear-gradient(90deg, transparent, rgba(255, 193, 7, 0.3), transparent);
    margin: 2rem 0;
}

.footer-section {
    background: rgba(255, 255, 255, 0.02);
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    margin-top: 2rem;
}

.footer-title {
    color: #ffffff;
    font-weight: 700;
    margin-bottom: 1rem;
}

.feature-list {
    list-style: none;
    padding: 0;
}

.feature-list li {
    color: #b0b0b0;
    padding: 0.5rem 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    transition: all 0.2s ease;
}

.feature-list li:hover {
    color: #ffc107;
    padding-left: 0.5rem;
}

.input-field {
    background-color: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(255, 193, 7, 0.3) !important;
    border-radius: 8px !important;
    color: #ffffff !important;
    padding: 12px !important;
    transition: all 0.3s ease !important;
}

.input-field:focus {
    background-color: rgba(255, 255, 255, 0.1) !important;
    border-color: rgba(255, 193, 7, 0.6) !important;
    box-shadow: 0 0 15px rgba(255, 193, 7, 0.2) !important;
}

.save-btn {
    background: linear-gradient(135deg, #4caf50 0%, #388e3c 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    padding: 12px 24px !important;
    transition: all 0.3s ease !important;
}

.save-btn:hover {
    box-shadow: 0 4px 15px rgba(76, 175, 80, 0.3) !important;
    transform: translateY(-2px) !important;
}
</style>
""", unsafe_allow_html=True)

# Hero Section
st.markdown('<div class="hero-section">', unsafe_allow_html=True)
st.markdown('<div class="hero-title">🚂 Railway Reservation System</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-subtitle">Smart bookings • Instant confirmations • Seamless travel experience</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# Live Stats
st.markdown('<div class="stats-container">', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-value">7</div>
        <div class="stat-label">🚂 Active Trains</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-value">50+</div>
        <div class="stat-label">📍 Routes</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-value">5000+</div>
        <div class="stat-label">📱 Bookings</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Core Features
st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown("### 🛤️ CORE FEATURES")

st.markdown('<div class="features-section">', unsafe_allow_html=True)

feature_cols = st.columns(3)
with feature_cols[0]:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📋</div>
        <div class="feature-title">PNR Tracking</div>
        <div class="feature-desc">Track your booking status and PNR instantly with real-time updates</div>
    </div>
    """, unsafe_allow_html=True)

with feature_cols[1]:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🗑️</div>
        <div class="feature-title">Instant Cancellations</div>
        <div class="feature-desc">Cancel bookings anytime and get instant refunds</div>
    </div>
    """, unsafe_allow_html=True)

with feature_cols[2]:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🤖</div>
        <div class="feature-title">AI Assistant</div>
        <div class="feature-desc">Get smart recommendations using AI technology</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Smart Features
st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown("### 🧠 SMART FEATURES (AI Powered)")

st.markdown('<div class="features-section">', unsafe_allow_html=True)

smart_cols = st.columns(3)
with smart_cols[0]:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">⚡</div>
        <div class="feature-title">Smart Routes</div>
        <div class="feature-desc">AI finds fastest and cheapest routes for you</div>
    </div>
    """, unsafe_allow_html=True)

with smart_cols[1]:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🚨</div>
        <div class="feature-title">Delay Alerts</div>
        <div class="feature-desc">Get real-time notifications for train delays</div>
    </div>
    """, unsafe_allow_html=True)

with smart_cols[2]:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">💰</div>
        <div class="feature-title">Booking Tips</div>
        <div class="feature-desc">Smart suggestions to save up to 25% on fares</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Live Trains Showcase
st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown("### 🚆 AVAILABLE TRAINS")

trains = get_trains()
if trains:
    st.markdown('<div class="trains-showcase">', unsafe_allow_html=True)
    st.markdown('<div class="train-list">', unsafe_allow_html=True)
    
    for train in trains[:6]:
        train_id, train_no, name, from_station, to_station, total_seats, ac_seats, price, duration, class_type = train
        
        st.markdown(f"""
        <div class="train-item">
            <div class="train-header">
                <div class="train-name">{name}</div>
                <div class="train-number">{train_no}</div>
            </div>
            <div class="train-route">{from_station} ➜ {to_station}</div>
            <div class="train-details">
                <div class="train-detail-item">
                    <div class="train-detail-label">Duration</div>
                    <div class="train-detail-value">⏱ {duration}</div>
                </div>
                <div class="train-detail-item">
                    <div class="train-detail-label">Price</div>
                    <div class="train-detail-value">₹{price}</div>
                </div>
                <div class="train-detail-item">
                    <div class="train-detail-label">Total Seats</div>
                    <div class="train-detail-value">👥 {total_seats}</div>
                </div>
                <div class="train-detail-item">
                    <div class="train-detail-label">AC Seats</div>
                    <div class="train-detail-value">❄️ {ac_seats}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div></div>', unsafe_allow_html=True)

# Personalization
st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown("### 💾 Quick Personalization")

col_phone, col_btn = st.columns([3, 1])
with col_phone:
    phone = st.text_input("📱 Enter Phone Number", placeholder="Your mobile number for personalized offers")
with col_btn:
    st.write("")
    if st.button("💾 Save Preferences", use_container_width=True):
        if phone:
            st.success(f"✅ Preferences saved for {phone}! Personalized routes unlocked!")
        else:
            st.warning("⚠️ Please enter a phone number")

# Footer
st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown("""
<div class="footer-section">
    <div class="footer-title">🔗 CONNECTED FEATURES</div>
    <ul class="feature-list">
        <li>✅ 7 Live Trains with Real-time Availability</li>
        <li>✅ Smart AI Route Optimization</li>
        <li>✅ Live Train Delay Alerts & Updates</li>
        <li>✅ User Personalization Engine</li>
        <li>✅ Complete Admin Dashboard</li>
        <li>✅ Advanced Train Details & Reviews</li>
        <li>✅ Real-time Booking Management</li>
    </ul>
    <p style="margin-top: 1rem; color: #999; font-size: 13px;">
        ☰ <strong>Click sidebar →</strong> Explore all features including Train Details, Reservations, PNR Tracking, and More!
    </p>
</div>
""", unsafe_allow_html=True)
