from pathlib import Path

from docx import Document

from .models import DocumentSection


def parse_docx(path: Path) -> list[DocumentSection]:
    document = Document(str(path))

    sections: list[DocumentSection] = []

    document_id = path.stem.lower().replace(" ", "_")

    current_section = ""
    current_subsection: str | None = None
    content_buffer: list[str] = []

    def flush_buffer() -> None:
        if not content_buffer:
            return

        content = "\n".join(content_buffer).strip()

        if content:
            sections.append(
                DocumentSection(
                    document_id=document_id,
                    document_name=path.name,
                    source_path=str(path),
                    document_type="docx",
                    section=current_section,
                    subsection=current_subsection,
                    page_number=None,
                    content=content,
                    metadata={},
                )
            )

        content_buffer.clear()

    for paragraph in document.paragraphs:
        text = paragraph.text.strip()

        if not text:
            continue

        style_name = paragraph.style.name if paragraph.style is not None else ""
        style = style_name.lower()

        if "heading 1" in style:
            flush_buffer()
            current_section = text
            current_subsection = None

        elif "heading 2" in style:
            flush_buffer()
            current_subsection = text

        else:
            content_buffer.append(text)

    flush_buffer()

    return sections

