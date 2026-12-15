from services.embedding_service import generate_embeddings
from services.similarity import cosine_similarity


sentences = [
    "Students must bring their hall ticket to examinations.",
    "Students should carry their exam admission ticket.",
    "The library closes at five in the evening."
]


# Generate embeddings
embeddings = generate_embeddings(sentences)


# Compare similar sentences
score1 = cosine_similarity(embeddings[0], embeddings[1])


# Compare different sentences
score2 = cosine_similarity(embeddings[0], embeddings[2])


print("Similar sentences score:", round(float(score1), 4))

print("Different sentences score:", round(float(score2), 4))
