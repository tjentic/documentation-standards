# Designs that read step by step

| Fact | Value |
| --- | --- |
| Status | Proposed, 5 Dec 2026 |
| Level | Brief: it changes conventions every session loads (B2, B4); `git revert` undoes it |
| Item | [#31](https://github.com/tjentic/documentation-standards/issues/31) |
| Prompted by | [tjentic#374](https://github.com/tjentic/tjentic/pull/374): Tommy couldn't read its re-review design, and its flowchart made "zero sense" |

### In 30 seconds

- **A yes/no path is a decision flow:** plain boxes, answers on the arrows. The boundary style stays for parts and what moves between them.
- **`draw-diagram` draws both kinds** from a short TOML spec, so the same spec always gives the same diagram and no agent hand-draws one.
- **Designs and docs read step by step:** the main diagram first, then a worked example, then the detail, with every term defined before it's used.

---

## 1. Requirements

| # | Requirement | Done when |
| --- | --- | --- |
| R1 | A decision path is drawn as a decision flow, not a boundary diagram | `documentation:diagram` names both kinds and when each applies |
| R2 | The two flowchart kinds always come out the same | `draw-diagram` renders each from a spec; the same spec gives byte-identical output |
| R3 | A design's high-level sections read step by step | `documentation:page-layout` asks for the diagram first, a worked example, nested bullets, terms before use, shallow before deep |
| R4 | A design shows what the reader will see | `page-layout` asks for one example each of the output, data or command |
| R5 | A docs explanation page is the design's picture, updated and compact | `documentation:topic-page` carries the diagram over and keeps to tables and bullets |

---

## 2. Which diagram

```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    wrappingWidth: 400
---
flowchart TB
    start(["A page needs a picture"])
    order{"Is the point the order<br>of messages over time?"}
    sequence("sequenceDiagram")
    boundary{"Does it show what is inside<br>a system, what is outside<br>and what moves between them?"}
    draw_boundary("Boundary diagram,<br>from draw-diagram")
    decisions{"Do answers to questions<br>lead to different outcomes?"}
    draw_flow("Decision flow,<br>from draw-diagram")
    states{"Does something move<br>between states?"}
    state("stateDiagram-v2")
    table("A table or a list, no diagram")

    start --> order
    order -->|"yes"| sequence
    order -->|"no"| boundary
    boundary -->|"yes"| draw_boundary
    boundary -->|"no"| decisions
    decisions -->|"yes"| draw_flow
    decisions -->|"no"| states
    states -->|"yes"| state
    states -->|"no"| table
```

---

## 3. The builder

- **Worked example:** the [guide](../docs/draw-diagram/README.md) shows a spec of five nodes and the block it prints. Its test draws each example and compares it byte for byte.
- **Where it lives:** `packages/draw-diagram/`, a member of this repository's uv workspace, beside `check-docs`. Agents run it with `uvx --from "git+…#subdirectory=packages/draw-diagram"`.
- **What it checks:** ids Mermaid can take, every arrow ending at a node, every node reachable, every part in a move. A broken spec exits 1, naming the key.
- **Python checklist:** frozen slotted dataclasses, invariants in `__post_init__`; `Shape`, `PartKind` and `Kind` enums carry their data; `DrawDiagramError` → `SpecError`, translated from cattrs' and TOML's errors; `cattrs` fills the dataclasses at the TOML boundary. The rest is unchanged.

<details>
<summary>Libraries compared</summary>

| Package | Latest | Why not, or why |
| --- | --- | --- |
| `mermaid-py` 0.9.0 | Sep 2026 | Emits `classDef`s from a set, so order varies by run; can't write our frontmatter; needs `requests`; untyped |
| `python-mermaid` 0.1.6 | Jun 2025 | Ships mypy and pre-commit as runtime dependencies; flowcharts only |
| `mermaid-builder` 0.0.3 | Jun 2024 | Unmaintained |
| `pydantic` 2.14.4 | Nov 2026 | Most used, but its config must sit on the domain classes, and it ignores unknown keys in stdlib dataclasses |
| **`cattrs` 26.2.1** | Sep 2026 | Chosen: fills plain frozen dataclasses unchanged, refuses unknown keys, typed |

</details>

---

## 4. Pages that read step by step

1. **`page-layout`:** after the "In 30 seconds" list, a design opens with its main diagram, then a worked example as numbered steps with nested bullets. Terms are defined before use, code names stay out of the high-level sections, and detail follows. Bullets stay under three lines, like paragraphs.
2. **`page-layout`:** each design shows what a reader sees: one example of the output, the saved data or the command.
3. **`topic-page`:** an explanation page under `docs/` carries its design's diagram, redrawn to what shipped, then the same order. Tables and bullets, no paragraph over three lines.

---

## 5. Tests

- `pytest` covers each check, the reading order, the even wrapping, the escaping and the CLI's exit codes; the guide's examples are tests.
- The skill changes are checked by `plugin-template` in CI and by reading [tjentic#374](https://github.com/tjentic/tjentic/pull/374)'s page against them.

Sources: [#31](https://github.com/tjentic/documentation-standards/issues/31) and [tjentic#374](https://github.com/tjentic/tjentic/pull/374), read 5 Dec 2026; PyPI, read 5 Dec 2026.
