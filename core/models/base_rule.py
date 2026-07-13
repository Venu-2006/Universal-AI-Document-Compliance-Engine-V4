from dataclasses import dataclass


@dataclass
class BaseRule:

    rule_id: str

    category: str

    description: str = ""

    severity: str = "HIGH"

    priority: int = 1