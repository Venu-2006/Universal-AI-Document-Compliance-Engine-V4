from utils.logger import logger

from core.resolver.section_resolver import SectionResolver
from core.models.condition_rule import ConditionRule

class ConditionCompiler:

    def compile(self, dom, repository):

        logger.info("Compiling Conditions...")

        resolver = SectionResolver()

        table = resolver.find_table(
            dom,
            ["condition"]
        )

        if table is None:

            logger.warning("Condition table not found.")

            return

        logger.info(
            f"Condition table found with {len(table.rows)} rows"
        )

        rows = table.rows[1:]      # Skip Header

        for row in rows:

            if len(row) != 3:
                continue

            condition = row[1].text.strip()

            rule = ConditionRule(

                rule_id=row[0].text.strip(),

                category="CONDITION",

                expression=condition

            )

            repository.condition_rules.append(rule)

        logger.info(
            f"Compiled {len(repository.condition_rules)} Condition Rules"
        )