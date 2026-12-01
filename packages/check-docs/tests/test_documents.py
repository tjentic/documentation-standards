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


def test_parse_reads_body_rows_of_every_table_above_the_first_section() -> None:
    document = Document.parse(
        "# Export\n\n"
        "Intro.\n\n"
        "| Step | What |\n| --- | --- |\n| 1 | Read |\n\n"
        "| Fact | Value |\n| --- | --- |\n"
        "| **Status:** | `Proposed` 1 Dec |\n| Owner | [Ana](people.md) |\n"
        "| Badge | ![Built](badge.svg) |\n| Lonely |\n\n"
        "## Fields\n\n"
        "| Fact | Value |\n| --- | --- |\n| Status | Accepted |\n"
    )
    assert [(fact.line, fact.name, fact.value) for fact in document.facts] == [
        (7, "1", "Read"),
        (11, "Status:", "Proposed 1 Dec"),
        (12, "Owner", "Ana"),
        (13, "Badge", "Built"),
        (14, "Lonely", ""),
    ]


@pytest.mark.parametrize(
    "row", ["| Status | Built |", "| **Status** | Built |", "| status: | Built |"]
)
def test_statuses_finds_a_status_row_however_it_is_marked_up(row: str) -> None:
    text = f"# Page\n\n| Fact | Value |\n| --- | --- |\n{row}\n"
    (status,) = Document.parse(text).statuses
    assert (status.line, status.value) == (5, "Built")


@pytest.mark.parametrize(
    ("cell", "value"),
    [
        ("![yellow](dot.svg) Proposed", "Proposed"),
        ("![Status: Proposed](badge.svg)", "Status: Proposed"),
    ],
)
def test_statuses_reads_alt_text_only_from_a_cell_without_text(
    cell: str, value: str
) -> None:
    text = f"# Page\n\n| Fact | Value |\n| --- | --- |\n| Status | {cell} |\n"
    (status,) = Document.parse(text).statuses
    assert status.value == value


@pytest.mark.parametrize(
    "opening",
    ["---\ntitle: Page\n---\n\n# Page\n", "> # Note\n\n# Page\n"],
)
def test_statuses_skips_front_matter_and_nested_headings(opening: str) -> None:
    text = f"{opening}\n| Fact | Value |\n| --- | --- |\n| Status | Built |\n"
    (status,) = Document.parse(text).statuses
    assert status.value == "Built"


def test_statuses_lists_every_status_row_in_the_opening() -> None:
    document = Document.parse(
        "# Page\n\n| Field | Meaning |\n| --- | --- |\n| Status | Its state |\n\n"
        "| Fact | Value |\n| --- | --- |\n| Status | Built |\n"
    )
    assert [status.value for status in document.statuses] == ["Its state", "Built"]


@pytest.mark.parametrize(
    "text",
    [
        "# Page\n\nNo table.\n",
        "# Page\n\n| Fact | Value |\n| --- | --- |\n| Owner | Ana |\n",
        "# Page\n\n| Status | Built |\n| --- | --- |\n",
        "# Page\n\n### In 30 seconds\n\n| Fact | Value |\n| --- | --- |\n"
        "| Status | Built |\n",
        "# Page\n\n# Fields\n\n| Fact | Value |\n| --- | --- |\n| Status | Built |\n",
        "## Page\n\n| Fact | Value |\n| --- | --- |\n| Status | Built |\n",
        "# Page\n\n- | Status | Built |\n",
    ],
)
def test_statuses_is_empty_without_a_status_row_in_the_opening(text: str) -> None:
    assert Document.parse(text).statuses == ()
