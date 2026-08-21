import json
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


from retrieval.retriever import LocalRetriever
from retrieval.bm25 import BM25Retriever
from retrieval.hybrid import HybridRetriever
from retrieval.multi_query import MultiQueryRetriever

from evaluation.retrieval_metrics import evaluate_results


DATASET_PATH = Path("evaluation/dataset.json")
INDEX_PATH = Path("data/index")


def load_dataset():
    with DATASET_PATH.open(
        encoding="utf-8"
    ) as file:
        return json.load(file)


def main():

    dataset = load_dataset()

    retrievers = {
        "Vector": LocalRetriever(INDEX_PATH),
        "Hybrid": HybridRetriever(INDEX_PATH),
        "MultiQuery": MultiQueryRetriever(INDEX_PATH),
    }

    for question in dataset:

        if not question["answerable"]:
            continue

        if question["ambiguous"]:
            continue

        print()
        print("=" * 100)
        print(question["id"])
        print(question["question"])
        print("=" * 100)

        for name, retriever in retrievers.items():

            results = retriever.search(
                question["question"],
                top_k=5,
            )

            metrics = evaluate_results(
                results,
                question["expected_evidence"],
            )

            print(
                f"{name:<12} "
                f"rank={metrics['first_relevant_rank']} "
                f"evidence="
                f"{metrics['matched_evidence_count']}/"
                f"{metrics['expected_evidence_count']}"
            )

            if (
                question["id"] == "Q007"
                or metrics["evidence_recall_at_5"] < 1.0
            ):
                for result in results:

                    print(
                        f"    [{result['rank']}] "
                        f"{result['document_name']} | "
                        f"{result['section']}"
                    )


if __name__ == "__main__":
    main()

