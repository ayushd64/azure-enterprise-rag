from pathlib import Path

from retrieval.bm25 import BM25Retriever
from retrieval.retriever import LocalRetriever


class HybridRetriever:

    def __init__(
        self,
        index_directory: Path,
        rrf_k: int = 60,
    ):
        self.vector = LocalRetriever(
            index_directory
        )

        self.bm25 = BM25Retriever(
            index_directory
        )

        self.rrf_k = rrf_k

    def search(
        self,
        query: str,
        top_k: int = 5,
        candidate_k: int = 20,
        metadata_filter: dict | None = None,
    ) -> list[dict]:

        vector_results = self.vector.search(
            query,
            top_k=candidate_k,
        )

        bm25_results = self.bm25.search(
            query,
            top_k=candidate_k,
        )

        if metadata_filter:
            vector_results = [
                result
                for result in vector_results
                if all(
                    result.get("metadata", {}).get(key) == value
                    for key, value in metadata_filter.items()
                )
            ]

            bm25_results = [
                result
                for result in bm25_results
                if all(
                    result.get("metadata", {}).get(key) == value
                    for key, value in metadata_filter.items()
                )
            ]


        fused = {}

        for result in vector_results:

            chunk_id = result["chunk_id"]

            fused.setdefault(
                chunk_id,
                {
                    "chunk": result,
                    "score": 0.0,
                },
            )

            fused[chunk_id]["score"] += (
                1
                / (
                    self.rrf_k
                    + result["rank"]
                )
            )

        for result in bm25_results:

            chunk_id = result["chunk_id"]

            fused.setdefault(
                chunk_id,
                {
                    "chunk": result,
                    "score": 0.0,
                },
            )

            fused[chunk_id]["score"] += (
                1
                / (
                    self.rrf_k
                    + result["rank"]
                )
            )

        ranked = sorted(
            fused.values(),
            key=lambda x: x["score"],
            reverse=True,
        )

        results = []

        for rank, item in enumerate(
            ranked[:top_k],
            start=1,
        ):

            result = dict(
                item["chunk"]
            )

            result["score"] = item["score"]
            result["rank"] = rank

            results.append(result)

        return results

