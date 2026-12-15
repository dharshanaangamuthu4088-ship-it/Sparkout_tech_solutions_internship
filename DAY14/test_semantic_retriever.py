from services.knowledge_base import create_knowledge_base
from services.semantic_retriever import semantic_search


# Load all document chunks
chunks = create_knowledge_base()

print("Total chunks:", len(chunks))


# Ask a question using different wording
question = "Which document is required to enter the exam hall?"

results = semantic_search(question, chunks)


print("\nQuestion:", question)

print("\nRetrieved Results:")

for result in results:

    print("\nSource:", result["source"])
    print("Similarity:", round(result["score"], 4))
    print("Content:", result["content"])