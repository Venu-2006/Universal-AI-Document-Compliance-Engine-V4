from utils.logger import logger

from core.models.document_node import ParagraphNode, TableNode
from core.resolver.section_matcher import SectionMatcher


class SectionResolver:

    def find_table(self, dom, keywords):

        logger.info(f"Searching section using keywords : {keywords}")

        found = False

        for element in dom.elements:

            #
            # Heading
            #

            if isinstance(element, ParagraphNode):

                if SectionMatcher.matches(
                    element.text,
                    keywords
                ):

                    logger.info(
                        f"Matched Section : {element.text}"
                    )

                    found = True

                    continue

            #
            # First table after heading
            #

            if found:

                if isinstance(element, TableNode):

                    logger.info(
                        f"Found Table : {len(element.rows)} rows"
                    )

                    return element

        logger.warning("Section not found.")

        return None