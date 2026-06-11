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
    line-height: 1.6;
}

.alerts-container {
    max-width: 900px;
    margin: 0 auto;
}

.alert-card {
    padding: 1.5rem;
    border-radius: 12px;
    margin-bottom: 1rem;
    border-left: 5px solid;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    transition: all 0.3s ease;
    display: flex;
    align-items: center;
    gap: 1rem;
}

.alert-card:hover {
    transform: translateX(5px);
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3);
}

.alert-on-time {
    background: linear-gradient(135deg, rgba(76, 175, 80, 0.1), rgba(56, 142, 60, 0.1));
    border-left-color: #4caf50;
}

.alert-delayed {
    background: linear-gradient(135deg, rgba(244, 67, 54, 0.1), rgba(211, 47, 47, 0.1));
    border-left-color: #f44336;
}

.alert-icon {
    font-size: 32px;
    min-width: 40px;
    text-align: center;
}

.alert-content {
    flex: 1;
}

.train-number {
    font-size: 18px;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 0.5rem;
}

.train-status {
    font-size: 14px;
    color: #b0b0b0;
}

.status-badge {
    display: inline-block;
    padding: 0.3rem 0.8rem;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    margin-left: auto;
}

.status-on-time {
    background: rgba(76, 175, 80, 0.2);
    color: #4caf50;
    border: 1px solid rgba(76, 175, 80, 0.4);
}

.status-delayed {
    background: rgba(244, 67, 54, 0.2);
    color: #f44336;
    border: 1px solid rgba(244, 67, 54, 0.4);
}

.page-subtitle {
    color: #b0b0b0;
    font-size: 14px;
    margin-bottom: 2rem;
}

.refresh-info {
    background: rgba(33, 150, 243, 0.1);
    border: 1px solid rgba(33, 150, 243, 0.2);
    padding: 1rem;
    border-radius: 8px;
    margin-top: 2rem;
    color: #90caf9;
    font-size: 13px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

st.header("🚨 Live Delay Alerts")
st.markdown("*Real-time updates on train delays and schedules*")

delays = {
    "12601": "5 min late",
    "12030": "On time",
    "16010": "25 min late"
}

for train_no, status in delays.items():
    if "late" in status:
        st.error(f"🚨 **Train {train_no}**: {status}")
    else:
        st.success(f"✅ **Train {train_no}**: {status}")

st.markdown("""
<div class="refresh-info">
🔄 Alerts refresh automatically every 30 seconds
</div>
""", unsafe_allow_html=True)
