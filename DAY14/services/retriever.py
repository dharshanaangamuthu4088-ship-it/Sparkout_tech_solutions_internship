
import re


def retrieve_documents(question, chunks, top_k=3):

    question_words = set(re.findall(r"\b\w+\b", question.lower()))

    results = []

    for item in chunks:

        chunk = item["content"].lower()

        chunk_words = set(re.findall(r"\b\w+\b", chunk))

        score = len(question_words.intersection(chunk_words))

        if score > 0:
            results.append({
                "content": item["content"],
                "source": item["source"],
                "score": score
            })

    results.sort(key=lambda item: item["score"], reverse=True)

    return results[:top_k]
