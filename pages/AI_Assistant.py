import streamlit as st
import google.generativeai as genai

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

.ai-container {
    max-width: 1000px;
    margin: 0 auto;
}

.input-section {
    background: linear-gradient(135deg, rgba(156, 39, 176, 0.1), rgba(103, 58, 183, 0.1));
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(156, 39, 176, 0.2);
    margin-bottom: 2rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

.response-section {
    background: linear-gradient(135deg, rgba(33, 150, 243, 0.1), rgba(21, 101, 192, 0.1));
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(33, 150, 243, 0.2);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
    margin-top: 1.5rem;
}

.input-field {
    background-color: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(156, 39, 176, 0.3) !important;
    border-radius: 10px !important;
    color: #ffffff !important;
    padding: 14px !important;
    transition: all 0.3s ease !important;
}

.input-field:focus {
    background-color: rgba(255, 255, 255, 0.1) !important;
    border-color: rgba(156, 39, 176, 0.6) !important;
    box-shadow: 0 0 15px rgba(156, 39, 176, 0.3) !important;
}

.ask-btn {
    background: linear-gradient(135deg, #9c27b0 0%, #673ab7 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 12px 30px !important;
    transition: all 0.3s ease !important;
    width: 100% !important;
    margin-top: 1rem !important;
}

.ask-btn:hover {
    box-shadow: 0 6px 20px rgba(156, 39, 176, 0.4) !important;
    transform: translateY(-2px) !important;
}

.response-text {
    color: #ffffff;
    background: rgba(255, 255, 255, 0.03);
    padding: 1.5rem;
    border-radius: 10px;
    border-left: 4px solid #2196f3;
    font-size: 15px;
    line-height: 1.8;
}

.ai-placeholder {
    text-align: center;
    padding: 3rem;
    color: #999;
}

.help-text {
    color: #999;
    font-size: 13px;
    margin-top: 0.5rem;
}
</style>
""", unsafe_allow_html=True)

genai.configure(api_key="AIzaSyCkALAmom6scuNUVZ03n1z1LVPRLWhrjsw")

model = genai.GenerativeModel("gemini-2.5-flash")

st.title("🤖 AI Railway Assistant")

st.markdown("""<div class="input-section">""", unsafe_allow_html=True)
question = st.text_input("Ask anything about trains, booking, routes, delays", key="ai_query", placeholder="e.g., What trains go from Chennai to Bangalore?")
st.markdown("""</div>""", unsafe_allow_html=True)

if st.button("Ask AI", use_container_width=True) and question:
    st.markdown("""<div class="response-section">""", unsafe_allow_html=True)
    response = model.generate_content(question)
    st.markdown(f"""<div class="response-text">{response.text}</div>""", unsafe_allow_html=True)
    st.markdown("""</div>""", unsafe_allow_html=True)
else:
    st.markdown("""<div class="ai-placeholder">💬 Ask me anything about trains and bookings!</div>""", unsafe_allow_html=True)
