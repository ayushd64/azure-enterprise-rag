from pathlib import Path

import openpyxl

from .models import DocumentSection


def parse_xlsx(path: Path) -> list[DocumentSection]:
    workbook = openpyxl.load_workbook(
        filename=path,
        data_only=True,
    )

    sections: list[DocumentSection] = []

    document_id = path.stem.lower().replace(" ", "_")

    for worksheet in workbook.worksheets:
        rows = worksheet.iter_rows(values_only=True)

        for row_number, row in enumerate(rows, start=1):
            values = [
                str(value).strip()
                for value in row
                if value is not None
            ]

            if not values:
                continue

            content = " | ".join(values)

            sections.append(
                DocumentSection(
                    document_id=document_id,
                    document_name=path.name,
                    source_path=str(path),
                    document_type="xlsx",
                    section=worksheet.title,
                    subsection=None,
                    page_number=None,
                    content=content,
                    metadata={
                        "sheet": worksheet.title,
                        "row_number": row_number,
                    },
                )
            )

    return sections

