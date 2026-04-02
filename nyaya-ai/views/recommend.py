import streamlit as st
import plotly.graph_objects as go


def render_recommendations(case):
    if case is None:
        st.warning("No case selected. Please go to Case Upload first.")
        return

    st.markdown(f"""
<div style='margin-bottom:24px'>
  <h1 style='font-size:28px;font-weight:900;letter-spacing:-1px;margin-bottom:6px'>
    💡 <span style='background:linear-gradient(135deg,#f0a500,#f5c842);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text'>Recommendation Engine</span>
  </h1>
  <p style='color:#8899bb;font-size:14px'>AI-generated strategic intelligence — hidden precedents, counter-arguments, and case strengths for <strong style='color:#f0f4ff'>{case['title']}</strong></p>
</div>""", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["🔎 Similar Cases", "🥊 Counter-Arguments", "📊 Case Strength Analysis"])

    with tab1:
        st.markdown("<br><div class='section-title'>🔎 Hidden Precedents (Semantic Search)</div>", unsafe_allow_html=True)
        st.markdown("""
<div class='alert-info'>
  🤖 <strong>Similar Case Finder Agent</strong> — Vector semantic search found these hidden precedents not cited in the judgment. These may be strategically valuable.
</div><br>""", unsafe_allow_html=True)

        for sc in case["similar_cases"]:
            sim = sc["similarity"]
            bar_color = "#00c9a7" if sim >= 85 else "#f0a500" if sim >= 70 else "#f43f5e"
            outcome_color = "#00c9a7" if sc["outcome"] in ["Reinstatement", "Acquittal", "Partial Acquittal"] else "#f43f5e"

            st.markdown(f"""
<div class='nyaya-card' style='margin-bottom:12px'>
  <div style='display:flex;align-items:center;gap:16px'>
    <div style='width:56px;height:56px;border-radius:50%;background:rgba(59,110,248,0.15);
         border:2px solid {bar_color}44;display:flex;align-items:center;justify-content:center;
         font-size:16px;font-weight:900;color:{bar_color};flex-shrink:0'>{sim}%</div>
    <div style='flex:1'>
      <div style='font-size:14px;font-weight:700;color:#f0f4ff;margin-bottom:3px'>{sc['name']}</div>
      <div style='display:flex;gap:12px;align-items:center;margin-bottom:8px'>
        <span style='font-size:12px;color:#8899bb'>🏛️ {sc['court']}</span>
        <span style='font-size:12px;font-weight:700;color:{outcome_color}'>Outcome: {sc['outcome']}</span>
      </div>
      <div class='conf-bar'><div class='conf-fill' style='width:{sim}%;background:linear-gradient(90deg,{bar_color},{bar_color}99)'></div></div>
    </div>
    <div style='text-align:right'>
      <span style='font-size:11px;font-weight:700;color:{bar_color}'>Similarity</span>
    </div>
  </div>
</div>""", unsafe_allow_html=True)

        st.markdown("""
<div class='alert-success' style='margin-top:16px'>
  💡 <strong>Strategy Tip:</strong> The top 2 similar cases can be cited as precedent in arguments. 
  Request full text from IndiKanoon and verify applicability to current facts.
</div>""", unsafe_allow_html=True)

    with tab2:
        st.markdown("<br><div class='section-title'>🥊 Predicted Counter-Arguments</div>", unsafe_allow_html=True)
        st.markdown("""
<div class='alert-warning'>
  ⚠️ <strong>Counter-Argument Agent</strong> — These are arguments the opposing counsel is likely to raise. Prepare rebuttals before the hearing.
</div><br>""", unsafe_allow_html=True)

        strengths = [85, 72, 68, 55]
        for i, (arg, strength) in enumerate(zip(case["counter_args"], strengths)):
            risk_color = "#f43f5e" if strength >= 75 else "#f0a500" if strength >= 60 else "#00c9a7"
            risk_label = "HIGH RISK" if strength >= 75 else "MEDIUM RISK" if strength >= 60 else "LOW RISK"
            st.markdown(f"""
<div style='background:#1a2340;border:1px solid rgba(244,63,94,0.2);border-left:4px solid {risk_color};
     border-radius:10px;padding:16px;margin-bottom:12px'>
  <div style='display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:8px'>
    <div style='font-size:11px;font-weight:700;color:#4a5a7a'>Counter-Argument {i+1}</div>
    <span style='background:{risk_color}22;color:{risk_color};padding:2px 8px;border-radius:4px;
          font-size:10px;font-weight:700'>{risk_label}</span>
  </div>
  <div style='font-size:13px;color:#d0d8f0;line-height:1.6;margin-bottom:10px'>{arg}</div>
  <div style='display:flex;align-items:center;gap:8px'>
    <span style='font-size:11px;color:#8899bb;min-width:80px'>Strength: {strength}%</span>
    <div class='conf-bar' style='flex:1'><div class='conf-fill' style='width:{strength}%;background:linear-gradient(90deg,{risk_color}bb,{risk_color})'></div></div>
  </div>
</div>""", unsafe_allow_html=True)

        st.markdown("""
<div class='alert-success'>
  🛡️ <strong>Preparation Tip:</strong> Focus rebuttal preparation on the HIGH RISK counter-arguments. 
  Request precedents from corpus that specifically address these weaknesses.
</div>""", unsafe_allow_html=True)

    with tab3:
        st.markdown("<br><div class='section-title'>📊 Case Strength Analysis</div>", unsafe_allow_html=True)

        # Radar chart
        categories = ['Evidence Strength', 'Precedent Support', 'Legal Sections', 'Argument Quality', 'Judge Alignment', 'Factual Clarity']
        values_pet = [88, 82, 91, 79, 74, 85]
        values_resp = [62, 68, 55, 71, 65, 58]

        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=values_pet + [values_pet[0]],
            theta=categories + [categories[0]],
            fill='toself',
            fillcolor='rgba(59,110,248,0.15)',
            line=dict(color='#3b6ef8', width=2),
            name='Petitioner'
        ))
        fig.add_trace(go.Scatterpolar(
            r=values_resp + [values_resp[0]],
            theta=categories + [categories[0]],
            fill='toself',
            fillcolor='rgba(244,63,94,0.1)',
            line=dict(color='#f43f5e', width=2),
            name='Respondent'
        ))
        fig.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 100], tickfont=dict(color='#4a5a7a', size=9),
                                gridcolor='rgba(59,110,248,0.15)', linecolor='rgba(59,110,248,0.2)'),
                angularaxis=dict(tickfont=dict(color='#8899bb', size=10), gridcolor='rgba(59,110,248,0.15)'),
                bgcolor='rgba(0,0,0,0)',
            ),
            showlegend=True,
            legend=dict(font=dict(color='#8899bb', size=12), bgcolor='rgba(0,0,0,0)'),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            height=360,
            margin=dict(l=40, r=40, t=20, b=20),
        )

        col1, col2 = st.columns([3, 2])
        with col1:
            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        with col2:
            st.markdown("<br>", unsafe_allow_html=True)
            for cat, vp, vr in zip(categories, values_pet, values_resp):
                winner = "🟢" if vp > vr else "🔴"
                st.markdown(f"""
<div style='margin-bottom:10px'>
  <div style='display:flex;justify-content:space-between;font-size:12px;margin-bottom:3px'>
    <span style='color:#d0d8f0;font-weight:500'>{winner} {cat}</span>
    <span style='color:#8899bb'>{vp} vs {vr}</span>
  </div>
  <div style='height:5px;background:#1a2340;border-radius:3px;overflow:hidden'>
    <div style='height:100%;width:{vp}%;background:linear-gradient(90deg,#3b6ef8,#00c9a7);border-radius:3px'></div>
  </div>
</div>""", unsafe_allow_html=True)

            overall = int(sum(values_pet) / len(values_pet))
            st.markdown(f"""
<div style='background:rgba(0,201,167,0.1);border:1px solid rgba(0,201,167,0.3);border-radius:10px;
     padding:14px;text-align:center;margin-top:16px'>
  <div style='font-size:28px;font-weight:900;color:#00c9a7'>{overall}%</div>
  <div style='font-size:11px;color:#8899bb;text-transform:uppercase;letter-spacing:1px'>Petitioner Case Strength</div>
</div>""", unsafe_allow_html=True)
