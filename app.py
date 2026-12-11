st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

/* ============ GLOBAL ============ */
html, body, [class*="css"], .stApp {
    font-family: 'Poppins', sans-serif !important;
}

.stApp {
    background:
        radial-gradient(circle at 10% 20%, rgba(23,107,135,0.10) 0%, transparent 40%),
        radial-gradient(circle at 90% 80%, rgba(16,42,67,0.10) 0%, transparent 40%),
        #f4f7fb;
}

/* Hide default Streamlit header/footer for clean look */
#MainMenu, footer, header[data-testid="stHeader"] {
    visibility: hidden;
    height: 0;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* ============ HERO HEADER ============ */
.main-title {
    background: linear-gradient(120deg, #102a43 0%, #176b87 60%, #1fa2a6 100%);
    padding: 45px 30px;
    border-radius: 22px;
    color: white;
    text-align: center;
    box-shadow: 0 18px 40px rgba(16,42,67,0.25);
    position: relative;
    overflow: hidden;
    animation: fadeDown 0.8s ease-out;
}
.main-title::before {
    content: "";
    position: absolute;
    width: 260px;
    height: 260px;
    background: rgba(255,255,255,0.08);
    border-radius: 50%;
    top: -90px;
    right: -60px;
}
.main-title::after {
    content: "";
    position: absolute;
    width: 180px;
    height: 180px;
    background: rgba(255,255,255,0.06);
    border-radius: 50%;
    bottom: -70px;
    left: -40px;
}
.main-title h1 {
    color: white;
    font-size: 2.4rem;
    font-weight: 700;
    margin-bottom: 8px;
    letter-spacing: 0.3px;
}
.main-title p {
    color: #d8eef7;
    font-size: 1.05rem;
    margin: 0;
}

/* ============ SUBHEADERS ============ */
h2, h3, [data-testid="stSubheader"] {
    color: #102a43 !important;
    font-weight: 600 !important;
}
h1 { color: #102a43; }

/* ============ CARDS (generic containers) ============ */
[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 16px !important;
}

/* ============ TEXT AREA ============ */
textarea {
    border-radius: 14px !important;
    border: 1.5px solid #dce5ed !important;
    background: #ffffff !important;
    font-size: 15px !important;
    transition: all 0.25s ease;
    box-shadow: 0 4px 14px rgba(16,42,67,0.05);
}
textarea:focus {
    border-color: #176b87 !important;
    box-shadow: 0 0 0 3px rgba(23,107,135,0.18) !important;
}

/* ============ SELECTBOX ============ */
div[data-baseweb="select"] > div {
    border-radius: 12px !important;
    border: 1.5px solid #dce5ed !important;
    background: #ffffff !important;
    box-shadow: 0 4px 14px rgba(16,42,67,0.05);
}

/* ============ INFO / WARNING / ERROR BOXES ============ */
[data-testid="stAlert"] {
    border-radius: 14px !important;
    border: none !important;
    box-shadow: 0 4px 14px rgba(16,42,67,0.06);
}

/* ============ PRIMARY BUTTON ============ */
.stButton > button[kind="primary"],
.stButton > button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(120deg, #176b87, #1fa2a6) !important;
    color: white !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 0.8rem 1.5rem !important;
    font-size: 1.05rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.3px;
    box-shadow: 0 10px 25px rgba(23,107,135,0.35);
    transition: all 0.3s ease;
}
.stButton > button[kind="primary"]:hover,
.stButton > button[data-testid="stBaseButton-primary"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 16px 32px rgba(23,107,135,0.45);
    filter: brightness(1.05);
}
.stButton > button[kind="primary"]:active {
    transform: translateY(0);
}

/* ============ RESULT CARD ============ */
.result-card {
    background: linear-gradient(180deg, #ffffff 0%, #f7fbff 100%);
    padding: 35px 25px;
    border-radius: 22px;
    text-align: center;
    border: 1px solid #dce5ed;
    box-shadow: 0 20px 45px rgba(16,42,67,0.12);
    animation: popIn 0.5s ease-out;
}
.result-card h3 {
    color: #102a43 !important;
    font-weight: 600;
    margin: 12px 0 8px 0;
}
.result-card p {
    color: #5b7083;
    font-size: 0.95rem;
    margin: 0;
}

.positive, .negative {
    display: inline-block;
    font-size: 34px;
    font-weight: 700;
    padding: 10px 28px;
    border-radius: 999px;
}
.positive {
    color: #138a52;
    background: #e6f7ef;
    box-shadow: 0 6px 18px rgba(19,138,82,0.18);
}
.negative {
    color: #d64545;
    background: #fdecec;
    box-shadow: 0 6px 18px rgba(214,69,69,0.18);
}

/* ============ PROGRESS BAR ============ */
[data-testid="stProgress"] > div > div > div > div {
    background: linear-gradient(90deg, #176b87, #1fa2a6) !important;
    border-radius: 999px;
}
[data-testid="stProgress"] > div > div {
    border-radius: 999px;
    background: #e3ebf2 !important;
}

/* ============ METRIC CARDS ============ */
[data-testid="stMetric"] {
    background: #ffffff;
    padding: 22px 18px;
    border-radius: 18px;
    border: 1px solid #dce5ed;
    box-shadow: 0 10px 25px rgba(16,42,67,0.08);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    text-align: center;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    box-shadow: 0 16px 35px rgba(16,42,67,0.14);
}
[data-testid="stMetricLabel"] {
    color: #5b7083 !important;
    font-weight: 500;
    justify-content: center;
}
[data-testid="stMetricValue"] {
    color: #176b87 !important;
    font-weight: 700;
    justify-content: center;
}

/* ============ EXPANDER ============ */
[data-testid="stExpander"] {
    border-radius: 14px !important;
    border: 1px solid #dce5ed !important;
    background: #ffffff;
    box-shadow: 0 6px 16px rgba(16,42,67,0.05);
}
[data-testid="stExpander"] summary {
    font-weight: 600;
    color: #102a43;
}

/* ============ LINK BUTTONS ============ */
a[data-testid="stLinkButton"], .stLinkButton a {
    border-radius: 14px !important;
    border: 1.5px solid #176b87 !important;
    color: #176b87 !important;
    font-weight: 600 !important;
    background: #ffffff !important;
    padding: 0.7rem 1rem !important;
    transition: all 0.3s ease;
}
a[data-testid="stLinkButton"]:hover, .stLinkButton a:hover {
    background: linear-gradient(120deg, #176b87, #1fa2a6) !important;
    color: white !important;
    transform: translateY(-3px);
    box-shadow: 0 12px 25px rgba(23,107,135,0.3);
}

/* ============ DIVIDERS ============ */
hr {
    border: none !important;
    height: 2px !important;
    background: linear-gradient(90deg, transparent, #176b87, transparent) !important;
    margin: 2rem 0 !important;
}

/* ============ CAPTION ============ */
.stCaptionContainer, [data-testid="stCaptionContainer"] {
    text-align: center;
    color: #7a8b99 !important;
}

/* ============ ANIMATIONS ============ */
@keyframes fadeDown {
    from { opacity: 0; transform: translateY(-20px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes popIn {
    from { opacity: 0; transform: scale(0.95); }
    to   { opacity: 1; transform: scale(1); }
}

/* ============ RESPONSIVE ============ */
@media (max-width: 768px) {
    .main-title { padding: 30px 18px; }
    .main-title h1 { font-size: 1.7rem; }
    .positive, .negative { font-size: 26px; padding: 8px 20px; }
}
</style>
""", unsafe_allow_html=True)
