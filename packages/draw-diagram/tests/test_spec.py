import re
from pathlib import Path

import pytest
from draw_diagram.boundary import Boundary
from draw_diagram.decision_flow import DecisionFlow
from draw_diagram.spec import SpecError, read_spec

FLOW = """\
kind = "decision-flow"
start = { text = "Run", then = "ok" }

[questions.ok]
text = "Passed?"
answers = { yes = "merge", no = "fix" }

[outcomes.merge]
text = "Merge"

[outcomes.fix]
text = "Fix"
"""

BOUNDARY = """\
kind = "boundary"
name = "Service"

[inside.api]
name = "API"

[outside.dev]
name = "Developer"
kind = "person"

[[moves]]
source = "dev"
target = "api"
what = "calls"
detail = "The developer calls the API"
"""


def test_read_spec_reads_a_decision_flow() -> None:
    assert isinstance(read_spec(FLOW), DecisionFlow)


def test_read_spec_reads_a_boundary() -> None:
    assert isinstance(read_spec(BOUNDARY), Boundary)


@pytest.mark.parametrize(
    ("text", "match"),
    [
        ("kind = ", "not TOML"),
        ("name = 'x'", "needs a `kind`"),
        ("kind = 'flow'", "`flow` is not a kind of diagram"),
        (
            FLOW.replace('text = "Merge"', 'txt = "Merge"'),
            r"extra fields found \(txt\)",
        ),
        (
            BOUNDARY.replace('"person"', '"robot"'),
            "use one of `service`, `person`, `store`, `queue`",
        ),
        (FLOW.replace('no = "fix"', 'no = "fixed"'), "no question, step or outcome"),
        (FLOW.replace('text = "Merge"', "text = false"), "expected a string, got bool"),
        (FLOW.replace('then = "ok"', "then = ['ok']"), "expected a string, got list"),
    ],
)
def test_read_spec_says_what_is_wrong(text: str, match: str) -> None:
    with pytest.raises(SpecError, match=match):
        read_spec(text)


SKILL = (
    Path(__file__).parents[3]
    / "plugins/documentation/skills/conventions/diagram/SKILL.md"
)


def test_read_spec_reads_each_example_in_the_diagram_convention() -> None:
    examples = re.findall(r"```toml\n(.*?)```", SKILL.read_text(encoding="utf-8"), re.S)
    assert len(examples) == 2
    for example in examples:
        assert read_spec(example).render().startswith("```mermaid\n")
