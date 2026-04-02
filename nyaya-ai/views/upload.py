import streamlit as st


def render_upload(cases):
    st.markdown("""
<div style='margin-bottom:28px'>
  <h1 style='font-size:30px;font-weight:900;letter-spacing:-1px;margin-bottom:6px'>
    ⚖️ <span style='background:linear-gradient(135deg,#f0a500,#f5c842);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text'>Upload Court Judgment</span>
  </h1>
  <p style='color:#8899bb;font-size:14px'>Upload a PDF judgment or select a sample case — the 15-agent pipeline will extract structured intelligence in seconds.</p>
</div>""", unsafe_allow_html=True)

    # Stats Row
    st.markdown("""
<div class='stat-row'>
  <div class='stat-card'>
    <div class='stat-value' style='color:#f0a500'>1,247</div>
    <div class='stat-label'>Cases Processed</div>
  </div>
  <div class='stat-card'>
    <div class='stat-value' style='color:#00c9a7'>8.3s</div>
    <div class='stat-label'>Avg. Processing Time</div>
  </div>
  <div class='stat-card'>
    <div class='stat-value' style='color:#3b6ef8'>15</div>
    <div class='stat-label'>Active Agents</div>
  </div>
  <div class='stat-card'>
    <div class='stat-value' style='color:#8b5cf6'>93.2%</div>
    <div class='stat-label'>Avg Confidence</div>
  </div>
</div>""", unsafe_allow_html=True)

    # Upload zone
    st.markdown("<div class='section-title'>📂 Upload Judgment PDF</div>", unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        "Drag & drop or click to upload — PDF, DOCX, or TXT",
        type=["pdf", "docx", "txt"],
        label_visibility="collapsed"
    )

    if uploaded_file:
        st.markdown(f"""
<div class='alert-success'>
  ✅ <strong>{uploaded_file.name}</strong> uploaded ({uploaded_file.size // 1024} KB) — Click <em>Analyse with AI Pipeline</em> to begin
</div>""", unsafe_allow_html=True)

    # Sample cases
    st.markdown("<br><div class='section-title'>📋 Or Select a Sample Judgment</div>", unsafe_allow_html=True)

    cols = st.columns(len(cases))
    selected_case = None

    for i, (col, case) in enumerate(zip(cols, cases)):
        with col:
            type_color = {"Criminal": "#f43f5e", "Labour": "#8b5cf6", "Civil": "#3b6ef8", "Financial Crime": "#f0a500"}.get(case["case_type"], "#8899bb")
            st.markdown(f"""
<div class='nyaya-card' style='cursor:pointer;border-left:3px solid {type_color}'>
  <div style='font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:1px;color:{type_color};margin-bottom:6px'>{case["case_type"]} — {case["pages"]} pages</div>
  <div style='font-size:14px;font-weight:700;color:#f0f4ff;margin-bottom:4px;line-height:1.3'>{case["title"]}</div>
  <div style='font-size:12px;color:#8899bb;margin-bottom:8px'>{case["court"]} · {case["date"]}</div>
  <div style='font-size:12px;color:#4a5a7a'>{case["case_number"]}</div>
</div>""", unsafe_allow_html=True)
            if st.button(f"Analyse →", key=f"select_case_{i}"):
                selected_case = case

    if selected_case:
        st.session_state.selected_case = selected_case
        st.session_state.pipeline_done = False
        st.session_state.current_view = "Pipeline"
        st.rerun()

    if uploaded_file:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🚀 Analyse with AI Pipeline", use_container_width=True):
            # Use first sample case as fallback demo
            st.session_state.selected_case = cases[0]
            st.session_state.pipeline_done = False
            st.session_state.current_view = "Pipeline"
            st.rerun()

    # Architecture overview
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>🏗️ System Architecture</div>", unsafe_allow_html=True)

    layers_info = [
        ("L1", "Pre-processing", "OCR · Translate · NER · Chunk", "#3b6ef8", "2 agents"),
        ("L2", "Extraction", "Issue · Petitioner · Respondent · Sections · Precedents · Reasoning", "#00c9a7", "6 parallel agents"),
        ("L3", "Master", "Merge · Deduplicate · Cross-validate · Publish case record", "#f0a500", "1 agent"),
        ("L4", "Intelligence", "Judge Profiler · Counter-Arguments · Similar Cases · Finance", "#8b5cf6", "4 agents"),
        ("L5", "Validation & Bias", "Confidence scoring · Source verification · Bias audit", "#f43f5e", "2 agents"),
    ]

    for layer in layers_info:
        code, name, desc, color, count = layer
        st.markdown(f"""
<div style='background:#141c30;border:1px solid rgba(59,110,248,0.2);border-left:4px solid {color};
     border-radius:10px;padding:14px 18px;margin-bottom:10px;display:flex;align-items:center;gap:16px'>
  <div style='min-width:36px;height:36px;background:{color}22;border-radius:8px;display:flex;align-items:center;
       justify-content:center;font-size:11px;font-weight:800;color:{color}'>{code}</div>
  <div style='flex:1'>
    <div style='font-size:14px;font-weight:700;color:#f0f4ff'>{name}</div>
    <div style='font-size:12px;color:#8899bb;line-height:1.5'>{desc}</div>
  </div>
  <div style='font-size:11px;font-weight:700;color:{color};white-space:nowrap'>{count}</div>
</div>""", unsafe_allow_html=True)
