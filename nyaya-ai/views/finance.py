import streamlit as st
import plotly.graph_objects as go


def render_finance(case):
    if case is None:
        st.warning("No case selected. Please go to Case Upload first.")
        return

    fin = case["finance"]

    st.markdown(f"""
<div style='margin-bottom:24px'>
  <h1 style='font-size:28px;font-weight:900;letter-spacing:-1px;margin-bottom:6px'>
    ₹ <span style='background:linear-gradient(135deg,#f0a500,#f5c842);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text'>Finance & Timeline Portal</span>
  </h1>
  <p style='color:#8899bb;font-size:14px'>Litigation cost estimation, timeline, and settle-vs-fight recommendation for <strong style='color:#f0f4ff'>{case['title']}</strong></p>
</div>""", unsafe_allow_html=True)

    # Verdict box
    verdict = fin["verdict"]
    verdict_class = {"Fight": "verdict-fight", "Negotiate": "verdict-negotiate", "Settle": "verdict-settle"}[verdict]
    verdict_icons = {"Fight": "⚔️", "Negotiate": "🤝", "Settle": "🕊️"}
    st.markdown(f"""
<div class='{verdict_class} verdict-box'>
  {verdict_icons[verdict]} AI Recommendation: {verdict.upper()}
</div>
<div style='background:#141c30;border:1px solid rgba(59,110,248,0.2);border-radius:10px;
     padding:16px;margin-bottom:24px;font-size:13px;color:#d0d8f0;line-height:1.7'>
  💡 <strong style='color:#f0a500'>Finance Manager Agent: </strong>{fin['verdict_reason']}
</div>""", unsafe_allow_html=True)

    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    metrics = [
        ("Total Cost (Min)", f"₹{fin['total_min']:,.0f}", "#00c9a7"),
        ("Total Cost (Max)", f"₹{fin['total_max']:,.0f}", "#f43f5e"),
        ("Expected Hearings", str(fin["estimated_hearings"]), "#3b6ef8"),
        ("Timeline", f"{fin['timeline_months']} months", "#8b5cf6"),
    ]
    for col, (label, value, color) in zip([col1, col2, col3, col4], metrics):
        with col:
            st.markdown(f"""
<div class='stat-card'>
  <div class='stat-value' style='color:{color};font-size:22px'>{value}</div>
  <div class='stat-label'>{label}</div>
</div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_left, col_right = st.columns([3, 2])

    with col_left:
        # Cost breakdown chart
        st.markdown("<div class='section-title'>💰 Cost Breakdown</div>", unsafe_allow_html=True)

        categories = ["Court Fees", "Trial Advocate", "Appeal Advocate", "Documents", "Miscellaneous"]
        values = [
            fin["court_fees"],
            fin["advocate_fees_trial"],
            fin["advocate_fees_appeal"],
            fin["document_costs"],
            fin["miscellaneous"],
        ]
        colors = ["#3b6ef8", "#f0a500", "#8b5cf6", "#00c9a7", "#f97316"]

        fig = go.Figure(go.Bar(
            x=[f"₹{v:,.0f}" for v in values],
            y=categories,
            orientation='h',
            marker=dict(
                color=colors,
                opacity=0.85,
                line=dict(width=0)
            ),
            text=[f"₹{v:,.0f}" for v in values],
            textposition='outside',
            textfont=dict(color='#8899bb', size=11, family='Inter'),
        ))
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(showgrid=False, showticklabels=False, zeroline=False),
            yaxis=dict(tickfont=dict(color='#8899bb', size=12, family='Inter'), gridcolor='rgba(59,110,248,0.1)'),
            height=280,
            margin=dict(l=10, r=80, t=10, b=10),
            bargap=0.35,
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

        # Detailed rows
        st.markdown("<div class='section-title'>📋 Detailed Cost Table</div>", unsafe_allow_html=True)
        for cat, val, color in zip(categories, values, colors):
            pct = int(val / fin["total_max"] * 100)
            st.markdown(f"""
<div style='display:flex;align-items:center;gap:12px;padding:10px;background:#1a2340;
     border-radius:8px;margin-bottom:6px'>
  <div style='width:10px;height:10px;border-radius:50%;background:{color};flex-shrink:0'></div>
  <div style='flex:1;font-size:13px;color:#d0d8f0'>{cat}</div>
  <div style='width:120px'>
    <div style='height:4px;background:#0a0e1a;border-radius:2px;overflow:hidden'>
      <div style='height:100%;width:{pct}%;background:{color};border-radius:2px'></div>
    </div>
  </div>
  <div style='font-size:13px;font-weight:700;color:#f0f4ff;min-width:80px;text-align:right'>₹{val:,.0f}</div>
</div>""", unsafe_allow_html=True)

        total_range = f"₹{fin['total_min']:,.0f} – ₹{fin['total_max']:,.0f}"
        st.markdown(f"""
<div style='display:flex;align-items:center;gap:12px;padding:12px;
     background:rgba(240,165,0,0.08);border:1px solid rgba(240,165,0,0.3);
     border-radius:8px;margin-top:8px'>
  <div style='flex:1;font-size:14px;font-weight:700;color:#f0a500'>Total Estimated Cost</div>
  <div style='font-size:16px;font-weight:800;color:#f0a500'>{total_range}</div>
</div>""", unsafe_allow_html=True)

    with col_right:
        # Timeline
        st.markdown("<div class='section-title'>📅 Litigation Timeline</div>", unsafe_allow_html=True)
        phase_colors = ["#3b6ef8", "#8b5cf6", "#f0a500", "#00c9a7"]
        for i, (phase, color) in enumerate(zip(fin["phases"], phase_colors)):
            connector = "↓" if i < len(fin["phases"]) - 1 else ""
            st.markdown(f"""
<div style='background:#1a2340;border:1px solid rgba(59,110,248,0.2);border-left:4px solid {color};
     border-radius:10px;padding:14px;margin-bottom:4px'>
  <div style='font-size:10px;font-weight:700;color:{color};text-transform:uppercase;letter-spacing:1px;margin-bottom:3px'>
    Phase {i+1} of {len(fin['phases'])}</div>
  <div style='font-size:14px;font-weight:700;color:#f0f4ff;margin-bottom:2px'>{phase['name']}</div>
  <div style='font-size:13px;color:#00c9a7;font-weight:600'>⏱ {phase['duration']}</div>
</div>
{'<div style="text-align:center;color:#4a5a7a;font-size:18px;line-height:1">↓</div>' if connector else ''}""",
                        unsafe_allow_html=True)

        # Hearing calendar estimate
        st.markdown("<br><div class='section-title'>🗓️ Hearing Estimate</div>", unsafe_allow_html=True)
        st.markdown(f"""
<div class='nyaya-card' style='text-align:center'>
  <div style='font-size:40px;font-weight:900;color:#3b6ef8;letter-spacing:-2px'>{fin['estimated_hearings']}</div>
  <div style='font-size:13px;color:#8899bb;margin-bottom:12px'>Estimated Hearings</div>
  <div style='font-size:13px;color:#4a5a7a'>{fin['timeline_months']} months total<br>
    Avg {round(fin['timeline_months'] * 30 / fin['estimated_hearings'], 1)} days between hearings</div>
</div>""", unsafe_allow_html=True)

        # Win probability gauge
        st.markdown("<div class='section-title'>🎯 Win Probability</div>", unsafe_allow_html=True)
        jp = case["judge_profile"]
        win_prob = jp["petitioner_win_rate"]

        fig2 = go.Figure(go.Indicator(
            mode="gauge+number",
            value=win_prob,
            number=dict(suffix="%", font=dict(size=28, color="#f0a500", family="Inter")),
            gauge=dict(
                axis=dict(range=[0, 100], tickcolor="#4a5a7a", tickfont=dict(color="#4a5a7a", size=9)),
                bar=dict(color="#f0a500", thickness=0.25),
                bgcolor="rgba(0,0,0,0)",
                bordercolor="rgba(59,110,248,0.2)",
                steps=[
                    dict(range=[0, 40], color="rgba(244,63,94,0.15)"),
                    dict(range=[40, 65], color="rgba(240,165,0,0.15)"),
                    dict(range=[65, 100], color="rgba(0,201,167,0.15)"),
                ],
                threshold=dict(line=dict(color="#f0a500", width=3), thickness=0.75, value=win_prob)
            )
        ))
        fig2.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            height=180,
            margin=dict(l=20, r=20, t=20, b=0),
            font=dict(family='Inter', color='#8899bb'),
        )
        st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})
        st.markdown(f"""
<div style='text-align:center;font-size:12px;color:#8899bb;margin-top:-10px'>
  Based on judge's historical win rate in similar cases
</div>""", unsafe_allow_html=True)
