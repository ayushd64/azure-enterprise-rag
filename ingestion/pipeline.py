from pathlib import Path

from .docx_parser import parse_docx
from .models import DocumentSection
from .pdf_parser import parse_pdf
from .xlsx_parser import parse_xlsx


SUPPORTED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".xlsx",
}


def parse_document(path: Path) -> list[DocumentSection]:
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


def parse_directory(directory: Path) -> list[DocumentSection]:
    sections: list[DocumentSection] = []

    for path in sorted(directory.iterdir()):
        if not path.is_file():
            continue

        if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        print(f"Parsing: {path.name}")

        document_sections = parse_document(path)
        sections.extend(document_sections)

        print(
            f"  extracted {len(document_sections)} sections"
        )

    return sections

if __name__ == "__main__":
    raw_directory = Path("data/raw")

    sections = parse_directory(raw_directory)

    print()
    print(f"Total sections extracted: {len(sections)}")

    for section in sections[:5]:
        print()
        print("=" * 80)
        print(section.document_name)
        print(f"Section: {section.section}")
        print(f"Page: {section.page_number}")
        print(section.content[:500])

