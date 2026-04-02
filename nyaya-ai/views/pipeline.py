import streamlit as st
from agents.simulator import run_pipeline_simulation


def render_pipeline(case):
    if case is None:
        st.warning("No case selected. Please upload or select a case first.")
        return

    st.markdown(f"""
<div style='margin-bottom:24px'>
  <h1 style='font-size:28px;font-weight:900;letter-spacing:-1px;margin-bottom:6px'>
    🤖 <span style='background:linear-gradient(135deg,#f0a500,#f5c842);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text'>15-Agent Pipeline</span>
  </h1>
  <p style='color:#8899bb;font-size:14px'>Processing: <strong style='color:#f0f4ff'>{case['title']}</strong> · {case['pages']} pages</p>
</div>""", unsafe_allow_html=True)

    # Case brief
    type_colors = {"Criminal": "#f43f5e", "Labour": "#8b5cf6", "Civil": "#3b6ef8", "Financial Crime": "#f0a500"}
    tc = type_colors.get(case["case_type"], "#8899bb")

    st.markdown(f"""
<div class='case-header-card'>
  <div style='display:flex;gap:16px;flex-wrap:wrap;margin-bottom:12px'>
    <div><div style='font-size:10px;color:#4a5a7a;text-transform:uppercase;letter-spacing:1px'>Case Number</div>
         <div style='font-size:13px;font-weight:600;color:#f0f4ff'>{case['case_number']}</div></div>
    <div><div style='font-size:10px;color:#4a5a7a;text-transform:uppercase;letter-spacing:1px'>Court</div>
         <div style='font-size:13px;font-weight:600;color:#f0f4ff'>{case['court']}</div></div>
    <div><div style='font-size:10px;color:#4a5a7a;text-transform:uppercase;letter-spacing:1px'>Judge</div>
         <div style='font-size:13px;font-weight:600;color:#f0f4ff'>{case['judge']}</div></div>
    <div><div style='font-size:10px;color:#4a5a7a;text-transform:uppercase;letter-spacing:1px'>Date</div>
         <div style='font-size:13px;font-weight:600;color:#f0f4ff'>{case['date']}</div></div>
    <div><div style='font-size:10px;color:#4a5a7a;text-transform:uppercase;letter-spacing:1px'>Type</div>
         <div style='font-size:13px;font-weight:700;color:{tc}'>{case['case_type']}</div></div>
    <div><div style='font-size:10px;color:#4a5a7a;text-transform:uppercase;letter-spacing:1px'>Pages</div>
         <div style='font-size:13px;font-weight:600;color:#f0f4ff'>{case['pages']}</div></div>
  </div>
  <div style='font-size:18px;font-weight:800;color:#f0f4ff;letter-spacing:-0.3px'>{case['title']}</div>
</div>""", unsafe_allow_html=True)

    if not st.session_state.get("pipeline_done", False):
        col1, col2 = st.columns([2, 1])
        with col1:
            if st.button("🚀 Run All 15 Agents", use_container_width=True):
                with st.spinner(""):
                    success = run_pipeline_simulation(case)
                    if success:
                        st.session_state.pipeline_done = True
                        st.rerun()
        with col2:
            if st.button("⏭ Skip to Results", use_container_width=True):
                st.session_state.pipeline_done = True
                st.rerun()
    else:
        st.markdown("""
<div class='alert-success'>
  ✅ <strong>Pipeline Complete</strong> — All 15 agents finished. Case record is validated and ready.
</div>""", unsafe_allow_html=True)

        # Show agent summary table
        st.markdown("<br><div class='section-title'>📊 Agent Execution Summary</div>", unsafe_allow_html=True)

        from data.cases import AGENT_DEFINITIONS
        agent_data = []
        for a in AGENT_DEFINITIONS:
            conf = 94 - (a["id"] % 7)  # slight variation
            agent_data.append({
                "Agent": f"{a['icon']} {a['name']}",
                "Layer": a["layer"],
                "Status": "✅ Done",
                "Confidence": f"{conf}%",
                "Outputs": len(a["outputs"])
            })

        import pandas as pd
        df = pd.DataFrame(agent_data)
        st.dataframe(df, use_container_width=True, hide_index=True)

        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            if st.button("🏛️ View Dashboard", use_container_width=True):
                st.session_state.current_view = "Dashboard"
                st.rerun()
        with col2:
            if st.button("💬 Query Interface", use_container_width=True):
                st.session_state.current_view = "NL Query"
                st.rerun()
        with col3:
            if st.button("💡 Recommendations", use_container_width=True):
                st.session_state.current_view = "Recommendations"
                st.rerun()
        with col4:
            if st.button("₹ Finance Portal", use_container_width=True):
                st.session_state.current_view = "Finance"
                st.rerun()
