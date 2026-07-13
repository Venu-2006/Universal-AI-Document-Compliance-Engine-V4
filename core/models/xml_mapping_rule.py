from dataclasses import dataclass

from core.models.base_rule import BaseRule


@dataclass
class XMLMappingRule(BaseRule):

    field_name: str = ""

    xml_tag: str = ""

    mandatory: bool = False

    data_type: str = ""