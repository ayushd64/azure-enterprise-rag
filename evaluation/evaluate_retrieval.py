import json
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from retrieval.retriever import LocalRetriever


DATASET_PATH = Path(
    "evaluation/dataset.json"
)

INDEX_PATH = Path(
    "data/index"
)


def load_dataset():
    with DATASET_PATH.open(
        encoding="utf-8"
    ) as file:
        return json.load(file)


def evidence_match(result, evidence):
    return (
        result["document_name"]
        == evidence["document"]
        and result["section"]
        == evidence["section"]
    )


def evaluate_question(
    retriever,
    question,
    top_k=5,
):
    results = retriever.search(
        question["question"],
        top_k=top_k,
    )

    expected_evidence = question[
        "expected_evidence"
    ]

    matched_evidence = []

    for evidence in expected_evidence:

        matched = any(
            evidence_match(
                result,
                evidence,
            )
            for result in results
        )

        if matched:
            matched_evidence.append(
                evidence
            )

    evidence_recall = (
        len(matched_evidence)
        / len(expected_evidence)
        if expected_evidence
        else None
    )

    first_relevant_rank = None

    for result in results:

        if any(
            evidence_match(
                result,
                evidence,
            )
            for evidence in expected_evidence
        ):
            first_relevant_rank = (
                result["rank"]
            )
            break

    hit_at_1 = (
        first_relevant_rank == 1
    )

    hit_at_3 = (
        first_relevant_rank is not None
        and first_relevant_rank <= 3
    )

    hit_at_5 = (
        first_relevant_rank is not None
        and first_relevant_rank <= 5
    )

    reciprocal_rank = (
        1 / first_relevant_rank
        if first_relevant_rank
        else 0
    )

    return {
        "id": question["id"],
        "question": question["question"],
        "answerable": question["answerable"],
        "ambiguous": question["ambiguous"],
        "expected_evidence_count": len(
            expected_evidence
        ),
        "matched_evidence_count": len(
            matched_evidence
        ),
        "evidence_recall_at_5": (
            evidence_recall
        ),
        "hit_at_1": hit_at_1,
        "hit_at_3": hit_at_3,
        "hit_at_5": hit_at_5,
        "first_relevant_rank": (
            first_relevant_rank
        ),
        "reciprocal_rank": reciprocal_rank,
    }


def main():

    dataset = load_dataset()

    retriever = LocalRetriever(
        INDEX_PATH
    )

    results = []

    for question in dataset:

        results.append(
            evaluate_question(
                retriever,
                question,
            )
        )

    answerable = [
        result
        for result in results
        if result["answerable"]
        and not result["ambiguous"]
    ]

    def rate(key):

        return (
            sum(
                result[key]
                for result in answerable
            )
            / len(answerable)
        )

    mrr = (
        sum(
            result["reciprocal_rank"]
            for result in answerable
        )
        / len(answerable)
    )

    evidence_recall = (
        sum(
            result["evidence_recall_at_5"]
            for result in answerable
        )
        / len(answerable)
    )

    print()
    print("=" * 70)
    print("BASELINE RETRIEVAL EVALUATION")
    print("=" * 70)

    print(
        f"Evaluated answerable questions: "
        f"{len(answerable)}"
    )

    print(
        f"Hit@1: {rate('hit_at_1'):.1%}"
    )

    print(
        f"Hit@3: {rate('hit_at_3'):.1%}"
    )

    print(
        f"Hit@5: {rate('hit_at_5'):.1%}"
    )

    print(
        f"MRR: {mrr:.3f}"
    )

    print(
        f"Evidence Recall@5: "
        f"{evidence_recall:.1%}"
    )

    print()

    for result in results:

        print(
            f"{result['id']} | "
            f"rank={result['first_relevant_rank']} | "
            f"evidence="
            f"{result['matched_evidence_count']}/"
            f"{result['expected_evidence_count']} | "
            f"{result['question']}"
        )

    output_path = Path(
        "evaluation/baseline_retrieval.json"
    )

    with output_path.open(
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            results,
            file,
            indent=2,
        )


if __name__ == "__main__":
    main()

