# app.py
import streamlit as st
import random
from data import MOVIES, get_genres
from recommender import NetflixRecommender

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="ZALU Recommender - Netflix Style",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- MODERN CSS - NO WHITE BLOCKS ----------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
        color: #ffffff;
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}
    .stAppDeployButton {display: none;}
    
    .stButton > button {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
        padding: 0px !important;
        margin: 0px !important;
        min-height: unset !important;
        height: auto !important;
        width: auto !important;
        line-height: 1 !important;
        color: rgba(255, 255, 255, 0.15) !important;
        font-size: 22px !important;
        transition: all 0.2s ease !important;
        border-radius: 0 !important;
    }
    
    .stButton > button:hover {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
        transform: scale(1.3) !important;
        color: #FFD700 !important;
    }
    
    .stButton > button:active,
    .stButton > button:focus,
    .stButton > button:focus-visible {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
        outline: none !important;
    }
    
    .element-container {
        background: transparent !important;
    }
    
    .stColumn {
        background: transparent !important;
    }
    
    .stColumns {
        background: transparent !important;
    }
    
    .stVerticalBlock {
        background: transparent !important;
    }
    
    .stHorizontalBlock {
        background: transparent !important;
    }
    
    .css-1r6slb0, .st-emotion-cache-1r6slb0 {
        background: transparent !important;
    }
    
    .st-emotion-cache-1v0mbdj {
        background: transparent !important;
        border: none !important;
        padding: 0 !important;
        margin: 0 !important;
    }
    
    .st-emotion-cache-1wivap2 {
        background: transparent !important;
        border: none !important;
        padding: 0 !important;
        margin: 0 !important;
    }
    
    .css-1r6slb0, .st-emotion-cache-1r6slb0 {
        background: transparent !important;
        padding: 0 !important;
        margin: 0 !important;
    }
    
    .st-emotion-cache-1jicfl2 {
        background: transparent !important;
    }
    
    .css-1l02zno, .st-emotion-cache-1l02zno {
        background: transparent !important;
        box-shadow: none !important;
    }
    
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 20px;
        padding: 20px;
        transition: all 0.3s ease;
    }
    
    .header-glass {
        background: rgba(10, 10, 10, 0.7);
        backdrop-filter: blur(30px);
        -webkit-backdrop-filter: blur(30px);
        border-bottom: 1px solid rgba(255, 255, 255, 0.03);
        padding: 15px 30px;
        border-radius: 0 0 20px 20px;
        margin-bottom: 20px;
    }
    
    .zalu-logo {
        font-family: 'Inter', sans-serif;
        font-size: 36px;
        font-weight: 900;
        background: linear-gradient(135deg, #E50914, #ff6b6b);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -1px;
    }
    .zalu-logo span {
        background: linear-gradient(135deg, #ffd700, #ff6b00);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .tagline {
        font-size: 14px;
        color: rgba(255, 255, 255, 0.3);
        font-weight: 300;
        letter-spacing: 3px;
        text-transform: uppercase;
    }
    
    .developer-name {
        font-family: 'Inter', sans-serif;
        font-size: 28px;
        font-weight: 800;
        background: linear-gradient(135deg, #ffd700, #ff6b00, #E50914);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: 1px;
        animation: glowPulse 3s ease-in-out infinite;
    }
    
    @keyframes glowPulse {
        0%, 100% { text-shadow: 0 0 40px rgba(255, 215, 0, 0.1); }
        50% { text-shadow: 0 0 80px rgba(255, 215, 0, 0.25); }
    }
    
    .developer-role {
        font-size: 16px;
        color: rgba(255, 255, 255, 0.4);
        font-weight: 400;
        letter-spacing: 4px;
        text-transform: uppercase;
        margin-top: 2px;
    }
    
    .developer-badge {
        background: linear-gradient(135deg, rgba(229, 9, 14, 0.15), rgba(255, 215, 0, 0.05));
        border: 1px solid rgba(255, 215, 0, 0.1);
        border-radius: 50px;
        padding: 2px 18px;
        font-size: 11px;
        color: #ffd700;
        font-weight: 500;
        display: inline-block;
        letter-spacing: 1px;
    }
    
    .movie-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        border-radius: 16px;
        overflow: hidden;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        border: 1px solid rgba(255, 255, 255, 0.05);
        margin: 6px 0;
    }
    .movie-card:hover {
        transform: translateY(-6px) scale(1.02);
        border-color: rgba(229, 9, 20, 0.3);
        box-shadow: 0 20px 60px rgba(229, 9, 20, 0.15);
        background: rgba(255, 255, 255, 0.06);
    }
    
    .movie-poster {
        width: 100%;
        aspect-ratio: 2/3;
        object-fit: cover;
        border-radius: 12px 12px 0 0;
        background: linear-gradient(135deg, #1a1a2e, #2a2a3e);
    }
    
    .movie-info {
        padding: 10px 12px 12px 12px;
        background: rgba(0, 0, 0, 0.2);
    }
    
    .movie-title {
        font-size: 13px;
        font-weight: 600;
        margin: 0 0 3px 0;
        color: #fff;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }
    
    .movie-meta {
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 11px;
        color: rgba(255, 255, 255, 0.5);
    }
    
    .genre-badge {
        background: rgba(229, 9, 14, 0.15);
        border: 1px solid rgba(229, 9, 14, 0.15);
        padding: 1px 10px;
        border-radius: 20px;
        font-size: 9px;
        color: #ff6b6b;
        font-weight: 500;
    }
    
    .rating-badge {
        background: rgba(255, 215, 0, 0.08);
        border: 1px solid rgba(255, 215, 0, 0.1);
        padding: 1px 8px;
        border-radius: 20px;
        font-size: 10px;
        color: #ffd700;
        font-weight: 600;
    }
    
    .section-title {
        font-size: 22px;
        font-weight: 700;
        color: #fff;
        margin: 25px 0 18px 0;
        padding-left: 14px;
        border-left: 4px solid #E50914;
    }
    .section-title .highlight {
        color: #E50914;
    }
    
    .netflix-btn {
        background: linear-gradient(135deg, #E50914, #b20710);
        color: white;
        border: none;
        padding: 12px 30px;
        border-radius: 12px;
        font-weight: 700;
        font-size: 15px;
        cursor: pointer;
        transition: all 0.3s ease;
        width: 100%;
        box-shadow: 0 4px 20px rgba(229, 9, 20, 0.2);
    }
    .netflix-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 40px rgba(229, 9, 20, 0.4);
        background: linear-gradient(135deg, #ff1a1a, #d40810);
    }
    
    .clear-btn {
        background: linear-gradient(135deg, #ff4444, #cc0000) !important;
        color: white !important;
        border: none !important;
        padding: 10px 20px !important;
        border-radius: 12px !important;
        font-weight: 700 !important;
        font-size: 14px !important;
        cursor: pointer !important;
        transition: all 0.3s ease !important;
        width: 100% !important;
        box-shadow: 0 4px 20px rgba(255, 0, 0, 0.2) !important;
    }
    .clear-btn:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 40px rgba(255, 0, 0, 0.4) !important;
        background: linear-gradient(135deg, #ff6666, #dd0000) !important;
    }
    
    .css-1d391kg {
        background: rgba(10, 10, 10, 0.85) !important;
        backdrop-filter: blur(20px);
        border-right: 1px solid rgba(255, 255, 255, 0.03);
    }
    
    ::-webkit-scrollbar {
        width: 5px;
    }
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.02);
    }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #E50914, #ff6b6b);
        border-radius: 10px;
    }
    
    .footer-glass {
        background: rgba(255, 255, 255, 0.02);
        backdrop-filter: blur(10px);
        border-top: 1px solid rgba(255, 255, 255, 0.03);
        padding: 25px 20px 15px 20px;
        text-align: center;
        border-radius: 20px 20px 0 0;
        margin-top: 40px;
    }
    
    .footer-name {
        font-size: 16px;
        font-weight: 700;
        background: linear-gradient(135deg, #ffd700, #ff6b00);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .rec-card {
        background: linear-gradient(135deg, rgba(229, 9, 14, 0.04), rgba(229, 9, 14, 0.01));
        border: 1px solid rgba(229, 9, 14, 0.1);
        border-radius: 16px;
        padding: 10px;
        transition: all 0.3s;
    }
    .rec-card:hover {
        background: linear-gradient(135deg, rgba(229, 9, 14, 0.08), rgba(229, 9, 14, 0.02));
        border-color: rgba(229, 9, 14, 0.2);
        transform: translateY(-3px);
    }
    
    .hero-banner {
        background: linear-gradient(135deg, rgba(229, 9, 14, 0.06), rgba(229, 9, 14, 0.01));
        border: 1px solid rgba(229, 9, 14, 0.08);
        border-radius: 20px;
        padding: 25px 35px;
        margin: 10px 0 20px 0;
    }
    
    .hero-greeting {
        font-size: 28px;
        font-weight: 700;
        margin: 0;
        color: #fff;
    }
    .hero-greeting span {
        color: #E50914;
    }
    .hero-sub {
        color: rgba(255, 255, 255, 0.4);
        margin: 4px 0 0 0;
        font-size: 14px;
    }
    
    /* Clear button style for sidebar */
    .stButton > button.clear-all-btn {
        background: linear-gradient(135deg, #ff4444, #cc0000) !important;
        color: white !important;
        border: none !important;
        padding: 10px 20px !important;
        border-radius: 12px !important;
        font-weight: 700 !important;
        font-size: 14px !important;
        cursor: pointer !important;
        transition: all 0.3s ease !important;
        width: 100% !important;
        box-shadow: 0 4px 20px rgba(255, 0, 0, 0.2) !important;
        height: auto !important;
        min-height: 45px !important;
    }
    .stButton > button.clear-all-btn:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 40px rgba(255, 0, 0, 0.4) !important;
        background: linear-gradient(135deg, #ff6666, #dd0000) !important;
        color: white !important;
    }
    
    @media (max-width: 768px) {
        .zalu-logo { font-size: 26px; }
        .developer-name { font-size: 20px; }
        .header-glass { padding: 10px 15px; }
        .hero-banner { padding: 15px 20px; }
        .hero-greeting { font-size: 20px; }
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# ====== SESSION STATE ======
# ============================================================
if 'user_id' not in st.session_state:
    st.session_state.user_id = 1001

if 'show_recommendations' not in st.session_state:
    st.session_state.show_recommendations = False

if 'user_ratings' not in st.session_state:
    st.session_state.user_ratings = {}

if 'selected_genre' not in st.session_state:
    st.session_state.selected_genre = None

if 'confirm_clear' not in st.session_state:
    st.session_state.confirm_clear = False

# ============================================================
# ====== INITIALIZE ======
# ============================================================
@st.cache_resource
def load_recommender():
    return NetflixRecommender()

recommender = load_recommender()

# ============================================================
# ====== HELPER FUNCTIONS ======
# ============================================================
def get_user_ratings():
    user_id = st.session_state.user_id
    if user_id not in st.session_state.user_ratings:
        st.session_state.user_ratings[user_id] = {}
    return st.session_state.user_ratings[user_id]

def rate_movie(movie_id, rating):
    user_id = st.session_state.user_id
    if user_id not in st.session_state.user_ratings:
        st.session_state.user_ratings[user_id] = {}
    st.session_state.user_ratings[user_id][movie_id] = rating
    recommender.rate_movie(user_id, movie_id, rating)

def clear_all_ratings():
    user_id = st.session_state.user_id
    if user_id in st.session_state.user_ratings:
        st.session_state.user_ratings[user_id] = {}
    st.session_state.show_recommendations = False

def get_rating(movie_id):
    user_id = st.session_state.user_id
    if user_id in st.session_state.user_ratings:
        return st.session_state.user_ratings[user_id].get(movie_id, 0)
    return 0

def get_rated_count():
    user_id = st.session_state.user_id
    if user_id in st.session_state.user_ratings:
        return len(st.session_state.user_ratings[user_id])
    return 0

# ============================================================
# ====== HEADER ======
# ============================================================
st.markdown(f"""
<div class="header-glass">
    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
        <div style="display: flex; align-items: center; gap: 25px;">
            <div>
                <div class="zalu-logo">🎬 ZALU <span>Recommender</span></div>
                <div class="tagline">AI-Powered Movie Recommendations</div>
            </div>
        </div>
        <div style="text-align: right;">
            <div class="developer-name">⚡ Muhammad Zalan</div>
            <div class="developer-role">🎯 Data Scientist & AI Engineer</div>
            <div style="margin-top: 4px;">
                <span class="developer-badge">🌟 Netflix Recommender System</span>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ============================================================
# ====== SIDEBAR ======
# ============================================================
with st.sidebar:
    st.markdown("### 👤 Your Profile")
    
    user_id = st.number_input("User ID", value=st.session_state.user_id, min_value=1000, max_value=9999, step=1)
    if user_id != st.session_state.user_id:
        st.session_state.user_id = user_id
        st.session_state.show_recommendations = False
        st.rerun()
    
    st.markdown("---")
    
    rated_count = get_rated_count()
    
    if rated_count > 0:
        st.success(f" Rated {rated_count} movies")
        
        with st.expander("📋 Your Ratings"):
            user_ratings = get_user_ratings()
            for movie_id, rating in user_ratings.items():
                movie = recommender.get_movie_by_id(movie_id)
                if movie:
                    st.write(f"{'⭐'*int(rating)} {movie['title']}")
        
        st.markdown("---")
        
        # ============================================================
        # ====== CLEAR ALL RATINGS BUTTON ======
        # ============================================================
        st.markdown("###  Reset Ratings")
        st.caption("Clear all your ratings and start fresh")
        
        # Use a unique key for clear button
        if st.button(" Clear All Ratings", key="clear_all_btn", use_container_width=True):
            st.session_state.confirm_clear = True
        
        if st.session_state.confirm_clear:
            st.warning(" Are you sure? This will delete all your ratings!")
            col1, col2 = st.columns(2)
            with col1:
                if st.button(" Yes, Clear", key="confirm_clear_yes", use_container_width=True):
                    clear_all_ratings()
                    st.session_state.confirm_clear = False
                    st.success(" All ratings cleared!")
                    st.rerun()
            with col2:
                if st.button(" Cancel", key="confirm_clear_no", use_container_width=True):
                    st.session_state.confirm_clear = False
                    st.rerun()
    else:
        st.info("💡 Rate movies to get recommendations!")
    
    st.markdown("---")
    st.markdown("### 🎯 Quick Filters")
    
    genres = get_genres()
    for genre in genres[:6]:
        if st.button(f"🎬 {genre}", key=f"sidebar_{genre}", use_container_width=True):
            st.session_state.selected_genre = genre
            st.rerun()

# ============================================================
# ====== HERO BANNER ======
# ============================================================
st.markdown("""
<div class="hero-banner">
    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
        <div>
            <div class="hero-greeting">🍿 Welcome to <span>ZALU</span></div>
            <div class="hero-sub">Rate movies & get personalized recommendations</div>
        </div>
        <div style="display: flex; gap: 10px; flex-wrap: wrap;">
            <span style="background: rgba(255,255,255,0.04); padding: 5px 14px; border-radius: 20px; font-size: 11px; border: 1px solid rgba(255,255,255,0.04);">🎬 30 Movies</span>
            <span style="background: rgba(255,255,255,0.04); padding: 5px 14px; border-radius: 20px; font-size: 11px; border: 1px solid rgba(255,255,255,0.04);">🤖 AI Powered</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ============================================================
# ====== ALL MOVIES GRID ======
# ============================================================
st.markdown('<div class="section-title">🎬 <span class="highlight">Popular</span> on Netflix</div>', unsafe_allow_html=True)

movies_per_row = 6

for i in range(0, len(MOVIES), movies_per_row):
    cols = st.columns(movies_per_row)
    for j, col in enumerate(cols):
        if i + j < len(MOVIES):
            movie = MOVIES[i + j]
            
            with col:
                # Movie card
                st.markdown(f"""
                <div class="movie-card">
                    <img src="{movie['poster']}" class="movie-poster" 
                         onerror="this.src='https://via.placeholder.com/300x450/1a1a2e/ffffff?text=No+Image'">
                    <div class="movie-info">
                        <div class="movie-title">{movie['title']}</div>
                        <div class="movie-meta">
                            <span>{movie['year']}</span>
                            <span class="rating-badge">⭐ {movie['rating']}</span>
                        </div>
                        <div style="margin-top: 3px;">
                            <span class="genre-badge">{movie['genre']}</span>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                # Rating stars
                rating_key = f"rating_{movie['id']}"
                current_rating = get_rating(movie['id'])
                
                star_cols = st.columns(5, gap="small")
                for r in range(1, 6):
                    with star_cols[r-1]:
                        if r <= current_rating:
                            if st.button(
                                "⭐", 
                                key=f"{rating_key}_{r}",
                                help=f"Rate {r} stars",
                                use_container_width=True
                            ):
                                rate_movie(movie['id'], r)
                                st.session_state.show_recommendations = False
                                st.rerun()
                        else:
                            if st.button(
                                "☆", 
                                key=f"{rating_key}_{r}",
                                help=f"Rate {r} stars",
                                use_container_width=True
                            ):
                                rate_movie(movie['id'], r)
                                st.session_state.show_recommendations = False
                                st.rerun()

# ============================================================
# ====== RECOMMENDATION CONTROLS ======
# ============================================================
st.markdown("---")
st.markdown('<div class="section-title">🎯 <span class="highlight">Get</span> Recommendations</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 1.5, 1])

with col1:
    st.markdown("""
    <div class="glass-card" style="text-align: center; padding: 12px;">
        <p style="color: rgba(255,255,255,0.4); font-size: 11px; margin: 0; text-transform: uppercase; letter-spacing: 1px;">
            Number of Recommendations
        </p>
        <p style="font-size: 28px; font-weight: 700; margin: 2px 0; color: #E50914;">1 – 16</p>
    </div>
    """, unsafe_allow_html=True)
    n_recs = st.slider(
        "Number of Recommendations",
        min_value=1,
        max_value=16,
        value=6,
        step=1,
        label_visibility="collapsed"
    )

with col2:
    if st.button("🎬 Generate Recommendations", use_container_width=True, type="primary"):
        st.session_state.show_recommendations = True
        st.rerun()

with col3:
    rated_count = get_rated_count()
    if rated_count > 0:
        st.success(f"✅ {rated_count} movies rated")
    else:
        st.warning("⚠️ No ratings yet")

# ============================================================
# ====== RECOMMENDATIONS ======
# ============================================================
if st.session_state.show_recommendations:
    st.markdown('<div class="section-title">🎯 <span class="highlight">Recommended</span> For You</div>', unsafe_allow_html=True)
    
    user_id = st.session_state.user_id
    
    for movie_id, rating in get_user_ratings().items():
        recommender.rate_movie(user_id, movie_id, rating)
    
    recommendations = recommender.get_recommendations(user_id, n_recommendations=n_recs)
    
    if recommendations:
        recs_per_row = min(6, n_recs)
        for i in range(0, len(recommendations), recs_per_row):
            cols = st.columns(recs_per_row)
            for j, col in enumerate(cols):
                if i + j < len(recommendations):
                    rec = recommendations[i + j]
                    
                    with col:
                        st.markdown(f"""
                        <div class="rec-card">
                            <div class="movie-card" style="margin: 0;">
                                <img src="{rec['poster']}" class="movie-poster"
                                     onerror="this.src='https://via.placeholder.com/300x450/1a1a2e/ffffff?text=No+Image'">
                                <div class="movie-info">
                                    <div class="movie-title">{rec['title']}</div>
                                    <div class="movie-meta">
                                        <span class="genre-badge">{rec['genre']}</span>
                                        <span class="rating-badge">⭐ {rec['rating']}</span>
                                    </div>
                                </div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        if st.button(f"▶️ Watch", key=f"watch_rec_{rec['id']}", use_container_width=True):
                            st.toast(f"🎬 Playing {rec['title']}...")
    else:
        st.warning("⚠️ Rate some movies to get recommendations!")

# ============================================================
# ====== FOOTER ======
# ============================================================
st.markdown("""
<div class="footer-glass">
    <div style="display: flex; justify-content: center; gap: 30px; flex-wrap: wrap; margin-bottom: 10px;">
        <span style="color: rgba(255,255,255,0.2); font-size: 12px;">🎬 ZALU Recommender v2.0</span>
        <span style="color: rgba(255,255,255,0.1);">|</span>
        <span style="color: rgba(255,255,255,0.2); font-size: 12px;">⚡ Built with Streamlit</span>
        <span style="color: rgba(255,255,255,0.1);">|</span>
        <span style="color: rgba(255,255,255,0.2); font-size: 12px;">🤖 AI-Powered</span>
    </div>
    <div style="color: rgba(255,255,255,0.15); font-size: 13px;">
        Developed with ❤️ by <span class="footer-name">Muhammad Zalan</span>
    </div>
    <div style="color: rgba(255,255,255,0.08); font-size: 11px; margin-top: 4px;">
        Data Scientist & AI Engineer
    </div>
</div>
""", unsafe_allow_html=True)