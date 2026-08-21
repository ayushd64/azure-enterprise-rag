import json
from pathlib import Path

import numpy as np

from retrieval.embeddings import embed_texts


class LocalVectorStore:

    def __init__(self):

        self.chunks = []
        self.embeddings = None

    def load_chunks(
        self,
        chunk_file: Path,
    ):

        self.chunks = []

        with open(
            chunk_file,
            encoding="utf-8",
        ) as f:

            for line in f:
                self.chunks.append(
                    json.loads(line)
                )

    def build_embeddings(self):

        texts = [
            chunk["content"]
            for chunk in self.chunks
        ]

        self.embeddings = embed_texts(texts)

    def save(
        self,
        output_dir: Path,
    ):

        output_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        np.save(
            output_dir / "embeddings.npy",
            self.embeddings,
        )

        with open(
            output_dir / "chunks.json",
            "w",
            encoding="utf-8",
        ) as f:

            json.dump(
                self.chunks,
                f,
                ensure_ascii=False,
                indent=2,
            )

