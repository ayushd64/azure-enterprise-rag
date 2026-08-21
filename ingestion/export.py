import json
from dataclasses import asdict
from pathlib import Path

from .chunker import chunk_elements
from .pipeline import parse_directory


def export_chunks(
    input_directory: Path,
    output_file: Path,
) -> None:

    elements = parse_directory(
        input_directory
    )

    chunks = chunk_elements(elements)

    output_file.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with output_file.open(
        "w",
        encoding="utf-8",
    ) as file:

        for chunk in chunks:
            file.write(
                json.dumps(
                    asdict(chunk),
                    ensure_ascii=False,
                )
                + "\n"
            )

    print(
        f"Exported {len(chunks)} chunks "
        f"to {output_file}"
    )


if __name__ == "__main__":

    export_chunks(
        Path("data/raw"),
        Path("data/processed/chunks.jsonl"),
    )

