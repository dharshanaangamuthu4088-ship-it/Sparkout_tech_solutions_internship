from services.text_chunker import split_text
from services.similarity import cosine_similarity
from services.document_loader import load_documents
from services.retriever import retrieve_documents


def test_text_chunking():

    text = "A" * 500

    chunks = split_text(text, chunk_size=300, overlap=50)

    assert len(chunks) == 2


def test_cosine_similarity():

    vector1 = [1, 0, 1]
    vector2 = [1, 0, 1]

    score = cosine_similarity(vector1, vector2)

    assert round(float(score), 2) == 1.00


def test_document_loading():

    documents = load_documents()

    assert len(documents) >= 5


def test_keyword_retrieval():

    chunks = [
        {
            "content": "Students must bring their hall ticket.",
            "source": "exam_rules.md"
        },
        {
            "content": "Students should maintain silence in library.",
            "source": "library_rules.txt"
        }
    ]

    results = retrieve_documents(
        "What should students bring?",
        chunks
    )

    assert len(results) > 0
    assert results[0]["source"] == "exam_rules.md"