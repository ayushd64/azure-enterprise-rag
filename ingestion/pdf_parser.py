import re
from pathlib import Path

from pypdf import PdfReader

from .models import DocumentElement


HEADING_PATTERN = re.compile(
    r"^\s*(\d+(?:\.\d+)*)[.)]?\s+(.+?)\s*$"
)


def is_heading(line: str) -> tuple[str, str] | None:
    match = HEADING_PATTERN.match(line)

    if not match:
        return None

    number = match.group(1)
    heading = match.group(2).strip()

    return number, heading


def is_header_line(line: str) -> bool:
    lowered = line.lower()

    return (
        "internal use only" in lowered
        or lowered.startswith("page ")
    )


def parse_pdf(path: Path) -> list[DocumentElement]:
    reader = PdfReader(str(path))

    elements: list[DocumentElement] = []

    document_id = path.stem.lower().replace(" ", "_")

    current_section: str | None = None
    current_subsection: str | None = None

    for page_number, page in enumerate(
        reader.pages,
        start=1,
    ):
        text = page.extract_text() or ""

        lines = [
            line.strip()
            for line in text.splitlines()
            if line.strip()
        ]

        buffer: list[str] = []

        def flush_buffer() -> None:
            if not buffer:
                return

            content = " ".join(buffer).strip()

            if content:
                elements.append(
                    DocumentElement(
                        document_id=document_id,
                        document_name=path.name,
                        source_path=str(path),
                        document_type="pdf",
                        content=content,
                        section=current_section,
                        subsection=current_subsection,
                        page_number=page_number,
                    )
                )

            buffer.clear()

        for line in lines:

            if is_header_line(line):
                continue

            heading = is_heading(line)

            if heading:
                flush_buffer()

                number, title = heading

                if "." not in number:
                    current_section = (
                        f"{number} {title}"
                    )
                    current_subsection = None
                else:
                    current_subsection = (
                        f"{number} {title}"
                    )

                continue

            buffer.append(line)

        flush_buffer()

    return elements

