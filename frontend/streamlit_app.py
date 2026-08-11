"""
Multi-Agent Startup Builder AI — Streamlit frontend.

Six agents run in a fixed LangGraph pipeline (CEO -> Market -> Branding ->
Finance -> Content -> UI/UX -> Combine). The UI treats that pipeline as the
literal subject of the design: the hero rail below IS the graph in
graph/workflow.py, not a decorative stand-in for it.
"""

import os
import sys
import threading
import time
from datetime import datetime

import streamlit as st

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from graph.workflow import build_graph  # noqa: E402


# ─────────────────────────────────────────────────────────────
# Page config
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Multi-Agent Startup Builder AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

AGENTS = [
    ("👑", "CEO", "Vision, mission, target audience, long-term goals", "ceo_report"),
    ("📊", "Market", "Competitors, market size and trends via live web search", "market_report"),
    ("🎨", "Branding", "Name direction, palette, brand personality", "branding_report"),
    ("💰", "Finance", "Revenue model, pricing tiers, projections", "finance_report"),
    ("✍️", "Content", "Launch copy for LinkedIn, X and the landing page", "content_report"),
    ("🖥️", "UI/UX", "Screens, user flow, core UX principles", "uiux_report"),
]

STACK = ["LangGraph", "LangChain", "Groq · Llama 3.1", "DuckDuckGo Search", "ChromaDB"]


# ─────────────────────────────────────────────────────────────
# Design system
#   ink        #0F1216   base background
#   surface    #171B21   card surface
#   surface-2  #1E232B   raised / hover surface
#   line       #262C35   hairline borders
#   amber      #F5A623   primary accent — ignition / action
#   teal       #5EEAD4   secondary accent — data / insight
#   text       #EDEFF2   primary text
#   muted      #8B93A1   secondary text
#   Display face: Space Grotesk · Body: Inter · Data/labels: JetBrains Mono
# ─────────────────────────────────────────────────────────────
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    --ink: #0F1216;
    --surface: #171B21;
    --surface-2: #1E232B;
    --line: #262C35;
    --amber: #F5A623;
    --teal: #5EEAD4;
    --text: #EDEFF2;
    --muted: #8B93A1;
}

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
h1, h2, h3, .display { font-family: 'Space Grotesk', sans-serif; }
code, .mono { font-family: 'JetBrains Mono', monospace; }

.stApp { background: var(--ink); }
section[data-testid="stSidebar"] { background: var(--surface); border-right: 1px solid var(--line); }

/* Respect reduced-motion preferences */
@media (prefers-reduced-motion: reduce) {
    * { animation-duration: 0.001ms !important; transition-duration: 0.001ms !important; }
}

/* ---------- Hero ---------- */
.hero {
    padding: 2.5rem 0 1rem 0;
    text-align: center;
    animation: fadeUp 0.5s ease-out;
}
.eyebrow {
    display: inline-block;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--teal);
    border: 1px solid rgba(94, 234, 212, 0.35);
    background: rgba(94, 234, 212, 0.06);
    padding: 0.3rem 0.75rem;
    border-radius: 999px;
    margin-bottom: 1rem;
}
.hero h1 {
    font-size: 2.6rem;
    font-weight: 700;
    color: var(--text);
    line-height: 1.15;
    margin: 0.25rem 0 0.75rem 0;
}
.hero h1 span { color: var(--amber); }
.hero p.sub {
    color: var(--muted);
    font-size: 1.05rem;
    max-width: 560px;
    margin: 0 auto;
    line-height: 1.55;
}

/* ---------- Pipeline rail (the signature element) ---------- */
.rail-wrap { padding: 2rem 0 1rem 0; overflow-x: auto; }
.rail {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0;
    min-width: 640px;
}
.rail-node {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.4rem;
    min-width: 84px;
}
.rail-node .dot {
    width: 44px; height: 44px;
    border-radius: 50%;
    background: var(--surface);
    border: 1px solid var(--line);
    display: flex; align-items: center; justify-content: center;
    font-size: 1.2rem;
    transition: border-color 0.2s, transform 0.2s;
}
.rail-node.active .dot {
    border-color: var(--amber);
    box-shadow: 0 0 0 4px rgba(245, 166, 35, 0.12);
    transform: scale(1.08);
}
.rail-node.done .dot { border-color: var(--teal); }
.rail-node .label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    color: var(--muted);
    letter-spacing: 0.02em;
}
.rail-node.active .label { color: var(--amber); }
.rail-node.done .label { color: var(--teal); }
.rail-edge {
    height: 1px;
    flex: 1;
    background: var(--line);
    min-width: 20px;
    margin-bottom: 1.6rem;
}
.rail-edge.done { background: var(--teal); }

/* ---------- Section labels ---------- */
.section-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--muted);
    margin: 0.5rem 0 1rem 0;
    display: flex; align-items: center; gap: 0.6rem;
}
.section-label::after {
    content: "";
    flex: 1;
    height: 1px;
    background: var(--line);
}

/* ---------- Agent cards ---------- */
.agent-card {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 12px;
    padding: 1rem 1.1rem;
    transition: border-color 0.2s ease, transform 0.2s ease;
    height: 100%;
}
.agent-card:hover {
    border-color: rgba(245, 166, 35, 0.4);
    transform: translateY(-2px);
}
.agent-card .icon { font-size: 1.4rem; }
.agent-card h4 { margin: 0.5rem 0 0.25rem 0; color: var(--text); font-size: 0.98rem; font-family: 'Space Grotesk', sans-serif; }
.agent-card p { margin: 0; color: var(--muted); font-size: 0.85rem; line-height: 1.4; }

/* ---------- Badges ---------- */
.badge-row { display: flex; flex-wrap: wrap; gap: 0.4rem; }
.badge {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    padding: 0.28rem 0.65rem;
    border-radius: 6px;
    background: var(--surface-2);
    color: var(--muted);
    border: 1px solid var(--line);
}
.badge.free {
    color: var(--teal);
    border-color: rgba(94, 234, 212, 0.35);
    background: rgba(94, 234, 212, 0.06);
}

/* ---------- Inputs & buttons ---------- */
div[data-testid="stTextInput"] input {
    background: var(--surface) !important;
    border: 1px solid var(--line) !important;
    color: var(--text) !important;
    border-radius: 8px !important;
}
div[data-testid="stTextInput"] input:focus {
    border-color: var(--amber) !important;
    box-shadow: 0 0 0 3px rgba(245, 166, 35, 0.15) !important;
    outline: none !important;
}

div.stButton > button {
    background: var(--amber);
    color: #14100A;
    font-weight: 600;
    font-size: 1rem;
    border: none;
    border-radius: 8px;
    padding: 0.65rem 1.5rem;
    width: 100%;
    transition: filter 0.15s ease, transform 0.15s ease;
}
div.stButton > button:hover { filter: brightness(1.08); transform: translateY(-1px); }
div.stButton > button:focus-visible { outline: 2px solid var(--teal); outline-offset: 2px; }

.example-chip button {
    background: var(--surface) !important;
    color: var(--muted) !important;
    border: 1px solid var(--line) !important;
    font-weight: 400 !important;
    font-size: 0.82rem !important;
    padding: 0.45rem 0.8rem !important;
}
.example-chip button:hover {
    color: var(--text) !important;
    border-color: var(--teal) !important;
}

/* ---------- Report tabs ---------- */
.stTabs [data-baseweb="tab-list"] { gap: 0.25rem; border-bottom: 1px solid var(--line); }
.stTabs [data-baseweb="tab"] {
    color: var(--muted);
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.82rem;
}
.stTabs [aria-selected="true"] { color: var(--amber) !important; }

.report-body {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 12px;
    padding: 1.5rem 1.75rem;
    color: var(--text);
    line-height: 1.6;
}

/* ---------- Footer ---------- */
.footer {
    text-align: center;
    color: var(--muted);
    font-size: 0.82rem;
    padding: 2.5rem 0 1.5rem 0;
    margin-top: 2rem;
    border-top: 1px solid var(--line);
}

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(8px); }
    to { opacity: 1; transform: translateY(0); }
}

/* ---------- Responsive ---------- */
@media (max-width: 640px) {
    .hero h1 { font-size: 1.9rem; }
    .hero p.sub { font-size: 0.95rem; }
    .rail { min-width: 520px; }
}
</style>
""",
    unsafe_allow_html=True,
)


def render_rail(active_index: int = -1) -> str:
    """Render the agent pipeline as HTML. active_index = -1 means idle,
    0..5 highlights that agent as running, 6 means all complete."""
    nodes = []
    for i, (emoji, name, _, _) in enumerate(AGENTS):
        state = ""
        if active_index > i or active_index >= len(AGENTS):
            state = "done"
        elif active_index == i:
            state = "active"
        nodes.append(
            f'<div class="rail-node {state}"><div class="dot">{emoji}</div>'
            f'<div class="label">{name.upper()}</div></div>'
        )
        if i < len(AGENTS) - 1:
            edge_state = "done" if (active_index > i or active_index >= len(AGENTS)) else ""
            nodes.append(f'<div class="rail-edge {edge_state}"></div>')
    return f'<div class="rail-wrap"><div class="rail">{"".join(nodes)}</div></div>'


# ─────────────────────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="section-label">Agent team</div>', unsafe_allow_html=True)
    for emoji, name, desc, _ in AGENTS:
        st.markdown(
            f'<div class="agent-card" style="margin-bottom:0.5rem;">'
            f'<span class="icon">{emoji}</span>'
            f"<h4>{name} Agent</h4><p>{desc}</p></div>",
            unsafe_allow_html=True,
        )

    st.markdown('<div class="section-label" style="margin-top:1.5rem;">Stack</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="badge-row">' + "".join(f'<span class="badge">{t}</span>' for t in STACK) + "</div>",
        unsafe_allow_html=True,
    )
    st.markdown('<div style="margin-top:0.6rem;"><span class="badge free">$0 cost</span></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-label" style="margin-top:1.5rem;">Setup</div>', unsafe_allow_html=True)
    st.markdown(
        '<p style="color:var(--muted); font-size:0.85rem; line-height:1.5;">'
        "Add <code>GROQ_API_KEY</code> to your <code>.env</code> file. "
        'Free key at <a href="https://console.groq.com" style="color:var(--teal);">console.groq.com</a>.</p>',
        unsafe_allow_html=True,
    )


# ─────────────────────────────────────────────────────────────
# Hero
# ─────────────────────────────────────────────────────────────
st.markdown(
    """
<div class="hero">
    <span class="eyebrow">6 agents · 1 graph · $0 cost</span>
    <h1>Turn one idea into a<br><span>complete startup plan</span></h1>
    <p class="sub">Six specialized agents run a fixed pipeline — vision, market
    research, branding, finance, launch copy and product design — and hand
    their work to each other like a real founding team.</p>
</div>
""",
    unsafe_allow_html=True,
)
st.markdown(render_rail(-1), unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# Input
# ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Your idea</div>', unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    idea = st.text_input(
        "Startup idea",
        placeholder="e.g. AI fitness app for university students",
        label_visibility="collapsed",
    )

    examples = ["AI fitness app for students", "Online tutoring marketplace", "Sustainable food delivery"]
    ex_cols = st.columns(3)
    for i, ex in enumerate(examples):
        with ex_cols[i]:
            st.markdown('<div class="example-chip">', unsafe_allow_html=True)
            if st.button(ex, key=f"ex_{i}", use_container_width=True):
                st.session_state["idea"] = ex
            st.markdown("</div>", unsafe_allow_html=True)

    if "idea" in st.session_state and not idea:
        idea = st.session_state["idea"]

    st.markdown("<div style='height:0.75rem'></div>", unsafe_allow_html=True)
    generate_btn = st.button("Generate startup plan →", use_container_width=True)


# ─────────────────────────────────────────────────────────────
# Run workflow
# ─────────────────────────────────────────────────────────────
if generate_btn:
    if not idea or len(idea.strip()) < 5:
        st.error("Enter a startup idea with at least 5 characters.")
    else:
        st.markdown('<div class="section-label">Pipeline</div>', unsafe_allow_html=True)
        rail_slot = st.empty()
        rail_slot.markdown(render_rail(0), unsafe_allow_html=True)
        status = st.empty()

        try:
            workflow = build_graph()
            step_ref = {"i": 0}

            def tick():
                for i, (_, name, _, _) in enumerate(AGENTS):
                    step_ref["i"] = i
                    rail_slot.markdown(render_rail(i), unsafe_allow_html=True)
                    status.markdown(f"**{name} Agent** is working…")
                    time.sleep(8)
                rail_slot.markdown(render_rail(len(AGENTS)), unsafe_allow_html=True)

            t = threading.Thread(target=tick, daemon=True)
            t.start()

            result = workflow.invoke(
                {
                    "idea": idea.strip(),
                    "ceo_report": "",
                    "market_report": "",
                    "branding_report": "",
                    "finance_report": "",
                    "content_report": "",
                    "uiux_report": "",
                    "final_report": "",
                }
            )

            rail_slot.markdown(render_rail(len(AGENTS)), unsafe_allow_html=True)
            status.empty()
            st.success(f"All 6 agents finished. Report ready for \u201c{idea}\u201d.")

            st.markdown('<div class="section-label" style="margin-top:2rem;">Report</div>', unsafe_allow_html=True)
            tab_labels = [f"{emoji} {name}" for emoji, name, _, _ in AGENTS] + ["📄 Full report"]
            tabs = st.tabs(tab_labels)

            for i, (emoji, name, desc, key) in enumerate(AGENTS):
                with tabs[i]:
                    st.markdown(f'<p style="color:var(--muted); margin-bottom:0.75rem;">{desc}</p>', unsafe_allow_html=True)
                    st.markdown(
                        f'<div class="report-body">{result.get(key, "No report generated.")}</div>',
                        unsafe_allow_html=True,
                    )

            with tabs[-1]:
                st.text_area("Full report", value=result.get("final_report", ""), height=500, label_visibility="collapsed")

            st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
            col_a, col_b, col_c = st.columns([1, 2, 1])
            with col_b:
                ts = datetime.now().strftime("%Y%m%d_%H%M%S")
                st.download_button(
                    label="⬇ Download full report (.txt)",
                    data=result.get("final_report", ""),
                    file_name=f"startup_report_{ts}.txt",
                    mime="text/plain",
                    use_container_width=True,
                )

        except Exception as e:
            rail_slot.empty()
            status.empty()
            st.error(f"Something went wrong: {e}")
            st.markdown("Check that `GROQ_API_KEY` is set correctly in `.env` — get a free key at https://console.groq.com")


# ─────────────────────────────────────────────────────────────
# Footer
# ─────────────────────────────────────────────────────────────
st.markdown(
    '<div class="footer">Built with LangGraph, LangChain, Groq Llama 3.1, DuckDuckGo and Streamlit — zero-cost stack.</div>',
    unsafe_allow_html=True,
)
