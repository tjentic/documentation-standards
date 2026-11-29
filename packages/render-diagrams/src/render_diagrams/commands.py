"""Render a repository's Graphviz diagrams, or check the committed SVGs."""

import argparse
import sys
from pathlib import Path

from render_diagrams.diagrams import stale, write
from render_diagrams.errors import RenderDiagramsError


def main() -> int:
    parser = argparse.ArgumentParser(prog="render-diagrams", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(), help="repository root")
    parser.add_argument(
        "--check",
        action="store_true",
        help="write nothing; exit 1 if a committed SVG is missing or out of date",
    )
    arguments = parser.parse_args()
    root: Path = arguments.root
    try:
        if arguments.check:
            outdated = [path.relative_to(root) for path in stale(root)]
            for path in outdated:
                print(f"stale: {path.as_posix()}")
            return 1 if outdated else 0
        for path in write(root):
            print(f"wrote {path.relative_to(root).as_posix()}")
    except (RenderDiagramsError, OSError, UnicodeDecodeError) as error:
        print(f"render-diagrams: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
