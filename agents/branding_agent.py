from langchain_groq import ChatGroq
from prompts.branding_prompt import BRANDING_PROMPT
from dotenv import load_dotenv
import os

load_dotenv()

_llm = None

def get_llm():
    global _llm
    if _llm is None:
        _llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.9,
            groq_api_key=os.getenv("GROQ_API_KEY")
        )
    return _llm


def branding_agent(state: dict) -> dict:
    """Branding Agent: Creates a full brand identity for the startup."""
    idea = state["idea"]
    print("🎨 Branding Agent working...")

    try:
        llm = get_llm()
        prompt = BRANDING_PROMPT.format(idea=idea)
        response = llm.invoke(prompt)
        report = response.content
    except Exception as e:
        report = f"Branding Agent encountered an error: {str(e)}"

    return {"branding_report": report}