from pathlib import Path

from ingestion.pipeline import parse_directory


RAW_DATA_DIR = Path("data/raw")


def test_parse_assignment_documents():
    sections = parse_directory(RAW_DATA_DIR)

    assert sections

    document_names = {
        section.document_name
        for section in sections
    }

    assert "ExpensePolicy.pdf" in document_names
    assert "TravelPolicy.docx" in document_names
    assert "Discounts.xlsx" in document_names

