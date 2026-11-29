"""Render Graphviz sources to light and dark SVGs and compare the committed ones."""

import enum
import os
import re
import subprocess
from collections.abc import Iterator
from pathlib import Path

from render_diagrams.errors import RenderDiagramsError
from render_diagrams.stylesheet import dark

SOURCE_FOLDER = "diagrams"

# Graphviz measures text with the fonts installed, and lays out differently from one
# release to the next, so these attributes change from machine to machine. The check
# ignores them and compares everything else: labels, ids, classes and colours.
GEOMETRY = re.compile(
    r'(?<![\w-])(points|d|x|y|x1|y1|x2|y2|cx|cy|rx|ry|width|height|viewBox|transform)="[^"]*"'
)
COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
# Newer releases mark every text element; older ones do not.
SPACE_ATTRIBUTE = re.compile(r' xml:space="[^"]*"')
SVG_OPEN = re.compile(r"<svg\b[^>]*>")


class GraphvizError(RenderDiagramsError):
    """Graphviz is missing, or it rejected a source."""


class RepositoryError(RenderDiagramsError):
    """The repository's files cannot be listed."""


class Theme(enum.Enum):
    LIGHT = ("light", False)
    DARK = ("dark", True)

    def __init__(self, suffix: str, restyled: bool) -> None:
        self.suffix = suffix
        self.restyled = restyled

    def apply(self, light: str) -> str:
        """This theme's SVG, derived from the light render."""
        return _with_stylesheet(light) if self.restyled else light


def sources(root: Path) -> list[Path]:
    """List the `diagrams/*.dot` files Git tracks or would track under the root."""
    try:
        listing = subprocess.run(
            [
                "git",
                "ls-files",
                "-z",
                "--cached",
                "--others",
                "--exclude-standard",
                "--",
                "*.dot",
            ],
            cwd=root,
            capture_output=True,
            check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError) as error:
        raise RepositoryError(f"cannot list the files in {root}: {error}") from error
    names = (root / os.fsdecode(name) for name in listing.split(b"\0") if name)
    return sorted(
        path for path in names if path.parent.name == SOURCE_FOLDER and path.is_file()
    )


def render(source: Path) -> str:
    """Render a source with Graphviz, in the light theme."""
    try:
        return subprocess.run(
            ["dot", "-Tsvg", str(source)],
            capture_output=True,
            check=True,
            text=True,
            encoding="utf-8",
        ).stdout
    except FileNotFoundError as error:
        raise GraphvizError(
            "Graphviz is not installed: `dot` is not on PATH"
        ) from error
    except subprocess.CalledProcessError as error:
        raise GraphvizError(
            f"{source}: Graphviz rejected the source: {error.stderr.strip()}"
        ) from error


def _with_stylesheet(svg: str) -> str:
    opening = SVG_OPEN.search(svg)
    if opening is None:
        raise GraphvizError("Graphviz produced no <svg> element")
    return f"{svg[: opening.end()]}\n<style>\n{dark()}</style>\n{svg[opening.end() :]}"


def variants(source: Path) -> Iterator[tuple[Path, str]]:
    """Each theme's SVG path beside the source, with its fresh content."""
    light = render(source)
    for theme in Theme:
        yield source.with_name(f"{source.stem}-{theme.suffix}.svg"), theme.apply(light)


def write(root: Path) -> Iterator[Path]:
    """Render every source and write its SVGs, yielding each file written."""
    for source in sources(root):
        for path, svg in variants(source):
            path.write_text(svg, encoding="utf-8", newline="\n")
            yield path


def stale(root: Path) -> Iterator[Path]:
    """Yield each committed SVG that is missing or differs from a fresh render."""
    for source in sources(root):
        for path, svg in variants(source):
            if not path.is_file() or structure(
                path.read_text(encoding="utf-8")
            ) != structure(svg):
                yield path


def structure(svg: str) -> str:
    """The SVG without what varies by machine: comments, coordinates and `xml:space`."""
    return GEOMETRY.sub(r'\1=""', SPACE_ATTRIBUTE.sub("", COMMENT.sub("", svg)))
