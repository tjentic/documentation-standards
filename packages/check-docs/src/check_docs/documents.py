"""Read the references and heading anchors in a Markdown document."""

import re
from dataclasses import dataclass
from pathlib import PurePosixPath
from urllib.parse import unquote

from markdown_it import MarkdownIt
from markdown_it.token import Token
from mdit_py_plugins.anchors import anchors_plugin

# Claude Code's `@path` import, as written in prose rather than in code.
IMPORT = re.compile(r"(?<![\w@`])@([\w./-]+\.md)\b")
SCHEME = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*:")
PARSER = MarkdownIt("commonmark").enable("table").use(anchors_plugin, max_level=6)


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
class Document:
    references: tuple[Reference, ...]
    anchors: frozenset[str]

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
