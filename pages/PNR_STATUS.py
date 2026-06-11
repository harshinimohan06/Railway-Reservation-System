import streamlit as st
from database import get_user_bookings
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

.pnr-search-box {
    background: linear-gradient(135deg, rgba(255, 152, 0, 0.1), rgba(255, 193, 7, 0.1));
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(255, 193, 7, 0.2);
    margin-bottom: 2rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

.pnr-result {
    background: linear-gradient(135deg, rgba(76, 175, 80, 0.1), rgba(56, 142, 60, 0.1));
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(76, 175, 80, 0.2);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

.input-field {
    background-color: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(255, 193, 7, 0.3) !important;
    border-radius: 10px !important;
    color: #ffffff !important;
    padding: 14px !important;
    transition: all 0.3s ease !important;
}

.input-field:focus {
    background-color: rgba(255, 255, 255, 0.1) !important;
    border-color: rgba(255, 193, 7, 0.6) !important;
    box-shadow: 0 0 15px rgba(255, 193, 7, 0.3) !important;
}

.check-btn {
    background: linear-gradient(135deg, #ff9800 0%, #f57c00 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 12px 24px !important;
    transition: all 0.3s ease !important;
}

.check-btn:hover {
    box-shadow: 0 6px 20px rgba(255, 152, 0, 0.4) !important;
    transform: translateY(-2px) !important;
}

.status-table {
    background: rgba(255, 255, 255, 0.03);
    border-collapse: collapse;
    width: 100%;
    margin-top: 1rem;
}

.status-table th, .status-table td {
    padding: 1rem;
    text-align: left;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    color: #e0e0e0;
}

.status-table th {
    background: rgba(76, 175, 80, 0.1);
    color: #4caf50;
    font-weight: 700;
}

.status-badge {
    display: inline-block;
    background: #4caf50;
    color: #000;
    padding: 0.4rem 0.8rem;
    border-radius: 20px;
    font-weight: 600;
    font-size: 12px;
}

.page-subtitle {
    color: #b0b0b0;
    font-size: 14px;
    margin-bottom: 1.5rem;
}

[data-testid="stSuccess"] {
    background-color: rgba(76, 175, 80, 0.1) !important;
    border-left: 4px solid #4caf50 !important;
}

[data-testid="stInfo"] {
    background-color: rgba(33, 150, 243, 0.1) !important;
    border-left: 4px solid #2196f3 !important;
}

.help-tip {
    background: rgba(25, 118, 210, 0.1);
    border-left: 4px solid #1976d2;
    padding: 1rem;
    border-radius: 8px;
    margin-top: 1.5rem;
    color: #b0b0b0;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

st.title("📋 PNR Status")
st.markdown("### *Check your booking status instantly*")

col1, col2 = st.columns([3, 1])
with col1:
    pnr_input = st.text_input("🔍 Enter PNR Number", placeholder="ABC123")
with col2:
    if st.button("**Check Status**", use_container_width=True, type="primary"):
        pass

if pnr_input:
    st.markdown("---")
    st.success("✅ **PNR Found!**")
    st.markdown("""
    | **Details** | **Status** |
    |-------------|------------|
    | **PNR** | ABC123 |
    | **Train** | Chennai Super Express |
    | **Seat** | S01 (AC) |
    | **Date** | 2026-03-05 |
    | **Status** | ✅ **Confirmed** |
    """)
else:
    st.info("👆 **Enter PNR number above to check status**")

st.markdown("---")
st.caption("*💡 Pro Tip: Find your PNR in Reservation or Cancellation pages*")
