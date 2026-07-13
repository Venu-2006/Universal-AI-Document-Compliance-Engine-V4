from utils.logger import logger


class SectionDetector:

    SECTION_HEADERS = [
        "Document Metadata",
        "Formatting Rules",
        "Branding & Header Requirements",
        "XML Field Mapping",
        "XML Validation Requirements",
        "Conditional Rules",
        "Layout Rules",
        "Validation Traceability Matrix",
        "Footer Rules",
        "Section Mapping",
        "Vehicle Communication Letter"
    ]

    def detect_sections(self, document):

        logger.info("Detecting DocSpec Sections...")

        sections = {}

        for index, paragraph in enumerate(document.paragraphs):

            text = paragraph.text.strip()

            if not text:
                continue

            for header in self.SECTION_HEADERS:

                if header.lower() in text.lower():

                    sections[header] = index

                    logger.info(f"Found Section : {header}")

        return sections