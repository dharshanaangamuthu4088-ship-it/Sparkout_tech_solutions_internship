
from sklearn.feature_extraction.text import HashingVectorizer

# Create a lightweight text vectorizer
vectorizer = HashingVectorizer(
    n_features=4096,
    alternate_sign=False,
    norm="l2"
)


def generate_embeddings(texts):
    """
    Convert text into numerical vectors
    using lightweight word-based hashing.
    """

    embeddings = vectorizer.transform(texts)

    return embeddings.toarray()
