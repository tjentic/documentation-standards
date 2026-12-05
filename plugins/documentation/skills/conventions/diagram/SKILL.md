---
name: diagram
description: Apply the diagram convention when deciding whether a page needs a diagram, or when drawing or reviewing a Mermaid diagram.
---

# Diagram

Owns when a page gets a diagram and how it is drawn.

Draw a diagram only for what prose or a table cannot show: which parts take part, where data lives, what moves between them in order, which answers lead where, and which states follow which. Put a linear sequence of stages or environments in a table, and a worked example in numbered steps, as the [page layout convention](../page-layout/SKILL.md) says. A project's README always gets one, as the [repository README convention](../repository-readme/SKILL.md) says.

Write each diagram in a fenced `mermaid` block and choose its kind by what it shows. A flowchart's source is its spec; any other diagram's is its block.

| Kind | Shows | Drawn by |
| --- | --- | --- |
| Boundary diagram | What is inside a system, what is outside, and what moves between them | `draw-diagram`, kind `boundary` |
| Decision flow | Questions, the answers to each, steps and outcomes | `draw-diagram`, kind `decision-flow` |
| `sequenceDiagram` | Messages between parts over time | Hand, with Mermaid's default layout |
| `stateDiagram-v2` | States and their transitions | Hand, with Mermaid's default layout |

Draw a process whose steps run in parallel as a `sequenceDiagram` with `par` blocks. Draw one idea per diagram: a current and a proposed design, or two alternatives, are separate diagrams.

## Drawing a flowchart

Draw both flowchart kinds with `draw-diagram`: write the spec, run it, and paste what it prints. Put the spec under the diagram in a `<details>` block summarised "Diagram spec", and change a diagram by editing its spec and drawing it again. A spec's ids are a letter, then letters, digits or `_`; a question has at least two answers; the start reaches every node, and every node reaches an outcome.

```sh
uvx --from "git+https://github.com/tjentic/documentation-standards#subdirectory=packages/draw-diagram" draw-diagram spec.toml
```

```toml
kind = "decision-flow"
start = { text = "A pull request is pushed", then = "checks" }
questions.checks = { text = "Do the checks pass?", answers = { yes = "merge", no = "fix" } }
steps.fix = { text = "The author fixes it and pushes again", then = "checks" }
outcomes.merge = { text = "Merge it" }
```

```toml
kind = "boundary"
name = "Order service"
inside.api = { name = "HTTP API" }
inside.orders = { name = "Orders database", kind = "store" }
outside.developer = { name = "Developer", kind = "person" }
moves = [
    { source = "developer", target = "api", what = "submits an order", detail = "The developer submits an order over HTTP" },
    { source = "api", target = "orders", what = "stores it", detail = "The API writes the order once" },
]
```

A part's `kind` is `service` (the default), `person`, `store` or `queue`.

## Check

Name what the diagram shows that a table cannot. Draw each flowchart's spec again and compare it with the page. Open the page on GitHub in light and dark themes and check that every label is whole and legible at page width and no line crosses a box it does not touch.
