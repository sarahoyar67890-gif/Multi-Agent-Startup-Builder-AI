from langchain_groq import ChatGroq
from prompts.uiux_prompt import UIUX_PROMPT
from dotenv import load_dotenv
import os

load_dotenv()

_llm = None

def get_llm():
    global _llm
    if _llm is None:
        _llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.8,
            groq_api_key=os.getenv("GROQ_API_KEY")
        )
    return _llm


def uiux_agent(state: dict) -> dict:
    """UI/UX Agent: Designs the product experience and app blueprint."""
    idea = state["idea"]
    branding_context = state.get("branding_report", "")
    market_context = state.get("market_report", "")
    print("🖥️ UI/UX Agent working...")

    try:
        llm = get_llm()
        context_parts = []
        if branding_context:
            context_parts.append(f"Brand Identity:\n{branding_context[:500]}")
        if market_context:
            context_parts.append(f"Target Audience:\n{market_context[:400]}")

        enriched_idea = idea
        if context_parts:
            enriched_idea = f"{idea}\n\n" + "\n\n".join(context_parts)

        prompt = UIUX_PROMPT.format(idea=enriched_idea)
        response = llm.invoke(prompt)
        report = response.content
    except Exception as e:
        report = f"UI/UX Agent encountered an error: {str(e)}"

    return {"uiux_report": report}