# 🚀 Multi-Agent Startup Builder AI

6 specialized AI agents collaborate like a real startup team to generate a complete business plan from a single idea — **100% FREE stack**.

---

## 💸 Why This Stack Is Free

| Tool | Purpose | Cost |
|------|---------|------|
| **Groq API** (LLaMA3-8b) | Language model for all 6 agents | ✅ Free tier |
| **DuckDuckGo Search** | Market research web search | ✅ Free, no key |
| **ChromaDB** | Vector memory storage | ✅ Free, local |
| **sentence-transformers** | Local embeddings (no API) | ✅ Free, local |
| **Streamlit** | Frontend UI | ✅ Free |

> You only need **one API key**: Groq. Get it free at https://console.groq.com

---

## 🤖 Agent Team

| Agent | Role |
|-------|------|
| 👑 CEO Agent | Vision, mission, target audience, long-term goals |
| 📊 Market Agent | Competitors, market size, trends (uses DuckDuckGo) |
| 🎨 Branding Agent | Brand name, colors, personality, logo concept |
| 💰 Finance Agent | Revenue model, pricing tiers, projections |
| ✍️ Content Agent | LinkedIn post, Twitter thread, landing page copy |
| 🖥️ UI/UX Agent | App layout, user flow, features, UX principles |

---

## 📁 Project Structure

```
multi-agent-startup-builder/
│
├── app.py                    ← CLI entry point
├── requirements.txt
├── .env                      ← Only GROQ_API_KEY needed
├── README.md
│
├── agents/
│   ├── ceo_agent.py          ← Uses Groq LLaMA3
│   ├── market_agent.py       ← Uses Groq + DuckDuckGo search
│   ├── branding_agent.py
│   ├── finance_agent.py
│   ├── content_agent.py
│   └── uiux_agent.py
│
├── graph/
│   └── workflow.py           ← LangGraph state machine
│
├── tools/
│   ├── search_tool.py        ← DuckDuckGo (free, no key)
│   └── memory_tool.py        ← ChromaDB + local embeddings
│
├── prompts/
│   ├── ceo_prompt.py
│   ├── market_prompt.py
│   ├── branding_prompt.py
│   ├── finance_prompt.py
│   ├── content_prompt.py
│   └── uiux_prompt.py
│
├── frontend/
│   └── streamlit_app.py      ← Streamlit UI with tabs + download
│
└── outputs/
    └── reports/              ← Auto-saved reports
```

---

## ⚡ Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Add your Groq API key

Edit `.env`:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your free key at: **https://console.groq.com**

### 3. Run

**Streamlit UI (recommended):**
```bash
streamlit run frontend/streamlit_app.py
```

**Command line:**
```bash
python app.py
```

---

## 🌐 Example

Input: `"AI fitness app for university students"`

Output:
- ✅ CEO vision & mission
- ✅ Market size, top competitors, trends
- ✅ Brand name options, colors, logo concept
- ✅ Pricing tiers, revenue projections
- ✅ LinkedIn post, Twitter thread, landing page copy
- ✅ App screens, user flow, UX principles
- ✅ Downloadable `.txt` report

---

## 🔮 Future Features

- 🎨 Logo generation (Stable Diffusion)
- 📄 PDF pitch deck export
- 🎙️ Voice input
- 🤖 Agents debate each other

---

MIT License