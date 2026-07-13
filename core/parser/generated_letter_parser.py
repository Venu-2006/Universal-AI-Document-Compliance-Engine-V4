import pdfplumber

from utils.logger import logger


class GeneratedLetterParser:

    def parse(self, pdf_path):

        logger.info(f"Reading PDF : {pdf_path}")

        lines = []

        with pdfplumber.open(pdf_path) as pdf:

            for page in pdf.pages:

                text = page.extract_text()

                if not text:
                    continue

                for line in text.split("\n"):

                    line = line.strip()

                    if line:

                        lines.append(line)

        logger.info(
            f"Extracted {len(lines)} lines"
        )

        return lines