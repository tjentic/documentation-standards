from collections.abc import Callable, Mapping
from pathlib import Path

import pytest
from check_docs.cli import main

type Repository = Callable[[Mapping[str, str]], Path]


def test_main_exits_one_for_an_error(
    repository: Repository,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    root = repository({"README.md": "[gone](gone.md)\n"})
    monkeypatch.setattr("sys.argv", ["check-docs", "--root", str(root)])
    assert main() == 1
    assert capsys.readouterr().out.splitlines() == [
        "error: README.md: `gone.md` does not exist",
        "1 error(s), 0 warning(s)",
    ]


def test_main_exits_zero_with_only_warnings(
    repository: Repository, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = repository({"reviews/old.md": "[gone](gone.md)\n"})
    monkeypatch.setattr("sys.argv", ["check-docs", "--root", str(root)])
    assert main() == 0


def test_main_exits_two_when_it_cannot_run(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr("sys.argv", ["check-docs", "--root", "/nonexistent/root"])
    assert main() == 2
    assert capsys.readouterr().err.startswith("check-docs: ")
