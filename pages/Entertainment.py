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

.tab-container {
    background: rgba(255, 255, 255, 0.02);
    border-radius: 15px;
    padding: 2rem;
    border: 1px solid rgba(255, 255, 255, 0.1);
}

.content-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 1.5rem;
    margin-top: 1.5rem;
}

.content-card {
    background: linear-gradient(135deg, rgba(255, 152, 0, 0.1), rgba(255, 193, 7, 0.1));
    border: 1px solid rgba(255, 193, 7, 0.2);
    border-radius: 12px;
    overflow: hidden;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.content-card:hover {
    border-color: rgba(255, 193, 7, 0.4);
    transform: translateY(-5px);
    box-shadow: 0 8px 25px rgba(255, 152, 0, 0.2);
}

.content-image {
    width: 100%;
    height: 200px;
    object-fit: cover;
    border-bottom: 1px solid rgba(255, 193, 7, 0.2);
}

.content-info {
    padding: 1.5rem;
}

.content-title {
    color: #ffffff;
    font-size: 16px;
    font-weight: 700;
    margin-bottom: 0.5rem;
}

.content-meta {
    color: #999;
    font-size: 13px;
    margin-bottom: 1rem;
}

.play-btn {
    background: linear-gradient(135deg, #ff9800 0%, #f57c00 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 10px 20px !important;
    font-weight: 700 !important;
    width: 100% !important;
    transition: all 0.3s ease !important;
}

.play-btn:hover {
    box-shadow: 0 4px 12px rgba(255, 152, 0, 0.3) !important;
    transform: scale(1.02) !important;
}

.playlist-item {
    background: rgba(255, 255, 255, 0.05);
    padding: 1rem;
    border-radius: 8px;
    margin-bottom: 0.8rem;
    border-left: 4px solid #ff9800;
    transition: all 0.3s ease;
    cursor: pointer;
}

.playlist-item:hover {
    background: rgba(255, 255, 255, 0.08);
    border-left-color: #ffc107;
}

.playlist-title {
    color: #ffffff;
    font-weight: 600;
    margin-bottom: 0.3rem;
}

.playlist-meta {
    color: #999;
    font-size: 12px;
}

.ebook-item {
    background: rgba(33, 150, 243, 0.1);
    border: 1px solid rgba(33, 150, 243, 0.2);
    padding: 1.2rem;
    border-radius: 10px;
    margin-bottom: 1rem;
    transition: all 0.3s ease;
}

.ebook-item:hover {
    border-color: rgba(33, 150, 243, 0.4);
    background: rgba(33, 150, 243, 0.15);
}

.ebook-icon {
    font-size: 24px;
    margin-right: 0.5rem;
}

.ebook-title {
    color: #ffffff;
    font-weight: 600;
}

.ebook-desc {
    color: #b0b0b0;
    font-size: 13px;
    margin-top: 0.5rem;
}
</style>
""", unsafe_allow_html=True)

st.title("🎬 Train Entertainment")
st.markdown("### *Enjoy your journey with onboard entertainment*")

tab1, tab2, tab3 = st.tabs(["🎥 Movies", "🎵 Music", "📖 eBooks"])

with tab1:
    st.subheader("🎥 Latest Movies")
    col1, col2 = st.columns(2)
    with col1:
        st.image("https://via.placeholder.com/300x400/ff6b6b/ffffff?text=Movie+1")
    with col2:
        st.markdown("**🚂 Train to Busan**")
        st.caption("Action | 2h 15m | 8.6/10")
        st.button("▶️ Play", use_container_width=True)

with tab2:
    st.subheader("🎵 Music Playlists")
    st.markdown("""
    - 🎸 **Indian Railways Special** - 50 tracks
    - 🇮🇳 **Bollywood Hits 2026** - 100+ songs
    - 🌟 **Chill Vibes** - Relaxing music
    """)

with tab3:
    st.subheader("📖 eBooks")
    st.markdown("""
    - 📚 **Railway Stories** - True stories
    - 🧠 **Travel Guides** - India 2026
    - 💼 **Business Books** - Productivity
    """)
