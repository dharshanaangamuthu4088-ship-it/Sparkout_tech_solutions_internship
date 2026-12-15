import numpy as np

from services.embedding_service import generate_embeddings
from services.similarity import cosine_similarity


# Store document embeddings
document_embeddings = None


def initialize_embeddings(chunks):

    global document_embeddings

    texts = []

    for chunk in chunks:
        texts.append(chunk["content"])

    document_embeddings = generate_embeddings(texts)


def semantic_search(question, chunks, top_k=3, threshold=0.40):

    global document_embeddings

    if document_embeddings is None:
        initialize_embeddings(chunks)

    # Generate embedding only for the question
    question_embedding = generate_embeddings([question])[0]

    results = []

    for i, chunk in enumerate(chunks):

        score = cosine_similarity(
            question_embedding,
            document_embeddings[i]
        )

        if score >= threshold:

            results.append({
                "content": chunk["content"],
                "source": chunk["source"],
                "score": float(score)
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]