import re
from pathlib import Path

from .models import DocumentMetadata


VERSION_PATTERN = re.compile(
    r"\bVersion\s+([0-9]+(?:\.[0-9]+)?)",
    flags=re.IGNORECASE,
)

YEAR_PATTERN = re.compile(r"\b(20\d{2})\b")

EFFECTIVE_PATTERN = re.compile(
    r"\bEffective\s*:\s*"
    r"([A-Za-z]+\s+\d{1,2},\s+\d{4})",
    flags=re.IGNORECASE,
)

PLAN_YEAR_PATTERN = re.compile(
    r"\bPlan Year\s*:\s*(20\d{2})\b",
    flags=re.IGNORECASE,
)

OWNER_PATTERN = re.compile(
    r"\bPolicy Owner\s*:\s*([^\n|]+)",
    flags=re.IGNORECASE,
)


def extract_metadata(
    path: Path,
    text: str,
) -> DocumentMetadata:

    document_id = path.stem.lower().replace(" ", "_")

    version = None
    effective_date = None
    document_year = None
    department = None
    policy_owner = None

    version_match = VERSION_PATTERN.search(text)

    if version_match:
        version = version_match.group(1)

    effective_match = EFFECTIVE_PATTERN.search(text)

    if effective_match:
        effective_date = effective_match.group(1)

    plan_year_match = PLAN_YEAR_PATTERN.search(text)

    if plan_year_match:
        document_year = int(
            plan_year_match.group(1)
        )
    else:
        year_match = YEAR_PATTERN.search(text)

        if year_match:
            document_year = int(
                year_match.group(1)
            )

    owner_match = OWNER_PATTERN.search(text)

    if owner_match:
        policy_owner = owner_match.group(1).strip()

    # For this corpus, department information may
    # appear in the document header rather than as
    # "Department: ...".
    department_match = re.search(
        r"\|\s*([^|\n]+?)\s*\|"
        r"\s*(?:Plan Year|Effective|Version)",
        text,
        flags=re.IGNORECASE,
    )

    if department_match:
        candidate = department_match.group(1).strip()

        if candidate:
            department = candidate

    return DocumentMetadata(
        document_id=document_id,
        document_name=path.name,
        document_type=path.suffix.lower().lstrip("."),
        version=version,
        effective_date=effective_date,
        document_year=document_year,
        department=department,
        policy_owner=policy_owner,
    )

