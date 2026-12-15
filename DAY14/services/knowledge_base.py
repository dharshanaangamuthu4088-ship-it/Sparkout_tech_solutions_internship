
from services.document_loader import load_documents
from services.text_chunker import split_text


def create_knowledge_base():

    documents = load_documents()

    all_chunks = []

    for document in documents:

        chunks = split_text(document["content"])

        for chunk in chunks:

            all_chunks.append({
                "content": chunk,
                "source": document["source"]
            })

    return all_chunks
