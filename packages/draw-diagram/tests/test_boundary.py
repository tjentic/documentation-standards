import pytest
from draw_diagram.boundary import Boundary, Move, Part, PartKind

EXPECTED = """\
```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    wrappingWidth: 400
---
flowchart TB
    dev(["Developer"]):::outside
    subgraph boundary["Order service"]
        api["HTTP API"]:::inside
        db[("Orders")]:::inside
    end
    bill["Billing"]:::outside

    dev -->|"1 submits an order"| api
    api -->|"2 stores it"| db
    api -->|"3 bills it"| bill

    classDef inside fill:#1F6FEB,stroke:#0B3D91,color:#FFFFFF
    classDef outside fill:#F2CC60,stroke:#9A6700,color:#1F2328
```

| # | What moves |
| --- | --- |
| 1 | The developer submits an order over HTTP |
| 2 | The API writes the order |
| 3 | The API asks billing \\| to charge \\<id\\> \\& \\*every\\* &grave;run&grave; |
"""


def _boundary(moves: tuple[Move, ...]) -> Boundary:
    return Boundary(
        name="Order service",
        inside={"db": Part("Orders", PartKind.STORE), "api": Part("HTTP API")},
        outside={"bill": Part("Billing"), "dev": Part("Developer", PartKind.PERSON)},
        moves=moves,
    )


MOVES = (
    Move("dev", "api", "submits an order", "The developer submits an order over HTTP"),
    Move("api", "db", "stores it", "The API writes the order"),
    Move(
        "api",
        "bill",
        "bills it",
        "The API asks billing | to charge <id> & *every* `run`",
    ),
)


def test_render_places_parts_in_the_order_the_moves_reach_them() -> None:
    rendered = _boundary(MOVES).render()
    assert rendered == EXPECTED


def test_boundary_refuses_a_move_to_an_unknown_part() -> None:
    with pytest.raises(ValueError, match="no part is named shop"):
        _boundary((*MOVES, Move("api", "shop", "x", "y")))


def test_boundary_refuses_a_part_in_no_move() -> None:
    with pytest.raises(ValueError, match="bill takes part in no move"):
        _boundary(MOVES[:2])


def test_boundary_refuses_an_id_the_diagram_uses() -> None:
    with pytest.raises(ValueError, match="inside is used by the diagram"):
        Boundary(
            name="Service",
            inside={"inside": Part("Worker")},
            moves=(Move("inside", "inside", "loops", "It loops"),),
        )


def test_part_kind_draws_each_kind_in_its_own_shape() -> None:
    assert len({kind.shape for kind in PartKind}) == len(PartKind)


def test_boundary_names_the_first_bad_id_in_spec_order() -> None:
    with pytest.raises(ValueError, match="`end` is a Mermaid keyword"):
        Boundary(
            name="Service",
            inside={"end": Part("A"), "call": Part("B")},
            moves=(Move("end", "call", "x", "y"),),
        )


def test_boundary_draws_a_part_moving_to_itself_once() -> None:
    drawn = Boundary(
        name="Service",
        inside={"api": Part("API")},
        moves=(Move("api", "api", "retries", "The API retries its own call"),),
    ).render()
    assert drawn.count("subgraph boundary") == 1
    assert drawn.count('api["API"]') == 1


def test_boundary_key_table_leaves_links_as_written() -> None:
    drawn = Boundary(
        name="Service",
        inside={"api": Part("API"), "hook": Part("Hook")},
        moves=(Move("api", "hook", "posts", "Posts to https://x.org/a_b#c|d *now*"),),
    ).render()
    assert "| 1 | Posts to https://x.org/a_b#c\\|d \\*now\\* |" in drawn


def test_boundary_key_table_ends_a_link_before_a_backtick() -> None:
    drawn = Boundary(
        name="Service",
        inside={"api": Part("API"), "hook": Part("Hook")},
        moves=(Move("api", "hook", "posts", "Calls `https://x.org/a_b`"),),
    ).render()
    assert "| 1 | Calls &grave;https://x.org/a_b&grave; |" in drawn


def test_boundary_key_table_escapes_text_github_does_not_link() -> None:
    drawn = Boundary(
        name="Service",
        inside={"api": Part("API"), "disk": Part("Disk")},
        moves=(Move("api", "disk", "copies", "Copies /srv/www.__init__.py"),),
    ).render()
    assert "| 1 | Copies /srv/www.\\_\\_init\\_\\_.py |" in drawn
