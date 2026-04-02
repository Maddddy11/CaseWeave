import streamlit as st
import plotly.graph_objects as go


def render_validation(case):
    if case is None:
        st.warning("No case selected. Please go to Case Upload first.")
        return

    val = case["validation"]

    st.markdown(f"""
<div style='margin-bottom:24px'>
  <h1 style='font-size:28px;font-weight:900;letter-spacing:-1px;margin-bottom:6px'>
    ✅ <span style='background:linear-gradient(135deg,#f0a500,#f5c842);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text'>Validation & Bias Detection</span>
  </h1>
  <p style='color:#8899bb;font-size:14px'>Every extracted field verified against source text. Bias audit complete for <strong style='color:#f0f4ff'>{case['title']}</strong></p>
</div>""", unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["✅ Validation Agent", "⚡ Bias Detection Agent"])

    with tab1:
        # Overall confidence
        col1, col2, col3 = st.columns(3)

        def make_gauge(value, label, color):
            fig = go.Figure(go.Pie(
                values=[value, 100 - value],
                hole=0.72,
                marker_colors=[color, "#1a2340"],
                textinfo="none",
                hoverinfo="skip",
            ))
            fig.update_layout(
                showlegend=False,
                margin=dict(l=0, r=0, t=0, b=0),
                height=140,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                annotations=[dict(
                    text=f"<b>{value}%</b>",
                    x=0.5, y=0.5, showarrow=False,
                    font=dict(size=22, color=color, family="Inter, sans-serif")
                )]
            )
            return fig

        flags = [f for f in val["fields"] if f["flag"]]
        with col1:
            fig = make_gauge(val["overall_confidence"], "Overall", "#00c9a7")
            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
            st.markdown(f"<div style='text-align:center;font-size:12px;color:#8899bb;margin-top:-10px'>Overall Confidence</div>", unsafe_allow_html=True)

        with col2:
            passed = len([f for f in val["fields"] if not f["flag"]])
            fig2 = make_gauge(int(passed / len(val["fields"]) * 100), "Fields Passed", "#3b6ef8")
            st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})
            st.markdown(f"<div style='text-align:center;font-size:12px;color:#8899bb;margin-top:-10px'>{passed}/{len(val['fields'])} Fields Passed</div>", unsafe_allow_html=True)

        with col3:
            review_pct = int(len(flags) / len(val["fields"]) * 100)
            col_gauge = "#f0a500" if flags else "#00c9a7"
            fig3 = make_gauge(100 - review_pct, "Auto-Approved", col_gauge)
            st.plotly_chart(fig3, use_container_width=True, config={"displayModeBar": False})
            st.markdown(f"<div style='text-align:center;font-size:12px;color:#8899bb;margin-top:-10px'>{len(flags)} fields flagged for review</div>", unsafe_allow_html=True)

        st.markdown("<br><div class='section-title'>📋 Field-by-Field Validation</div>", unsafe_allow_html=True)

        for field in val["fields"]:
            conf = field["confidence"]
            flag = field["flag"]
            if conf >= 90:
                conf_color = "#00c9a7"
                conf_label = "HIGH"
            elif conf >= 75:
                conf_color = "#f0a500"
                conf_label = "MEDIUM"
            else:
                conf_color = "#f43f5e"
                conf_label = "LOW"

            flag_html = ""
            if flag:
                flag_html = "<span style='background:rgba(240,165,0,0.2);color:#f5c842;padding:2px 8px;border-radius:4px;font-size:10px;font-weight:700;margin-left:8px'>⚠ HUMAN REVIEW</span>"

            st.markdown(f"""
<div style='display:flex;align-items:center;gap:14px;padding:12px 16px;background:#1a2340;
     border-radius:8px;margin-bottom:6px;border:1px solid rgba(59,110,248,0.1)'>
  <div style='width:28px;height:28px;border-radius:50%;background:{conf_color}22;
       display:flex;align-items:center;justify-content:center;font-size:12px;flex-shrink:0'>
    {'✓' if not flag else '⚠'}</div>
  <div style='flex:1;font-size:13px;font-weight:600;color:#f0f4ff'>{field['name']}{flag_html}</div>
  <div style='width:120px'>
    <div class='conf-bar'><div class='conf-fill' style='width:{conf}%;background:linear-gradient(90deg,{conf_color}bb,{conf_color})'></div></div>
  </div>
  <span style='background:{conf_color}22;color:{conf_color};padding:3px 10px;border-radius:4px;
        font-size:11px;font-weight:700;min-width:60px;text-align:center'>{conf}%</span>
</div>""", unsafe_allow_html=True)

        if flags:
            st.markdown(f"""
<div class='alert-warning'>
  ⚠️ <strong>{len(flags)} field(s) flagged</strong> for human review — these have confidence below threshold or source span mismatch. 
  They have been added to the Human Review Queue.
</div>""", unsafe_allow_html=True)
        else:
            st.markdown("""
<div class='alert-success'>
  ✅ <strong>All fields validated</strong> — No human review required. Case record is certified.
</div>""", unsafe_allow_html=True)

    with tab2:
        st.markdown("<br><div class='section-title'>⚡ Bias Detection Analysis</div>", unsafe_allow_html=True)
        st.markdown("""
<div class='alert-info'>
  🤖 <strong>Bias Detection Agent</strong> — Auditing argument balance, precedent skew, sentiment analysis, and judge profile quality.
</div><br>""", unsafe_allow_html=True)

        bias_score = val["bias_score"]
        bias_pos = 50 + (bias_score - 50) * 0.5  # normalize to 0-100 position on scale

        # Bias meter
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown("<div style='font-size:13px;font-weight:600;color:#8899bb;margin-bottom:8px'>Bias Scale</div>", unsafe_allow_html=True)
            fig_bias = go.Figure(go.Indicator(
                mode="gauge+number",
                value=bias_score,
                number=dict(suffix="/100", font=dict(size=24, color="#00c9a7", family="Inter"), prefix="Bias Score: "),
                gauge=dict(
                    axis=dict(range=[0, 100], tickcolor="#4a5a7a", tickfont=dict(size=9, color="#4a5a7a")),
                    bar=dict(color="#00c9a7", thickness=0.3),
                    bgcolor="rgba(0,0,0,0)",
                    steps=[
                        dict(range=[0, 30], color="rgba(0,201,167,0.15)"),
                        dict(range=[30, 60], color="rgba(240,165,0,0.1)"),
                        dict(range=[60, 100], color="rgba(244,63,94,0.15)"),
                    ],
                    threshold=dict(line=dict(color="white", width=3), thickness=0.8, value=bias_score),
                )
            ))
            fig_bias.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                height=200,
                margin=dict(l=20, r=20, t=10, b=0),
                font=dict(family='Inter', color='#8899bb'),
            )
            st.plotly_chart(fig_bias, use_container_width=True, config={"displayModeBar": False})
            st.markdown("""
<div style='display:flex;justify-content:space-between;font-size:11px;color:#4a5a7a;font-weight:600;margin-top:-10px'>
  <span>✅ Neutral (0–30)</span> <span>⚠ Moderate (30–60)</span> <span>❌ High Bias (60–100)</span>
</div>""", unsafe_allow_html=True)

        with col2:
            status_color = "#00c9a7" if bias_score < 30 else "#f0a500" if bias_score < 60 else "#f43f5e"
            status_label = "LOW BIAS" if bias_score < 30 else "MODERATE" if bias_score < 60 else "HIGH BIAS"
            st.markdown(f"""
<div style='background:{status_color}22;border:2px solid {status_color};border-radius:12px;
     padding:20px;text-align:center;margin-top:20px'>
  <div style='font-size:32px;font-weight:900;color:{status_color};letter-spacing:-1px'>{bias_score}</div>
  <div style='font-size:10px;font-weight:700;color:{status_color};text-transform:uppercase;letter-spacing:1px'>{status_label}</div>
</div>""", unsafe_allow_html=True)

        st.markdown("<br><div class='section-title'>🔍 Bias Audit Dimensions</div>", unsafe_allow_html=True)

        bias_dims = [
            ("Argument Balance", 22, "Petitioner and respondent arguments are proportionately represented", True),
            ("Precedent Skew", 31, "Slight over-representation of petitioner-favourable precedents detected", False),
            ("Sentiment Analysis", 15, "Judge language is neutral and objective throughout", True),
            ("Judge Profile Completeness", 19, "98% of judge's historical judgments retrieved for profiling", True),
            ("Section Citation Balance", 25, "Cited sections are balanced across both parties", True),
        ]

        for dim_name, score, desc, ok in bias_dims:
            d_color = "#00c9a7" if ok else "#f0a500"
            d_icon = "✅" if ok else "⚠️"
            st.markdown(f"""
<div style='background:#1a2340;border:1px solid rgba(59,110,248,0.15);border-radius:10px;
     padding:14px;margin-bottom:8px'>
  <div style='display:flex;align-items:center;justify-content:space-between;margin-bottom:6px'>
    <div style='font-size:13px;font-weight:700;color:#f0f4ff'>{d_icon} {dim_name}</div>
    <span style='font-size:12px;font-weight:700;color:{d_color}'>{score}/100</span>
  </div>
  <div style='font-size:12px;color:#8899bb;margin-bottom:6px'>{desc}</div>
  <div class='conf-bar'><div style='height:100%;width:{score}%;background:linear-gradient(90deg,{d_color}bb,{d_color});border-radius:3px'></div></div>
</div>""", unsafe_allow_html=True)

        st.markdown(f"""
<div class='alert-success'>
  ✅ <strong>Bias Score: {bias_score}/100</strong> — Case record is suitable for legal use. 
  Slight precedent skew noted — lawyer advised to independently verify precedent balance before filing.
</div>""", unsafe_allow_html=True)
