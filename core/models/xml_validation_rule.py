from dataclasses import dataclass

from core.models.base_rule import BaseRule


@dataclass
class XMLValidationRule(BaseRule):

    xml_tag: str = ""

    mandatory: bool = False

    validation_type: str = ""

    validation_value: str = ""

    description: str = ""