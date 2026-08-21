from pathlib import Path

from retrieval.hybrid import HybridRetriever
from retrieval.metadata_reranker import (
    MetadataAwareReranker,
)


class MetadataAwareHybridRetriever:

    def __init__(
        self,
        index_directory: Path,
    ):
        self.hybrid = HybridRetriever(
            index_directory
        )

        self.reranker = (
            MetadataAwareReranker()
        )

    def search(
        self,
        query: str,
        top_k: int = 5,
        candidate_k: int = 20,
    ) -> list[dict]:

        candidates = self.hybrid.search(
            query,
            top_k=candidate_k,
            candidate_k=candidate_k,
        )

        reranked = self.reranker.rerank(
            query,
            candidates,
        )

        return reranked[:top_k]

