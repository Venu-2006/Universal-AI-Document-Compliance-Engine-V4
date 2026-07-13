from dataclasses import dataclass

from core.models.base_rule import BaseRule


@dataclass
class TemplateRule(BaseRule):

    line_number: int = 0

    text: str = ""