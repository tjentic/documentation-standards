"""The stylesheet that turns a light render into the dark one."""

from importlib import resources


def dark() -> str:
    """The CSS for the dark theme, which restyles the classes a source assigns."""
    return (
        resources.files("render_diagrams")
        .joinpath("dark.css")
        .read_text(encoding="utf-8")
    )
