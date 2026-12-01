"""Read the references, heading anchors and opening facts of a Markdown document."""

import re
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import PurePosixPath
from urllib.parse import unquote

from markdown_it import MarkdownIt
from markdown_it.token import Token
from mdit_py_plugins.anchors import anchors_plugin
from mdit_py_plugins.front_matter import front_matter_plugin

# Claude Code's `@path` import, as written in prose rather than in code.
IMPORT = re.compile(r"(?<![\w@`])@([\w./-]+\.md)\b")
SCHEME = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*:")
PARSER = (
    MarkdownIt("commonmark")
    .enable("table")
    .use(front_matter_plugin)
    .use(anchors_plugin, max_level=6)
)


@dataclass(frozen=True, slots=True)
class Reference:
    """A repository-relative target named by a link or an `@` import."""

    written: str
    path: str
    anchor: str

    @classmethod
    def parse(cls, written: str) -> "Reference | None":
        """Read a link target, or return None for one outside the repository's files."""
        target = written.strip().removeprefix("<").removesuffix(">")
        if not target or SCHEME.match(target) or target.startswith("~"):
            return None
        path, _, anchor = target.partition("#")
        return cls(written, unquote(path), unquote(anchor))

    @property
    def root_absolute(self) -> bool:
        return PurePosixPath(self.path).is_absolute()


@dataclass(frozen=True, slots=True)
class Fact:
    """A table body row in a page's opening, such as `| Status | Proposed |`."""

    line: int
    name: str
    value: str


@dataclass(frozen=True, slots=True)
class Document:
    references: tuple[Reference, ...]
    anchors: frozenset[str]
    facts: tuple[Fact, ...]

    @property
    def statuses(self) -> tuple[Fact, ...]:
        """The Status rows in the page's opening."""
        return tuple(
            fact
            for fact in self.facts
            if fact.name.removesuffix(":").strip().casefold() == "status"
        )

    @classmethod
    def parse(cls, text: str) -> "Document":
        environment: dict[str, dict[str, dict[str, str]]] = {}
        tokens = PARSER.parse(text, environment)
        anchors = {
            str(token.attrs["id"])
            for token in tokens
            if token.type == "heading_open" and "id" in token.attrs
        }
        # Count a reference definition even when no link uses it.
        definitions = environment.get("references", {}).values()
        written = [*targets(tokens), *(entry["href"] for entry in definitions)]
        references = (Reference.parse(target) for target in dict.fromkeys(written))
        return cls(
            tuple(reference for reference in references if reference is not None),
            frozenset(anchors),
            facts(tokens),
        )


def targets(tokens: list[Token]) -> list[str]:
    """List link and image targets and `@` imports outside code."""
    found = []
    for token in tokens:
        for child in token.children or []:
            if child.type == "link_open":
                found.append(str(child.attrs["href"]))
            elif child.type == "image":
                found.append(str(child.attrs["src"]))
            elif child.type == "text":
                found.extend(IMPORT.findall(child.content))
    return found


def facts(tokens: Sequence[Token]) -> tuple[Fact, ...]:
    """Read the table body rows above the first heading after the page's title.

    A header row names the columns, as `| Fact | Value |` does, so it is no fact.
    """
    rows: list[list[Token]] = []
    titled = False
    body = False
    for token in tokens:
        if token.type == "heading_open" and token.level == 0:
            if titled or token.tag != "h1":
                break
            titled = True
        elif token.type in {"tbody_open", "tbody_close"}:
            body = token.type == "tbody_open"
        elif token.type == "tr_open" and body:
            rows.append([])
        elif token.type == "inline" and body:
            rows[-1].append(token)
    return tuple(
        Fact(row[0].map[0] + 1, plain(row[0]), plain(row[1]))
        for row in rows
        if len(row) > 1 and row[0].map is not None
    )


def plain(cell: Token) -> str:
    """Return a cell's text without markup, or its images' alt text if it has none."""
    children = cell.children or []
    text = (
        child.content for child in children if child.type in {"text", "code_inline"}
    )
    alt = (child.content for child in children if child.type == "image")
    return "".join(text).strip() or "".join(alt).strip()
