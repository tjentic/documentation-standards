from collections.abc import Callable, Mapping
from pathlib import Path

import pytest
from render_diagrams.commands import main

type Repository = Callable[[Mapping[str, str]], Path]

SOURCE = 'digraph g { a [label="a"] }\n'


def run(monkeypatch: pytest.MonkeyPatch, root: Path, *flags: str) -> int:
    monkeypatch.setattr("sys.argv", ["render-diagrams", "--root", str(root), *flags])
    return main()


def test_main_writes_both_themes(
    repository: Repository,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    root = repository({"docs/diagrams/a.dot": SOURCE})
    assert run(monkeypatch, root) == 0
    assert sorted(capsys.readouterr().out.splitlines()) == [
        "wrote docs/diagrams/a-dark.svg",
        "wrote docs/diagrams/a-light.svg",
    ]


def test_main_check_exits_zero_when_current(
    repository: Repository, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = repository({"diagrams/a.dot": SOURCE})
    assert run(monkeypatch, root) == 0
    assert run(monkeypatch, root, "--check") == 0


def test_main_check_exits_one_for_a_missing_svg_and_writes_nothing(
    repository: Repository,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    root = repository({"diagrams/a.dot": SOURCE})
    assert run(monkeypatch, root, "--check") == 1
    assert sorted(capsys.readouterr().out.splitlines()) == [
        "stale: diagrams/a-dark.svg",
        "stale: diagrams/a-light.svg",
    ]
    assert not (root / "diagrams/a-light.svg").exists()


def test_main_exits_two_when_it_cannot_run(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    assert run(monkeypatch, Path("/nonexistent/root")) == 2
    assert capsys.readouterr().err.startswith("render-diagrams: ")
