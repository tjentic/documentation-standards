import pytest
from check_docs.documents import Document, Reference


def test_parse_reads_links_images_definitions_and_imports_outside_code() -> None:
    document = Document.parse(
        "# Guide\n\n"
        "See [setup](docs/setup.md#install), ![map](img/a%20b.png) and [ref][r].\n"
        "Imports @AGENTS.md, not `@code.md`.\n\n"
        "```text\n[fenced](nope.md) @nope.md\n```\n\n"
        "[r]: docs/ref.md\n[unused]: docs/unused.md\n"
    )
    assert [(ref.path, ref.anchor) for ref in document.references] == [
        ("docs/setup.md", "install"),
        ("img/a b.png", ""),
        ("docs/ref.md", ""),
        ("AGENTS.md", ""),
        ("docs/unused.md", ""),
    ]


def test_parse_names_headings_as_github_does() -> None:
    document = Document.parse("# Set up `uv`!\n\n## Notes\n\n## Notes\n")
    assert document.anchors == {"set-up-uv", "notes", "notes-1"}


@pytest.mark.parametrize(
    "written",
    ["https://example.org/a.md", "mailto:someone@example.org", "~/notes.md"],
)
def test_reference_parse_skips_targets_outside_the_repository(written: str) -> None:
    assert Reference.parse(written) is None


def test_reference_parse_keeps_a_same_page_anchor() -> None:
    reference = Reference.parse("#notes")
    assert reference is not None
    assert (reference.path, reference.anchor) == ("", "notes")
    assert not reference.root_absolute
