GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

:root {
    --bg-primary: #0a0e1a;
    --bg-card: #141c30;
    --bg-input: #1a2340;
    --accent-gold: #f0a500;
    --accent-gold-light: #f5c842;
    --accent-blue: #3b6ef8;
    --accent-teal: #00c9a7;
    --accent-purple: #8b5cf6;
    --accent-rose: #f43f5e;
    --accent-orange: #f97316;
    --text-primary: #f0f4ff;
    --text-secondary: #8899bb;
    --text-muted: #4a5a7a;
    --border-card: rgba(59,110,248,0.2);
    --border-gold: rgba(240,165,0,0.4);
}

html, body, [class*="css"], .stApp {
    font-family: 'Inter', sans-serif !important;
    background-color: var(--bg-primary) !important;
}

/* Hide default Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }

/* App background */
.stApp {
    background: linear-gradient(135deg, #0a0e1a 0%, #0d1322 50%, #0a0e1a 100%) !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0f1628 !important;
    border-right: 1px solid rgba(59,110,248,0.15) !important;
}

[data-testid="stSidebar"] .stMarkdown p { color: #8899bb !important; font-size: 13px; }

/* Main area padding */
.main .block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 2rem !important;
    max-width: 1400px !important;
}

/* Headings */
h1 { color: var(--text-primary) !important; font-weight: 900 !important; letter-spacing: -1px !important; }
h2 { color: var(--text-primary) !important; font-weight: 800 !important; }
h3 { color: var(--text-primary) !important; font-weight: 700 !important; }

/* Cards */
.nyaya-card {
    background: #141c30;
    border: 1px solid rgba(59,110,248,0.2);
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 16px;
    transition: all 0.25s ease;
}

.nyaya-card:hover {
    border-color: rgba(59,110,248,0.4);
    background: #1a2340;
}

/* Stat Cards */
.stat-row {
    display: flex;
    gap: 16px;
    margin-bottom: 24px;
    flex-wrap: wrap;
}

.stat-card {
    flex: 1;
    min-width: 160px;
    background: #141c30;
    border: 1px solid rgba(59,110,248,0.2);
    border-radius: 14px;
    padding: 20px;
    text-align: center;
    transition: all 0.25s ease;
}

.stat-card:hover { border-color: rgba(240,165,0,0.5); transform: translateY(-2px); }

.stat-value {
    font-size: 32px;
    font-weight: 900;
    letter-spacing: -1px;
    margin-bottom: 4px;
}

.stat-label {
    font-size: 11px;
    font-weight: 600;
    color: #4a5a7a;
    text-transform: uppercase;
    letter-spacing: 1px;
}

/* Badges */
.badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin: 2px;
}

.badge-criminal { background: rgba(244,63,94,0.15); color: #f43f5e; border: 1px solid rgba(244,63,94,0.3); }
.badge-labour { background: rgba(139,92,246,0.15); color: #8b5cf6; border: 1px solid rgba(139,92,246,0.3); }
.badge-civil { background: rgba(59,110,248,0.15); color: #6b94ff; border: 1px solid rgba(59,110,248,0.3); }
.badge-financial { background: rgba(240,165,0,0.15); color: #f0a500; border: 1px solid rgba(240,165,0,0.3); }
.badge-teal { background: rgba(0,201,167,0.15); color: #00c9a7; border: 1px solid rgba(0,201,167,0.3); }
.badge-gold { background: rgba(240,165,0,0.15); color: #f0a500; border: 1px solid rgba(240,165,0,0.3); }
.badge-rose { background: rgba(244,63,94,0.15); color: #f43f5e; border: 1px solid rgba(244,63,94,0.3); }

/* Agent Cards */
.agent-card {
    background: #141c30;
    border: 1px solid rgba(59,110,248,0.2);
    border-radius: 12px;
    padding: 16px;
    border-left: 3px solid #3b6ef8;
    margin-bottom: 10px;
    transition: all 0.2s ease;
}

.agent-card:hover { background: #1a2340; }

.agent-card.running {
    border-left-color: #f0a500;
    background: rgba(240,165,0,0.04);
    animation: agent-pulse 1.5s infinite;
}

.agent-card.done { border-left-color: #00c9a7; }

@keyframes agent-pulse {
    0%, 100% { box-shadow: 0 0 0 0 rgba(240,165,0,0.2); }
    50% { box-shadow: 0 0 0 6px rgba(240,165,0,0); }
}

/* Progress bar custom */
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #f0a500, #3b6ef8) !important;
    border-radius: 4px !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #f0a500, #f97316) !important;
    color: #0a0e1a !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 10px 24px !important;
    font-family: 'Inter', sans-serif !important;
    transition: all 0.2s ease !important;
    font-size: 14px !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 24px rgba(240,165,0,0.35) !important;
}

/* Secondary buttons */
.btn-secondary > button {
    background: rgba(59,110,248,0.15) !important;
    color: #6b94ff !important;
    border: 1px solid rgba(59,110,248,0.3) !important;
}

/* Text inputs */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div {
    background: #1a2340 !important;
    border: 1px solid rgba(59,110,248,0.25) !important;
    color: #f0f4ff !important;
    border-radius: 10px !important;
    font-family: 'Inter', sans-serif !important;
}

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #f0a500 !important;
    box-shadow: 0 0 0 3px rgba(240,165,0,0.1) !important;
}

/* Metrics */
[data-testid="stMetric"] {
    background: #141c30 !important;
    border: 1px solid rgba(59,110,248,0.2) !important;
    border-radius: 12px !important;
    padding: 16px !important;
}

[data-testid="stMetricValue"] {
    color: #f0f4ff !important;
    font-weight: 900 !important;
    font-family: 'Inter', sans-serif !important;
}

[data-testid="stMetricLabel"] {
    color: #8899bb !important;
    font-weight: 600 !important;
    font-family: 'Inter', sans-serif !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #0f1628 !important;
    border-radius: 10px !important;
    padding: 4px !important;
    gap: 4px !important;
}

.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: #8899bb !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-family: 'Inter', sans-serif !important;
    padding: 8px 16px !important;
}

.stTabs [aria-selected="true"] {
    background: rgba(240,165,0,0.15) !important;
    color: #f0a500 !important;
}

/* Expanders */
.stExpander {
    background: #141c30 !important;
    border: 1px solid rgba(59,110,248,0.2) !important;
    border-radius: 12px !important;
}

details > summary {
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    color: #f0f4ff !important;
}

/* Audio/File Uploader */
[data-testid="stFileUploader"] {
    background: #141c30 !important;
    border: 2px dashed rgba(240,165,0,0.4) !important;
    border-radius: 14px !important;
}

/* Chat bubbles */
.chat-user {
    background: linear-gradient(135deg, #3b6ef8, #8b5cf6);
    border-radius: 16px 16px 4px 16px;
    padding: 12px 18px;
    color: white;
    font-size: 14px;
    line-height: 1.6;
    margin: 8px 0;
    max-width: 80%;
    margin-left: auto;
    font-family: 'Inter', sans-serif;
}

.chat-ai {
    background: #141c30;
    border: 1px solid rgba(59,110,248,0.2);
    border-radius: 16px 16px 16px 4px;
    padding: 14px 18px;
    color: #f0f4ff;
    font-size: 14px;
    line-height: 1.6;
    margin: 8px 0;
    max-width: 85%;
    font-family: 'Inter', sans-serif;
}

/* Brand header */
.brand-header {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 16px 20px;
    border-bottom: 1px solid rgba(59,110,248,0.15);
    margin-bottom: 20px;
}

.brand-name {
    font-size: 22px;
    font-weight: 900;
    background: linear-gradient(135deg, #f0a500, #f5c842);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: -0.5px;
}

/* Case card */
.case-header-card {
    background: linear-gradient(135deg, rgba(240,165,0,0.08), rgba(59,110,248,0.08));
    border: 1px solid rgba(240,165,0,0.3);
    border-radius: 16px;
    padding: 24px;
    margin-bottom: 24px;
}

/* Section headers */
.section-title {
    font-size: 13px;
    font-weight: 700;
    color: #8899bb;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 14px;
    padding-bottom: 8px;
    border-bottom: 1px solid rgba(59,110,248,0.15);
}

/* Argument items */
.arg-item {
    background: #1a2340;
    border-left: 3px solid #3b6ef8;
    border-radius: 0 8px 8px 0;
    padding: 12px 16px;
    margin-bottom: 8px;
    font-size: 13px;
    line-height: 1.6;
    color: #d0d8f0;
}

.arg-item.respondent { border-left-color: #f43f5e; }
.arg-item.reasoning { border-left-color: #f0a500; }
.arg-item.counter { border-left-color: #f97316; background: rgba(249,115,22,0.05); }

/* Precedent cards */
.precedent-card {
    background: #1a2340;
    border: 1px solid rgba(59,110,248,0.15);
    border-radius: 10px;
    padding: 14px;
    margin-bottom: 8px;
}

.precedent-name { font-size: 14px; font-weight: 700; color: #f0f4ff; margin-bottom: 4px; }
.precedent-citation { font-size: 11px; color: #8899bb; margin-bottom: 6px; font-style: italic; }
.precedent-desc { font-size: 12px; color: #8899bb; line-height: 1.5; }

/* Law section tags */
.law-tag {
    display: inline-block;
    background: rgba(139,92,246,0.15);
    border: 1px solid rgba(139,92,246,0.35);
    color: #8b5cf6;
    padding: 4px 10px;
    border-radius: 6px;
    font-size: 12px;
    font-weight: 700;
    margin: 3px;
}

.law-tag.relied { background: rgba(0,201,167,0.15); border-color: rgba(0,201,167,0.35); color: #00c9a7; }

/* Finance verdict */
.verdict-box {
    padding: 16px 24px;
    border-radius: 12px;
    font-size: 18px;
    font-weight: 800;
    text-align: center;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 16px;
}

.verdict-fight { background: rgba(244,63,94,0.15); color: #f43f5e; border: 2px solid #f43f5e; }
.verdict-negotiate { background: rgba(240,165,0,0.15); color: #f0a500; border: 2px solid #f0a500; }
.verdict-settle { background: rgba(0,201,167,0.15); color: #00c9a7; border: 2px solid #00c9a7; }

/* Progress rings */
.ring-container {
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 10px 0;
}

/* Similar case cards */
.similar-case {
    display: flex;
    align-items: center;
    gap: 12px;
    background: #1a2340;
    border: 1px solid rgba(59,110,248,0.15);
    border-radius: 10px;
    padding: 12px 16px;
    margin-bottom: 8px;
    font-size: 13px;
}

/* Table styling */
[data-testid="stTable"] {
    background: #141c30 !important;
    border-radius: 12px !important;
    overflow: hidden !important;
}

/* Alert boxes */
.alert-success {
    background: rgba(0,201,167,0.1);
    border: 1px solid rgba(0,201,167,0.3);
    border-radius: 10px;
    padding: 14px 18px;
    color: #00c9a7;
    font-size: 13px;
    font-weight: 500;
    margin: 10px 0;
}

.alert-warning {
    background: rgba(240,165,0,0.1);
    border: 1px solid rgba(240,165,0,0.3);
    border-radius: 10px;
    padding: 14px 18px;
    color: #f5c842;
    font-size: 13px;
    font-weight: 500;
    margin: 10px 0;
}

.alert-info {
    background: rgba(59,110,248,0.1);
    border: 1px solid rgba(59,110,248,0.3);
    border-radius: 10px;
    padding: 14px 18px;
    color: #6b94ff;
    font-size: 13px;
    font-weight: 500;
    margin: 10px 0;
}

/* Quick query pills */
.quick-pill {
    display: inline-block;
    padding: 6px 14px;
    background: #1a2340;
    border: 1px solid rgba(59,110,248,0.25);
    border-radius: 20px;
    font-size: 12px;
    color: #8899bb;
    cursor: pointer;
    margin: 3px;
    font-family: 'Inter', sans-serif;
    transition: all 0.2s;
}

/* Dividers */
hr {
    border: none !important;
    border-top: 1px solid rgba(59,110,248,0.15) !important;
    margin: 20px 0 !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(59,110,248,0.3); border-radius: 3px; }

/* Sidebar radio */
[data-testid="stSidebar"] .stRadio label {
    color: #8899bb !important;
    font-size: 13px !important;
    font-weight: 500 !important;
}

/* Status indicators */
.status-live {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    color: #00c9a7;
    font-size: 12px;
    font-weight: 600;
}

.dot-live {
    width: 8px;
    height: 8px;
    background: #00c9a7;
    border-radius: 50%;
    box-shadow: 0 0 8px #00c9a7;
    animation: pulse-dot 2s infinite;
    display: inline-block;
}

@keyframes pulse-dot {
    0%, 100% { box-shadow: 0 0 4px #00c9a7; }
    50% { box-shadow: 0 0 12px #00c9a7; }
}

/* Judge profile box */
.judge-box {
    background: linear-gradient(135deg, rgba(240,165,0,0.08), rgba(249,115,22,0.08));
    border: 1px solid rgba(240,165,0,0.25);
    border-radius: 14px;
    padding: 20px;
}

/* Confidence bar */
.conf-bar {
    height: 6px;
    background: rgba(59,110,248,0.15);
    border-radius: 3px;
    overflow: hidden;
    margin: 4px 0;
}

.conf-fill {
    height: 100%;
    border-radius: 3px;
    background: linear-gradient(90deg, #00c9a7, #3b6ef8);
}

/* Timeline phases */
.timeline-phase {
    background: #1a2340;
    border: 1px solid rgba(59,110,248,0.2);
    border-radius: 10px;
    padding: 12px;
    text-align: center;
    flex: 1;
}

.timeline-arrow {
    color: #4a5a7a;
    font-size: 18px;
    display: flex;
    align-items: center;
}

/* Finance number */
.finance-number {
    font-size: 36px;
    font-weight: 900;
    letter-spacing: -2px;
    color: #f0a500;
}

/* Gradient text utility */
.gradient-gold {
    background: linear-gradient(135deg, #f0a500, #f5c842);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
</style>
"""
