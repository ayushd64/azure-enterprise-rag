def evaluate_results(
    results,
    expected_evidence,
):
    first_relevant_rank = None
    matched = []

    for evidence in expected_evidence:

        for result in results:

            if (
                result["document_name"]
                == evidence["document"]
                and result["section"]
                == evidence["section"]
            ):
                matched.append(evidence)
                break

    for result in results:

        if any(
            result["document_name"]
            == evidence["document"]
            and result["section"]
            == evidence["section"]
            for evidence in expected_evidence
        ):
            first_relevant_rank = result["rank"]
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

    evidence_recall = (
        len(matched)
        / len(expected_evidence)
        if expected_evidence
        else None
    )

    return {
        "first_relevant_rank": first_relevant_rank,
        "hit_at_1": hit_at_1,
        "hit_at_3": hit_at_3,
        "hit_at_5": hit_at_5,
        "reciprocal_rank": reciprocal_rank,
        "matched_evidence_count": len(matched),
        "expected_evidence_count": len(
            expected_evidence
        ),
        "evidence_recall_at_5": evidence_recall,
    }

