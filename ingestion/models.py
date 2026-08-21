from dataclasses import dataclass, field
from typing import Any


@dataclass
class DocumentSection:
    document_id: str
    document_name: str
    source_path: str
    document_type: str
    section: str
    subsection: str | None
    page_number: int | None
    content: str
    metadata: dict[str, Any] = field(default_factory=dict)

