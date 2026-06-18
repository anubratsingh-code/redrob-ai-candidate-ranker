from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

def create_embeddings(texts):

    embeddings = model.encode(
        texts,
        batch_size=64,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    return embeddings


def save_embeddings(
    embeddings,
    path="models/candidate_embeddings.npy"
):

    np.save(path, embeddings)