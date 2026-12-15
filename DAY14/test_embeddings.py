
from services.knowledge_base import create_knowledge_base
from services.embedding_service import generate_embeddings

# Load document chunks
chunks = create_knowledge_base()

# Extract chunk text
texts = []

for chunk in chunks:
    texts.append(chunk["content"])

# Generate embeddings
embeddings = generate_embeddings(texts)

print("Total chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)

print("\nFirst chunk embedding:")
print(embeddings[0])
