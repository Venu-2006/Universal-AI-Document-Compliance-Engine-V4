from utils.logger import logger

from core.models.document_node import ParagraphNode, TableNode
from core.models.xml_mapping_rule import XMLMappingRule
from core.resolver.section_resolver import SectionResolver

class XMLMappingCompiler:

    SECTION_NAME = "XML Field Mapping"

    def _find_mapping_table(self, dom):

        found = False

        for element in dom.elements:

            if isinstance(element, ParagraphNode):

                text = " ".join(element.text.split()).lower()

                if "xml field mapping" in text:
                    found = True
                    continue

            if found and isinstance(element, TableNode):
                return element

        return None

    def compile(self, dom, repository):

        logger.info("Compiling XML Mapping...")
        logger.info("----- DOM Elements -----")

        for element in dom.elements:

            if isinstance(element, ParagraphNode):
                logger.info(f"PARAGRAPH : '{element.text}'")

            elif isinstance(element, TableNode):
                logger.info(f"TABLE : {len(element.rows)} rows")

        resolver = SectionResolver()

        table = resolver.find_table(
            dom,
            ["xml", "mapping"]
        )

        if table is None:

            logger.warning("XML Mapping table not found.")

            return

        logger.info(f"XML Mapping table found with {len(table.rows)} rows")
        self._validate_header(table)
        rows = table.rows[1:]   # Skip header

        for row in rows:

            self._validate_row(row)

            rule = XMLMappingRule(
                rule_id=row[0].text.strip(),
                category="XML_MAPPING",
                field_name=row[1].text.strip(),
                xml_tag=row[2].text.strip(),
                mandatory=row[3].text.strip().upper() == "YES",
                data_type=row[4].text.strip(),
                description=row[5].text.strip()
            )

            repository.xml_mapping_rules.append(rule)
        logger.info(
    f"Compiled {len(repository.xml_mapping_rules)} XML Mapping Rules"
)
    def _validate_header(self, table):

        expected = [
            "Rule ID",
            "Field Name",
            "XML Tag",
            "Mandatory",
            "Format / Length",
            "Description"
        ]

        actual = []

        for cell in table.rows[0]:
            actual.append(cell.text.strip())

        if actual != expected:

            raise Exception(
                f"Invalid XML Mapping Table Header\n"
                f"Expected : {expected}\n"
                f"Actual   : {actual}"
            )
    def _validate_row(self, row):

        if len(row) != 6:
            raise Exception(
                f"Invalid XML Mapping Row. Expected 6 columns, found {len(row)}"
            )

        for cell in row:
            if cell.text is None:
                raise Exception("Empty cell found in XML Mapping table.")