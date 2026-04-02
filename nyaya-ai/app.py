import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from data.styles import GLOBAL_CSS
from data.cases import SAMPLE_CASES, CORPUS_STATS
from views.upload import render_upload
from views.pipeline import render_pipeline
from views.dashboard import render_dashboard
from views.query import render_query
from views.recommend import render_recommendations
from views.finance import render_finance
from views.validation import render_validation

# ─── Page config ───────────────────────────────────────────────
st.set_page_config(
    page_title="NyayaAI — Indian Legal Intelligence",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Inject CSS ────────────────────────────────────────────────
st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

# ─── Session state defaults ────────────────────────────────────
if "current_view" not in st.session_state:
    st.session_state.current_view = "Case Upload"
if "selected_case" not in st.session_state:
    st.session_state.selected_case = None
if "pipeline_done" not in st.session_state:
    st.session_state.pipeline_done = False

# ─── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
<div class='brand-header'>
  <span style='font-size:28px;filter:drop-shadow(0 0 8px rgba(240,165,0,0.6))'>⚖️</span>
  <div>
    <div class='brand-name'>NyayaAI</div>
    <div style='font-size:10px;color:#4a5a7a;font-weight:600;letter-spacing:1.5px;text-transform:uppercase'>Legal Intelligence</div>
  </div>
</div>""", unsafe_allow_html=True)

    # Active case indicator
    if st.session_state.selected_case:
        case = st.session_state.selected_case
        tc_map = {"Criminal": "#f43f5e", "Labour": "#8b5cf6", "Civil": "#3b6ef8", "Financial Crime": "#f0a500"}
        tc = tc_map.get(case["case_type"], "#8899bb")
        st.markdown(f"""
<div style='background:#141c30;border:1px solid rgba(59,110,248,0.2);border-left:3px solid {tc};
     border-radius:8px;padding:10px 12px;margin-bottom:16px'>
  <div style='font-size:10px;color:#4a5a7a;text-transform:uppercase;letter-spacing:0.8px;margin-bottom:3px'>Active Case</div>
  <div style='font-size:12px;font-weight:700;color:#f0f4ff;line-height:1.3'>{case['title'][:45]}...</div>
  <div style='font-size:11px;color:{tc};margin-top:3px'>{case['case_type']}</div>
  {'<div style="font-size:11px;color:#00c9a7;margin-top:3px">✅ Pipeline complete</div>' if st.session_state.pipeline_done else ''}
</div>""", unsafe_allow_html=True)

    st.markdown("""
<div style='font-size:10px;color:#4a5a7a;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;
     padding:8px 4px 4px;'>📋 PLATFORM</div>""", unsafe_allow_html=True)

    nav_items = [
        ("📂", "Case Upload", "Upload & ingest judgment"),
        ("🤖", "Agent Pipeline", "15-agent processing"),
        ("🏛️", "Lawyer Dashboard", "Full structured case card"),
        ("💬", "NL Query", "Ask about any case"),
        ("💡", "Recommendations", "Precedents & strategy"),
        ("₹", "Finance Portal", "Cost & timeline"),
    ]

    st.markdown("""
<div style='font-size:10px;color:#4a5a7a;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;
     padding:16px 4px 4px;'>🛡️ QUALITY</div>""", unsafe_allow_html=True)

    nav_items_quality = [
        ("✅", "Validation & Bias", "Quality & audit"),
    ]

    all_nav = nav_items + nav_items_quality
    view_labels = [item[1] for item in all_nav]
    current_idx = view_labels.index(st.session_state.current_view) if st.session_state.current_view in view_labels else 0

    selected = st.radio(
        "Navigation",
        view_labels,
        index=current_idx,
        label_visibility="collapsed",
    )

    if selected != st.session_state.current_view:
        st.session_state.current_view = selected
        st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("---")

    # System status
    st.markdown(f"""
<div>
  <div style='display:flex;align-items:center;gap:6px;margin-bottom:4px'>
    <span class='dot-live'></span>
    <span style='font-size:12px;font-weight:600;color:#00c9a7'>15 Agents Active</span>
  </div>
  <div style='font-size:11px;color:#4a5a7a'>Corpus: {CORPUS_STATS['total_cases']:,} judgments</div>
  <div style='font-size:11px;color:#4a5a7a'>Processed today: {CORPUS_STATS['processed_today']}</div>
  <div style='font-size:11px;color:#4a5a7a'>Avg time: {CORPUS_STATS['avg_processing_time_sec']}s/case</div>
  <div style='font-size:11px;color:#f0a500;margin-top:4px'>Review queue: {CORPUS_STATS['human_review_queue']} cases</div>
</div>""", unsafe_allow_html=True)

    st.markdown("""
<div style='margin-top:16px;padding:10px;background:#141c30;border:1px solid rgba(59,110,248,0.15);border-radius:8px'>
  <div style='font-size:10px;color:#4a5a7a;text-transform:uppercase;letter-spacing:1px;margin-bottom:6px'>Courts Covered</div>
  <div style='font-size:11px;color:#8899bb;line-height:1.6'>Supreme Court · Delhi HC<br>Bombay HC · Calcutta HC<br>Madras HC · Allahabad HC</div>
</div>""", unsafe_allow_html=True)

# ─── Main router ───────────────────────────────────────────────
view = st.session_state.current_view
case = st.session_state.selected_case

if view == "Case Upload":
    render_upload(SAMPLE_CASES)

elif view == "Agent Pipeline":
    render_pipeline(case)

elif view == "Lawyer Dashboard":
    if case is None:
        st.info("👈 Please upload or select a case from **Case Upload** first.")
        render_upload(SAMPLE_CASES)
    else:
        render_dashboard(case)

elif view == "NL Query":
    render_query(SAMPLE_CASES)

elif view == "Recommendations":
    if case is None:
        st.info("👈 Please select a case from **Case Upload** first.")
    else:
        render_recommendations(case)

elif view == "Finance Portal":
    if case is None:
        st.info("👈 Please select a case from **Case Upload** first.")
    else:
        render_finance(case)

elif view == "Validation & Bias":
    if case is None:
        st.info("👈 Please select a case from **Case Upload** first.")
    else:
        render_validation(case)
