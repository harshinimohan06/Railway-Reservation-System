import streamlit as st
from database import search_trains, get_all_stations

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

.smartroutes-header {
    background: linear-gradient(135deg, rgba(156, 39, 176, 0.1), rgba(103, 58, 183, 0.1));
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(156, 39, 176, 0.2);
    margin-bottom: 2rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

.route-selector {
    background: linear-gradient(135deg, rgba(33, 150, 243, 0.1), rgba(21, 101, 192, 0.1));
    padding: 1.5rem;
    border-radius: 12px;
    border: 1px solid rgba(33, 150, 243, 0.2);
    margin-bottom: 2rem;
}

.select-input {
    background-color: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(33, 150, 243, 0.3) !important;
    border-radius: 8px !important;
    color: #ffffff !important;
    padding: 10px !important;
    margin-bottom: 1rem !important;
}

.find-btn {
    background: linear-gradient(135deg, #9c27b0 0%, #673ab7 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 12px 30px !important;
    transition: all 0.3s ease !important;
    width: 100% !important;
}

.find-btn:hover {
    box-shadow: 0 6px 20px rgba(156, 39, 176, 0.4) !important;
    transform: translateY(-2px) !important;
}

.result-container {
    background: rgba(255, 255, 255, 0.03);
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    margin-top: 2rem;
}

.recommended-route {
    background: linear-gradient(135deg, rgba(255, 193, 7, 0.15), rgba(255, 152, 0, 0.1));
    border: 2px solid rgba(255, 193, 7, 0.3);
    padding: 1.5rem;
    border-radius: 12px;
    margin-bottom: 1.5rem;
    box-shadow: 0 4px 15px rgba(255, 193, 7, 0.2);
}

.route-badge {
    display: inline-block;
    background: linear-gradient(135deg, #ffc107, #ff9800);
    color: #000;
    padding: 0.5rem 1rem;
    border-radius: 20px;
    font-weight: 700;
    font-size: 12px;
    margin-bottom: 1rem;
}

.option-card {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    padding: 1.2rem;
    border-radius: 10px;
    margin-bottom: 1rem;
    transition: all 0.3s ease;
}

.option-card:hover {
    background: rgba(255, 255, 255, 0.08);
    border-color: rgba(255, 255, 255, 0.2);
}

.route-info {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1rem;
    margin-top: 1rem;
}

.info-box {
    background: rgba(255, 255, 255, 0.05);
    padding: 1rem;
    border-radius: 8px;
    text-align: center;
    border-left: 3px solid #ffc107;
}

.info-label {
    color: #999;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 0.5rem;
}

.info-value {
    color: #ffc107;
    font-size: 18px;
    font-weight: 700;
}

[data-testid="stSuccess"] {
    background-color: rgba(76, 175, 80, 0.1) !important;
    border-left: 4px solid #4caf50 !important;
}

[data-testid="stWarning"] {
    background-color: rgba(255, 152, 0, 0.1) !important;
    border-left: 4px solid #ff9800 !important;
}

[data-testid="stInfo"] {
    background-color: rgba(33, 150, 243, 0.1) !important;
    border-left: 4px solid #2196f3 !important;
}
</style>
""", unsafe_allow_html=True)

st.header("🧠 Smart Route Finder")
st.markdown("*AI-powered route optimization for the best travel experience*")

stations = get_all_stations()

st.markdown('<div class="route-selector">', unsafe_allow_html=True)

col1, col2, col3 = st.columns([2, 2, 1])

with col1:
    from_city = st.selectbox("From", options=stations)
with col2:
    to_city = st.selectbox("To", options=stations)
with col3:
    st.write("")
    find_clicked = st.button("🧠 Find Smart Routes", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

if find_clicked:
    if from_city == to_city:
        st.warning("⚠️ Please select different stations")
    else:
        trains = search_trains(from_city, to_city)
        
        if trains:
            st.success(f"✅ Found {len(trains)} route(s) available")
            st.markdown("---")
            
            # Sort by different criteria
            sorted_by_price = sorted(trains, key=lambda x: x[7])
            sorted_by_duration = sorted(trains, key=lambda x: x[8])
            
            st.markdown('<div class="result-container">', unsafe_allow_html=True)
            
            # Recommended Route (best value)
            if sorted_by_price:
                recommended = sorted_by_price[0]
                train_id, train_no, name, f_station, t_station, total_seats, ac_seats, price, duration, class_type = recommended
                
                st.markdown(f"""
                <div class="recommended-route">
                    <div class="route-badge">⭐ RECOMMENDED</div>
                    <div style="font-size: 1.2rem; font-weight: 700; color: #ffffff; margin-bottom: 0.5rem;">
                        {name} ({train_no})
                    </div>
                    <div style="color: #999; font-size: 14px; margin-bottom: 1rem;">
                        Best value option - Good price with acceptable journey time
                    </div>
                    <div class="route-info">
                        <div class="info-box">
                            <div class="info-label">💰 Price</div>
                            <div class="info-value">₹{price}</div>
                        </div>
                        <div class="info-box">
                            <div class="info-label">⏱ Duration</div>
                            <div class="info-value">{duration}</div>
                        </div>
                        <div class="info-box">
                            <div class="info-label">💼 Class</div>
                            <div class="info-value">{class_type}</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("#### 📊 All Available Routes", unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("<div style='background: rgba(76, 175, 80, 0.1); padding: 1rem; border-radius: 10px; border-left: 4px solid #4caf50;'><strong>⚡ Fastest Routes</strong></div>", unsafe_allow_html=True)
                for train in sorted_by_duration[:3]:
                    train_id, train_no, name, f_station, t_station, total_seats, ac_seats, price, duration, class_type = train
                    st.markdown(f"""
                    <div class="option-card">
                        <div style="color: #ffc107; font-weight: 700; margin-bottom: 0.5rem;">{name} ({train_no})</div>
                        <div style="color: #999; font-size: 13px;">⏱ {duration} | ₹{price}</div>
                    </div>
                    """, unsafe_allow_html=True)
            
            with col2:
                st.markdown("<div style='background: rgba(33, 150, 243, 0.1); padding: 1rem; border-radius: 10px; border-left: 4px solid #2196f3;'><strong>💰 Cheapest Routes</strong></div>", unsafe_allow_html=True)
                for train in sorted_by_price[:3]:
                    train_id, train_no, name, f_station, t_station, total_seats, ac_seats, price, duration, class_type = train
                    st.markdown(f"""
                    <div class="option-card">
                        <div style="color: #ffc107; font-weight: 700; margin-bottom: 0.5rem;">{name} ({train_no})</div>
                        <div style="color: #999; font-size: 13px;">⏱ {duration} | ₹{price}</div>
                    </div>
                    """, unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.warning(f"⚠️ No direct routes found from {from_city} to {to_city}")
            st.info("💡 Try different station combinations")
