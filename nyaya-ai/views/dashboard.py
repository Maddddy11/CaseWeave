import streamlit as st
import plotly.graph_objects as go


def render_dashboard(case):
    if case is None:
        st.warning("No case selected. Please go to Case Upload and select a case first.")
        return

    st.markdown(f"""
<div style='margin-bottom:24px'>
  <h1 style='font-size:28px;font-weight:900;letter-spacing:-1px;margin-bottom:6px'>
    🏛️ <span style='background:linear-gradient(135deg,#f0a500,#f5c842);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text'>Lawyer Dashboard</span>
  </h1>
  <p style='color:#8899bb;font-size:14px'>Full structured case card — one screen replaces {case['pages']} pages</p>
</div>""", unsafe_allow_html=True)

    # Case Header
    type_colors = {"Criminal": "#f43f5e", "Labour": "#8b5cf6", "Civil": "#3b6ef8", "Financial Crime": "#f0a500"}
    tc = type_colors.get(case["case_type"], "#8899bb")
    outcome_color = "#00c9a7" if "Allowed" in case["outcome"] or "Acquit" in case["outcome"] else "#f43f5e"

    st.markdown(f"""
<div class='case-header-card'>
  <div style='display:flex;gap:12px;flex-wrap:wrap;margin-bottom:14px;align-items:center'>
    <span class='badge badge-{case["case_type"].lower().replace(" ", "")}'>{case["case_type"]}</span>
    <span class='badge badge-teal'>{case["status"]}</span>
    <span style='background:rgba(0,201,167,0.15);color:{outcome_color};border:1px solid {outcome_color}44;
          padding:3px 10px;border-radius:20px;font-size:11px;font-weight:700'>{case["outcome"]}</span>
    <span style='font-size:12px;color:#4a5a7a;margin-left:auto'>Dispatch Confidence: 
          <strong style='color:#f0a500'>{case["dispatch_confidence"]}%</strong></span>
  </div>
  <div style='font-size:22px;font-weight:900;color:#f0f4ff;letter-spacing:-0.5px;margin-bottom:12px'>{case["title"]}</div>
  <div style='display:flex;gap:24px;flex-wrap:wrap'>
    <div><span style='font-size:10px;color:#4a5a7a;text-transform:uppercase;letter-spacing:1px'>Case No.</span>
         <div style='font-size:13px;font-weight:600;color:#d0d8f0'>{case["case_number"]}</div></div>
    <div><span style='font-size:10px;color:#4a5a7a;text-transform:uppercase;letter-spacing:1px'>Court</span>
         <div style='font-size:13px;font-weight:600;color:#d0d8f0'>{case["court"]}</div></div>
    <div><span style='font-size:10px;color:#4a5a7a;text-transform:uppercase;letter-spacing:1px'>Judge</span>
         <div style='font-size:13px;font-weight:600;color:#d0d8f0'>{case["judge"]}</div></div>
    <div><span style='font-size:10px;color:#4a5a7a;text-transform:uppercase;letter-spacing:1px'>Decided</span>
         <div style='font-size:13px;font-weight:600;color:#d0d8f0'>{case["date"]}</div></div>
  </div>
</div>""", unsafe_allow_html=True)

    # Core Issue
    st.markdown("<div class='section-title'>⚖️ Core Legal Issue</div>", unsafe_allow_html=True)
    st.markdown(f"""
<div class='nyaya-card' style='border-left:4px solid #f0a500;background:rgba(240,165,0,0.05)'>
  <div style='font-size:14px;line-height:1.7;color:#f0f4ff'>{case["issue"]}</div>
</div>""", unsafe_allow_html=True)

    # Arguments
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-title'>🧑‍⚖️ Petitioner Arguments</div>", unsafe_allow_html=True)
        for arg in case["petitioner_args"]:
            st.markdown(f"<div class='arg-item'>• {arg}</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='section-title'>🏛️ Respondent Arguments</div>", unsafe_allow_html=True)
        for arg in case["respondent_args"]:
            st.markdown(f"<div class='arg-item respondent'>• {arg}</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Sections of Law
    st.markdown("<div class='section-title'>📜 Sections of Law Cited</div>", unsafe_allow_html=True)
    st.markdown("<div style='margin-bottom:16px'>", unsafe_allow_html=True)
    for s in case["sections"]:
        relied = s.get("relied_by_court", False)
        tag_class = "law-tag relied" if relied else "law-tag"
        relied_label = " ✓ Relied" if relied else ""
        st.markdown(
            f"<span class='{tag_class}'>{s['code']} — {s['title']}{relied_label}</span>",
            unsafe_allow_html=True
        )
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("""
<div class='alert-info'>
  🟢 <strong>Green tags</strong> = relied upon by court in final order &nbsp;|&nbsp; ⬜ <strong>Grey tags</strong> = cited by parties only
</div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Precedents
    st.markdown("<div class='section-title'>📚 Cited Precedents</div>", unsafe_allow_html=True)
    treatment_colors = {"Followed": "#00c9a7", "Distinguished": "#f0a500", "Overruled": "#f43f5e"}
    for p in case["precedents"]:
        tc2 = treatment_colors.get(p["treatment"], "#8899bb")
        st.markdown(f"""
<div class='precedent-card'>
  <div style='display:flex;align-items:flex-start;gap:12px'>
    <div style='font-size:24px;flex-shrink:0;margin-top:2px'>📖</div>
    <div style='flex:1'>
      <div class='precedent-name'>{p["name"]}</div>
      <div class='precedent-citation'>{p["citation"]}</div>
      <span style='background:{tc2}22;color:{tc2};border:1px solid {tc2}44;
            padding:2px 8px;border-radius:4px;font-size:11px;font-weight:700;margin-bottom:6px;display:inline-block'>{p["treatment"]}</span>
      &nbsp;<span style='font-size:11px;color:#8899bb'>Relevance: <strong style='color:{tc2}'>{p["relevance"]}%</strong></span>
      <div class='precedent-desc'>{p["desc"]}</div>
    </div>
  </div>
</div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Court Reasoning + Judge Profile side by side
    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown("<div class='section-title'>🧠 Court's Reasoning</div>", unsafe_allow_html=True)
        st.markdown(f"""
<div class='arg-item reasoning' style='font-size:13px;line-height:1.7;padding:16px'>
  {case["reasoning"]}
</div>""", unsafe_allow_html=True)

        st.markdown("<br><div class='section-title'>⚖️ Final Decision</div>", unsafe_allow_html=True)
        dcolor = "#00c9a7" if "Allowed" in case["outcome"] or "upheld" in case["decision"].lower() else "#f43f5e"
        st.markdown(f"""
<div style='background:rgba(0,201,167,0.06);border:1px solid {dcolor}44;border-left:4px solid {dcolor};
     border-radius:10px;padding:16px;font-size:13px;line-height:1.7;color:#f0f4ff'>
  {case["decision"]}
</div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='section-title'>👨‍⚖️ Judge Profile</div>", unsafe_allow_html=True)
        jp = case["judge_profile"]

        # Donut chart for petitioner win rate
        fig = go.Figure(go.Pie(
            values=[jp["petitioner_win_rate"], 100 - jp["petitioner_win_rate"]],
            hole=0.72,
            marker_colors=["#f0a500", "#1a2340"],
            textinfo="none",
            hoverinfo="skip",
        ))
        fig.update_layout(
            showlegend=False,
            margin=dict(l=0, r=0, t=0, b=0),
            height=130,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            annotations=[dict(
                text=f"<b>{jp['petitioner_win_rate']}%</b>",
                x=0.5, y=0.5, showarrow=False,
                font=dict(size=20, color="#f0a500", family="Inter")
            )]
        )

        st.markdown("<div class='judge-box'>", unsafe_allow_html=True)
        st.markdown(f"""
<div style='font-size:16px;font-weight:800;color:#f0f4ff;margin-bottom:2px'>{jp['name']}</div>
<div style='font-size:12px;color:#8899bb;margin-bottom:10px'>{jp['court']} · {jp['years_on_bench']} years on bench</div>""",
                    unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown(f"""
<div style='text-align:center;font-size:11px;color:#8899bb;margin-top:-10px;margin-bottom:10px'>Petitioner Win Rate</div>
<div style='display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px'>
  <div style='text-align:center'><div style='font-size:18px;font-weight:800;color:#00c9a7'>{jp['bail_grant_rate']}%</div>
    <div style='font-size:10px;color:#8899bb'>Bail Rate</div></div>
  <div style='text-align:center'><div style='font-size:18px;font-weight:800;color:#3b6ef8'>{jp['precedent_adherence']}%</div>
    <div style='font-size:10px;color:#8899bb'>Precedent Adherence</div></div>
  <div style='text-align:center'><div style='font-size:18px;font-weight:800;color:#8b5cf6'>{jp['rationality_score']}</div>
    <div style='font-size:10px;color:#8899bb'>Rationality Score</div></div>
</div>
<div style='margin-top:12px;padding-top:10px;border-top:1px solid rgba(59,110,248,0.15);
     font-size:12px;color:#8899bb;line-height:1.5'><strong style='color:#f0a500'>Style: </strong>{jp['style']}</div>
<div style='font-size:12px;color:#8899bb;margin-top:6px'>
  📋 {jp['similar_cases_decided']} similar cases · ⏱ Avg {jp['avg_judgment_days']} days to judgment</div>""",
                    unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
