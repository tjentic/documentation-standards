"""Mermaid flowchart syntax: node shapes, labels, arrows and the fenced block."""

import re
import textwrap
from enum import Enum

NODE_WIDTH = 30
EDGE_WIDTH = 20
INDENT = "    "

_FRONTMATTER = """\
---
config:
  markdownAutoWrap: false
  flowchart:
    wrappingWidth: 400
---"""
_ID = re.compile(r"[A-Za-z][A-Za-z0-9_]*")
_AUTOLINK = re.compile(r"(?<=www)\.|:(?=//)", re.IGNORECASE)
_KEYWORD = re.compile(r"d(?=irection)|s(?=tyle)|c(?=lassdef)", re.IGNORECASE)
_KEYWORDS = frozenset(
    {
        "accdescr",
        "acctitle",
        "call",
        "class",
        "classdef",
        "click",
        "default",
        "direction",
        "end",
        "flowchart",
        "graph",
        "href",
        "interpolate",
        "linkstyle",
        "style",
        "subgraph",
    }
)
_ESCAPES = str.maketrans(
    {
        "#": "#35;",
        ":": "#58;",
        "$": "#36;",
        "%": "#37;",
        "{": "#123;",
        "}": "#125;",
        "\\": "#92;",
        "&": "#38;",
        '"': "#quot;",
        "<": "#lt;",
        ">": "#gt;",
        "`": "#96;",
        "|": "#124;",
    }
)

_CELL_ESCAPES = str.maketrans(
    {each: f"\\{each}" for each in "\\*_[]<>&|~!#$"} | {"`": "&grave;"}
)


class Shape(Enum):
    """A flowchart node's shape, with the brackets that draw it."""

    BOX = ("[", "]")
    ROUNDED = ("(", ")")
    STADIUM = ("([", "])")
    RHOMBUS = ("{", "}")
    CYLINDER = ("[(", ")]")
    SUBROUTINE = ("[[", "]]")

    def __init__(self, opening: str, closing: str) -> None:
        self.opening = opening
        self.closing = closing


def check_id(value: str) -> None:
    """Raise ValueError unless `value` can be a node id."""
    if not _ID.fullmatch(value):
        message = f"`{value}` is not an id: use a letter, then letters, digits or _"
        raise ValueError(message)
    # Mermaid 11.17.1 draws ids that only start with a keyword, such as classify.
    if value.lower() in _KEYWORDS:
        message = f"`{value}` is a Mermaid keyword: choose another id"
        raise ValueError(message)


def check_text(value: str, where: str) -> None:
    """Raise ValueError if the text at `where` is blank."""
    if not value.strip():
        message = f"{where} is empty"
        raise ValueError(message)


def label(text: str, width: int) -> str:
    """Escape text for a quoted label, in the fewest lines of `width`, evenly filled."""
    words = " ".join(text.split())
    count = len(_wrap(words, width))
    narrowest = next(
        each for each in range(1, width + 1) if len(_wrap(words, each)) <= count
    )
    # Mermaid 11.17.1 shows Markdown, list markers and links in a label as typed;
    # only keywords and the characters in _ESCAPES change a label; encoding : also
    # breaks icon syntax such as fa:fa-lock.
    lines = (
        _KEYWORD.sub(lambda match: f"#{ord(match[0])};", line.translate(_ESCAPES))
        for line in _wrap(words, narrowest)
    )
    return "<br>".join(lines)


def cell(text: str) -> str:
    """Escape text for a Markdown table cell that GitHub shows as written.

    Web addresses stay unlinked text. GitHub still links an email address, showing
    it as written, and draws an emoji shortcode such as :lock: whatever the escape.
    """
    escaped = " ".join(text.split()).translate(_CELL_ESCAPES)
    return _AUTOLINK.sub(lambda match: f"&#{ord(match[0])};", escaped)


def node(node_id: str, shape: Shape, text: str) -> str:
    """Declare a node with its shape and label."""
    return f'{node_id}{shape.opening}"{label(text, NODE_WIDTH)}"{shape.closing}'


def edge(source: str, target: str, text: str | None) -> str:
    """Draw an arrow, labelled when `text` is given."""
    if text is None:
        return f"{source} --> {target}"
    return f'{source} -->|"{label(text, EDGE_WIDTH)}"| {target}'


def fence(lines: list[str]) -> str:
    """Wrap a flowchart's lines in a fenced `mermaid` block with its frontmatter."""
    return "\n".join(["```mermaid", _FRONTMATTER, *lines, "```"]) + "\n"


def _wrap(text: str, width: int) -> list[str]:
    return textwrap.wrap(text, width, break_long_words=False, break_on_hyphens=False)
