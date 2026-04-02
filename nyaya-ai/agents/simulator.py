import time
import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from data.cases import AGENT_DEFINITIONS


def run_pipeline_simulation(case):
    """Simulate the 15-agent pipeline with live progress updates."""
    st.markdown("### 🤖 Agent Pipeline Running")

    layers = {
        "L1 — Pre-processing": [1, 2],
        "L2 — Extraction (Parallel)": [3, 4, 5, 6, 7, 8],
        "L3 — Master": [9],
        "L4 — Intelligence": [10, 11, 12, 13],
        "L5 — Validation & Bias": [14, 15],
    }

    agent_map = {a["id"]: a for a in AGENT_DEFINITIONS}

    progress_bar = st.progress(0)
    status_container = st.empty()
    total = len(AGENT_DEFINITIONS)
    done_count = 0

    for layer_name, agent_ids in layers.items():
        with st.expander(f"**{layer_name}**", expanded=True):
            cols = st.columns(min(len(agent_ids), 3))
            placeholders = {}
            for i, aid in enumerate(agent_ids):
                col = cols[i % len(cols)]
                with col:
                    placeholders[aid] = st.empty()
                    a = agent_map[aid]
                    placeholders[aid].markdown(f"""
<div class='agent-card running'>
  <div style='font-size:10px;color:#4a5a7a;text-transform:uppercase;letter-spacing:1px;margin-bottom:4px'>Agent {a['id']}</div>
  <div style='font-size:14px;font-weight:700;margin-bottom:4px;color:#f0f4ff'>{a['icon']} {a['name']}</div>
  <div style='font-size:11px;color:#8899bb;margin-bottom:8px'>{a['desc']}</div>
  <span style='background:rgba(240,165,0,0.2);color:#f5c842;padding:2px 8px;border-radius:4px;font-size:10px;font-weight:700'>⏳ RUNNING</span>
</div>""", unsafe_allow_html=True)

            # Parallel simulation: small sleep per layer
            sleep_time = 0.5 if len(agent_ids) > 1 else 0.8
            time.sleep(sleep_time)

            for aid in agent_ids:
                a = agent_map[aid]
                outputs_html = "".join(
                    f"<code style='background:rgba(0,201,167,0.1);color:#00c9a7;padding:1px 6px;border-radius:4px;font-size:10px;margin:2px;display:inline-block'>{o}</code>"
                    for o in a["outputs"]
                )
                placeholders[aid].markdown(f"""
<div class='agent-card done'>
  <div style='font-size:10px;color:#4a5a7a;text-transform:uppercase;letter-spacing:1px;margin-bottom:4px'>Agent {a['id']}</div>
  <div style='font-size:14px;font-weight:700;margin-bottom:4px;color:#f0f4ff'>{a['icon']} {a['name']}</div>
  <div style='font-size:11px;color:#8899bb;margin-bottom:8px'>{a['desc']}</div>
  <div style='margin-bottom:6px'>{outputs_html}</div>
  <span style='background:rgba(0,201,167,0.2);color:#00c9a7;padding:2px 8px;border-radius:4px;font-size:10px;font-weight:700'>✓ DONE</span>
</div>""", unsafe_allow_html=True)
                done_count += 1
                progress_bar.progress(done_count / total)
                status_container.markdown(
                    f"<div class='alert-info'>🔄 Processing: <strong>{a['name']}</strong> — Agent {a['id']} of {total}</div>",
                    unsafe_allow_html=True
                )
                time.sleep(0.15)

    progress_bar.progress(1.0)
    status_container.markdown(
        "<div class='alert-success'>✅ All 15 agents completed — Case record validated and ready</div>",
        unsafe_allow_html=True
    )
    return True
