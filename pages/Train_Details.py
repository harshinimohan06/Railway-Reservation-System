import streamlit as st
from database import (
    get_trains, get_train_by_id, search_trains, get_available_seats,
    get_all_stations, get_train_reviews, add_train_review, get_train_stats
)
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

.search-container {
    background: linear-gradient(135deg, rgba(33, 150, 243, 0.1), rgba(21, 101, 192, 0.1));
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(33, 150, 243, 0.2);
    margin-bottom: 2rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

.select-input {
    background-color: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(33, 150, 243, 0.3) !important;
    border-radius: 8px !important;
    color: #ffffff !important;
    padding: 10px !important;
    margin-bottom: 1rem !important;
}

.search-btn {
    background: linear-gradient(135deg, #2196f3 0%, #1976d2 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 12px 24px !important;
    transition: all 0.3s ease !important;
    width: 100% !important;
}

.search-btn:hover {
    box-shadow: 0 6px 20px rgba(33, 150, 243, 0.4) !important;
    transform: translateY(-2px) !important;
}

.train-detail-container {
    background: linear-gradient(135deg, rgba(255, 193, 7, 0.1), rgba(255, 152, 0, 0.1));
    border: 1px solid rgba(255, 193, 7, 0.2);
    padding: 2rem;
    border-radius: 15px;
    margin-bottom: 2rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

.train-header {
    display: grid;
    grid-template-columns: 1fr auto;
    align-items: start;
    margin-bottom: 2rem;
    padding-bottom: 1.5rem;
    border-bottom: 2px solid rgba(255, 193, 7, 0.2);
}

.train-title-section h2 {
    margin-bottom: 0.5rem;
}

.train-number-badge {
    display: inline-block;
    background: linear-gradient(135deg, #ffc107, #ff9800);
    color: #000;
    padding: 0.5rem 1.2rem;
    border-radius: 20px;
    font-weight: 700;
    font-size: 14px;
    margin-bottom: 1rem;
}

.train-route-info {
    color: #999;
    font-size: 14px;
    margin-bottom: 0.5rem;
}

.rating-display {
    display: flex;
    align-items: center;
    gap: 1rem;
}

.stars {
    color: #ffc107;
    font-size: 20px;
}

.rating-text {
    color: #b0b0b0;
    font-size: 14px;
}

.details-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1.5rem;
    margin: 1.5rem 0;
}

.detail-box {
    background: rgba(255, 255, 255, 0.05);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #ffc107;
}

.detail-label {
    color: #999;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 0.5rem;
}

.detail-value {
    color: #ffc107;
    font-size: 24px;
    font-weight: 700;
}

.availability-box {
    background: linear-gradient(135deg, rgba(76, 175, 80, 0.1), rgba(56, 142, 60, 0.1));
    border: 1px solid rgba(76, 175, 80, 0.2);
    padding: 1.5rem;
    border-radius: 12px;
    margin-top: 1.5rem;
}

.availability-header {
    color: #4caf50;
    font-weight: 700;
    margin-bottom: 1rem;
}

.seats-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 1rem;
}

.seat-info {
    background: rgba(255, 255, 255, 0.03);
    padding: 1rem;
    border-radius: 8px;
    border-left: 3px solid #4caf50;
    text-align: center;
}

.seat-number {
    color: #4caf50;
    font-size: 28px;
    font-weight: 700;
}

.seat-label {
    color: #999;
    font-size: 12px;
}

.reviews-section {
    background: rgba(255, 255, 255, 0.02);
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    margin-top: 2rem;
}

.review-form {
    background: linear-gradient(135deg, rgba(156, 39, 176, 0.1), rgba(103, 58, 183, 0.1));
    padding: 1.5rem;
    border-radius: 12px;
    border: 1px solid rgba(156, 39, 176, 0.2);
    margin-bottom: 2rem;
}

.review-card {
    background: rgba(255, 255, 255, 0.03);
    padding: 1.5rem;
    border-radius: 10px;
    border-left: 4px solid #2196f3;
    margin-bottom: 1rem;
}

.review-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1rem;
}

.review-rating {
    background: rgba(255, 193, 7, 0.2);
    padding: 0.3rem 0.8rem;
    border-radius: 20px;
    color: #ffc107;
    font-weight: 700;
    font-size: 12px;
}

.review-text {
    color: #b0b0b0;
    font-style: italic;
    line-height: 1.6;
}

.review-date {
    color: #666;
    font-size: 12px;
    margin-top: 0.5rem;
}

.textarea-input {
    background-color: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(156, 39, 176, 0.3) !important;
    border-radius: 10px !important;
    color: #ffffff !important;
    padding: 12px !important;
    transition: all 0.3s ease !important;
}

.textarea-input:focus {
    background-color: rgba(255, 255, 255, 0.1) !important;
    border-color: rgba(156, 39, 176, 0.6) !important;
    box-shadow: 0 0 15px rgba(156, 39, 176, 0.3) !important;
}

.submit-btn {
    background: linear-gradient(135deg, #9c27b0 0%, #673ab7 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 12px 30px !important;
    transition: all 0.3s ease !important;
    width: 100% !important;
}

.submit-btn:hover {
    box-shadow: 0 6px 20px rgba(156, 39, 176, 0.4) !important;
    transform: translateY(-2px) !important;
}

.book-btn {
    background: linear-gradient(135deg, #4caf50 0%, #388e3c 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 12px 24px !important;
    transition: all 0.3s ease !important;
    width: 100% !important;
}

.book-btn:hover {
    box-shadow: 0 6px 20px rgba(76, 175, 80, 0.4) !important;
    transform: translateY(-2px) !important;
}
</style>
""", unsafe_allow_html=True)

st.title("🚆 Train Details & Information")
st.markdown("*Search, explore, and book trains with detailed information*")

# Search Section
st.markdown('<div class="search-container">', unsafe_allow_html=True)
st.markdown("### 🔍 Search Trains")

col1, col2, col3 = st.columns([2, 2, 1])

stations = get_all_stations()
with col1:
    from_station = st.selectbox("From Station", options=stations, key="from_search")
with col2:
    to_station = st.selectbox("To Station", options=stations, key="to_search")
with col3:
    st.write("")
    search_clicked = st.button("Search Trains", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# Search Results
if search_clicked or st.session_state.get('show_search_results'):
    st.session_state.show_search_results = True
    
    search_results = search_trains(from_station, to_station)
    
    if search_results:
        st.success(f"✅ Found {len(search_results)} train(s) from {from_station} to {to_station}")
        
        # Display search results
        for train in search_results:
            train_id, train_no, name, f_station, t_station, total_seats, ac_seats, price, duration, class_type = train
            
            st.markdown(f"""
            <div class="train-detail-container">
                <div class="train-header">
                    <div>
                        <div class="train-number-badge">{train_no}</div>
                        <h3>{name}</h3>
                        <div class="train-route-info">{f_station} ➜ {t_station}</div>
                    </div>
                    <div style="text-align: right;">
                        <div style="font-size: 2rem; font-weight: 700; color: #ffc107;">₹{price}</div>
                        <div style="color: #999; font-size: 12px;">Per Passenger</div>
                    </div>
                </div>
                
                <div class="details-grid">
                    <div class="detail-box">
                        <div class="detail-label">⏱ Duration</div>
                        <div class="detail-value">{duration}</div>
                    </div>
                    <div class="detail-box">
                        <div class="detail-label">💼 Class Type</div>
                        <div class="detail-value">{class_type}</div>
                    </div>
                    <div class="detail-box">
                        <div class="detail-label">👥 Total Seats</div>
                        <div class="detail-value">{total_seats}</div>
                    </div>
                    <div class="detail-box">
                        <div class="detail-label">❄️ AC Seats</div>
                        <div class="detail-value">{ac_seats}</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"View Full Details & Reviews - {train_no}", key=f"view_{train_id}"):
                st.session_state.selected_train_id = train_id
    else:
        st.warning(f"⚠️ No trains found from {from_station} to {to_station}")

# Detailed View of Selected Train
if st.session_state.get('selected_train_id'):
    train_id = st.session_state.selected_train_id
    train = get_train_by_id(train_id)
    
    if train:
        train_id, train_no, name, f_station, t_station, total_seats, ac_seats, price, duration, class_type = train
        
        st.markdown("---")
        st.markdown('<div class="train-detail-container">', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="train-header">
            <div class="train-title-section">
                <div class="train-number-badge">{train_no}</div>
                <h2>{name}</h2>
                <div class="train-route-info">{f_station} ➜ {t_station}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Train Statistics
        stats = get_train_stats(train_id)
        st.markdown(f"""
        <div class="details-grid">
            <div class="detail-box">
                <div class="detail-label">💰 Fare</div>
                <div class="detail-value">₹{price}</div>
            </div>
            <div class="detail-box">
                <div class="detail-label">⏱ Journey Duration</div>
                <div class="detail-value">{duration}</div>
            </div>
            <div class="detail-box">
                <div class="detail-label">💼 Class</div>
                <div class="detail-value">{class_type}</div>
            </div>
            <div class="detail-box">
                <div class="detail-label">👥 Capacity</div>
                <div class="detail-value">{total_seats}</div>
            </div>
            <div class="detail-box">
                <div class="detail-label">❄️ AC Seats</div>
                <div class="detail-value">{ac_seats}</div>
            </div>
            <div class="detail-box">
                <div class="detail-label">⭐ Reviews</div>
                <div class="detail-value">{stats['total_reviews']}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Availability Section
        st.markdown("### 📅 Check Availability")
        col_date, col_check = st.columns([3, 1])
        with col_date:
            selected_date = st.date_input("Select Journey Date", value=datetime.now() + timedelta(days=1))
        with col_check:
            st.write("")
            check_clicked = st.button("Check Seats", use_container_width=True)
        
        if check_clicked:
            available_seats = get_available_seats(train_id, str(selected_date))
            st.markdown(f"""
            <div class="availability-box">
                <div class="availability-header">✅ Seats Available: {available_seats}/{total_seats}</div>
                <div class="seats-grid">
                    <div class="seat-info">
                        <div class="seat-number">{available_seats}</div>
                        <div class="seat-label">Available</div>
                    </div>
                    <div class="seat-info">
                        <div class="seat-number">{total_seats - available_seats}</div>
                        <div class="seat-label">Booked</div>
                    </div>
                    <div class="seat-info">
                        <div class="seat-number">{int((available_seats/total_seats)*100)}%</div>
                        <div class="seat-label">Occupancy</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if available_seats > 0:
                if st.button(f"🚀 Book This Train", use_container_width=True):
                    st.info("👉 Please go to the Reservation page to complete your booking!")
            else:
                st.warning("❌ No seats available for this date. Try another date!")
        
        # Reviews Section
        st.markdown("---")
        st.markdown("### ⭐ Passenger Reviews & Ratings")
        
        reviews = get_train_reviews(train_id)
        
        # Add Review Form
        st.markdown('<div class="review-form">', unsafe_allow_html=True)
        st.markdown("#### 💬 Share Your Experience")
        
        if st.session_state.get('logged_in'):
            col_rating, col_submit = st.columns([3, 1])
            with col_rating:
                user_rating = st.slider("Your Rating", 1, 5, 4, key=f"rating_{train_id}")
            
            review_text = st.text_area("Your Review", placeholder="Share your experience with this train...", height=100, key=f"review_{train_id}")
            
            with col_submit:
                st.write("")
                if st.button("Submit Review", use_container_width=True):
                    if review_text:
                        if add_train_review(st.session_state.user_id, train_id, user_rating, review_text):
                            st.success("✅ Review submitted successfully!")
                            st.rerun()
                        else:
                            st.error("❌ Failed to submit review")
                    else:
                        st.warning("⚠️ Please write a review")
        else:
            st.info("👉 Login to submit a review!")
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Display Reviews
        if reviews:
            st.markdown(f"#### 📋 {len(reviews)} Review(s)")
            for review in reviews:
                rating, review_txt, username, review_date = review
                stars = "⭐" * rating
                st.markdown(f"""
                <div class="review-card">
                    <div class="review-header">
                        <div><strong>{username}</strong></div>
                        <div class="review-rating">{stars}</div>
                    </div>
                    <div class="review-text">{review_txt}</div>
                    <div class="review-date">{review_date}</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("📝 No reviews yet. Be the first to review this train!")
