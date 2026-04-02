import streamlit as st
import time

QUICK_QUERIES = [
    "Show all Delhi HC Section 138 acquittals in 2023",
    "Which judges have the highest petitioner win rate in labour disputes?",
    "Find cases where force majeure succeeded in criminal matters",
    "List SC judgments on IPC 420 from 2020–2023",
    "What is the average cost of HC criminal appeals in Maharashtra?",
    "Cases similar to State v. Sharma 2023",
]

AI_RESPONSES = {
    "Show all Delhi HC Section 138 acquittals in 2023": {
        "text": "Found **34 acquittals** under Section 138 NI Act at Delhi High Court in 2023. Key patterns:\n\n• 68% involved technical defects in legal demand notice\n• 22% succeeded on cheque dishonour rebuttable presumption\n• 10% based on limitation bar\n\n**Top 3 cases:**",
        "results": [
            {"name": "Suresh Kumar v. State (2023)", "court": "Delhi HC", "date": "Mar 2023", "note": "Notice defect — wrong address"},
            {"name": "ABC Pvt Ltd v. XYZ Corp (2023)", "court": "Delhi HC", "date": "Jun 2023", "note": "Rebutted dishonour presumption"},
            {"name": "Ramji Lal v. Deepak Sharma (2023)", "court": "Delhi HC", "date": "Sep 2023", "note": "Limitation bar — 30 days exceeded"},
        ]
    },
    "Which judges have the highest petitioner win rate in labour disputes?": {
        "text": "Analysed **198 labour dispute cases** across 6 High Courts. Top 5 judges by petitioner win rate:",
        "results": [
            {"name": "Hon. Justice S.R. Chandrachud", "court": "Delhi HC", "date": "72% win rate", "note": "Strong on natural justice violations"},
            {"name": "Hon. Justice K.T. Vijaya", "court": "Madras HC", "date": "69% win rate", "note": "Favours reinstatement over compensation"},
            {"name": "Hon. Justice M.K. Khandelwal", "court": "Allahabad HC", "date": "67% win rate", "note": "Strictly enforces CCS Rules"},
        ]
    },
    "default": {
        "text": "Searching corpus of **1,247 judgments** across all Indian High Courts...\n\nFound **23 relevant cases** matching your query. Results ranked by semantic similarity and precedent value:",
        "results": [
            {"name": "State of Maharashtra v. Arun Gawali (2018)", "court": "Bombay HC", "date": "Apr 2018", "note": "Similarity: 89%"},
            {"name": "CBI v. Ravi Shankar Prasad (2020)", "court": "Delhi HC", "date": "Nov 2020", "note": "Similarity: 84%"},
            {"name": "Dhananjay Singh v. State of UP (2021)", "court": "Allahabad HC", "date": "Jan 2021", "note": "Similarity: 78%"},
        ]
    }
}


def render_query(cases):
    st.markdown("""
<div style='margin-bottom:24px'>
  <h1 style='font-size:28px;font-weight:900;letter-spacing:-1px;margin-bottom:6px'>
    💬 <span style='background:linear-gradient(135deg,#f0a500,#f5c842);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text'>Natural Language Query</span>
  </h1>
  <p style='color:#8899bb;font-size:14px'>Ask anything about Indian case law in plain English — search across 1,247 judgments instantly.</p>
</div>""", unsafe_allow_html=True)

    # Quick queries
    st.markdown("<div class='section-title'>⚡ Quick Queries</div>", unsafe_allow_html=True)
    cols = st.columns(3)
    clicked_quick = None
    for i, q in enumerate(QUICK_QUERIES):
        with cols[i % 3]:
            if st.button(q, key=f"qq_{i}", use_container_width=True):
                clicked_quick = q

    st.markdown("<br>", unsafe_allow_html=True)

    # Chat history
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {
                "role": "ai",
                "text": "👋 **Welcome to NyayaAI Query Interface!**\n\nI can search across 1,247 Indian court judgments and help you find relevant cases, analyse trends, or answer legal queries.\n\nTry a quick query above or type your own question below.",
                "results": None
            }
        ]

    # Show chat
    for msg in st.session_state.chat_history:
        if msg["role"] == "user":
            st.markdown(f"""
<div style='display:flex;justify-content:flex-end;margin:10px 0'>
  <div class='chat-user'>{msg['text']}</div>
</div>""", unsafe_allow_html=True)
        else:
            # Format markdown-like bold
            formatted = msg["text"].replace("**", "<strong>", 1)
            while "**" in formatted:
                formatted = formatted.replace("**", "</strong>", 1).replace("**", "<strong>", 1)
            formatted = formatted.replace("\n\n", "<br><br>").replace("\n•", "<br>•")
            st.markdown(f"""
<div style='display:flex;margin:10px 0'>
  <div style='margin-right:10px;font-size:22px'>⚖️</div>
  <div class='chat-ai'>{formatted}</div>
</div>""", unsafe_allow_html=True)

            if msg.get("results"):
                for r in msg["results"]:
                    st.markdown(f"""
<div style='margin-left:36px'>
  <div style='background:#1a2340;border:1px solid rgba(59,110,248,0.2);border-radius:10px;
       padding:12px 16px;margin-bottom:8px;cursor:pointer;transition:all 0.2s'>
    <div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:4px'>
      <div style='font-size:13px;font-weight:700;color:#f0f4ff'>{r['name']}</div>
      <div style='font-size:11px;font-weight:600;color:#8899bb'>{r['date']}</div>
    </div>
    <div style='display:flex;gap:8px;align-items:center'>
      <span style='font-size:11px;color:#3b6ef8'>{r['court']}</span>
      <span style='font-size:11px;color:#4a5a7a'>·</span>
      <span style='font-size:11px;color:#8899bb'>{r['note']}</span>
    </div>
  </div>
</div>""", unsafe_allow_html=True)

    # Input
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns([5, 1])
    with col1:
        user_query = st.text_input(
            "Query",
            placeholder="e.g. Show me Section 420 IPC cases where accused was acquitted in 2022...",
            label_visibility="collapsed",
            key="query_input"
        )
    with col2:
        send = st.button("Search 🔍", use_container_width=True)

    # Handle query
    query_to_run = None
    if send and user_query:
        query_to_run = user_query
    elif clicked_quick:
        query_to_run = clicked_quick

    if query_to_run:
        st.session_state.chat_history.append({"role": "user", "text": query_to_run, "results": None})
        # Simulate AI response
        resp = AI_RESPONSES.get(query_to_run, AI_RESPONSES["default"])
        time.sleep(0.3)
        st.session_state.chat_history.append({
            "role": "ai",
            "text": resp["text"],
            "results": resp["results"]
        })
        st.rerun()

    if st.button("🗑️ Clear Chat", key="clear_chat"):
        st.session_state.chat_history = []
        st.rerun()

    # Corpus stats
    st.markdown("<br><div class='section-title'>📊 Corpus Statistics</div>", unsafe_allow_html=True)
    col1, col2, col3, col4, col5 = st.columns(5)
    stats = [
        ("⚖️", "1,247", "Total Judgments"),
        ("🏛️", "6", "Courts Covered"),
        ("📅", "2018-2024", "Date Range"),
        ("🔤", "English + 8", "Languages"),
        ("🎯", "93.2%", "Avg Confidence"),
    ]
    for col, (icon, val, label) in zip([col1, col2, col3, col4, col5], stats):
        with col:
            st.markdown(f"""
<div class='stat-card'>
  <div style='font-size:20px;margin-bottom:4px'>{icon}</div>
  <div style='font-size:18px;font-weight:800;letter-spacing:-0.5px;color:#f0a500'>{val}</div>
  <div class='stat-label'>{label}</div>
</div>""", unsafe_allow_html=True)
