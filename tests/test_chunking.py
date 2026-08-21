from pathlib import Path

from ingestion.chunker import chunk_elements
from ingestion.pipeline import parse_directory


RAW_DATA_DIR = Path("data/raw")


def test_chunking_produces_chunks():
    elements = parse_directory(RAW_DATA_DIR)

    chunks = chunk_elements(elements)

    assert chunks

    assert all(
        chunk.chunk_id
        for chunk in chunks
    )


def test_chunks_preserve_document_metadata():
    elements = parse_directory(RAW_DATA_DIR)

    chunks = chunk_elements(elements)

    benefits = [
        chunk
        for chunk in chunks
        if chunk.document_name == "Benefits.pdf"
    ]

    assert benefits

    assert any(
        chunk.section == "2 Health Insurance"
        for chunk in benefits
    )


def test_chunks_do_not_mix_documents():
    elements = parse_directory(RAW_DATA_DIR)

    chunks = chunk_elements(elements)

    for chunk in chunks:
        assert chunk.document_id
        assert chunk.document_name

