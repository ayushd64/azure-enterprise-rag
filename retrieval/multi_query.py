from pathlib import Path

from retrieval.hybrid import HybridRetriever
from retrieval.query_decomposer import decompose_query
from retrieval.query_metadata import extract_query_metadata



class MultiQueryRetriever:

    def __init__(
        self,
        index_directory: Path,
    ):
        self.retriever = HybridRetriever(
            index_directory
        )

    def search(
        self,
        query: str,
        top_k: int = 5,
        per_query_k: int = 5,
    ) -> list[dict]:

        subqueries = decompose_query(query)

        grouped_results = []

        for subquery in subqueries:

            metadata_filter = extract_query_metadata(
                subquery
            )

            results = self.retriever.search(
                subquery,
                top_k=per_query_k,
                candidate_k=20,
                metadata_filter=metadata_filter,
            )



            for result in results:

                enriched = dict(result)
                enriched["source_query"] = subquery

                grouped_results.append(
                    enriched
                )

        # For multi-query questions, guarantee that
        # evidence from every subquery gets represented.
        selected = []
        selected_ids = set()

        if len(subqueries) > 1:

            quota = max(
                1,
                top_k // len(subqueries),
            )

            for subquery in subqueries:

                candidates = [
                    result
                    for result in grouped_results
                    if result["source_query"]
                    == subquery
                ]

                for result in candidates[:quota]:

                    chunk_id = result[
                        "chunk_id"
                    ]

                    if chunk_id in selected_ids:
                        continue

                    selected.append(result)
                    selected_ids.add(chunk_id)

        # Fill remaining slots using global score.
                # Fill remaining slots using global score.
        remaining = [
            result
            for result in grouped_results
            if result["chunk_id"] not in selected_ids
        ]

        remaining.sort(
            key=lambda x: x["score"],
            reverse=True,
        )

        selected.extend(
            remaining[
                : max(
                    0,
                    top_k - len(selected),
                )
            ]
        )

        # Do NOT globally sort here.
        #
        # The ordering already guarantees evidence
        # coverage across subqueries.
        for rank, result in enumerate(
            selected[:top_k],
            start=1,
        ):
            result["rank"] = rank

        return selected[:top_k]



