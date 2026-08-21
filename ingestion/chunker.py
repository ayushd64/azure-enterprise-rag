from dataclasses import dataclass, field
from typing import Any

from .models import DocumentElement


@dataclass
class Chunk:
    chunk_id: str
    document_id: str
    document_name: str
    document_type: str

    content: str

    section: str | None = None
    subsection: str | None = None
    page_number: int | None = None
    sheet_name: str | None = None
    row_number: int | None = None

    metadata: dict[str, Any] = field(default_factory=dict)


def estimate_tokens(text: str) -> int:
    return max(1, len(text) // 4)


def _chunk_group(
    elements: list[DocumentElement],
    max_tokens: int,
    overlap_tokens: int,
) -> list[Chunk]:

    chunks: list[Chunk] = []

    current: list[DocumentElement] = []
    current_tokens = 0

    def create_chunk(
        chunk_elements: list[DocumentElement],
    ) -> Chunk:

        first = chunk_elements[0]

        return Chunk(
            chunk_id="",
            document_id=first.document_id,
            document_name=first.document_name,
            document_type=first.document_type,
            content="\n\n".join(
                element.content
                for element in chunk_elements
            ),
            section=first.section,
            subsection=first.subsection,
            page_number=first.page_number,
            sheet_name=first.sheet_name,
            row_number=first.row_number,
            metadata=dict(first.metadata),
        )

    def flush() -> None:
        nonlocal current
        nonlocal current_tokens

        if not current:
            return

        chunk = create_chunk(current)
        chunks.append(chunk)

        if overlap_tokens <= 0:
            current = []
            current_tokens = 0
            return

        overlap: list[DocumentElement] = []
        overlap_count = 0

        for element in reversed(current):

            tokens = estimate_tokens(
                element.content
            )

            if (
                overlap_count + tokens
                > overlap_tokens
            ):
                break

            overlap.insert(0, element)
            overlap_count += tokens

        current = overlap
        current_tokens = overlap_count

    for element in elements:

        tokens = estimate_tokens(
            element.content
        )

        if (
            current
            and current_tokens + tokens
            > max_tokens
        ):
            flush()

        current.append(element)
        current_tokens += tokens

    flush()

    return chunks


def chunk_elements(
    elements: list[DocumentElement],
    max_tokens: int = 500,
    overlap_tokens: int = 75,
) -> list[Chunk]:

    groups: dict[
        tuple[str, str | None, str | None],
        list[DocumentElement],
    ] = {}

    for element in elements:

        key = (
            element.document_id,
            element.section,
            element.subsection,
        )

        groups.setdefault(key, []).append(element)

    chunks: list[Chunk] = []

    for group_elements in groups.values():

        chunks.extend(
            _chunk_group(
                group_elements,
                max_tokens=max_tokens,
                overlap_tokens=overlap_tokens,
            )
        )

    for index, chunk in enumerate(chunks):
        chunk.chunk_id = (
            f"{chunk.document_id}-"
            f"{index:04d}"
        )

    return chunks

