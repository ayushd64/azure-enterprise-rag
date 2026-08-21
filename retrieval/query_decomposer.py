import re


def decompose_query(query: str) -> list[str]:
    years = re.findall(
        r"\b20\d{2}\b",
        query,
    )

    years = list(dict.fromkeys(years))

    # No multi-year comparison.
    if len(years) < 2:
        return [query]

    # Remove the year references.
    subject = re.sub(
        r"\b20\d{2}\b",
        "",
        query,
    )

    # Remove comparison language.
    subject = re.sub(
        r"\bwhat is\b",
        "",
        subject,
        flags=re.IGNORECASE,
    )

    subject = re.sub(
        r"\bdifference between\b",
        "",
        subject,
        flags=re.IGNORECASE,
    )

    subject = re.sub(
        r"\band\b",
        "",
        subject,
        flags=re.IGNORECASE,
    )

    # Remove duplicate articles.
    subject = re.sub(
        r"\bthe\b",
        "",
        subject,
        flags=re.IGNORECASE,
    )

    # Normalize plural.
    subject = re.sub(
        r"\bprices\b",
        "price",
        subject,
        flags=re.IGNORECASE,
    )

    subject = re.sub(
        r"\s+",
        " ",
        subject,
    ).strip()

    subject = subject.rstrip("?").strip()

    return [
    f"{subject.replace('price', '').strip()} subscription tier price per seat per month {year}"
    for year in years
]



