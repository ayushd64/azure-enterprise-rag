from sentence_transformers import CrossEncoder


class CrossEncoderReranker:

    def __init__(
        self,
        model_name: str = (
            "cross-encoder/"
            "ms-marco-MiniLM-L-6-v2"
        ),
    ):
        self.model = CrossEncoder(
            model_name
        )

    def rerank(
        self,
        query: str,
        results: list[dict],
        top_k: int = 5,
    ) -> list[dict]:

        if not results:
            return []

        pairs = [
            (
                query,
                result["content"],
            )
            for result in results
        ]

        scores = self.model.predict(
            pairs
        )

        reranked = []

        for result, score in zip(
            results,
            scores,
        ):

            updated = dict(result)

            updated["reranker_score"] = float(
                score
            )

            reranked.append(updated)

        reranked.sort(
            key=lambda x: x[
                "reranker_score"
            ],
            reverse=True,
        )

        for rank, result in enumerate(
            reranked[:top_k],
            start=1,
        ):
            result["rank"] = rank

        return reranked[:top_k]

