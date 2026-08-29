
import os
import streamlit as st
from datetime import datetime
from langchain_core.messages import HumanMessage
from main import app

st.set_page_config(
    page_title="AI Travel Booking System",
    page_icon="✈️",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    --bg-0: #05070d;
    --bg-1: #0b0f1a;
    --bg-2: #10162340;
    --card: #0d1220cc;
    --card-border: #202a40;
    --accent: #6c8cff;
    --accent-2: #9b6cff;
    --accent-3: #4de0c4;
    --text-1: #f1f5fb;
    --text-2: #a9b8d4;
    --text-3: #6e7f9e;
}

html, body, .stApp {
    font-family: 'Inter', sans-serif;
    background:
        radial-gradient(circle at 15% 0%, rgba(108,140,255,0.10), transparent 40%),
        radial-gradient(circle at 85% 15%, rgba(155,108,255,0.10), transparent 45%),
        var(--bg-0);
    color: var(--text-1);
}

.block-container { padding-top: 2rem; }

/* ── Hero ── */
.hero-wrapper {
    position: relative;
    border-radius: 24px;
    overflow: hidden;
    margin-bottom: 2rem;
    height: 300px;
    border: 1px solid var(--card-border);
}
.hero-bg {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    filter: brightness(0.28) saturate(1.1);
    position: absolute;
    top: 0; left: 0;
}
.hero-wrapper::after {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(180deg, rgba(5,7,13,0.1) 0%, rgba(5,7,13,0.85) 100%);
    z-index: 1;
}
.hero-content {
    position: relative;
    z-index: 2;
    height: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 2rem;
}
.hero-badge {
    background: linear-gradient(90deg, rgba(108,140,255,0.18), rgba(155,108,255,0.18));
    border: 1px solid rgba(108,140,255,0.4);
    color: #b9c8ff !important;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    padding: 0.35rem 1rem;
    border-radius: 30px;
    margin-bottom: 1rem;
    display: inline-block;
}
.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.9rem;
    font-weight: 700;
    background: linear-gradient(90deg, #ffffff 30%, #a9c0ff 100%);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    margin: 0 0 0.6rem;
    line-height: 1.15;
}
.hero-sub {
    color: var(--text-2);
    font-size: 1.02rem;
    max-width: 580px;
}

/* ── Destination chips ── */
.dest-card {
    border-radius: 14px;
    overflow: hidden;
    position: relative;
    height: 100px;
    cursor: pointer;
    border: 1px solid var(--card-border);
    transition: transform 0.25s ease, border-color 0.25s ease;
}
.dest-card:hover { transform: translateY(-3px); border-color: var(--accent); }
.dest-card img { width:100%; height:100%; object-fit:cover; filter:brightness(0.5); }
.dest-card .dest-label {
    position:absolute; bottom:10px; left:0; right:0; text-align:center;
    color:#fff; font-size:0.85rem; font-weight:600;
}

/* ── Input section ── */
.input-label {
    color: var(--accent);
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 0.6rem;
}

/* Quick prompt buttons */
div[data-testid="stHorizontalBlock"] div[data-testid="stButton"] > button {
    background: var(--card) !important;
    color: var(--text-2) !important;
    border: 1px solid var(--card-border) !important;
    border-radius: 20px !important;
    padding: 0.4rem 1rem !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    box-shadow: none !important;
    width: auto !important;
    transition: all 0.2s ease !important;
}
div[data-testid="stHorizontalBlock"] div[data-testid="stButton"] > button:hover {
    border-color: var(--accent) !important;
    color: #fff !important;
    transform: none !important;
    box-shadow: 0 0 0 3px rgba(108,140,255,0.15) !important;
}

/* Generate button (main CTA) */
div.element-container:has(button[kind="secondary"]) {}
div[data-testid="stButton"]:has(button:contains("Generate")) {}

.stButton > button {
    border-radius: 12px;
}

/* Target the primary CTA specifically by using a wrapper class trick isn't native,
   so we style all full-width buttons distinctly via container width heuristics below. */
div[data-testid="stButton"] > button[kind="primary"] {
    background: linear-gradient(135deg, #6c8cff 0%, #7a5cf0 50%, #9b6cff 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 0.95rem 2.5rem !important;
    font-size: 1.05rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.02em !important;
    width: 100% !important;
    box-shadow: 0 0 30px rgba(108,140,255,0.35), 0 6px 20px rgba(0,0,0,0.45) !important;
    transition: all 0.3s ease !important;
}
div[data-testid="stButton"] > button[kind="primary"]:hover {
    box-shadow: 0 0 45px rgba(108,140,255,0.55), 0 8px 26px rgba(0,0,0,0.5) !important;
    transform: translateY(-2px) !important;
}
div[data-testid="stButton"] > button[kind="primary"]:active {
    transform: translateY(0px) !important;
}

/* ── Agent status cards ── */
[data-testid="stStatusWidget"] {
    background: var(--card) !important;
    border: 1px solid var(--card-border) !important;
    border-radius: 14px !important;
    backdrop-filter: blur(6px);
}
[data-testid="stStatusWidget"] > div:first-child {
    background: transparent !important;
    border-radius: 14px 14px 0 0 !important;
}
[data-testid="stStatusWidget"] details,
[data-testid="stStatusWidget"] details > div,
[data-testid="stStatusWidget"] [data-testid="stVerticalBlock"] {
    background: transparent !important;
    color: var(--text-1) !important;
    padding: 0.3rem 0.6rem !important;
}
[data-testid="stStatusWidget"] * { color: var(--text-1) !important; }
[data-testid="stStatusWidget"] a { color: var(--accent) !important; }
[data-testid="stStatusWidget"] hr { border-color: var(--card-border) !important; }

/* ── Section headers ── */
.sec-head {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    margin: 2.2rem 0 0.9rem;
    padding-bottom: 0.6rem;
    border-bottom: 1px solid var(--card-border);
}
.sec-head span {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.2rem;
    font-weight: 600;
    color: var(--text-1);
}

/* ── Metric bar ── */
.metric-row {
    display: flex;
    gap: 1rem;
    margin: 1.5rem 0;
}
.metric-box {
    flex: 1;
    background: var(--card);
    border: 1px solid var(--card-border);
    border-radius: 14px;
    padding: 1.1rem 1.2rem;
    text-align: center;
    transition: border-color 0.2s ease;
}
.metric-box:hover { border-color: var(--accent); }
.metric-val {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.9rem;
    font-weight: 700;
    background: linear-gradient(90deg, var(--accent), var(--accent-2));
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
}
.metric-lbl {
    font-size: 0.76rem;
    color: var(--text-2) !important;
    margin-top: 0.3rem;
    text-transform: uppercase;
    letter-spacing: 0.09em;
}

/* ── Final plan ── */
.final-card {
    background: linear-gradient(160deg, #0e1526 0%, #0a1120 100%);
    border: 1px solid var(--card-border);
    border-left: 3px solid var(--accent);
    border-radius: 16px;
    padding: 2rem;
    line-height: 1.85;
    color: #d6e2f5;
    font-size: 0.96rem;
    box-shadow: 0 10px 40px rgba(0,0,0,0.3);
}

/* ── Save bar ── */
.save-bar {
    background: var(--card);
    border: 1px solid var(--card-border);
    border-radius: 12px;
    padding: 0.9rem 1.2rem;
    color: #8ea8cc;
    font-size: 0.88rem;
    margin-top: 0.6rem;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #070a12 0%, #05070d 100%) !important;
    border-right: 1px solid #141b2a !important;
}
.sidebar-title {
    font-family: 'Space Grotesk', sans-serif;
    color: var(--text-1);
    font-size: 1.05rem;
    font-weight: 700;
    margin: 0.4rem 0 0.5rem;
}
.sidebar-chip {
    background: var(--card);
    border: 1px solid var(--card-border);
    border-radius: 10px;
    padding: 0.5rem 0.8rem;
    margin-bottom: 0.45rem;
    font-size: 0.83rem;
    color: #9fb4d8;
}

/* Hide branding */
#MainMenu, footer, header { visibility: hidden; }

/* Textarea */
.stTextArea textarea {
    background: #0b1120 !important;
    border: 1px solid var(--card-border) !important;
    border-radius: 12px !important;
    color: #eaf1ff !important;
    font-size: 0.95rem !important;
    resize: none !important;
}
.stTextArea textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(108,140,255,0.18) !important;
}
.stTextArea textarea::placeholder { color: #55688a !important; }

/* Text input (sidebar User ID field) */
input[type="text"], .stTextInput input {
    background: var(--card) !important;
    border: 1px solid var(--card-border) !important;
    border-radius: 10px !important;
    color: var(--text-1) !important;
}
input[type="text"]:focus, .stTextInput input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(108,140,255,0.18) !important;
}
input[type="text"]::placeholder { color: #47597a !important; }

/* All Streamlit labels — dark bg → light text */
.stTextInput label, .stTextArea label,
.stSelectbox label, .stNumberInput label {
    color: var(--accent) !important;
    font-size: 0.8rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.08em !important;
}

/* General markdown / paragraph text */
.stMarkdown p, .stMarkdown li, .stMarkdown td, .stMarkdown th {
    color: #cfdcf2 !important;
}
.stMarkdown h1, .stMarkdown h2, .stMarkdown h3 { color: #eef4ff !important; }
.stMarkdown code {
    background: #101a2c !important;
    color: #8fb0ff !important;
    padding: 0.15em 0.4em;
    border-radius: 5px;
}

/* Streamlit warning / info / success on dark bg */
.stAlert { background: var(--card) !important; border-radius: 12px !important; border: 1px solid var(--card-border) !important; }
.stAlert p, .stAlert div { color: #e0edf8 !important; }

/* Sidebar text & dividers */
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] .stMarkdown { color: #a0c4e0 !important; }
section[data-testid="stSidebar"] hr { border-color: #182338 !important; }

/* Download button */
div[data-testid="stDownloadButton"] > button {
    background: linear-gradient(135deg, #1a2740, #101a2c) !important;
    color: #e8f4ff !important;
    border: 1px solid var(--card-border) !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    transition: all 0.2s ease !important;
}
div[data-testid="stDownloadButton"] > button:hover {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(108,140,255,0.15) !important;
}
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("<div class='sidebar-title'>🌍 AI Travel Planner</div>", unsafe_allow_html=True)
    st.markdown("---")

    thread_id = st.text_input("👤 User ID", value="Tripti_user",
                              help="Your session ID — keeps travel history across queries")

    st.markdown("<div class='sidebar-title'>Agent Pipeline</div>", unsafe_allow_html=True)
    for step in ["① Flight Agent", "② Hotel Agent", "③ Itinerary Agent", "④ Final Agent"]:
        st.markdown(f"<div class='sidebar-chip'>{step}</div>", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrapper">
    <img class="hero-bg"
         src="https://images.unsplash.com/photo-1436491865332-7a61a109cc05?w=1400&q=80"
         alt="airplane above clouds"/>
    <div class="hero-content">
        <div class="hero-badge">✦ Multi-Agent AI System</div>
        <div class="hero-title">✈️ AI Travel Booking System</div>
        <div class="hero-sub">Four specialized agents work together — searching flights, hotels, building an itinerary, and delivering your perfect trip plan.</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Destination image strip ───────────────────────────────────────────────────
DESTINATIONS = [
    ("🇯🇵 Tokyo",     "https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?w=300&q=70"),
    ("🇫🇷 Paris",     "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?w=300&q=70"),
    ("🇹🇭 Bangkok",   "https://images.unsplash.com/photo-1508009603885-50cf7c579365?w=300&q=70"),
    ("🇮🇹 Rome",      "https://images.unsplash.com/photo-1552832230-c0197dd311b5?w=300&q=70"),
    ("🇦🇪 Dubai",     "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=300&q=70"),
]

cols = st.columns(5)
for col, (name, img_url) in zip(cols, DESTINATIONS):
    with col:
        st.markdown(f"""
        <div class="dest-card">
            <img src="{img_url}" />
            <div class="dest-label">{name}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Input ─────────────────────────────────────────────────────────────────────
st.markdown("<div class='input-label'>🗺️ Describe your trip</div>", unsafe_allow_html=True)

QUICK = ["7-day Japan under ₹2L", "Paris trip for 5 days", "Dubai weekend trip", "Bali backpacking 10 days"]
qcols = st.columns(len(QUICK))
quick_fill = ""
for qc, label in zip(qcols, QUICK):
    with qc:
        if st.button(label, key=f"q_{label}"):
            quick_fill = label

user_query = st.text_area(
    "",
    value=quick_fill,
    placeholder="e.g. Plan a complete 7-day Japan trip including flights, hotels and sightseeing under ₹2 lakhs",
    height=100,
    label_visibility="collapsed",
)

generate = st.button("🚀  Generate My Travel Plan", use_container_width=True, type="primary")

# ── Agent pipeline ────────────────────────────────────────────────────────────
AGENT_META = {
    "flight_agent":    ("✈️", "Flight Agent"),
    "hotel_agent":     ("🏨", "Hotel Agent"),
    "itinerary_agent": ("🗓️", "Itinerary Agent"),
    "final_agent":     ("🧠", "Final Agent"),
}

if generate:
    if not user_query.strip():
        st.warning("Please describe your trip first.")
    else:
        config = {"configurable": {"thread_id": thread_id}}
        collected = {"flight_results": "", "hotel_results": "",
                     "itinerary": "", "final_response": "", "llm_calls": 0}

        st.markdown("---")
        st.markdown("<div class='sec-head'><span>🤖 Agent Pipeline — Live</span></div>",
                    unsafe_allow_html=True)

        for chunk in app.stream(
            {
                "messages": [HumanMessage(content=user_query)],
                "user_query": user_query,
                "flight_results": "",
                "hotel_results": "",
                "itinerary": "",
                "llm_calls": 0,
            },
            config=config,
            stream_mode="updates",
        ):
            for node_name, state_update in chunk.items():
                icon, label = AGENT_META.get(node_name, ("🔧", node_name))

                with st.status(f"{icon}  {label}", state="complete", expanded=True):
                    if node_name == "flight_agent":
                        text = state_update.get("flight_results", "")
                        collected["flight_results"] = text
                        st.markdown(text or "_No flight data returned._")

                    elif node_name == "hotel_agent":
                        text = state_update.get("hotel_results", "")
                        collected["hotel_results"] = text
                        st.markdown(text or "_No hotel data returned._")

                    elif node_name == "itinerary_agent":
                        text = state_update.get("itinerary", "")
                        collected["itinerary"] = text
                        st.markdown(text or "_No itinerary generated._")

                    elif node_name == "final_agent":
                        msgs = state_update.get("messages", [])
                        text = msgs[-1].content if msgs else ""
                        collected["final_response"] = text
                        st.markdown(text or "_No final response._")

                    collected["llm_calls"] = state_update.get("llm_calls", collected["llm_calls"])

        # Metrics
        st.markdown(f"""
        <div class="metric-row">
            <div class="metric-box"><div class="metric-val">4</div><div class="metric-lbl">Agents Run</div></div>
            <div class="metric-box"><div class="metric-val">{collected['llm_calls']}</div><div class="metric-lbl">LLM Calls</div></div>
            <div class="metric-box"><div class="metric-val">✅</div><div class="metric-lbl">Status</div></div>
        </div>
        """, unsafe_allow_html=True)

        # Final plan card
        if collected["final_response"]:
            st.markdown("<div class='sec-head'><span>🧠 Final Travel Plan</span></div>",
                        unsafe_allow_html=True)
            st.markdown(f"<div class='final-card'>{collected['final_response']}</div>",
                        unsafe_allow_html=True)

        # Save
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"travel_plan_{timestamp}.md"
        save_dir = os.path.join(os.path.dirname(__file__), "travel_plans")
        os.makedirs(save_dir, exist_ok=True)

        file_content = f"""# Travel Plan
**Query:** {user_query}
**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**User ID:** {thread_id}

---

## ✈️ Flight Information
{collected['flight_results'] or 'N/A'}

---

## 🏨 Hotel Information
{collected['hotel_results'] or 'N/A'}

---

## 🗓️ Itinerary
{collected['itinerary'] or 'N/A'}

---

## 🧠 Final Travel Plan
{collected['final_response'] or 'N/A'}

---
*LLM Calls: {collected['llm_calls']}*
"""
        with open(os.path.join(save_dir, filename), "w", encoding="utf-8") as f:
            f.write(file_content)

        dl_col, info_col = st.columns([1, 3])
        with dl_col:
            st.download_button("⬇️ Download Plan", data=file_content,
                               file_name=filename, mime="text/markdown",
                               use_container_width=True)
        with info_col:
            st.markdown(f"<div class='save-bar'>📁 Auto-saved → <code>travel_plans/{filename}</code></div>",
                        unsafe_allow_html=True)