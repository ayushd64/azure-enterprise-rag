from pathlib import Path

from .docx_parser import parse_docx
from .models import DocumentElement
from .pdf_parser import parse_pdf
from .xlsx_parser import parse_xlsx
from .metadata import extract_metadata, DocumentMetadata


SUPPORTED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".xlsx",
}


def read_source_text(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        from pypdf import PdfReader

        reader = PdfReader(str(path))

        return "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

    if path.suffix.lower() == ".docx":
        from docx import Document

        document = Document(str(path))

        paragraphs = [
            paragraph.text
            for paragraph in document.paragraphs
        ]

        return "\n".join(paragraphs)

    if path.suffix.lower() == ".xlsx":
        return ""

    return ""



def parse_document(path: Path) -> list[DocumentElement]:
    suffix = path.suffix.lower()

    if suffix == ".pdf":
        return parse_pdf(path)

    if suffix == ".docx":
        return parse_docx(path)

    if suffix == ".xlsx":
        return parse_xlsx(path)

    raise ValueError(
        f"Unsupported document type: {path.suffix}"
    )


def parse_directory(
    directory: Path,
) -> list[DocumentElement]:
    elements: list[DocumentElement] = []

    for path in sorted(directory.iterdir()):
        if not path.is_file():
            continue

        if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        print(f"Parsing: {path.name}")

        source_text = read_source_text(path)
        metadata = extract_metadata(path, source_text)
        document_elements = parse_document(path)

        for element in document_elements:
            element.metadata.update(
                {
                    "version": metadata.version,
                    "effective_date": metadata.effective_date,
                    "document_year": metadata.document_year,
                    "department": metadata.department,
                    "policy_owner": metadata.policy_owner,
                }
            )

        elements.extend(document_elements)

        print(
            f"  extracted "
            f"{len(document_elements)} elements"
        )

    return elements


if __name__ == "__main__":
    raw_directory = Path("data/raw")

    elements = parse_directory(raw_directory)

    print()
    print(
        f"Total elements extracted: "
        f"{len(elements)}"
    )

    for element in elements[:10]:
        print()
        print("=" * 80)
        print(element.document_name)
        print(f"Section: {element.section}")
        print(f"Subsection: {element.subsection}")
        print(f"Page: {element.page_number}")
        print(f"Sheet: {element.sheet_name}")
        print(f"Row: {element.row_number}")
        print(element.content[:500])

