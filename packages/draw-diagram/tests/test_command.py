import io
import re
from pathlib import Path

import pytest
from draw_diagram.command import main

GUIDE = Path(__file__).parents[3] / "docs" / "draw-diagram" / "README.md"
EXAMPLE = re.compile(
    r"```toml\n(?P<spec>.*?)```\n\n.*?\n\n(?P<drawn>```mermaid\n.*?```\n(?:\n\|.*?\n(?=\n|\Z))?)",
    re.S,
)

FLOW = """\
kind = "decision-flow"
start = { text = "Run", then = "done" }

[outcomes.done]
text = "Done"
"""


def _run(arguments: list[str], monkeypatch: pytest.MonkeyPatch, stdin: str = "") -> int:
    monkeypatch.setattr("sys.argv", ["draw-diagram", *arguments])
    monkeypatch.setattr(
        "sys.stdin", io.TextIOWrapper(io.BytesIO(stdin.encode()), encoding="utf-8")
    )
    return main()


def test_main_prints_the_diagram_from_a_spec_file(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsysbinary: pytest.CaptureFixture[bytes],
) -> None:
    spec = tmp_path / "flow.toml"
    spec.write_text(FLOW, encoding="utf-8")
    assert _run([str(spec)], monkeypatch) == 0
    assert b'    start(["Run"])\n' in capsysbinary.readouterr().out


def test_main_reads_the_spec_from_standard_input(
    monkeypatch: pytest.MonkeyPatch, capsysbinary: pytest.CaptureFixture[bytes]
) -> None:
    assert _run(["-"], monkeypatch, stdin=FLOW) == 0
    assert b"start --> done" in capsysbinary.readouterr().out


def test_main_exits_one_and_says_why_for_a_bad_spec(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    assert _run(["-"], monkeypatch, stdin="kind = 'flow'\n") == 1
    assert capsys.readouterr().err.startswith("draw-diagram: `flow` is not a kind")


def test_main_exits_one_for_a_missing_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    assert _run([str(tmp_path / "gone.toml")], monkeypatch) == 1
    assert "gone.toml" in capsys.readouterr().err


def test_main_draws_each_example_in_the_guide_as_shown(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsysbinary: pytest.CaptureFixture[bytes],
) -> None:
    examples = list(EXAMPLE.finditer(GUIDE.read_text(encoding="utf-8")))
    assert len(examples) == 2
    for example in examples:
        assert _run(["-"], monkeypatch, stdin=example["spec"]) == 0
        assert capsysbinary.readouterr().out.decode() == example["drawn"]


def test_main_reads_a_spec_saved_with_a_byte_order_mark(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsysbinary: pytest.CaptureFixture[bytes],
) -> None:
    spec = tmp_path / "flow.toml"
    spec.write_text(FLOW, encoding="utf-8-sig")
    assert _run([str(spec)], monkeypatch) == 0
    assert b"start --> done" in capsysbinary.readouterr().out
