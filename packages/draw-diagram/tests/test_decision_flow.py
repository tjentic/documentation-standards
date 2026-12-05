import pytest
from draw_diagram.decision_flow import DecisionFlow, Outcome, Question, Start, Step

EXPECTED = """\
```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    wrappingWidth: 400
---
flowchart TB
    start(["A pull request is pushed"])
    passed{"Checks passed?"}
    review["Review it"]
    fix("Fix the checks")
    merge("Merge it")

    start --> passed
    passed -->|"yes"| review
    passed -->|"no"| fix
    review --> merge
```
"""


def _flow(outcomes: dict[str, Outcome]) -> DecisionFlow:
    return DecisionFlow(
        start=Start("A pull request is pushed", then="passed"),
        questions={
            "passed": Question("Checks passed?", {"yes": "review", "no": "fix"})
        },
        steps={"review": Step("Review it", then="merge")},
        outcomes=outcomes,
    )


def test_render_draws_plain_boxes_in_reading_order() -> None:
    flow = _flow({"fix": Outcome("Fix the checks"), "merge": Outcome("Merge it")})
    assert flow.render() == EXPECTED


def test_render_is_the_same_whatever_order_the_spec_lists_nodes_in() -> None:
    flow = _flow({"merge": Outcome("Merge it"), "fix": Outcome("Fix the checks")})
    assert flow.render() == EXPECTED


def test_decision_flow_refuses_an_answer_leading_nowhere() -> None:
    with pytest.raises(ValueError, match="no question, step or outcome is named fix"):
        _flow({"merge": Outcome("Merge it")})


def test_decision_flow_refuses_a_node_nothing_leads_to() -> None:
    outcomes = {
        "fix": Outcome("Fix the checks"),
        "merge": Outcome("Merge it"),
        "lost": Outcome("Never reached"),
    }
    with pytest.raises(ValueError, match="nothing leads to lost"):
        _flow(outcomes)


def test_decision_flow_refuses_one_id_for_two_nodes() -> None:
    with pytest.raises(ValueError, match="review names two nodes"):
        _flow(
            {
                "fix": Outcome("Fix the checks"),
                "merge": Outcome("Merge it"),
                "review": Outcome("Again"),
            }
        )


def test_decision_flow_draws_a_loop_back_to_an_earlier_question() -> None:
    flow = DecisionFlow(
        start=Start("Run", then="done"),
        questions={"done": Question("Done?", {"yes": "stop", "no": "work"})},
        steps={"work": Step("Work", then="done")},
        outcomes={"stop": Outcome("Stop")},
    )
    assert "    work --> done\n" in flow.render()


def test_question_needs_two_answers() -> None:
    with pytest.raises(ValueError, match="needs at least two answers"):
        Question("Ready?", {"yes": "go"})


def test_outcome_refuses_blank_text() -> None:
    with pytest.raises(ValueError, match="an outcome's text is empty"):
        Outcome("  ")


def _one_outcome(text: str, name: str = "done") -> DecisionFlow:
    return DecisionFlow(start=Start("Run", then=name), outcomes={name: Outcome(text)})


@pytest.mark.parametrize(
    ("text", "drawn"),
    [
        ("Waiting for your decision?", "Waiting for your decision?"),
        ("Set the status again. No reviewer", "Set the status<br>again. No reviewer"),
        ("two\n   lines", "two lines"),
        ('say "#1" <b> `x` | y', "say #quot;#35;1#quot; #lt;b#gt; #96;x#96; #124; y"),
        ("Replace &lt; here", "Replace #38;lt; here"),
        ("Open C:\\new", "Open C:#92;new"),
        ("Costs $5", "Costs #36;5"),
        ("Set direction LR", "Set #100;irection LR"),
        ("1. Merge it", "1#46; Merge it"),
        ("- note", "#45; note"),
        ("1) Merge it", "1#41; Merge it"),
        (
            "Run __init__ [docs](https://x)",
            "Run #95;#95;init#95;#95; #91;docs#93;#40;https#58;//x#41;",
        ),
        ("Pay 5 - 2", "Pay 5 - 2"),
        ("Pick a style: classDef", "Pick a #115;tyle: #99;lassDef"),
        ("%%{x}%%", "#37;#37;#123;x#125;#37;#37;"),
    ],
)
def test_render_wraps_evenly_and_escapes_mermaid_syntax(text: str, drawn: str) -> None:
    assert f'    done("{drawn}")\n' in _one_outcome(text).render()


@pytest.mark.parametrize(
    ("name", "match"),
    [
        ("end", "Mermaid keyword"),
        ("Graph", "Mermaid keyword"),
        ("classify", "starts with a Mermaid keyword"),
        ("call", "Mermaid keyword"),
        ("href", "Mermaid keyword"),
        ("1st", "not an id"),
    ],
)
def test_decision_flow_refuses_an_id_mermaid_cannot_take(name: str, match: str) -> None:
    with pytest.raises(ValueError, match=match):
        _one_outcome("Done", name)


def test_decision_flow_refuses_a_loop_no_path_leaves() -> None:
    with pytest.raises(ValueError, match="no path from start, spin reaches an outcome"):
        DecisionFlow(
            start=Start("Run", then="spin"),
            steps={"spin": Step("Spin", then="spin")},
        )
