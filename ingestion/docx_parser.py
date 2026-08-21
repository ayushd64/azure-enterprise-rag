from pathlib import Path

from docx import Document

from .models import DocumentElement


def parse_docx(path: Path) -> list[DocumentElement]:
    document = Document(str(path))

    elements: list[DocumentElement] = []

    document_id = path.stem.lower().replace(" ", "_")

    current_section: str | None = None
    current_subsection: str | None = None

    for paragraph_number, paragraph in enumerate(
        document.paragraphs,
        start=1,
    ):
        text = paragraph.text.strip()

        if not text:
            continue

        style_name = paragraph.style.name if paragraph.style is not None else ""
        style = style_name.lower()

        if "heading 1" in style:
            current_section = text
            current_subsection = None
            continue

        if "heading 2" in style:
            current_subsection = text
            continue

        elements.append(
            DocumentElement(
                document_id=document_id,
                document_name=path.name,
                source_path=str(path),
                document_type="docx",
                content=text,
                section=current_section,
                subsection=current_subsection,
                metadata={
                    "paragraph_number": paragraph_number,
                    "element_type": "paragraph",
                },
            )
        )

    for table_number, table in enumerate(
        document.tables,
        start=1,
    ):
        rows = []

        for row in table.rows:
            values = [
                cell.text.strip()
                for cell in row.cells
            ]

            if any(values):
                rows.append(values)

        if not rows:
            continue

        headers = rows[0]

        for row_number, row in enumerate(
            rows[1:],
            start=2,
        ):
            fields = []

            for index, value in enumerate(row):
                if not value:
                    continue

                header = (
                    headers[index]
                    if index < len(headers)
                    else f"column_{index + 1}"
                )

                fields.append(
                    f"{header}: {value}"
                )

            if not fields:
                continue

            elements.append(
                DocumentElement(
                    document_id=document_id,
                    document_name=path.name,
                    source_path=str(path),
                    document_type="docx",
                    content=" | ".join(fields),
                    section=current_section,
                    subsection=current_subsection,
                    metadata={
                        "table_number": table_number,
                        "row_number": row_number,
                        "element_type": "table_row",
                    },
                )
            )

    return elements

