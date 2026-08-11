from duckduckgo_search import DDGS


def web_search(query: str, max_results: int = 5) -> str:
    """
    Search the web using DuckDuckGo (100% free, no API key needed).
    Returns formatted search results as a string.
    """
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))

        if not results:
            return "No search results found."

        formatted = []
        for i, r in enumerate(results, 1):
            title = r.get("title", "No Title")
            href = r.get("href", "")
            body = r.get("body", "")
            formatted.append(f"{i}. {title}\n   URL: {href}\n   {body[:300]}...\n")

        return "\n".join(formatted)

    except Exception as e:
        return f"Search failed: {str(e)}. Proceeding without search results."