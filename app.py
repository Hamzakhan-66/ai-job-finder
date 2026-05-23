# Modern AI Job Finder UI (Full Streamlit Code)
import streamlit as st
from job_scraper import fetch_jobs
from ai_engine import analyze_jobs

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Job Finder",
    page_icon="🤖",
    layout="wide",
)

# ─────────────────────────────────────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&display=swap');

/* ──────────────────────────────────────────────────────────────────────────
GLOBAL
────────────────────────────────────────────────────────────────────────── */

:root {
    --bg: #070b14;
    --card: rgba(17, 25, 40, 0.72);
    --border: rgba(255,255,255,0.08);
    --text: #f5f7ff;
    --muted: #8b93a7;
    --accent: #ff6b2c;
    --accent2: #ffb347;
    --glow: rgba(255,107,44,0.35);
    --radius: 24px;
}

html,
body,
[data-testid="stAppViewContainer"] {
    background: var(--bg);
    color: var(--text);
    font-family: 'Inter', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stToolbar"] {
    display: none;
}

#MainMenu,
footer {
    visibility: hidden;
}

section.main > div {
    max-width: 1300px;
    padding-top: 1rem;
}

/* ──────────────────────────────────────────────────────────────────────────
BACKGROUND GLOW
────────────────────────────────────────────────────────────────────────── */

.bg-blur-1 {
    position: fixed;
    width: 500px;
    height: 500px;
    background: rgba(255,107,44,0.18);
    filter: blur(120px);
    top: -120px;
    left: -100px;
    z-index: -1;
}

.bg-blur-2 {
    position: fixed;
    width: 400px;
    height: 400px;
    background: rgba(255,179,71,0.12);
    filter: blur(120px);
    bottom: -120px;
    right: -100px;
    z-index: -1;
}

/* ──────────────────────────────────────────────────────────────────────────
SIDEBAR
────────────────────────────────────────────────────────────────────────── */

[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.02);
    border-right: 1px solid rgba(255,255,255,0.06);
}

.sidebar-logo {
    font-family: 'Syne', sans-serif;
    font-size: 1.4rem;
    font-weight: 800;
    margin-bottom: 2rem;
}

.sidebar-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.06);
    padding: 1rem;
    border-radius: 18px;
    margin-bottom: 1rem;
}

.sidebar-title {
    color: white;
    font-size: .95rem;
    font-weight: 700;
    margin-bottom: .4rem;
}

.sidebar-sub {
    color: var(--muted);
    font-size: .82rem;
    line-height: 1.6;
}

/* ──────────────────────────────────────────────────────────────────────────
HERO
────────────────────────────────────────────────────────────────────────── */

.hero {
    padding: 3rem 0 2rem;
    position: relative;
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: .5rem;
    padding: .5rem 1rem;
    border-radius: 999px;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    margin-bottom: 1.5rem;
    font-size: .8rem;
    color: #d8dcef;
}

.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(3rem, 7vw, 5.2rem);
    line-height: 1.02;
    font-weight: 800;
    margin-bottom: 1rem;
    letter-spacing: -2px;
}

.gradient-text {
    background: linear-gradient(135deg, var(--accent), var(--accent2));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    max-width: 760px;
    color: var(--muted);
    font-size: 1rem;
    line-height: 1.9;
}

/* ──────────────────────────────────────────────────────────────────────────
STATS
────────────────────────────────────────────────────────────────────────── */

.stats-row {
    display: flex;
    gap: 1rem;
    margin-top: 2rem;
    flex-wrap: wrap;
}

.stat-card {
    flex: 1;
    min-width: 180px;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 20px;
    padding: 1.2rem;
    backdrop-filter: blur(18px);
}

.stat-number {
    font-size: 1.8rem;
    font-weight: 800;
    color: white;
}

.stat-label {
    color: var(--muted);
    margin-top: .3rem;
    font-size: .9rem;
}

/* ──────────────────────────────────────────────────────────────────────────
MAIN CARD
────────────────────────────────────────────────────────────────────────── */

.main-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 30px;
    padding: 2rem;
    backdrop-filter: blur(18px);
    margin-top: 2rem;
    box-shadow: 0 0 40px rgba(0,0,0,0.25);
}

.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.2rem;
    font-weight: 700;
    margin-bottom: 1.5rem;
}

/* ──────────────────────────────────────────────────────────────────────────
INPUTS
────────────────────────────────────────────────────────────────────────── */

[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
.stSelectbox div[data-baseweb="select"] > div {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 18px !important;
    color: white !important;
    min-height: 56px;
}

[data-testid="stTextInput"] input:focus,
[data-testid="stTextArea"] textarea:focus {
    border: 1px solid rgba(255,107,44,0.6) !important;
    box-shadow: 0 0 0 3px rgba(255,107,44,0.12) !important;
}

label {
    color: #c8cfdd !important;
    font-weight: 600 !important;
    font-size: .92rem !important;
}

/* ──────────────────────────────────────────────────────────────────────────
BUTTON
────────────────────────────────────────────────────────────────────────── */

.stButton > button {
    width: 100%;
    height: 58px;
    border: none;
    border-radius: 18px;
    background: linear-gradient(135deg, var(--accent), var(--accent2));
    color: white;
    font-size: 1rem;
    font-weight: 700;
    font-family: 'Syne', sans-serif;
    transition: all .25s ease;
    box-shadow: 0 12px 30px rgba(255,107,44,0.25);
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 18px 40px rgba(255,107,44,0.35);
}

/* ──────────────────────────────────────────────────────────────────────────
RESULT BOX
────────────────────────────────────────────────────────────────────────── */

.result-box {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 26px;
    padding: 2rem;
    margin-top: 2rem;
    line-height: 2;
    white-space: pre-wrap;
    backdrop-filter: blur(18px);
    animation: fadeIn .4s ease;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* ──────────────────────────────────────────────────────────────────────────
FOOTER
────────────────────────────────────────────────────────────────────────── */

.footer {
    text-align: center;
    color: var(--muted);
    padding: 3rem 0 1rem;
    font-size: .85rem;
}

</style>

<div class="bg-blur-1"></div>
<div class="bg-blur-2"></div>

""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────

with st.sidebar:

    st.markdown("""
    <div class="sidebar-logo">
        🔥 AI Job Finder
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-card">
        <div class="sidebar-title">AI Career Intelligence</div>
        <div class="sidebar-sub">
            Real-time job discovery powered by LLM reasoning and autonomous matching.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-card">
        <div class="sidebar-title">Features</div>
        <div class="sidebar-sub">
            • Live Job Scraping<br>
            • AI Skill Analysis<br>
            • Career Roadmaps<br>
            • Location Intelligence<br>
            • Smart Recommendations
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-card">
        <div class="sidebar-title">Powered By</div>
        <div class="sidebar-sub">
            Groq LLMs + Streamlit + BeautifulSoup
        </div>
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# HERO SECTION
# ─────────────────────────────────────────────────────────────────────────────

st.markdown("""
<div class="hero">

<div class="hero-badge">
⚡ Autonomous AI Career Agent
</div>

<h1>
Find Your Next <span class="gradient-text">AI Career</span><br>
With Intelligence
</h1>

<p>
An advanced AI-powered job discovery platform that scrapes real opportunities,
analyzes your skills, detects career gaps, and recommends the best matching jobs
using LLM reasoning.
</p>

<div class="stats-row">

<div class="stat-card">
<div class="stat-number">10K+</div>
<div class="stat-label">Jobs Indexed</div>
</div>

<div class="stat-card">
<div class="stat-number">AI</div>
<div class="stat-label">Smart Matching</div>
</div>

<div class="stat-card">
<div class="stat-number">24/7</div>
<div class="stat-label">Live Search</div>
</div>

</div>

</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# MAIN FORM
# ─────────────────────────────────────────────────────────────────────────────

st.markdown('<div class="main-card">', unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">🚀 Tell AI About Yourself</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:

    interest = st.text_input(
        "Desired Role",
        placeholder="Generative AI Engineer, ML Engineer..."
    )

    skills = st.text_input(
        "Your Skills",
        placeholder="Python, LLMs, APIs, LangChain..."
    )

    experience = st.text_input(
        "Experience Level",
        placeholder="Fresher, 1 year, 3+ years..."
    )

with col2:

    location = st.text_input(
        "Preferred Location",
        placeholder="Kathmandu, Nepal"
    )

    work_mode = st.selectbox(
        "Work Preference",
        [
            "Remote",
            "Hybrid",
            "On-Site"
        ]
    )

    job_type = st.selectbox(
        "Opportunity Type",
        [
            "Jobs",
            "Internships",
            "Training",
            "All"
        ]
    )

st.markdown("<br>", unsafe_allow_html=True)

run = st.button("🔥 Find Opportunities")

st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# RESULTS
# ─────────────────────────────────────────────────────────────────────────────

if run:

    if (
        not interest.strip()
        or not skills.strip()
        or not experience.strip()
        or not location.strip()
    ):

        st.warning(
            "Please fill all required fields before continuing."
        )

    else:

        with st.spinner("🔎 Searching live opportunities..."):
            jobs = fetch_jobs(interest)

        with st.spinner("🧠 AI is analyzing your profile..."):
            result = analyze_jobs(
                skills,
                experience,
                interest,
                location,
                work_mode,
                jobs
            )

        st.markdown(
            f'''
            <div class="result-box">
            {result}
            </div>
            ''',
            unsafe_allow_html=True
        )

# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────────

st.markdown("""
<div class="footer">
Built with using Groq LLMs · Streamlit · AI Reasoning and it helps you to find your dream job
</div>
""", unsafe_allow_html=True)
