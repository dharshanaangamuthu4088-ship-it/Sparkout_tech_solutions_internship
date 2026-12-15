
from services.knowledge_base import create_knowledge_base
from services.retriever import retrieve_documents


# Prepare all document chunks
chunks = create_knowledge_base()

print("Total chunks available:", len(chunks))


# Ask a question
question = "What should students bring to the examination?"

results = retrieve_documents(question, chunks)

print("\nQuestion:", question)

if results:

    print("\nRetrieved Results:")

    for result in results:
        print("\nSource:", result["source"])
        print("Score:", result["score"])
        print("Content:", result["content"])

else:
    print("No matching information found.")
