from typing import List


class TableReader:
    """
    Converts python-docx tables into simple row data.
    """

    def read(self, table) -> List[List[str]]:

        rows = []

        for row in table.rows:

            values = []

            for cell in row.cells:

                values.append(cell.text.strip())

            rows.append(values)

        return rows