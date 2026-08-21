from pathlib import Path
import json
import re

from rank_bm25 import BM25Okapi


def tokenize(text: str) -> list[str]:
    return re.findall(
        r"\b\w+\b",
        text.lower(),
    )


class BM25Retriever:

    def __init__(
        self,
        index_directory: Path,
    ):
        with open(
            index_directory / "chunks.json",
            encoding="utf-8",
        ) as file:
            self.chunks = json.load(file)

        corpus = [
            tokenize(chunk["content"])
            for chunk in self.chunks
        ]

        self.bm25 = BM25Okapi(corpus)

    def search(
        self,
        query: str,
        top_k: int = 5,
    ) -> list[dict]:

        query_tokens = tokenize(query)

        scores = self.bm25.get_scores(
            query_tokens
        )

        ranked_indices = sorted(
            range(len(scores)),
            key=lambda i: scores[i],
            reverse=True,
        )[:top_k]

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

