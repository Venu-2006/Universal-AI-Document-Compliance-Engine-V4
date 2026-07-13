from utils.logger import logger

from core.models.template_rule import TemplateRule


class TemplateCompiler:

    def compile(self, dom, repository):

        logger.info("Compiling Template...")

        found = False

        line_number = 1

        for element in dom.elements:

            # Ignore tables
            if not hasattr(element, "text"):
                continue

            text = element.text.strip()

            # Find template start
            if not found:

                if text == "Vehicle Communication Letter":

                    found = True

                continue

            # Skip empty lines
            if text == "":
                continue

            rule = TemplateRule(

                rule_id=f"TMP{line_number:03}",

                category="TEMPLATE",

                line_number=line_number,

                text=text

            )

            repository.template_rules.append(rule)

            line_number += 1

        logger.info(
            f"Compiled {len(repository.template_rules)} Template Lines"
        )