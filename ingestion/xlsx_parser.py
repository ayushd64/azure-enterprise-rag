from pathlib import Path

import openpyxl

from .models import DocumentElement


def parse_xlsx(path: Path) -> list[DocumentElement]:
    workbook = openpyxl.load_workbook(
        filename=path,
        data_only=True,
    )

    elements: list[DocumentElement] = []

    document_id = path.stem.lower().replace(" ", "_")

    for worksheet in workbook.worksheets:
        rows = list(
            worksheet.iter_rows(values_only=True)
        )

        if not rows:
            continue

        headers = [
            str(value).strip()
            if value is not None
            else f"column_{index + 1}"
            for index, value in enumerate(rows[0])
        ]

        for row_number, row in enumerate(
            rows[1:],
            start=2,
        ):
            values = list(row)

            if not any(
                value is not None
                for value in values
            ):
                continue

            fields = []

            for index, value in enumerate(values):
                if value is None:
                    continue

                header = (
                    headers[index]
                    if index < len(headers)
                    else f"column_{index + 1}"
                )

                fields.append(
                    f"{header}: {value}"
                )

            content = " | ".join(fields)

            elements.append(
                DocumentElement(
                    document_id=document_id,
                    document_name=path.name,
                    source_path=str(path),
                    document_type="xlsx",
                    content=content,
                    section=worksheet.title,
                    sheet_name=worksheet.title,
                    row_number=row_number,
                )
            )

    return elements

