from langchain_groq import ChatGroq
from prompts.market_prompt import MARKET_PROMPT
from tools.search_tool import web_search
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


def market_agent(state: dict) -> dict:
    """Market Research Agent: Searches the web and analyzes market data."""
    idea = state["idea"]
    print("📊 Market Research Agent working...")

    search1 = web_search(f"top startups competitors in {idea} market 2024")
    search2 = web_search(f"market size trends {idea} industry")
    combined_search = f"--- Search 1 ---\n{search1}\n\n--- Search 2 ---\n{search2}"

    try:
        llm = get_llm()
        prompt = MARKET_PROMPT.format(idea=idea, search_results=combined_search)
        response = llm.invoke(prompt)
        report = response.content
    except Exception as e:
        report = f"Market Agent encountered an error: {str(e)}"

    return {"market_report": report}