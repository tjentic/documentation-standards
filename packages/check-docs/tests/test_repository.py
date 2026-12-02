from collections.abc import Callable, Mapping
from pathlib import Path, PurePosixPath

import pytest
from check_docs.repository import Finding, RepositoryError, Severity, check, instruction

type Repository = Callable[[Mapping[str, str]], Path]


def messages(findings: list[Finding]) -> list[str]:
    return [str(finding) for finding in findings]


def test_check_accepts_linked_instruction_files(repository: Repository) -> None:
    root = repository(
        {
            "CLAUDE.md": "@AGENTS.md\n",
            "AGENTS.md": "# Rules\n\nRead [the guide](agents/guide.md#scope).\n",
            "agents/guide.md": "# Guide\n\n## Scope\n\nSee [detail](detail.md).\n",
            "agents/detail.md": "# Detail\n",
            "skills/review/SKILL.md": "---\nname: review\n---\n\n[Notes](notes/)\n",
            "skills/review/notes/one.md": "# One\n\nBack to [top](#one).\n",
            "skills/README.md": "# Skills\n",
        }
    )
    assert check(root) == []


def test_check_reports_an_instruction_file_nothing_loaded_reaches(
    repository: Repository,
) -> None:
    root = repository(
        {
            "AGENTS.md": "# Rules\n",
            "README.md": "[orphan](skills/review/orphan.md)\n",
            "skills/review/SKILL.md": "---\nname: review\n---\n\nReview it.\n",
            "skills/review/orphan.md": "# Orphan\n",
        }
    )
    assert messages(check(root)) == [
        "error: skills/review/orphan.md: no AGENTS.md, CLAUDE.md or SKILL.md "
        "reaches this instruction file by link or @ import"
    ]


def test_check_reports_dead_references(repository: Repository) -> None:
    root = repository(
        {
            "README.md": (
                "[gone](docs/gone.md) [heading](docs/page.md#missing)"
                " [abs](/docs/page.md) [out](../elsewhere.md) [ok](docs/page.md#page)\n"
            ),
            "docs/page.md": "# Page\n",
        }
    )
    assert messages(check(root)) == [
        "error: README.md: `docs/gone.md` does not exist",
        "error: README.md: `docs/page.md#missing` names a missing heading",
        "error: README.md: `/docs/page.md` is root-absolute; link relatively",
        "error: README.md: `../elsewhere.md` leaves the repository",
    ]


def test_check_only_warns_about_working_documents(repository: Repository) -> None:
    root = repository({"plans/next.md": "[spent](scratch.md)\n"})
    (finding,) = check(root)
    assert finding.severity is Severity.WARNING
    assert finding.path == PurePosixPath("plans/next.md")


def test_check_ignores_files_git_ignores(repository: Repository) -> None:
    root = repository({".gitignore": "build/\n", "build/out.md": "[gone](gone.md)\n"})
    assert check(root) == []


def test_check_needs_a_git_repository(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    outside = tmp_path / "plain"
    outside.mkdir()
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path))
    with pytest.raises(RepositoryError, match="cannot list the files"):
        check(outside)


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        ("skills/review/notes.md", True),
        ("agents/guide.md", True),
        ("skills/review/SKILL.md", False),
        ("skills/README.md", False),
        ("docs/guide.md", False),
    ],
)
def test_instruction_names_files_read_only_through_a_reference(
    path: str, expected: bool
) -> None:
    assert instruction(PurePosixPath(path)) is expected


def facts_page(status: str) -> str:
    return f"# Export\n\n| Fact | Value |\n| --- | --- |\n| Status | {status} |\n"


def test_check_reports_a_design_under_docs(repository: Repository) -> None:
    root = repository({"docs/export/README.md": facts_page("Proposed 1 Dec 2026")})
    assert messages(check(root)) == [
        "error: docs/export/README.md:5: status `Proposed` marks a design; "
        "designs belong in designs/, not docs/"
    ]


@pytest.mark.parametrize(
    "status",
    [
        "Accepted",
        "Withdrawn, the queue was dropped",
        "agreed 21 Oct 2026",
        "**Built**, documented in this folder",
        "Shipped",
        "Superseded by the export v2 design",
        "Proposed-2026-12-01",
        "![Status: Proposed](https://img.shields.io/badge/status-proposed-blue)",
        "![status-accepted](https://example.org/badge.svg)",
    ],
)
def test_check_reports_every_design_status(repository: Repository, status: str) -> None:
    root = repository({"docs/export.md": facts_page(status)})
    (finding,) = check(root)
    assert finding.severity is Severity.ERROR
    assert finding.line == 5


def test_check_reports_a_status_row_in_a_later_opening_table(
    repository: Repository,
) -> None:
    root = repository(
        {
            "docs/second.md": (
                "# Second\n\nIntro.\n\n"
                "| Status | Meaning |\n| --- | --- |\n| 1 | Read |\n\n"
                "| Fact | Value |\n| --- | --- |\n| Status | Accepted |\n"
            ),
        }
    )
    assert [(str(finding.path), finding.line) for finding in check(root)] == [
        ("docs/second.md", 11),
    ]


@pytest.mark.parametrize(
    "text",
    [
        "# Export\n\nThe export job writes each order once.\n",
        facts_page("Stable"),
        facts_page("Experimental, behind the `--export` flag"),
        facts_page("Not proposed"),
        facts_page("Built-in default"),
        "# Fields\n\n| Status | Accepted values |\n| --- | --- |\n",
        (
            "# Order API\n\nIntro.\n\n# Fields\n\n"
            "| Field | Value |\n| --- | --- |\n| Status | Proposed or accepted |\n"
        ),
        "# Codes\n\n| Status | Meaning |\n| --- | --- |\n| 404 | Not found |\n",
        (
            "# Export\n\n## Fields\n\n"
            "| Field | Value |\n| --- | --- |\n| Status | Proposed or accepted |\n"
        ),
    ],
)
def test_check_accepts_a_page_that_describes_the_project(
    repository: Repository, text: str
) -> None:
    root = repository({"docs/export/README.md": text})
    assert check(root) == []


@pytest.mark.parametrize(
    "path",
    [
        "designs/export.md",
        "README.md",
        "packages/export/docs/README.md",
        "plans/export.md",
    ],
)
def test_check_accepts_a_design_outside_the_top_level_docs(
    repository: Repository, path: str
) -> None:
    root = repository({path: facts_page("Proposed 1 Dec 2026")})
    assert check(root) == []
