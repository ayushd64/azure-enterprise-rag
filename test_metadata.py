from pathlib import Path

from retrieval.metadata_hybrid import (
    MetadataAwareHybridRetriever,
)


retriever = MetadataAwareHybridRetriever(
    Path("data/index")
)


queries = [
    "What is the Enterprise plan price?",
    "What is the Enterprise plan price per seat per month in 2026?",
    "What is the difference between the 2025 and 2026 Enterprise prices?",
]


for query in queries:

    print()
    print("=" * 100)
    print(f"QUERY: {query}")
    print("=" * 100)

    results = retriever.search(
        query,
        top_k=5,
    )

    for result in results:

        metadata = result.get(
            "metadata",
            {}
        )

        print(
            f"\n[{result['rank']}] "
            f"score={result['score']:.6f} "
            f"year={metadata.get('document_year')}"
        )

        print(
            f"{result['document_name']} "
            f"| {result['section']}"
        )

        print(
            result["content"][:500]
        )

