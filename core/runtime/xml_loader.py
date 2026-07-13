import xml.etree.ElementTree as ET

from utils.logger import logger


class XMLLoader:

    def load(self, xml_path):

        logger.info(f"Loading XML : {xml_path}")

        tree = ET.parse(xml_path)

        root = tree.getroot()

        variables = {}

        for element in root.iter():

            # Skip the root element
            if element is root:
                continue

            value = element.text.strip() if element.text else ""

            variables[element.tag] = value

        logger.info(f"Loaded {len(variables)} XML Variables")

        return variables