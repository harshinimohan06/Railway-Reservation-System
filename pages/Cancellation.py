import streamlit as st
from database import get_user_bookings, delete_booking

# ------------------ Styling ------------------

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
    padding: 2rem;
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

.page-subtitle {
    color: #b0b0b0;
    font-size: 14px;
    margin-bottom: 1.5rem;
}

.booking-card {
    background: linear-gradient(135deg, rgba(244, 67, 54, 0.1), rgba(233, 30, 99, 0.1));
    border: 1px solid rgba(244, 67, 54, 0.2);
    padding: 1.5rem;
    border-radius: 12px;
    margin-bottom: 1rem;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    transition: all 0.3s ease;
}

.booking-card:hover {
    border-color: rgba(244, 67, 54, 0.4);
    box-shadow: 0 6px 20px rgba(244, 67, 54, 0.2);
}

.booking-info {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1rem;
}

.info-item {
    background: rgba(255, 255, 255, 0.05);
    padding: 1rem;
    border-radius: 8px;
    border-left: 3px solid #e91e63;
}

.info-label {
    color: #999;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 0.5rem;
}

.info-value {
    color: #ffffff;
    font-size: 18px;
    font-weight: 600;
}

.cancel-btn {
    background: linear-gradient(135deg, #f44336, #e53935) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    padding: 10px 20px !important;
    transition: all 0.3s ease !important;
}

.cancel-btn:hover {
    box-shadow: 0 4px 12px rgba(244, 67, 54, 0.4) !important;
    transform: translateY(-2px) !important;
}

[data-testid="stSuccess"] {
    background-color: rgba(76, 175, 80, 0.1) !important;
    border-left: 4px solid #4caf50 !important;
}

[data-testid="stError"] {
    background-color: rgba(244, 67, 54, 0.1) !important;
    border-left: 4px solid #f44336 !important;
}

[data-testid="stInfo"] {
    background-color: rgba(33, 150, 243, 0.1) !important;
    border-left: 4px solid #2196f3 !important;
}

.empty-state {
    text-align: center;
    padding: 3rem;
    background: rgba(255, 255, 255, 0.02);
    border-radius: 12px;
    border: 2px dashed rgba(255, 255, 255, 0.1);
}

.empty-state-icon {
    font-size: 3rem;
    margin-bottom: 1rem;
}
</style>
""", unsafe_allow_html=True)

# ------------------ Page ------------------

st.title("🗑️ Ticket Cancellation")
st.markdown("### *Manage and cancel your active bookings*")

if not st.session_state.get("logged_in", False):
    st.error("🔒 Login required!")
    st.stop()

st.markdown("---")

bookings = get_user_bookings(st.session_state.user_id)

if bookings:
    st.success(f"📋 {len(bookings)} Active Booking(s)")

    for booking in bookings:
        with st.container(border=True):
            col1, col2, col3, col4 = st.columns([3, 2, 2, 1])

            with col1:
                st.markdown("**🚂 Seat Information**")
                st.caption(f"💺 Seat: {booking[2]}")

            with col2:
                st.metric("PNR", booking[1])

            with col3:
                st.caption(f"📅 {booking[3]} | 📌 {booking[4]}")

            with col4:
                if st.button(
                    "🗑️ Cancel",
                    key=f"cancel_{booking[0]}",
                    use_container_width=True
                ):
                    if delete_booking(booking[0], st.session_state.user_id):
                        st.success("✅ Booking cancelled successfully!")
                        st.rerun()
                    else:
                        st.error("❌ Unable to cancel booking")

else:
    st.info("📭 No active bookings found.")
    st.markdown("👆 Book your first ticket from the Reservation page")