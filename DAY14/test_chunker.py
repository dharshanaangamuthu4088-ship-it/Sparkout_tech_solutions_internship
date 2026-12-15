
from services.document_loader import load_documents
from services.text_chunker import split_text

documents = load_documents()

for document in documents:

    print("\nSource:", document["source"])

    chunks = split_text(document["content"])

    print("Total chunks:", len(chunks))

    for i, chunk in enumerate(chunks):
        print(f"\nChunk {i + 1}:")
        print(chunk)

    print("-" * 50)
