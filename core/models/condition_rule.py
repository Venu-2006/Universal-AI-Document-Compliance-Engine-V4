from dataclasses import dataclass

from core.models.base_rule import BaseRule


@dataclass
class ConditionRule(BaseRule):

    expression: str = ""

    operator: str = ""

    left_operand: str = ""

    right_operand: str = ""

    true_block: list = None

    false_block: list = None