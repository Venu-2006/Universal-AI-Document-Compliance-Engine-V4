from dataclasses import dataclass


@dataclass
class DocumentMetadata:

    document_name: str = ""
    document_type: str = ""
    business_unit: str = ""
    template_id: str = ""
    version: str = ""
    language: str = ""
    channel: str = ""
    page_count: str = ""