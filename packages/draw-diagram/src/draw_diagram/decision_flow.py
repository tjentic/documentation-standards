"""A decision flow: questions and their answers, steps and outcomes, in plain boxes."""

from collections import deque
from collections.abc import Mapping
from dataclasses import dataclass, field

from draw_diagram._mermaid import INDENT, Shape, check_id, check_text, edge, fence, node

_START = "start"


@dataclass(frozen=True, slots=True)
class _Arrow:
    """An arrow from one node to another, labelled with an answer or not."""

    source: str
    answer: str | None
    target: str


@dataclass(frozen=True, slots=True)
class Start:
    """Where the flow begins, and the node it goes to first."""

    text: str
    then: str

    def __post_init__(self) -> None:
        check_text(self.text, "the start's text")


@dataclass(frozen=True, slots=True)
class Question:
    """A question, and the node each answer leads to, in the order they are drawn."""

    text: str
    answers: Mapping[str, str]

    def __post_init__(self) -> None:
        check_text(self.text, "a question's text")
        if len(self.answers) < 2:
            message = f"`{self.text}` needs at least two answers"
            raise ValueError(message)
        for answer in self.answers:
            check_text(answer, f"an answer to `{self.text}`")


@dataclass(frozen=True, slots=True)
class Step:
    """Something that happens, and the node it leads to."""

    text: str
    then: str

    def __post_init__(self) -> None:
        check_text(self.text, "a step's text")


@dataclass(frozen=True, slots=True)
class Outcome:
    """Where a path ends."""

    text: str

    def __post_init__(self) -> None:
        check_text(self.text, "an outcome's text")


@dataclass(frozen=True, slots=True)
class DecisionFlow:
    """A start, then questions, steps and outcomes, drawn top to bottom.

    Every node has its own id, every answer and step leads to a node that
    exists, and the start reaches every node.
    """

    start: Start
    questions: Mapping[str, Question] = field(default_factory=dict)
    steps: Mapping[str, Step] = field(default_factory=dict)
    outcomes: Mapping[str, Outcome] = field(default_factory=dict)

    def __post_init__(self) -> None:
        names = [_START, *self.questions, *self.steps, *self.outcomes]
        for name in names[1:]:
            check_id(name)
        repeated = sorted({name for name in names if names.count(name) > 1})
        if repeated:
            message = f"{', '.join(repeated)} names two nodes: give each its own id"
            raise ValueError(message)
        for each in self._arrows().values():
            for arrow in each:
                if arrow.target not in names:
                    where = (
                        f"{arrow.source}.then"
                        if arrow.answer is None
                        else f"{arrow.source}.answers.{arrow.answer}"
                    )
                    message = (
                        f"{where} leads to {arrow.target}, "
                        f"but no question, step or outcome is named {arrow.target}"
                    )
                    raise ValueError(message)
        reaches = self._reaches()
        unreachable = [name for name in reaches if name not in self._reading_order()]
        if unreachable:
            message = f"nothing leads to {', '.join(unreachable)}"
            raise ValueError(message)
        ending = set(self.outcomes)
        while grown := {
            name
            for name, reached in reaches.items()
            if name not in ending and not ending.isdisjoint(reached)
        }:
            ending |= grown
        endless = [name for name in reaches if name not in ending]
        if endless:
            message = f"no path from {', '.join(endless)} reaches an outcome"
            raise ValueError(message)

    def render(self) -> str:
        """Return the fenced Mermaid block, its nodes and arrows in reading order."""
        order = self._reading_order()
        arrows = self._arrows()
        lines = ["flowchart TB"]
        lines += [INDENT + node(name, *self._look(name)) for name in order]
        lines.append("")
        for name in order:
            lines += [
                INDENT + edge(arrow.source, arrow.target, arrow.answer)
                for arrow in arrows[name]
            ]
        return fence(lines)

    def _arrows(self) -> dict[str, tuple[_Arrow, ...]]:
        """Map each node to the arrows leaving it, in the order they are drawn."""
        arrows: dict[str, tuple[_Arrow, ...]] = {
            _START: (_Arrow(_START, None, self.start.then),)
        }
        for name, question in self.questions.items():
            arrows[name] = tuple(
                _Arrow(name, answer, target)
                for answer, target in question.answers.items()
            )
        for name, step in self.steps.items():
            arrows[name] = (_Arrow(name, None, step.then),)
        return arrows | dict.fromkeys(self.outcomes, ())

    def _reaches(self) -> dict[str, set[str]]:
        """Map each node to the nodes its arrows lead to."""
        reaches: dict[str, set[str]] = {}
        for name, each in self._arrows().items():
            reaches[name] = {arrow.target for arrow in each}
        return reaches

    def _look(self, name: str) -> tuple[Shape, str]:
        """Return the shape and text of the node `name`."""
        if name == _START:
            return Shape.STADIUM, self.start.text
        if name in self.questions:
            return Shape.RHOMBUS, self.questions[name].text
        if name in self.steps:
            return Shape.BOX, self.steps[name].text
        return Shape.ROUNDED, self.outcomes[name].text

    def _reading_order(self) -> list[str]:
        """List the nodes the start reaches, breadth first, answers in order."""
        arrows = self._arrows()
        order = [_START]
        queue = deque(order)
        while queue:
            for arrow in arrows[queue.popleft()]:
                if arrow.target in arrows and arrow.target not in order:
                    order.append(arrow.target)
                    queue.append(arrow.target)
        return order
