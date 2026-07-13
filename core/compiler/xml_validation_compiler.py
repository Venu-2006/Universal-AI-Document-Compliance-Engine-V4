from utils.logger import logger

from core.resolver.section_resolver import SectionResolver
from core.models.xml_validation_rule import XMLValidationRule

class XMLValidationCompiler:
    def _validate_header(self, table):

        expected = [
            "Rule ID",
            "Requirement"
        ]

        actual = []

        for cell in table.rows[0]:
            actual.append(cell.text.strip())

        if actual != expected:

            raise Exception(

                f"Invalid XML Validation Header\n"

                f"Expected : {expected}\n"

                f"Actual   : {actual}"

            )
    def compile(self, dom, repository):

        logger.info("Compiling XML Validation...")

        resolver = SectionResolver()

        table = resolver.find_table(
            dom,
            ["xml", "validation"]
        )

        if table is None:

            logger.warning("XML Validation table not found.")

            return

        logger.info(
            f"XML Validation table found with {len(table.rows)} rows"
        )

        self._validate_header(table)

        rows = table.rows[1:]

        for row in rows:

            self._validate_row(row)

            rule = XMLValidationRule(

                rule_id=row[0].text.strip(),

                category="XML_VALIDATION",

                description=row[1].text.strip()

            )

            repository.xml_validation_rules.append(rule)
        logger.info(

    f"Compiled "

    f"{len(repository.xml_validation_rules)} "

    f"XML Validation Rules"

)
    def _validate_row(self, row):

        if len(row) != 2:

            raise Exception(

                f"Invalid XML Validation Row. "

                f"Expected 2 columns but found {len(row)}"

            )

        for cell in row:

            if cell.text is None:

                raise Exception(

                    "Empty cell found in XML Validation table."

                )
    