from langchain_groq import ChatGroq
from prompts.finance_prompt import FINANCE_PROMPT
from dotenv import load_dotenv
import os

load_dotenv()

_llm = None

def get_llm():
    global _llm
    if _llm is None:
        _llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.5,
            groq_api_key=os.getenv("GROQ_API_KEY")
        )
    return _llm


def finance_agent(state: dict) -> dict:
    """Finance Agent: Creates monetization and financial strategy."""
    idea = state["idea"]
    ceo_context = state.get("ceo_report", "")
    print("💰 Finance Agent working...")

    try:
        llm = get_llm()
        enriched_idea = f"{idea}\n\nCEO Vision Context:\n{ceo_context[:500]}" if ceo_context else idea
        prompt = FINANCE_PROMPT.format(idea=enriched_idea)
        response = llm.invoke(prompt)
        report = response.content
    except Exception as e:
        report = f"Finance Agent encountered an error: {str(e)}"

    return {"finance_report": report}