"""Read a diagram spec from TOML into the diagram it describes."""

import tomllib
from enum import Enum
from typing import Protocol, Self

from cattrs import ClassValidationError, Converter, transform_error
from cattrs.v import format_exception

from draw_diagram.boundary import Boundary
from draw_diagram.decision_flow import DecisionFlow
from draw_diagram.errors import DrawDiagramError


class Kind(Enum):
    """A kind of diagram, named as a spec's `kind` names it, with its type."""

    DECISION_FLOW = ("decision-flow", DecisionFlow)
    BOUNDARY = ("boundary", Boundary)

    def __new__(cls, value: str, diagram: type[DecisionFlow | Boundary]) -> Self:
        member = object.__new__(cls)
        member._value_ = value
        member.diagram = diagram
        return member

    diagram: type[DecisionFlow | Boundary]

    @classmethod
    def named(cls, value: str) -> Self:
        """Return the kind a spec names `value`, or raise ValueError."""
        for kind in cls:
            if kind.value == value:
                return kind
        message = f"`{value}` is not a kind of diagram"
        raise ValueError(message)


class Diagram(Protocol):
    """A diagram that can be drawn as Markdown."""

    def render(self) -> str:
        """Return the Markdown to paste into a page."""
        ...


_CONVERTER = Converter(forbid_extra_keys=True)


def _text(value: object, _: type) -> str:
    """Accept only a TOML string where the spec expects text or an id."""
    if not isinstance(value, str):
        message = f"expected a string, got {type(value).__name__}"
        raise ValueError(message)
    return value


_CONVERTER.register_structure_hook(str, _text)


class SpecError(DrawDiagramError):
    """The spec is not a diagram this package can draw."""


def read_spec(text: str) -> Diagram:
    """Read a spec, whose `kind` is `decision-flow` or `boundary`, into its diagram."""
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as error:
        message = f"the spec is not TOML: {error}"
        raise SpecError(message) from error
    kind = _kind(data.pop("kind", None))
    try:
        diagram = _CONVERTER.structure(data, kind.diagram)
    except ClassValidationError as error:
        raise SpecError(
            "\n".join(transform_error(error, format_exception=_say))
        ) from error
    except ValueError as error:
        raise SpecError(str(error)) from error
    return diagram


def _kind(value: object) -> Kind:
    kinds = ", ".join(f"`{each.value}`" for each in Kind)
    if not isinstance(value, str):
        message = f"the spec needs a `kind`: {kinds}"
        raise SpecError(message)
    try:
        kind = Kind.named(value)
    except ValueError as error:
        message = f"`{value}` is not a kind of diagram: use {kinds}"
        raise SpecError(message) from error
    return kind


def _say(error: BaseException, type_: type | None) -> str:
    """Give a check's own message, the choices for an enum, and cattrs' wording."""
    if isinstance(type_, type) and issubclass(type_, Enum):
        choices = ", ".join(f"`{each.value}`" for each in type_)
        return f"use one of {choices}"
    if type(error) is ValueError:
        return str(error)
    return format_exception(error, type_)
