"""A boundary diagram: parts inside a system, parts outside, and what moves between."""

from collections.abc import Mapping
from dataclasses import dataclass, field
from enum import Enum
from typing import Self, assert_never

from draw_diagram._mermaid import (
    INDENT,
    NODE_WIDTH,
    Shape,
    cell,
    check_id,
    check_text,
    edge,
    fence,
    label,
    node,
)

_RESERVED = frozenset({"boundary", "inside", "outside"})
_CLASSES = [
    "classDef inside fill:#1F6FEB,stroke:#0B3D91,color:#FFFFFF",
    "classDef outside fill:#F2CC60,stroke:#9A6700,color:#1F2328",
]


class Side(Enum):
    """Which side of the boundary a part is on, named as its Mermaid class."""

    INSIDE = "inside"
    OUTSIDE = "outside"


class PartKind(Enum):
    """What a part is, named as a spec names it, with the shape that draws it."""

    SERVICE = ("service", Shape.BOX)
    PERSON = ("person", Shape.STADIUM)
    STORE = ("store", Shape.CYLINDER)
    QUEUE = ("queue", Shape.SUBROUTINE)

    def __new__(cls, value: str, shape: Shape) -> Self:
        member = object.__new__(cls)
        member._value_ = value
        member.shape = shape
        return member

    shape: Shape


@dataclass(frozen=True, slots=True)
class Part:
    """A part of the diagram: a service, a person, a store or a queue."""

    name: str
    kind: PartKind = PartKind.SERVICE

    def __post_init__(self) -> None:
        check_text(self.name, "a part's name")


@dataclass(frozen=True, slots=True)
class Move:
    """One thing that moves from one part to another, numbered in the order given."""

    source: str
    target: str
    what: str
    detail: str

    def __post_init__(self) -> None:
        check_text(self.what, f"what moves from {self.source} to {self.target}")
        check_text(self.detail, f"the detail of {self.source} to {self.target}")


@dataclass(frozen=True, slots=True)
class Boundary:
    """A named boundary, the parts inside and outside it, and the moves between them.

    Parts have their own ids, each on one side; every move joins two parts; every part
    takes part in a move.
    """

    name: str
    inside: Mapping[str, Part]
    moves: tuple[Move, ...]
    outside: Mapping[str, Part] = field(default_factory=dict)

    def __post_init__(self) -> None:
        check_text(self.name, "the boundary's name")
        if not self.inside:
            message = "a boundary needs at least one part inside"
            raise ValueError(message)
        if not self.moves:
            message = "a boundary needs at least one move"
            raise ValueError(message)
        parts = self.inside.keys() | self.outside.keys()
        for name in (*self.inside, *self.outside):
            check_id(name)
        both = sorted(self.inside.keys() & self.outside.keys())
        if both:
            message = f"{', '.join(both)} cannot be both inside and outside"
            raise ValueError(message)
        reserved = sorted(_RESERVED & parts)
        if reserved:
            message = f"{', '.join(reserved)} is used by the diagram: choose another id"
            raise ValueError(message)
        for number, move in enumerate(self.moves, start=1):
            for end in (move.source, move.target):
                if end not in parts:
                    message = f"move {number} names {end}, but no part is named {end}"
                    raise ValueError(message)
        ends = self._order()
        unused = [name for name in (*self.inside, *self.outside) if name not in ends]
        if unused:
            message = f"{', '.join(unused)} takes part in no move"
            raise ValueError(message)

    def render(self) -> str:
        """Return the fenced Mermaid block and the table keyed to its numbered moves."""
        order = self._order()
        inside = [name for name in order if name in self.inside]
        lines = ["flowchart TB"]
        for name in order:
            if name in self.outside:
                lines.append(INDENT + self._part(name, Side.OUTSIDE))
            elif name == inside[0]:
                lines.append(
                    f'{INDENT}subgraph boundary["{label(self.name, NODE_WIDTH)}"]'
                )
                lines += [INDENT * 2 + self._part(each, Side.INSIDE) for each in inside]
                lines.append(f"{INDENT}end")
        lines.append("")
        lines += [
            INDENT + edge(move.source, move.target, f"{number} {move.what}")
            for number, move in enumerate(self.moves, start=1)
        ]
        lines.append("")
        lines += [INDENT + line for line in _CLASSES]
        table = ["| # | What moves |", "| --- | --- |"]
        table += [
            f"| {number} | {cell(move.detail)} |"
            for number, move in enumerate(self.moves, start=1)
        ]
        return fence(lines) + "\n" + "\n".join(table) + "\n"

    def _order(self) -> list[str]:
        """List the parts in the order the moves first reach them."""
        order: list[str] = []
        for move in self.moves:
            for end in (move.source, move.target):
                if end not in order:
                    order.append(end)
        return order

    def _part(self, name: str, side: Side) -> str:
        match side:
            case Side.INSIDE:
                part = self.inside[name]
            case Side.OUTSIDE:
                part = self.outside[name]
            case _:
                assert_never(side)
        return f"{node(name, part.kind.shape, part.name)}:::{side.value}"
