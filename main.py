from src.ingest import (
    load_candidates,
    build_candidate_text
)

from src.embeddings import (
    create_embeddings,
    save_embeddings
)

from src.retrieval import (
    build_index,
    save_index
)


def main():

    print("Loading candidates...")

    candidates = load_candidates(
        "data/candidates.jsonl"
    )

    print(
        f"Loaded {len(candidates)} candidates"
    )

    print("Building text corpus...")

    texts = [
        build_candidate_text(c)
        for c in candidates
    ]

    print("Generating embeddings...")

    embeddings = create_embeddings(
        texts
    )

    save_embeddings(
        embeddings
    )

    print(
        "Embeddings saved."
    )

    print(
        "Building FAISS index..."
    )

    index = build_index(
        embeddings
    )

    save_index(index)

    print(
        "FAISS index saved."
    )


if __name__ == "__main__":
    main()