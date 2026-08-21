from pathlib import Path

from retrieval.multi_query import (
    MultiQueryRetriever,
)


retriever = MultiQueryRetriever(
    Path("data/index")
)

query = (
    "What is the difference between "
    "the 2025 and 2026 Enterprise prices?"
)

print("=" * 100)
print(f"QUERY: {query}")
print("=" * 100)

results = retriever.search(
    query,
    top_k=10,
    per_query_k=5,
)

for result in results:

    print(
        f"\n[{result['rank']}] "
        f"score={result['score']:.6f} "
        f"source_query="
        f"{result['source_query']}"
    )

    print(
        f"{result['document_name']} "
        f"| {result['section']}"
    )

    print(
        result["content"][:500]
    )

