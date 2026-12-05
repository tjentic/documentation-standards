"""Draw a diagram from a TOML spec, printing the Markdown to paste into a page."""

import argparse
import sys
from pathlib import Path

from draw_diagram.errors import DrawDiagramError
from draw_diagram.spec import read_spec


def main() -> int:
    parser = argparse.ArgumentParser(prog="draw-diagram", description=__doc__)
    parser.add_argument(
        "spec", help="the spec file, or - to read it from standard input"
    )
    arguments = parser.parse_args()
    try:
        text = _read(arguments.spec)
    except (OSError, UnicodeDecodeError) as error:
        print(f"draw-diagram: {error}", file=sys.stderr)
        return 1
    try:
        diagram = read_spec(text)
    except DrawDiagramError as error:
        print(f"draw-diagram: {error}", file=sys.stderr)
        return 1
    sys.stdout.buffer.write(diagram.render().encode())
    return 0


def _read(spec: str) -> str:
    if spec == "-":
        return sys.stdin.buffer.read().decode("utf-8-sig")
    return Path(spec).read_text(encoding="utf-8-sig")


if __name__ == "__main__":
    raise SystemExit(main())
