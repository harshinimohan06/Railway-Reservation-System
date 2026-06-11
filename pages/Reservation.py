import streamlit as st
from database import get_trains, get_available_seats, book_seat, get_all_stations, search_trains, get_train_by_id
from datetime import datetime, timedelta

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

.search-form {
    background: linear-gradient(135deg, rgba(76, 175, 80, 0.1), rgba(56, 142, 60, 0.1));
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(76, 175, 80, 0.2);
    margin-bottom: 2rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

.select-input {
    background-color: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(76, 175, 80, 0.3) !important;
    border-radius: 8px !important;
    color: #ffffff !important;
    padding: 10px !important;
}

.date-input {
    background-color: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(76, 175, 80, 0.3) !important;
    border-radius: 8px !important;
    color: #ffffff !important;
}

.search-btn {
    background: linear-gradient(135deg, #4caf50 0%, #388e3c 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 12px 24px !important;
    transition: all 0.3s ease !important;
    width: 100% !important;
}

.search-btn:hover {
    box-shadow: 0 6px 20px rgba(76, 175, 80, 0.4) !important;
    transform: translateY(-2px) !important;
}

.train-card {
    background: linear-gradient(135deg, rgba(255, 193, 7, 0.1), rgba(255, 152, 0, 0.1));
    border: 1px solid rgba(255, 193, 7, 0.2);
    padding: 1.5rem;
    border-radius: 12px;
    margin-bottom: 1rem;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.train-card:hover {
    border-color: rgba(255, 193, 7, 0.4);
    transform: translateY(-5px);
    box-shadow: 0 8px 25px rgba(255, 152, 0, 0.2);
}

.train-header {
    display: grid;
    grid-template-columns: 2fr 1fr;
    gap: 1rem;
    margin-bottom: 1rem;
    padding-bottom: 1rem;
    border-bottom: 1px solid rgba(255, 193, 7, 0.2);
}

.train-name {
    font-size: 1.2rem;
    font-weight: 700;
    color: #ffffff;
}

.train-number {
    display: inline-block;
    background: linear-gradient(135deg, #ff9800, #f57c00);
    color: #000;
    padding: 0.3rem 0.8rem;
    border-radius: 20px;
    font-weight: 700;
    font-size: 12px;
    margin-bottom: 0.5rem;
}

.train-price {
    text-align: right;
    color: #ffc107;
    font-size: 1.5rem;
    font-weight: 700;
}

.train-info {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 1rem;
    margin-bottom: 1rem;
}

.info-item {
    background: rgba(255, 255, 255, 0.03);
    padding: 0.8rem;
    border-radius: 8px;
    border-left: 3px solid #ffc107;
}

.info-label {
    color: #999;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 0.3rem;
}

.info-value {
    color: #ffc107;
    font-weight: 600;
}

.availability-badge {
    display: inline-block;
    background: linear-gradient(135deg, rgba(76, 175, 80, 0.2), rgba(76, 175, 80, 0.1));
    border: 1px solid rgba(76, 175, 80, 0.3);
    color: #4caf50;
    padding: 0.5rem 1rem;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
    margin: 0.5rem 0;
}

.book-btn {
    background: linear-gradient(135deg, #4caf50 0%, #388e3c 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 10px 20px !important;
    font-weight: 700 !important;
    transition: all 0.3s ease !important;
}

.book-btn:hover {
    box-shadow: 0 4px 12px rgba(76, 175, 80, 0.3) !important;
    transform: translateY(-2px) !important;
}

.booking-form {
    background: linear-gradient(135deg, rgba(33, 150, 243, 0.1), rgba(21, 101, 192, 0.1));
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(33, 150, 243, 0.2);
    margin-top: 2rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

.form-input {
    background-color: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(33, 150, 243, 0.3) !important;
    border-radius: 8px !important;
    color: #ffffff !important;
    padding: 12px !important;
}

.confirm-btn {
    background: linear-gradient(135deg, #2196f3 0%, #1976d2 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 12px 24px !important;
    width: 100% !important;
    transition: all 0.3s ease !important;
}

.confirm-btn:hover {
    box-shadow: 0 6px 20px rgba(33, 150, 243, 0.4) !important;
    transform: translateY(-2px) !important;
}
</style>
""", unsafe_allow_html=True)

st.title("🚆 Train Reservation")
st.markdown("### *Book your journey with ease*")

# Check login
if not st.session_state.get('logged_in', False):
    st.error("🔒 Please login first!")
    st.stop()

# Search Section
st.markdown("### 🔍 Search Trains")
st.markdown('<div class="search-form">', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

stations = get_all_stations()

with col1:
    from_station = st.selectbox("From", options=stations, key="res_from")
with col2:
    to_station = st.selectbox("To", options=stations, key="res_to")
with col3:
    journey_date = st.date_input("Date", value=datetime.now() + timedelta(days=1))

search_clicked = st.button("🔍 Search Trains", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

if search_clicked:
    trains = search_trains(from_station, to_station)
    
    if trains:
        st.success(f"✅ Found {len(trains)} train(s) available")
        st.markdown("---")
        
        for train in trains:
            train_id, train_no, name, f_station, t_station, total_seats, ac_seats, price, duration, class_type = train
            available = get_available_seats(train_id, str(journey_date))
            
            st.markdown(f"""
            <div class="train-card">
                <div class="train-header">
                    <div>
                        <div class="train-number">{train_no}</div>
                        <div class="train-name">{name}</div>
                        <div style="color: #999; font-size: 13px;">{f_station} ➜ {t_station}</div>
                    </div>
                    <div class="train-price">₹{price}</div>
                </div>
                
                <div class="train-info">
                    <div class="info-item">
                        <div class="info-label">Duration</div>
                        <div class="info-value">⏱ {duration}</div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">Class</div>
                        <div class="info-value">💼 {class_type}</div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">Available Seats</div>
                        <div class="info-value">👥 {available}/{total_seats}</div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">AC Seats</div>
                        <div class="info-value">❄️ {ac_seats}</div>
                    </div>
                </div>
                
                <div style="display: flex; gap: 1rem; margin-top: 1rem;">
            """, unsafe_allow_html=True)
            
            col_view, col_book = st.columns([1, 1])
            with col_view:
                if st.button("👁️ View Details", key=f"view_{train_id}", use_container_width=True):
                    st.session_state.selected_train_id = train_id
                    st.session_state.selected_date = str(journey_date)
            
            with col_book:
                if available > 0:
                    if st.button("✅ Book Now", key=f"book_{train_id}", use_container_width=True):
                        st.session_state.booking_train_id = train_id
                        st.session_state.booking_date = str(journey_date)
                else:
                    st.button("❌ No Seats", disabled=True, use_container_width=True)
            
            st.markdown("</div></div>", unsafe_allow_html=True)
    else:
        st.warning(f"⚠️ No trains available from {from_station} to {to_station} on {journey_date}")

# Booking Form
if st.session_state.get('booking_train_id'):
    train_id = st.session_state.booking_train_id
    journey_date = st.session_state.booking_date
    
    train = get_train_by_id(train_id)
    if train:
        train_id, train_no, name, f_station, t_station, total_seats, ac_seats, price, duration, class_type = train
        
        st.markdown("---")
        st.markdown('<div class="booking-form">', unsafe_allow_html=True)
        st.markdown(f"### 🎫 Booking Details for {name} ({train_no})")
        
        with st.form("booking_form"):
            col1, col2 = st.columns(2)
            with col1:
                passenger_name = st.text_input("Passenger Name", placeholder="Full Name")
                passenger_age = st.number_input("Age", min_value=1, max_value=120, value=25)
            
            with col2:
                passenger_gender = st.selectbox("Gender", ["Male", "Female", "Other"])
                seat_number = st.text_input("Seat Number", placeholder="e.g., 12A")
            
            st.info(f"💰 Total Fare: ₹{price} | 📅 Date: {journey_date}")
            
            if st.form_submit_button("🎟️ Confirm Booking", use_container_width=True):
                if passenger_name and seat_number:
                    success, result = book_seat(
                        st.session_state.user_id,
                        train_id,
                        seat_number,
                        journey_date,
                        passenger_name,
                        passenger_age,
                        passenger_gender
                    )
                    
                    if success:
                        st.success(f"✅ Booking Confirmed! PNR: {result}")
                        st.balloons()
                        st.session_state.booking_train_id = None
                    else:
                        st.error(f"❌ {result}")
                else:
                    st.warning("⚠️ Please fill all fields")
        
        st.markdown('</div>', unsafe_allow_html=True)


def get_user_bookings(user_id):
    conn = get_connection()
    c = conn.cursor()
    
    c.execute("""
        SELECT 
            b.pnr, 
            t.name, 
            t.from_station, 
            t.to_station, 
            u.username, 
            b.booking_date,
            b.status
        FROM bookings b
        JOIN trains t ON b.train_id = t.train_id
        JOIN Users u ON b.user_id = u.user_id
        WHERE b.user_id = ?
        ORDER BY b.booking_date DESC
    """, (user_id,))
    
    data = c.fetchall()
    conn.close()  # Close the connection after fetching data
    return data   # Return the data at the very end

# --- SESSION SIMULATION ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = True
    st.session_state.username = "Harshini"
    st.session_state.user_id = 1

# --- UI ---
st.set_page_config(page_title="Reservation", layout="wide")
st.title("🚆 Train Reservation")

tabs = st.tabs(["🚂 Available Trains", "🪑 Book Ticket", "📋 My Bookings"])

# --- TAB 1: All Trains ---
with tabs[0]:
    st.subheader("Available Trains")
    trains = get_trains()
    for t in trains:
        with st.container(border=True):
            st.markdown(f"""
            **🚆 {t[1]}**  
            📍 {t[2]} ➜ {t[3]}  
            ⏱ {t[7]} | 💺 {t[4]} seats | AC: {t[5]}  
            💰 ₹{t[6]}
            """)
            if st.button("Select Train", key=f"train_{t[0]}"):
                st.session_state.selected_train = t
                st.success("Train selected!")

# --- TAB 2: Book Ticket ---
with tabs[1]:
    if "selected_train" not in st.session_state:
        st.info("Select a train first")
    else:
        t = st.session_state.selected_train
        st.success(f"🚆 {t[1]} ({t[2]} ➜ {t[3]})")
        # Seat selection
        cols = st.columns(5)
        for i in range(1, 26):
            if cols[(i-1)%5].button(f"S{i:02d}", key=f"seat_{i}"):
                st.session_state.selected_seat = f"S{i:02d}"

        if "selected_seat" in st.session_state:
            st.markdown("### 👤 Passenger Details")
            name = st.text_input("Passenger Name")
            age = st.number_input("Age", min_value=1, max_value=120)
            gender = st.selectbox("Gender", ["Male","Female","Other"])
            date = st.date_input("Journey Date", datetime.now().date())

            if st.button("💳 Confirm Booking", use_container_width=True):
                if not name:
                    st.warning("Enter passenger name")
                else:
                    success, msg = book_seat(
                        st.session_state.user_id, t[0],
                        st.session_state.selected_seat, date,
                        name, age, gender
                    )
                    if success:
                        st.success(f"🎉 Booking Confirmed | PNR: {msg}")
                        del st.session_state.selected_seat
                    else:
                        st.error(msg)

# --- TAB 3: My Bookings ---
with tabs[2]:
    st.subheader("Your Booked Tickets")
    bookings = get_user_bookings(st.session_state.user_id)
    if not bookings:
        st.info("No bookings yet")
    else:
        for b in bookings:
            st.markdown(f"""
            **PNR:** `{b[0]}` | **Train:** {b[1]} ({b[2]} ➜ {b[3]})  
            💺 Seat: {b[4]} | 📅 Date: {b[5]}  
            👤 Seat {b[2]} | Date {b[3]}

            📌 Status: {b[6]}
            """)
            st.divider()