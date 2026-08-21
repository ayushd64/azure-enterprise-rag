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


def evaluate_retriever(
    name,
    retriever,
    questions,
):
    results = []

    for question in questions:

        # Only evaluate answerable, non-ambiguous questions.
        if not question["answerable"]:
            continue

        if question["ambiguous"]:
            continue

        retrieved = retriever.search(
            question["question"],
            top_k=5,
        )

        metrics = evaluate_results(
            retrieved,
            question["expected_evidence"],
        )

        results.append(metrics)

    total = len(results)

    hit_at_1 = sum(
        result["hit_at_1"]
        for result in results
    ) / total

    hit_at_3 = sum(
        result["hit_at_3"]
        for result in results
    ) / total

    hit_at_5 = sum(
        result["hit_at_5"]
        for result in results
    ) / total

    mrr = sum(
        result["reciprocal_rank"]
        for result in results
    ) / total

    evidence_recall = sum(
        result["evidence_recall_at_5"]
        for result in results
    ) / total

    return {
        "name": name,
        "hit_at_1": hit_at_1,
        "hit_at_3": hit_at_3,
        "hit_at_5": hit_at_5,
        "mrr": mrr,
        "evidence_recall": evidence_recall,
    }


def main():

    dataset = load_dataset()

    vector = LocalRetriever(
        INDEX_PATH
    )

    bm25 = BM25Retriever(
        INDEX_PATH
    )

    hybrid = HybridRetriever(
        INDEX_PATH
    )

    multi_query = MultiQueryRetriever(
        INDEX_PATH
    )

    retrievers = [
        (
            "Vector",
            vector,
        ),
        (
            "BM25",
            bm25,
        ),
        (
            "Hybrid RRF",
            hybrid,
        ),
        (
            "MultiQuery",
            multi_query,
        ),
    ]

    evaluations = []

    for name, retriever in retrievers:

        print()
        print(
            f"Evaluating {name}..."
        )

        evaluations.append(
            evaluate_retriever(
                name,
                retriever,
                dataset,
            )
        )

    print()
    print("=" * 90)
    print(
        "RETRIEVAL STRATEGY COMPARISON"
    )
    print("=" * 90)

    print(
        f"{'Retriever':<15}"
        f"{'Hit@1':>10}"
        f"{'Hit@3':>10}"
        f"{'Hit@5':>10}"
        f"{'MRR':>10}"
        f"{'Evidence@5':>15}"
    )

    print("-" * 90)

    for result in evaluations:

        print(
            f"{result['name']:<15}"
            f"{result['hit_at_1']:>9.1%}"
            f"{result['hit_at_3']:>10.1%}"
            f"{result['hit_at_5']:>10.1%}"
            f"{result['mrr']:>10.3f}"
            f"{result['evidence_recall']:>14.1%}"
        )

    output_path = Path(
        "evaluation/retrieval_comparison.json"
    )

    with output_path.open(
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            evaluations,
            file,
            indent=2,
        )

    print()
    print(
        f"Saved results to "
        f"{output_path}"
    )


if __name__ == "__main__":
    main()

