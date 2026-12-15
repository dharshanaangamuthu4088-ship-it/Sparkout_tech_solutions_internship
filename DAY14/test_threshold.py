from services.knowledge_base import create_knowledge_base
from services.semantic_retriever import semantic_search

chunks = create_knowledge_base()

questions = [
    "Which document is required to enter the exam hall?",
    "What is the salary of the college principal?"
]

for question in questions:

    print("\nQuestion:", question)

    results = semantic_search(question, chunks)

    if results:
        for result in results:
            print("Source:", result["source"])
            print("Similarity:", round(result["score"], 4))
    else:
        print("Answer: Not found in the available documents.")