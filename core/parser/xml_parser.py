import xml.etree.ElementTree as ET

from core.runtime.variable_store import VariableStore


class XMLParser:

    def parse(self, xml_path):

        tree = ET.parse(xml_path)

        root = tree.getroot()

        store = VariableStore()

        for child in root:

            value = child.text.strip() if child.text else ""

            store.set(child.tag, value)

        return store