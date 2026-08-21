from pathlib import Path

from retrieval.bm25 import BM25Retriever


retriever = BM25Retriever(
    Path("data/index")
)


queries = [
    "What is the Enterprise plan price?",
    "What is the Enterprise plan price per seat per month in 2026?",
    "How much can an employee spend on professional development without additional approval?",
    "What is the difference between the 2025 and 2026 Enterprise prices?",
    "What is the maximum hotel rate for domestic travel?",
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

        print()
        print(
            f"[{result['rank']}] "
            f"score={result['score']:.4f}"
        )

        print(
            f"{result['document_name']} "
            f"| {result['section']}"
        )

        print(
            result["content"][:500]
        )

