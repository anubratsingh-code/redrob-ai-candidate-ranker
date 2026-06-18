import faiss
import numpy as np


def build_index(vectors):

    vectors = vectors.astype("float32")

    dim = vectors.shape[1]

    index = faiss.IndexFlatIP(dim)

    index.add(vectors)

    return index


def save_index(
    index,
    path="models/candidate.index"
):

    faiss.write_index(
        index,
        path
    )