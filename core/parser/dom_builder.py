from docx.table import Table
from docx.text.paragraph import Paragraph

from core.models.document_node import (
    DocumentDOM,
    ParagraphNode,
    TableNode,
    TableCellNode,
)

from core.parser.document_iterator import DocumentIterator


class DOMBuilder:

    def build(self, document):

        dom = DocumentDOM()

        paragraph_index = 0
        table_index = 0

        for block in DocumentIterator.iter_blocks(document):

            # ---------------------
            # Paragraph
            # ---------------------

            if isinstance(block, Paragraph):

                node = ParagraphNode(

                    index=paragraph_index,

                    text=block.text.strip()

                )

                dom.paragraphs.append(node)

                dom.elements.append(node)

                paragraph_index += 1

            # ---------------------
            # Table
            # ---------------------

            elif isinstance(block, Table):

                table_node = TableNode(index=table_index)

                for row_index, row in enumerate(block.rows):

                    row_cells = []

                    for col_index, cell in enumerate(row.cells):

                        row_cells.append(

                            TableCellNode(

                                row=row_index,

                                column=col_index,

                                text=cell.text.strip()

                            )

                        )

                    table_node.rows.append(row_cells)

                dom.tables.append(table_node)

                dom.elements.append(table_node)

                table_index += 1

        return dom