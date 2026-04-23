import streamlit as st
import pickle
import numpy as np
import base64
import os

st.set_page_config(
    page_title="House Price Oracle",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
)

@st.cache_resource
def load_models():
    model     = pickle.load(open("model.pkl", "rb"))
    le_loc    = pickle.load(open("le_location.pkl", "rb"))
    le_cond   = pickle.load(open("le_condition.pkl", "rb"))
    le_garage = pickle.load(open("le_garage.pkl", "rb"))
    return model, le_loc, le_cond, le_garage

model, le_location, le_condition, le_garage = load_models()

def get_base64_img(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

bg_b64, bg_ext = "", "jpg"
for fname in ("house.jpg", "house.jpeg", "house.png"):
    if os.path.exists(fname):
        bg_b64 = get_base64_img(fname)
        bg_ext = fname.rsplit(".", 1)[-1]
        break

# Build hero bg style
hero_bg = (
    f"background-image: url('data:image/{bg_ext};base64,{bg_b64}'); background-size: cover; background-position: center center;"
    if bg_b64
    else "background: linear-gradient(135deg,#1a2a4a,#0d1220);"
)

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=DM+Sans:wght@300;400;500;600&display=swap');

html, body, [class*="css"] {{
    font-family: 'DM Sans', sans-serif;
    color: #e2e8f0;
}}

/* App background */
[data-testid="stAppViewContainer"] {{
    background: #080c16 !important;
}}
[data-testid="stHeader"] {{ background: transparent !important; }}

/* ── SIDEBAR ── */
[data-testid="stSidebar"] {{
    background: #0b0f1e !important;
    border-right: 1px solid rgba(245,158,11,0.18) !important;
    min-width: 280px !important;
    max-width: 280px !important;
}}
button[data-testid="collapsedControl"],
[data-testid="stSidebar"] button[kind="header"] {{
    display: none !important;
}}
[data-testid="stSidebar"] > div:first-child {{
    padding: 2rem 1.5rem !important;
}}
[data-testid="stSidebar"] label {{
    color: #64748b !important;
    font-size: 0.68rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.14em !important;
    text-transform: uppercase !important;
}}
[data-testid="stSidebar"] input[type="number"] {{
    background: #141c30 !important;
    border: 1px solid #1e2d47 !important;
    border-radius: 8px !important;
    color: #f1f5f9 !important;
    font-size: 0.95rem !important;
}}
[data-testid="stSidebar"] .stSelectbox > div > div {{
    background: #141c30 !important;
    border: 1px solid #1e2d47 !important;
    border-radius: 8px !important;
    color: #f1f5f9 !important;
}}
[data-testid="stSidebar"] [role="slider"] {{
    background: #f59e0b !important;
    border-color: #f59e0b !important;
}}
[data-testid="stSidebar"] [data-testid="stSliderTrackFill"] {{
    background: linear-gradient(90deg, #f59e0b, #ef4444) !important;
}}
div.stButton > button {{
    width: 100% !important;
    background: linear-gradient(135deg, #f59e0b, #ef4444) !important;
    color: #fff !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.90rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.09em !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.85rem 1rem !important;
    margin-top: 1.5rem !important;
    box-shadow: 0 4px 24px rgba(245,158,11,0.35) !important;
    transition: all 0.2s !important;
}}
div.stButton > button:hover {{
    opacity: 0.84 !important;
    transform: translateY(-2px) !important;
}}

/* ── Remove default block padding ── */
.block-container {{
    padding: 0 !important;
    max-width: 100% !important;
}}

/* ── HERO: image fills properly ── */
.hero-section {{
    width: 100%;
    height: 560px;
    position: relative;
    {hero_bg}
    background-repeat: no-repeat;
}}
/* Dark overlay — heavier at top & bottom, lighter in middle so house shows clearly */
.hero-section::after {{
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(
        to bottom,
        rgba(8,12,22,0.55) 0%,
        rgba(8,12,22,0.20) 35%,
        rgba(8,12,22,0.20) 60%,
        rgba(8,12,22,0.80) 100%
    );
}}
/* Text sits at bottom of hero */
.hero-text {{
    position: absolute;
    bottom: 2.4rem;
    left: 3rem;
    z-index: 2;
    max-width: 640px;
}}
.accent-bar {{
    width: 44px; height: 4px;
    background: linear-gradient(90deg, #f59e0b, #ef4444);
    border-radius: 99px;
    margin-bottom: 0.8rem;
}}
.hero-title {{
    font-family: 'Playfair Display', serif;
    font-size: clamp(2.2rem, 3.5vw, 3.4rem);
    font-weight: 900;
    line-height: 1.1;
    color: #ffffff;
    letter-spacing: -0.02em;
    margin: 0 0 0.5rem 0;
    text-shadow: 0 2px 24px rgba(0,0,0,0.7);
}}
.hero-sub {{
    font-size: 0.88rem;
    color: #e2e8f0;
    font-weight: 400;
    letter-spacing: 0.04em;
    text-shadow: 0 1px 8px rgba(0,0,0,0.8);
}}

/* ── BOTTOM PANEL ── */
.bottom-panel {{
    background: #0b0f1e;
    padding: 2.4rem 3rem 3rem 3rem;
    border-top: 1px solid rgba(245,158,11,0.12);
}}

/* Stat chips */
.stat-row {{ display:flex; gap:1rem; flex-wrap:wrap; margin-bottom:2rem; }}
.stat-chip {{
    background: #101624;
    border: 1px solid #1a2540;
    border-radius: 14px;
    padding: 1rem 1.4rem;
    min-width: 145px;
    transition: border-color 0.2s;
}}
.stat-chip:hover {{ border-color: rgba(245,158,11,0.30); }}
.stat-chip .chip-val {{
    font-family: 'Playfair Display', serif;
    font-size: 1.25rem;
    font-weight: 700;
    color: #f1f5f9;
}}
.stat-chip .chip-lbl {{
    font-size: 0.61rem;
    color: #334155;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin-top: 3px;
}}

/* Result card */
.result-card {{
    background: #101624;
    border: 1px solid rgba(245,158,11,0.32);
    border-radius: 20px;
    padding: 2.2rem 2.6rem;
    position: relative;
    overflow: hidden;
    animation: pop-in 0.40s cubic-bezier(0.34,1.56,0.64,1) both;
}}
.result-card::before {{
    content:"";
    position:absolute; top:-80px; right:-80px;
    width:240px; height:240px;
    background: radial-gradient(circle, rgba(245,158,11,0.10), transparent 70%);
    pointer-events:none;
}}
@keyframes pop-in {{
    from {{ transform:scale(0.93) translateY(8px); opacity:0; }}
    to   {{ transform:scale(1)    translateY(0);   opacity:1; }}
}}
.result-label {{
    font-size: 0.66rem;
    text-transform: uppercase;
    letter-spacing: 0.17em;
    color: #f59e0b;
    font-weight: 700;
    margin-bottom: 0.4rem;
}}
.result-price {{
    font-family: 'Playfair Display', serif;
    font-size: clamp(2.8rem, 5vw, 4.2rem);
    font-weight: 900;
    color: #ffffff;
    letter-spacing: -0.02em;
    line-height: 1;
}}
.result-note {{
    font-size: 0.78rem;
    color: #475569;
    margin-top: 0.6rem;
}}
.feat-pills {{ display:flex; gap:0.5rem; flex-wrap:wrap; margin-top:1.2rem; }}
.pill {{
    background: #141c30;
    border: 1px solid #1e2d47;
    border-radius: 99px;
    padding: 0.28rem 0.9rem;
    font-size: 0.71rem;
    color: #94a3b8;
}}

/* Placeholder */
.placeholder-card {{
    background: #0e1422;
    border: 1.5px dashed #1a2540;
    border-radius: 20px;
    padding: 2.2rem 2.6rem;
}}
.ph-icon {{ font-size:2rem; margin-bottom:0.8rem; }}
.ph-title {{
    font-family: 'Playfair Display', serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: #cbd5e1;
    margin-bottom: 0.5rem;
}}
.ph-body {{
    font-size: 0.86rem;
    color: #334155;
    line-height: 1.8;
}}
.ph-cta {{
    display: inline-block;
    margin-top: 1rem;
    font-size: 0.84rem;
    font-weight: 600;
    color: #f59e0b;
    letter-spacing: 0.02em;
}}

/* Sidebar branding */
.sb-logo {{
    font-family: 'Playfair Display', serif;
    font-size: 1.2rem;
    font-weight: 700;
    color: #fff;
}}
.sb-tagline {{
    font-size: 0.63rem;
    color: #2d3f5c;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    margin-top: 3px;
    margin-bottom: 0.5rem;
}}
.sb-divider {{
    height: 1px;
    background: rgba(245,158,11,0.16);
    margin: 0.5rem 0 1.2rem 0;
}}
.sb-section {{
    font-size: 0.58rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #f59e0b;
    font-weight: 700;
    margin: 1.4rem 0 0.5rem 0;
    padding-bottom: 0.3rem;
    border-bottom: 1px solid rgba(245,158,11,0.13);
}}
</style>
""", unsafe_allow_html=True)

# ── SIDEBAR ──
with st.sidebar:
    st.markdown("""
    <div class="sb-logo">🏠 House Oracle</div>
    <div class="sb-tagline">Price Prediction Engine</div>
    <div class="sb-divider"></div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sb-section">📐 Property Size</div>', unsafe_allow_html=True)
    area       = st.number_input("Area (sq ft)", min_value=200, max_value=10000, value=2000, step=50)
    year_built = st.number_input("Year Built",   min_value=1880, max_value=2024,  value=2000, step=1)

    st.markdown('<div class="sb-section">🛏 Rooms</div>', unsafe_allow_html=True)
    bedrooms  = st.slider("Bedrooms",  1, 10, 3)
    bathrooms = st.slider("Bathrooms", 1, 8,  2)
    floors    = st.slider("Floors",    1, 5,  1)

    st.markdown('<div class="sb-section">🏡 Features</div>', unsafe_allow_html=True)
    location  = st.selectbox("Location",  list(le_location.classes_))
    condition = st.selectbox("Condition", list(le_condition.classes_))
    garage    = st.selectbox("Garage",    list(le_garage.classes_))

    predict_clicked = st.button("✦  Predict Price")

# ── HERO SECTION ──
st.markdown("""
<div class="hero-section">
    <div class="hero-text">
        <div class="accent-bar"></div>
        <div class="hero-title">Discover Your<br>Home's True Value.</div>
        <div class="hero-sub">AI-powered pricing &nbsp;·&nbsp; Real estate intelligence &nbsp;·&nbsp; Instant estimates</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── BOTTOM PANEL ──
st.markdown('<div class="bottom-panel">', unsafe_allow_html=True)

st.markdown("""
<div class="stat-row">
    <div class="stat-chip">
        <div class="chip-val">$50K – $1M</div>
        <div class="chip-lbl">Price Range</div>
    </div>
    <div class="stat-chip">
        <div class="chip-val">Random Forest</div>
        <div class="chip-lbl">Algorithm</div>
    </div>
    <div class="stat-chip">
        <div class="chip-val">8 Features</div>
        <div class="chip-lbl">Input Variables</div>
    </div>
</div>
""", unsafe_allow_html=True)

if predict_clicked:
    loc_enc  = le_location.transform([location])[0]
    cond_enc = le_condition.transform([condition])[0]
    gar_enc  = le_garage.transform([garage])[0]
    features = np.array([[area, bedrooms, bathrooms, floors, year_built, loc_enc, cond_enc, gar_enc]])
    price    = model.predict(features)[0]
    age      = 2024 - year_built

    st.markdown(f"""
    <div class="result-card">
        <div class="result-label">✦ Estimated Market Value</div>
        <div class="result-price">${price:,.0f}</div>
        <div class="result-note">Powered by Random Forest AI &nbsp;·&nbsp; Based on {bedrooms}bd · {bathrooms}ba · {area:,} sqft · {location}</div>
        <div class="feat-pills">
            <span class="pill">🛏 {bedrooms} bed</span>
            <span class="pill">🚿 {bathrooms} bath</span>
            <span class="pill">📐 {area:,} sq ft</span>
            <span class="pill">🏢 {floors} floor{"s" if floors > 1 else ""}</span>
            <span class="pill">🗓 {year_built} ({age}y old)</span>
            <span class="pill">🚗 Garage: {garage}</span>
            <span class="pill">📍 {location}</span>
            <span class="pill">⭐ {condition}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

else:
    st.markdown("""
    <div class="placeholder-card">
        <div class="ph-icon">🏡</div>
        <div class="ph-title">Ready to estimate your property value?</div>
        <div class="ph-body">
            Use the sidebar on the left to fill in your property details —
            area, rooms, year built, location, condition and garage.
        </div>
        <div class="ph-cta">← Fill details in sidebar &nbsp;&nbsp;·&nbsp;&nbsp; ✦ Click Predict Price</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)