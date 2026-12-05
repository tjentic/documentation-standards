"""A decision flow: questions and their answers, steps and outcomes, in plain boxes."""

from collections import deque
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field

from draw_diagram._mermaid import INDENT, Shape, check_id, check_text, edge, fence, node

_START = "start"

type _Exit = tuple[str | None, str]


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
        exits = self._exits()
        unknown = sorted(
            {target for _, _, target in self._arrows(exits) if target not in exits}
        )
        if unknown:
            message = f"no question, step or outcome is named {', '.join(unknown)}"
            raise ValueError(message)
        unreachable = [name for name in exits if name not in self._reading_order()]
        if unreachable:
            message = f"nothing leads to {', '.join(unreachable)}"
            raise ValueError(message)

    def render(self) -> str:
        """Return the fenced Mermaid block, its nodes and arrows in reading order."""
        order = self._reading_order()
        lines = ["flowchart TB"]
        lines += [INDENT + node(name, *self._look(name)) for name in order]
        lines.append("")
        lines += [
            INDENT + edge(name, target, answer)
            for name, answer, target in self._arrows(order)
        ]
        return fence(lines)

    def _exits(self) -> dict[str, tuple[_Exit, ...]]:
        """Map each node to its arrows: each one's answer, if any, and its target."""
        return {
            _START: ((None, self.start.then),),
            **{
                name: tuple(each.answers.items())
                for name, each in self.questions.items()
            },
            **{name: ((None, each.then),) for name, each in self.steps.items()},
            **dict.fromkeys(self.outcomes, ()),
        }

    def _arrows(self, names: Iterable[str]) -> list[tuple[str, str | None, str]]:
        """List the arrows leaving `names`, in order: source, answer and target."""
        exits = self._exits()
        arrows: list[tuple[str, str | None, str]] = []
        for name in names:
            arrows += [(name, answer, target) for answer, target in exits[name]]
        return arrows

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
        exits = self._exits()
        order = [_START]
        queue = deque(order)
        while queue:
            for _, target in exits[queue.popleft()]:
                if target in exits and target not in order:
                    order.append(target)
                    queue.append(target)
        return order
