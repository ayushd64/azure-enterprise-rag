from pathlib import Path

from retrieval.hybrid import HybridRetriever
from retrieval.metadata_reranker import (
    MetadataFilter,
)
from retrieval.reranker import (
    CrossEncoderReranker,
)


class RerankedHybridRetriever:

    def __init__(
        self,
        index_directory: Path,
        candidate_k: int = 20,
    ):
        self.hybrid = HybridRetriever(
            index_directory
        )

        self.metadata_filter = (
            MetadataFilter()
        )

        self.reranker = (
            CrossEncoderReranker()
        )

        self.candidate_k = candidate_k

    def search(
        self,
        query: str,
        top_k: int = 5,
    ) -> list[dict]:

        candidates = self.hybrid.search(
            query,
            top_k=self.candidate_k,
            candidate_k=self.candidate_k,
        )

        candidates = (
            self.metadata_filter.filter(
                query,
                candidates,
            )
        )

        return self.reranker.rerank(
            query,
            candidates,
            top_k=top_k,
        )

