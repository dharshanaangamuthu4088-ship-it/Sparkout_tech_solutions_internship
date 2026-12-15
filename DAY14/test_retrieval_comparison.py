from services.knowledge_base import create_knowledge_base
from services.retriever import retrieve_documents
from services.semantic_retriever import semantic_search


# Load document chunks
chunks = create_knowledge_base()

question = "Which document is required to enter the exam hall?"


# Keyword retrieval
keyword_results = retrieve_documents(question, chunks)


# Semantic retrieval
semantic_results = semantic_search(question, chunks)


print("\nQUESTION:", question)


print("\n========== KEYWORD RETRIEVAL ==========")

for result in keyword_results:

    print("\nSource:", result["source"])
    print("Score:", result["score"])
    print("Content:", result["content"][:150])


print("\n========== SEMANTIC RETRIEVAL ==========")

for result in semantic_results:

    print("\nSource:", result["source"])
    print("Score:", round(result["score"], 4))
    print("Content:", result["content"][:150])