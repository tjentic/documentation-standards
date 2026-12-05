# Designs that read step by step

| Fact | Value |
| --- | --- |
| Status | Built, 5 Dec 2026: accepted by Tommy the same day; the builder is documented in [Draw a diagram](../docs/draw-diagram/README.md) |
| Level | Brief: it changes conventions every session loads (B2, B4); `git revert` undoes it |
| Item | [#31](https://github.com/tjentic/documentation-standards/issues/31); the `design:approach` half is [design-standards#26](https://github.com/tjentic/design-standards/issues/26) |

### In 30 seconds

- **A yes/no path is a decision flow:** plain boxes, answers on the arrows. The boundary style stays for parts and what moves between them.
- **A builder draws both kinds** from a short spec, so the same spec always gives the same diagram.
- **Designs and docs read step by step:** main diagram, worked example, then detail.

---

## 1. Requirements

**Problem:** Tommy couldn't read [tjentic#374](https://github.com/tjentic/tjentic/pull/374)'s design (4–5 Dec 2026). Its yes/no flowchart wore the boundary style, which `documentation:diagram` required of every flowchart, and its prose ran five to eight lines a bullet, with nothing he would see.

| # | A reader or agent can… | Done when |
| --- | --- | --- |
| R1 | Follow a decision path as questions and answers | A decision path is drawn as a decision flow |
| R2 | Trust that one spec always gives one diagram | Drawing a spec twice gives identical text; a broken spec is refused, naming its key |
| R3 | Read a design top down, shallow before deep | The main diagram and a worked example come before the detail; terms are defined where they first appear |
| R4 | See what they will get | A design shows one example of the output, data or command |
| R5 | Read how a shipped part works at a glance | A docs explanation carries its design's diagram, as shipped, in tables and bullets |

**Not in scope:** sequence and state diagrams, which stay hand-drawn; how much reason a design gives, which is design-standards#26.

**Constraints:** running the builder needs uv and access to GitHub.

**Decided:** pages run the builder from `main` (Tommy, 5 Dec 2026); pin it to a commit if a release breaks a page.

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
    draw_boundary("Boundary diagram,<br>from the builder")
    decisions{"Do answers to questions<br>lead to different outcomes?"}
    draw_flow("Decision flow,<br>from the builder")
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

<details>
<summary>Diagram spec</summary>

```toml
kind = "decision-flow"
start = { text = "A page needs a picture", then = "order" }

[questions.order]
text = "Is the point the order of messages over time?"
answers = { yes = "sequence", no = "boundary" }

[questions.boundary]
text = "Does it show what is inside a system, what is outside and what moves between them?"
answers = { yes = "draw_boundary", no = "decisions" }

[questions.decisions]
text = "Do answers to questions lead to different outcomes?"
answers = { yes = "draw_flow", no = "states" }

[questions.states]
text = "Does something move between states?"
answers = { yes = "state", no = "table" }

[outcomes.sequence]
text = "sequenceDiagram"

[outcomes.draw_boundary]
text = "Boundary diagram, from the builder"

[outcomes.draw_flow]
text = "Decision flow, from the builder"

[outcomes.state]
text = "stateDiagram-v2"

[outcomes.table]
text = "A table or a list, no diagram"
```

</details>

---

## 3. A worked example

1. **The author writes a spec.**

   ```toml
   kind = "decision-flow"
   start = { text = "A pull request is pushed", then = "checks" }
   questions.checks = { text = "Do the checks pass?", answers = { yes = "merge", no = "fix" } }
   outcomes.merge = { text = "Merge it" }
   outcomes.fix = { text = "Fix it" }
   ```

2. **They run `draw-diagram spec.toml`.** It prints a fenced block.

   <details>
   <summary>Its body, after the frontmatter</summary>

   ```text
   flowchart TB
       start(["A pull request is pushed"])
       checks{"Do the checks pass?"}
       merge("Merge it")
       fix("Fix it")

       start --> checks
       checks -->|"yes"| merge
       checks -->|"no"| fix
   ```

   </details>

3. **They paste it into the page,** with the spec folded underneath, and GitHub draws it.

---

## 4. The detail

- **The builder:** `packages/draw-diagram/`, beside `check-docs`. It checks ids, arrows, reachability and string types, then wraps and escapes every label.
- **The conventions:** `diagram` gets the kinds table and the builder; `page-layout` and `topic-page` get the step-by-step order.

<details>
<summary>Python checklist and libraries</summary>

- **Distribution:** a new workspace member, because other repositories run it as a command.
- **Modules:** `decision_flow`, `boundary`, `spec` (TOML boundary), `command`, `errors`; `_mermaid` holds the syntax.
- **Types:** frozen slotted dataclasses, invariants in `__post_init__`; `Shape`, `PartKind`, `Side` and `Kind` enums carry their data.
- **Dispatch:** `Kind` carries the diagram type a spec reads into.
- **Errors:** `DrawDiagramError`, then `SpecError`, from TOML and cattrs errors; `main` prints it and exits 1.
- **Public API:** the `draw-diagram` command, and `read_spec` with the diagram types it returns; `_mermaid` is internal.
- **Dependency direction:** `command` → `spec` → `decision_flow`, `boundary` → `_mermaid`; no cycle.
- **Behaviour owner:** each diagram type checks and renders itself; `Diagram` is the protocol `spec` returns.
- **Absence:** none; every failure raises.
- **Entry point:** `draw-diagram`, which reads only its argument or standard input.
- **Dependencies**, observed on PyPI, GitHub and pypistats on 5 Dec 2026:

  | Package | Latest release | Last commit | Downloads a month | Verdict |
  | --- | --- | --- | --- | --- |
  | `cattrs` | 26.2.1, 26 Sep 2026 | 26 Nov 2026 | 36 million | **Chosen:** fills plain dataclasses |
  | `pydantic` | 2.14.4, 19 Nov 2026 | 5 Dec 2026 | 1.2 billion | Needs its own config on the domain classes |
  | `mermaid-py` | 0.9.0, 16 Sep 2026 | 30 Nov 2026 | 131,000 | Orders `classDef`s by set; can't write the frontmatter |
  | `python-mermaid` | 0.1.6, 8 Jun 2025 | no repository listed | not checked | Ships mypy at runtime |
  | `mermaid-builder` | 0.0.3, 14 Jun 2024 | 22 Jun 2024 | not checked | Unmaintained |
- **Toolchain:** mypy and pytest paths, the lockfile and a CI step for the installed command.

</details>

---

## 5. Tests

| # | Observed by |
| --- | --- |
| R1 | The diagram convention's two examples parse and draw, in `test_spec.py` |
| R2 | Two specs listing nodes in different orders draw identically; wrong ids, types and targets exit 1 naming the key |
| R3, R4 | `page-layout`'s example opens with a diagram and numbered steps showing a response; this page follows it |
| R5 | `topic-page`'s example opens with the diagram and has no paragraph |

Sources: #31 and tjentic#374, read 5 Dec 2026; PyPI, read 5 Dec 2026.
