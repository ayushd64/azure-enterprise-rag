from dataclasses import dataclass, field
from typing import Any


@dataclass
class DocumentElement:
    document_id: str
    document_name: str
    source_path: str
    document_type: str

    content: str

    section: str | None = None
    subsection: str | None = None

    page_number: int | None = None
    sheet_name: str | None = None
    row_number: int | None = None

    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class DocumentMetadata:
    document_id: str
    document_name: str
    document_type: str

    version: str | None = None
    effective_date: str | None = None
    expiration_date: str | None = None
    document_year: int | None = None

    department: str | None = None
    policy_owner: str | None = None

    metadata: dict[str, Any] = field(default_factory=dict)

