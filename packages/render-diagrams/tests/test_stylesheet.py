import re

import pytest
from render_diagrams.stylesheet import dark

RULE = re.compile(r"\.(\w+) > (polygon|text) \{([^}]*)\}")
PROPERTY = re.compile(r"(fill|stroke): (#[0-9A-Fa-f]{6})")


def luminance(colour: str) -> float:
    channels = [int(colour[index : index + 2], 16) / 255 for index in (1, 3, 5)]
    red, green, blue = (
        value / 12.92 if value <= 0.03928 else ((value + 0.055) / 1.055) ** 2.4
        for value in channels
    )
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast(first: str, second: str) -> float:
    lighter, darker = sorted((luminance(first), luminance(second)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def colours() -> dict[tuple[str, str], dict[str, str]]:
    return {
        (name, element): dict(PROPERTY.findall(body))
        for name, element, body in RULE.findall(dark())
    }


# GitHub's dark, dark dimmed and dark high contrast page backgrounds.
PAGES = ["#0D1117", "#22272E", "#0A0C10"]


@pytest.mark.parametrize("container", ["boundary", "group"])
def test_stylesheet_container_text_has_aa_contrast(container: str) -> None:
    sheet = colours()
    fill = sheet[(container, "polygon")]["fill"]
    assert contrast(sheet[(container, "text")]["fill"], fill) >= 4.5


@pytest.mark.parametrize("background", ["#0C2D6B", *PAGES])
def test_stylesheet_edge_labels_have_aa_contrast(background: str) -> None:
    assert contrast(colours()[("flow", "text")]["fill"], background) >= 4.5
