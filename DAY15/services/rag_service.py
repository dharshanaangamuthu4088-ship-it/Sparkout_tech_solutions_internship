from services.knowledge_base import create_knowledge_base
from services.semantic_retriever import (
    semantic_search,
    initialize_embeddings
)
from services.llm_service import generate_answer


# Load documents and create chunks once
chunks = create_knowledge_base()

# Generate document embeddings once
initialize_embeddings(chunks)


def ask_question(question):

    # Retrieve relevant chunks
    results = semantic_search(question, chunks)

    if not results:
        return {
            "answer": "Not found in the available documents.",
            "sources": []
        }

    # Prepare context for Gemini
    context = ""
    sources = []

    for result in results:

        context += f"""
Source: {result["source"]}

Content:
{result["content"]}

"""

        if result["source"] not in sources:
            sources.append(result["source"])

    # Generate grounded answer
    answer = generate_answer(question, context)

    # Remove irrelevant sources when answer is not found
    if "not found in the available documents" in answer.lower():
        return {
            "answer": answer,
            "sources": []
        }

    return {
        "answer": answer,
        "sources": sources
    }