from dataclasses import dataclass, field
from core.models.xml_validation_rule import XMLValidationRule
from core.models.xml_mapping_rule import XMLMappingRule
from core.models.xml_validation_rule import XMLValidationRule
from core.models.condition_rule import ConditionRule
@dataclass
class RuleRepository:

    metadata_rules: list = field(default_factory=list)

    formatting_rules: list = field(default_factory=list)

    branding_rules: list = field(default_factory=list)
    condition_rules: list[ConditionRule] = field(default_factory=list)
    xml_mapping_rules: list[XMLMappingRule] = field(default_factory=list)

    xml_validation_rules: list[XMLValidationRule] = field(default_factory=list)

    condition_rules: list = field(default_factory=list)

    layout_rules: list = field(default_factory=list)

    footer_rules: list = field(default_factory=list)

    section_rules: list = field(default_factory=list)

    template_rules: list = field(default_factory=list)