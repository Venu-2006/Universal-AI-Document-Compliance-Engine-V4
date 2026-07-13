from docx import Document

from utils.logger import logger


class DocumentLoader:

    def load(self, path):

        logger.info(f"Loading DocSpec : {path}")

        document = Document(path)

        logger.info("DocSpec Loaded Successfully")

        return document