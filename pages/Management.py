import streamlit as st
from database import get_trains, get_user_bookings, login, signup
import sqlite3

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
}

p, span, label {
    color: #e0e0e0;
    font-size: 16px;
    line-height: 1.6;
}

.admin-panel {
    background: linear-gradient(135deg, rgba(244, 67, 54, 0.1), rgba(211, 47, 47, 0.1));
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(244, 67, 54, 0.2);
    margin-bottom: 2rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

.stats-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1rem;
    margin-bottom: 2rem;
}

.stat-card {
    background: linear-gradient(135deg, rgba(33, 150, 243, 0.1), rgba(21, 101, 192, 0.1));
    border: 1px solid rgba(33, 150, 243, 0.2);
    padding: 1.5rem;
    border-radius: 12px;
    text-align: center;
}

.stat-value {
    font-size: 2rem;
    font-weight: 800;
    color: #2196f3;
    margin-bottom: 0.5rem;
}

.stat-label {
    color: #999;
    font-size: 12px;
    text-transform: uppercase;
}

.data-table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 1rem;
}

.data-table th {
    background: linear-gradient(135deg, rgba(76, 175, 80, 0.2), rgba(76, 175, 80, 0.1));
    color: #4caf50;
    padding: 1rem;
    text-align: left;
    font-weight: 700;
    border-bottom: 2px solid rgba(76, 175, 80, 0.2);
}

.data-table td {
    padding: 1rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    color: #e0e0e0;
}

.data-table tr:hover {
    background: rgba(255, 255, 255, 0.03);
}

.action-btn {
    background: linear-gradient(135deg, #ff9800 0%, #f57c00 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 6px !important;
    padding: 8px 16px !important;
    font-weight: 700 !important;
    font-size: 12px !important;
    transition: all 0.3s ease !important;
}

.action-btn:hover {
    box-shadow: 0 2px 8px rgba(255, 152, 0, 0.3) !important;
}

.section-container {
    background: rgba(255, 255, 255, 0.02);
    padding: 2rem;
    border-radius: 12px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    margin-bottom: 2rem;
}

.section-title {
    color: #ffc107;
    font-size: 1.3rem;
    font-weight: 700;
    margin-bottom: 1.5rem;
    border-bottom: 2px solid rgba(255, 193, 7, 0.2);
    padding-bottom: 1rem;
}

.form-section {
    background: linear-gradient(135deg, rgba(76, 175, 80, 0.1), rgba(56, 142, 60, 0.1));
    padding: 1.5rem;
    border-radius: 10px;
    border: 1px solid rgba(76, 175, 80, 0.2);
}

.form-input {
    background-color: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(76, 175, 80, 0.3) !important;
    border-radius: 8px !important;
    color: #ffffff !important;
    padding: 10px !important;
    margin-bottom: 1rem !important;
}

.submit-btn {
    background: linear-gradient(135deg, #4caf50 0%, #388e3c 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    padding: 12px 24px !important;
    width: 100% !important;
    transition: all 0.3s ease !important;
}

.submit-btn:hover {
    box-shadow: 0 4px 12px rgba(76, 175, 80, 0.3) !important;
}
</style>
""", unsafe_allow_html=True)

st.title("👑 Admin Management Panel")
st.markdown("### *Railway System Administration*")

# Admin Authentication
if not st.session_state.get('logged_in', False):
    st.error("🔒 Admin access required!")
    st.stop()

if not (st.session_state.get('username', '').lower() == 'harshini'):
    st.error("⛔ You don't have admin privileges!")
    st.stop()

st.success("✅ Admin Panel Loaded")

# Dashboard Stats
st.markdown("### 📊 System Dashboard")

conn = sqlite3.connect('railway.db')
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM Trains")
total_trains = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM Users")
total_users = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM Bookings WHERE status='confirmed'")
total_bookings = cursor.fetchone()[0]

cursor.execute("SELECT SUM(price * (SELECT COUNT(*) FROM Bookings b WHERE b.train_id = Trains.rowid)) FROM Trains")
total_revenue = cursor.fetchone()[0] or 0

conn.close()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-value">🚆 {total_trains}</div>
        <div class="stat-label">Active Trains</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-value">👥 {total_users}</div>
        <div class="stat-label">Registered Users</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-value">🎫 {total_bookings}</div>
        <div class="stat-label">Total Bookings</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-value">₹ {int(total_revenue)}</div>
        <div class="stat-label">Revenue</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Tabs for Admin Functions
tab1, tab2, tab3 = st.tabs(["🚆 Trains", "👥 Users", "🎫 Bookings"])

# Trains Management
with tab1:
    st.markdown('<div class="section-container">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">🚆 Train Management</div>', unsafe_allow_html=True)
    
    trains = get_trains()
    
    if trains:
        st.markdown("#### Available Trains")
        
        col_headers = st.columns([1, 2, 2, 2, 1, 1, 1])
        with col_headers[0]:
            st.markdown("**No.**")
        with col_headers[1]:
            st.markdown("**Train**")
        with col_headers[2]:
            st.markdown("**Route**")
        with col_headers[3]:
            st.markdown("**Price**")
        with col_headers[4]:
            st.markdown("**Seats**")
        with col_headers[5]:
            st.markdown("**Duration**")
        with col_headers[6]:
            st.markdown("**Actions**")
        
        st.divider()
        
        for idx, train in enumerate(trains, 1):
            train_id, train_no, name, f_station, t_station, total_seats, ac_seats, price, duration, class_type = train
            
            col1, col2, col3, col4, col5, col6, col7 = st.columns([1, 2, 2, 1, 1, 1, 1])
            
            with col1:
                st.write(str(idx))
            with col2:
                st.write(f"{name} ({train_no})")
            with col3:
                st.write(f"{f_station} → {t_station}")
            with col4:
                st.write(f"₹{price}")
            with col5:
                st.write(f"{total_seats}")
            with col6:
                st.write(duration)
            with col7:
                if st.button("✏️", key=f"edit_{train_id}"):
                    st.info(f"Edit functionality for {name} coming soon!")
    
    st.markdown('</div>', unsafe_allow_html=True)

# Users Management
with tab2:
    st.markdown('<div class="section-container">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">👥 User Management</div>', unsafe_allow_html=True)
    
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()
    
    cursor.execute("SELECT user_id, username, email, phone FROM Users")
    users = cursor.fetchall()
    conn.close()
    
    if users:
        st.markdown("#### Registered Users")
        
        col_headers = st.columns([1, 2, 3, 2, 1])
        with col_headers[0]:
            st.markdown("**ID**")
        with col_headers[1]:
            st.markdown("**Username**")
        with col_headers[2]:
            st.markdown("**Email**")
        with col_headers[3]:
            st.markdown("**Phone**")
        with col_headers[4]:
            st.markdown("**Actions**")
        
        st.divider()
        
        for user_id, username, email, phone in users:
            col1, col2, col3, col4, col5 = st.columns([1, 2, 3, 2, 1])
            
            with col1:
                st.write(str(user_id))
            with col2:
                st.write(username)
            with col3:
                st.write(email)
            with col4:
                st.write(phone or "N/A")
            with col5:
                if st.button("👁️", key=f"view_user_{user_id}"):
                    st.info(f"User {username} details")
    
    st.markdown('</div>', unsafe_allow_html=True)

# Bookings Management
with tab3:
    st.markdown('<div class="section-container">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">🎫 Booking Management</div>', unsafe_allow_html=True)
    
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT b.booking_id, b.pnr, b.seat_number, b.journey_date, b.status, u.username, t.name
        FROM Bookings b
        JOIN Users u ON b.user_id = u.user_id
        JOIN Trains t ON b.train_id = t.rowid
        ORDER BY b.booking_date DESC
        LIMIT 20
    """)
    
    bookings = cursor.fetchall()
    conn.close()
    
    if bookings:
        st.markdown("#### Recent Bookings")
        
        col_headers = st.columns([1, 2, 2, 2, 1, 2, 1])
        with col_headers[0]:
            st.markdown("**PNR**")
        with col_headers[1]:
            st.markdown("**User**")
        with col_headers[2]:
            st.markdown("**Train**")
        with col_headers[3]:
            st.markdown("**Date**")
        with col_headers[4]:
            st.markdown("**Seat**")
        with col_headers[5]:
            st.markdown("**Status**")
        with col_headers[6]:
            st.markdown("**Actions**")
        
        st.divider()
        
        for booking_id, pnr, seat, date, status, username, train_name in bookings:
            col1, col2, col3, col4, col5, col6, col7 = st.columns([1, 2, 2, 2, 1, 2, 1])
            
            with col1:
                st.write(pnr)
            with col2:
                st.write(username)
            with col3:
                st.write(train_name[:20])
            with col4:
                st.write(date)
            with col5:
                st.write(seat)
            with col6:
                status_color = "✅" if status == "confirmed" else "❌"
                st.write(f"{status_color} {status}")
            with col7:
                if st.button("📋", key=f"booking_{booking_id}"):
                    st.info(f"Booking {pnr} details")
    
    st.markdown('</div>', unsafe_allow_html=True)

# System Settings
st.markdown("---")
st.markdown("### ⚙️ System Settings")

settings_col1, settings_col2 = st.columns(2)

with settings_col1:
    st.markdown("#### Database")
    if st.button("🔄 Refresh Database"):
        st.success("Database refreshed!")

with settings_col2:
    st.markdown("#### System")
    if st.button("📊 Generate Report"):
        st.info("Report generation coming soon!")
