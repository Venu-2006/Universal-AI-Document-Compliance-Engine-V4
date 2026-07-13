from dataclasses import dataclass, field
from typing import List, Union


# -----------------------------
# Paragraph
# -----------------------------

@dataclass
class ParagraphNode:

    index: int

    text: str


# -----------------------------
# Table Cell
# -----------------------------

@dataclass
class TableCellNode:

    row: int

    column: int

    text: str


# -----------------------------
# Table
# -----------------------------

@dataclass
class TableNode:

    index: int

    rows: List[List[TableCellNode]] = field(default_factory=list)


# -----------------------------
# Document DOM
# -----------------------------

@dataclass
class DocumentDOM:

    paragraphs: List[ParagraphNode] = field(default_factory=list)

    tables: List[TableNode] = field(default_factory=list)

    #
    # NEW
    #
    # Original document order
    #

    elements: List[Union[ParagraphNode, TableNode]] = field(default_factory=list)