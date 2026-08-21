from pathlib import Path

import numpy as np

from retrieval.embeddings import embed_query


class LocalRetriever:

    def __init__(
        self,
        index_directory: Path,
    ):
        self.index_directory = index_directory

        self.embeddings = np.load(
            index_directory / "embeddings.npy"
        )

        import json

        with open(
            index_directory / "chunks.json",
            encoding="utf-8",
        ) as file:
            self.chunks = json.load(file)

    def search(
        self,
        query: str,
        top_k: int = 5,
    ) -> list[dict]:

        query_embedding = embed_query(query)

        scores = self.embeddings @ query_embedding

        ranked_indices = np.argsort(
            scores
        )[::-1][:top_k]

        results = []

        for rank, index in enumerate(
            ranked_indices,
            start=1,
        ):
            chunk = dict(self.chunks[index])

            chunk["score"] = float(
                scores[index]
            )

            chunk["rank"] = rank

            results.append(chunk)

        return results

