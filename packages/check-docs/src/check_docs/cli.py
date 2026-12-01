"""Report dead Markdown links, unreachable instruction files and designs in docs/."""

import argparse
import sys
from pathlib import Path

from check_docs.errors import CheckDocsError
from check_docs.repository import Severity, check


def main() -> int:
    parser = argparse.ArgumentParser(prog="check-docs", description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(), help="repository root")
    arguments = parser.parse_args()
    try:
        findings = check(arguments.root)
    except (CheckDocsError, OSError, UnicodeDecodeError) as error:
        print(f"check-docs: {error}", file=sys.stderr)
        return 2
    for finding in findings:
        print(finding)
    errors = sum(finding.severity is Severity.ERROR for finding in findings)
    print(f"{errors} error(s), {len(findings) - errors} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
