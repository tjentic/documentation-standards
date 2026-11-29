"""Check a repository's Markdown links and the reachability of its instruction files."""

import enum
import os
import subprocess
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

from check_docs.documents import Document, Reference
from check_docs.errors import CheckDocsError

# Claude Code and Codex load these files themselves.
LOADED = frozenset({"AGENTS.md", "CLAUDE.md", "SKILL.md"})
# Plans and review notes are deleted once spent, so their dead links only warn.
WORKING = frozenset({"plans", "reviews"})


class RepositoryError(CheckDocsError):
    """The repository's files cannot be listed."""


class Severity(enum.Enum):
    ERROR = "error"
    WARNING = "warning"


@dataclass(frozen=True, slots=True)
class Finding:
    path: PurePosixPath
    severity: Severity
    message: str

    def __str__(self) -> str:
        return f"{self.severity.value}: {self.path}: {self.message}"


def markdown_files(root: Path) -> list[PurePosixPath]:
    """List the Markdown files Git tracks or would track under the root."""
    try:
        listing = subprocess.run(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            cwd=root,
            capture_output=True,
            check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError) as error:
        raise RepositoryError(f"cannot list the files in {root}: {error}") from error
    names = (PurePosixPath(os.fsdecode(name)) for name in listing.split(b"\0"))
    return sorted(
        name for name in names if name.suffix == ".md" and (root / name).is_file()
    )


def instruction(path: PurePosixPath) -> bool:
    """Whether an agent reads this file only by following a link or import to it."""
    if path.name in LOADED:
        return False
    folders = path.parts[:-1]
    return "agents" in folders or ("skills" in folders and folders[-1] != "skills")


def check(root: Path) -> list[Finding]:
    """Report dead references and instruction files nothing loaded can reach."""
    root = root.resolve()
    documents = {
        path: Document.parse((root / path).read_text(encoding="utf-8"))
        for path in markdown_files(root)
    }
    findings = list(dead_references(root, documents))
    reached = reachable(root, documents)
    findings.extend(
        Finding(
            path,
            Severity.ERROR,
            "no AGENTS.md, CLAUDE.md or SKILL.md reaches this instruction file "
            "by link or @ import",
        )
        for path in documents
        if instruction(path) and path not in reached
    )
    return findings


def resolve(
    root: Path, source: PurePosixPath, reference: Reference
) -> PurePosixPath | None:
    """Return the target's repository path, or None when it leaves the repository."""
    if not reference.path:
        return source
    target = Path(os.path.normpath(root / source.parent / reference.path))
    if not target.is_relative_to(root):
        return None
    return PurePosixPath(target.relative_to(root).as_posix())


def dead_references(
    root: Path, documents: Mapping[PurePosixPath, Document]
) -> Iterator[Finding]:
    for path, document in documents.items():
        severity = Severity.WARNING if path.parts[0] in WORKING else Severity.ERROR
        for reference in document.references:
            written = f"`{reference.written}`"
            if reference.root_absolute:
                # It resolves against the filesystem, not the repository.
                yield Finding(
                    path, Severity.ERROR, f"{written} is root-absolute; link relatively"
                )
                continue
            target = resolve(root, path, reference)
            if target is None:
                yield Finding(path, severity, f"{written} leaves the repository")
            elif not (root / target).exists():
                yield Finding(path, severity, f"{written} does not exist")
            elif (
                reference.anchor
                and target in documents
                and reference.anchor not in documents[target].anchors
            ):
                yield Finding(path, severity, f"{written} names a missing heading")


def reachable(
    root: Path, documents: Mapping[PurePosixPath, Document]
) -> set[PurePosixPath]:
    """Follow links and imports from every file a host loads."""
    pending = [path for path in documents if path.name in LOADED]
    reached: set[PurePosixPath] = set()
    while pending:
        path = pending.pop()
        if path in reached:
            continue
        reached.add(path)
        pending.extend(linked(root, path, documents[path].references, documents))
    return reached


def linked(
    root: Path,
    source: PurePosixPath,
    references: Iterable[Reference],
    documents: Mapping[PurePosixPath, Document],
) -> Iterator[PurePosixPath]:
    for reference in references:
        target = resolve(root, source, reference)
        if target is None:
            continue
        if target in documents:
            yield target
        elif (root / target).is_dir():
            # A folder link reaches the Markdown files directly inside it.
            yield from (path for path in documents if path.parent == target)
