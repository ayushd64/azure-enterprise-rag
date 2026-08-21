from pathlib import Path

from pypdf import PdfReader

from .models import DocumentSection


def parse_pdf(path: Path) -> list[DocumentSection]:
    reader = PdfReader(str(path))

    sections: list[DocumentSection] = []

    document_id = path.stem.lower().replace(" ", "_")

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        text = text.strip()

        if not text:
            continue

        sections.append(
            DocumentSection(
                document_id=document_id,
                document_name=path.name,
                source_path=str(path),
                document_type="pdf",
                section="",
                subsection=None,
                page_number=page_number,
                content=text,
                metadata={},
            )
        )

    return sections

