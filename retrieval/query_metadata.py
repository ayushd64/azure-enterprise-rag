import re


def extract_query_metadata(
    query: str,
) -> dict:

    metadata = {}

    year_match = re.search(
        r"\b(20\d{2})\b",
        query,
    )

    if year_match:
        metadata["document_year"] = int(
            year_match.group(1)
        )

    return metadata

