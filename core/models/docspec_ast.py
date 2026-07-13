from dataclasses import dataclass, field
from typing import List


from core.models.metadata_rule import DocumentMetadata


@dataclass
class MetadataSection:

    document: DocumentMetadata = field(default_factory=DocumentMetadata)

@dataclass
class FormattingSection:
    rows: List = field(default_factory=list)


@dataclass
class BrandingSection:
    rows: List = field(default_factory=list)


@dataclass
class XMLMappingSection:
    rows: List = field(default_factory=list)


@dataclass
class XMLValidationSection:
    rows: List = field(default_factory=list)


@dataclass
class ConditionSection:
    rows: List = field(default_factory=list)


@dataclass
class LayoutSection:
    rows: List = field(default_factory=list)


@dataclass
class TraceabilitySection:
    rows: List = field(default_factory=list)


@dataclass
class FooterSection:
    rows: List = field(default_factory=list)


@dataclass
class SectionMappingSection:
    rows: List = field(default_factory=list)


@dataclass
class TemplateSection:
    paragraphs: List = field(default_factory=list)


@dataclass
class DocSpecAST:

    metadata: MetadataSection = field(default_factory=MetadataSection)

    formatting: FormattingSection = field(default_factory=FormattingSection)

    branding: BrandingSection = field(default_factory=BrandingSection)

    xml_mapping: XMLMappingSection = field(default_factory=XMLMappingSection)

    xml_validation: XMLValidationSection = field(default_factory=XMLValidationSection)

    conditions: ConditionSection = field(default_factory=ConditionSection)

    layout: LayoutSection = field(default_factory=LayoutSection)

    traceability: TraceabilitySection = field(default_factory=TraceabilitySection)

    footer: FooterSection = field(default_factory=FooterSection)

    section_mapping: SectionMappingSection = field(default_factory=SectionMappingSection)

    template: TemplateSection = field(default_factory=TemplateSection)