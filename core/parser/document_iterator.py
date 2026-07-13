from docx.document import Document
from docx.oxml.table import CT_Tbl
from docx.oxml.text.paragraph import CT_P
from docx.table import Table
from docx.text.paragraph import Paragraph


class DocumentIterator:

    """
    Iterate through a Word document
    preserving the original order.
    """

    @staticmethod
    def iter_blocks(document: Document):

        parent = document.element.body

        for child in parent.iterchildren():

            if isinstance(child, CT_P):

                yield Paragraph(child, document)

            elif isinstance(child, CT_Tbl):

                yield Table(child, document)