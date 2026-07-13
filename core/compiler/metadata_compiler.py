from utils.logger import logger


class MetadataCompiler:

    def compile(self, dom, repository):

        logger.info("Compiling Metadata...")

        if len(dom.tables) == 0:

            logger.warning("No tables found.")

            return

        metadata_table = dom.tables[0]

        from core.models.metadata_rule import DocumentMetadata

        metadata = DocumentMetadata()

        for row in metadata_table.rows:

            if len(row) < 2:

                continue

            key = row[0].text.strip()

            value = row[1].text.strip()

            if key == "Document Name":

                metadata.document_name = value

            elif key == "Document Type":

                metadata.document_type = value

            elif key == "Business Unit":

                metadata.business_unit = value

            elif key == "Template ID":

                metadata.template_id = value

            elif key == "Version":

                metadata.version = value

            elif key == "Language":

                metadata.language = value

            elif key == "Channel":

                metadata.channel = value

            elif key == "Pages":

                metadata.page_count = value

        logger.info("Metadata Compilation Complete")
        repository.metadata_rules.append(metadata)