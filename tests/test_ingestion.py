from pathlib import Path

from ingestion.pipeline import parse_directory


RAW_DATA_DIR = Path("data/raw")


def test_parse_assignment_documents():
    elements = parse_directory(RAW_DATA_DIR)

    assert elements

    document_names = {
        element.document_name
        for element in elements
    }

    assert "ExpensePolicy.pdf" in document_names
    assert "TravelPolicy.docx" in document_names
    assert "Discounts.xlsx" in document_names


def test_pdf_sections_are_detected():
    elements = parse_directory(RAW_DATA_DIR)

    benefits = [
        element
        for element in elements
        if element.document_name == "Benefits.pdf"
    ]

    assert benefits

    sections = {
        element.section
        for element in benefits
        if element.section
    }

    assert any(
        "Overview" in section
        for section in sections
    )


def test_xlsx_contains_structured_rows():
    elements = parse_directory(RAW_DATA_DIR)

    discounts = [
        element
        for element in elements
        if element.document_name == "Discounts.xlsx"
    ]

    assert discounts

    assert all(
        element.sheet_name
        for element in discounts
    )

    assert all(
        element.row_number is not None
        for element in discounts
    )

