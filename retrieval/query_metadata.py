import re


def extract_query_metadata(
    query: str,
) -> dict:

    years = [
        int(year)
        for year in re.findall(
            r"\b(20\d{2})\b",
            query,
        )
    ]

    # Remove duplicates while preserving order.
    years = list(dict.fromkeys(years))

    metadata = {}

    if len(years) == 1:
        metadata["document_year"] = years[0]

    elif len(years) > 1:
        metadata["document_years"] = years

    return metadata

