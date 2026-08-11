from langchain_groq import ChatGroq
from prompts.ceo_prompt import CEO_PROMPT
from dotenv import load_dotenv
import os

load_dotenv()

_llm = None

def get_llm():
    global _llm
    if _llm is None:
        _llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.7,
            groq_api_key=os.getenv("GROQ_API_KEY")
        )
    return _llm


def ceo_agent(state: dict) -> dict:
    """CEO Agent: Analyzes the startup idea and generates vision & strategy."""
    idea = state["idea"]
    print("👑 CEO Agent working...")

    try:
        llm = get_llm()
        prompt = CEO_PROMPT.format(idea=idea)
        response = llm.invoke(prompt)
        report = response.content
    except Exception as e:
        report = f"CEO Agent encountered an error: {str(e)}"

    return {"ceo_report": report}