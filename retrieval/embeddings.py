from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"

_model = None


def get_model():
    global _model

    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)

    return _model


def embed_texts(texts: list[str]):
    model = get_model()

    return model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=True,
    )


def embed_query(query: str):
    model = get_model()

    return model.encode(
        query,
        normalize_embeddings=True,
    )

