from pathlib import Path

from retrieval.vector_store import LocalVectorStore

store = LocalVectorStore()

store.load_chunks(
    Path("data/processed/chunks.jsonl")
)

store.build_embeddings()

store.save(
    Path("data/index")
)

print("Index built.")

