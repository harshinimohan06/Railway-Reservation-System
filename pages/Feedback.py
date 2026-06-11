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

.page-subtitle {
    color: #b0b0b0;
    font-size: 14px;
    margin-bottom: 2rem;
}

.feedback-form-container {
    background: linear-gradient(135deg, rgba(76, 175, 80, 0.1), rgba(56, 142, 60, 0.1));
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(76, 175, 80, 0.2);
    margin-bottom: 2rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

.textarea-input {
    background-color: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(76, 175, 80, 0.3) !important;
    border-radius: 10px !important;
    color: #ffffff !important;
    padding: 12px !important;
    transition: all 0.3s ease !important;
    font-family: monospace !important;
}

.textarea-input:focus {
    background-color: rgba(255, 255, 255, 0.1) !important;
    border-color: rgba(76, 175, 80, 0.6) !important;
    box-shadow: 0 0 15px rgba(76, 175, 80, 0.3) !important;
}

.form-label {
    color: #ffffff;
    font-weight: 600;
    margin-bottom: 0.5rem;
    font-size: 14px;
}

.submit-btn {
    background: linear-gradient(135deg, #4caf50 0%, #388e3c 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 12px 30px !important;
    transition: all 0.3s ease !important;
    width: 100% !important;
}

.submit-btn:hover {
    box-shadow: 0 6px 20px rgba(76, 175, 80, 0.4) !important;
    transform: translateY(-2px) !important;
}

.quick-feedback-section {
    margin-top: 2rem;
}

.quick-btn {
    border-radius: 8px !important;
    font-weight: 600 !important;
    padding: 10px 20px !important;
    transition: all 0.3s ease !important;
}

.rating-section {
    background: rgba(255, 255, 255, 0.03);
    padding: 1.5rem;
    border-radius: 10px;
    border-left: 4px solid #ffc107;
    margin: 1rem 0;
}

.testimonials-section {
    background: linear-gradient(135deg, rgba(33, 150, 243, 0.1), rgba(21, 101, 192, 0.1));
    padding: 2rem;
    border-radius: 15px;
    border: 1px solid rgba(33, 150, 243, 0.2);
    margin-top: 2rem;
}

.testimonial {
    background: rgba(255, 255, 255, 0.03);
    padding: 1.5rem;
    border-radius: 10px;
    border-left: 4px solid #2196f3;
    margin-bottom: 1rem;
    font-style: italic;
}

.testimonial-author {
    color: #ffc107;
    font-weight: 600;
    margin-top: 0.5rem;
    text-align: right;
}

[data-testid="stSuccess"] {
    background-color: rgba(76, 175, 80, 0.1) !important;
    border-left: 4px solid #4caf50 !important;
}
</style>
""", unsafe_allow_html=True)

st.title("📝 Feedback & Suggestions")
st.markdown("### *Help us improve your experience!*")

# MAIN FEEDBACK FORM
with st.form("feedback_form"):
    feedback_text = st.text_area("💭 Your Feedback", placeholder="What do you love? What can we improve?", height=150)
    rating = st.slider("⭐ Rate Us (1-5)", 1, 5, 4)
    email = st.text_input("📧 Email (optional)")

    submitted = st.form_submit_button("📤 Submit Feedback", use_container_width=True)
    if submitted:
        st.success("✅ **Thank you for your feedback!** 🎉")
        st.balloons()
        st.rerun()

# QUICK BUTTONS - OUTSIDE FORM ✅
st.markdown("---")
st.subheader("🚂 Quick Feedback")
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("⭐⭐⭐⭐⭐ Excellent!"):
        st.success("😊 **Thank you!**")
        st.balloons()
with col2:
    if st.button("⭐⭐⭐ Good"):
        st.info("👍 **Appreciate it!**")
with col3:
    if st.button("⭐ Needs Work"):
        st.warning("📝 **We'll improve!**")

st.markdown("---")
st.subheader("💬 What Users Say")
st.markdown("""
> "Best booking experience ever!" ⭐⭐⭐⭐⭐  
> — Harshini M.

> "AI assistant is genius!" ⭐⭐⭐⭐⭐  
> — Demo User
""")
