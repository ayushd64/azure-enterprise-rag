from pathlib import Path

from retrieval.retriever import LocalRetriever


retriever = LocalRetriever(
    Path("data/index")
)


queries = [
    "What is the employee monthly cost for the Silver health insurance plan?",
    "What is the maximum annual tuition reimbursement?",
    "What is the password minimum length?",
    "What is the Enterprise plan price?",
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
