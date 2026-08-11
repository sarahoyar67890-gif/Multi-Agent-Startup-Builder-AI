from langchain_groq import ChatGroq
from prompts.content_prompt import CONTENT_PROMPT
from dotenv import load_dotenv
import os

load_dotenv()

_llm = None

def get_llm():
    global _llm
    if _llm is None:
        _llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=1.0,
            groq_api_key=os.getenv("GROQ_API_KEY")
        )
    return _llm


def content_agent(state: dict) -> dict:
    """Content Agent: Generates viral marketing copy and launch content."""
    idea = state["idea"]
    branding_context = state.get("branding_report", "")
    print("✍️ Content Agent working...")

    try:
        llm = get_llm()
        enriched_idea = f"{idea}\n\nBrand Context:\n{branding_context[:600]}" if branding_context else idea
        prompt = CONTENT_PROMPT.format(idea=enriched_idea)
        response = llm.invoke(prompt)
        report = response.content
    except Exception as e:
        report = f"Content Agent encountered an error: {str(e)}"

    return {"content_report": report}