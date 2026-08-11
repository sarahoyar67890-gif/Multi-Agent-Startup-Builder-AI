from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings

_vectorstore = None


def get_vectorstore():
    """
    Lazy-load the ChromaDB vectorstore using a free local embedding model.
    Uses sentence-transformers (no API key required).
    """
    global _vectorstore
    if _vectorstore is None:
        embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
        _vectorstore = Chroma(
            collection_name="startup_memory",
            embedding_function=embeddings,
            persist_directory="memory_db"
        )
    return _vectorstore


def save_memory(text: str) -> bool:
    """Save text into the vector memory store."""
    try:
        vs = get_vectorstore()
        vs.add_texts([text])
        return True
    except Exception as e:
        print(f"Memory save failed: {e}")
        return False


def retrieve_memory(query: str, k: int = 3) -> list:
    """Retrieve the k most similar documents from memory."""
    try:
        vs = get_vectorstore()
        docs = vs.similarity_search(query, k=k)
        return docs
    except Exception as e:
        print(f"Memory retrieval failed: {e}")
        return []


def format_memory_context(query: str) -> str:
    """Retrieve memory and return as a formatted string for prompts."""
    docs = retrieve_memory(query)
    if not docs:
        return "No relevant memory found."
    return "\n\n".join([doc.page_content for doc in docs])