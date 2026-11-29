---
name: diagram
description: Apply the diagram convention when deciding whether a page needs a diagram, or when drawing or reviewing a Mermaid diagram.
---

# Diagram

Draw a diagram only for what prose or a table cannot show: which parts take
part, where data lives, and what moves between them in order. A linear sequence
of steps, stages, or environments is a table. Boxes in a chain add nothing.

Draw in [Mermaid](https://mermaid.js.org/), never ASCII art. Text boxes break
when wrapped, ignore the reader's theme, and cannot be edited as a diagram. Pick
the kind by the idea: `sequenceDiagram` for messages between parts over time,
`flowchart` with numbered edges for systems, stores, and what flows between
them, and `stateDiagram-v2` for states and their transitions. Draw one idea per
diagram, so the current design and the proposed one are two diagrams.

A project's README always earns one: its boundary, what runs inside, and what it
talks to outside, as the [repository README convention](../repository-readme/SKILL.md)
describes.

Viewers shrink a wide diagram to fit and can truncate long labels. Use
`flowchart TB` beyond about four nodes. Keep labels to a few of the reader's
words, and put the detail in a table under the diagram keyed to the edge
numbers.

Use colour for one distinction, such as owner, state, or before and after. Set
it through `classDef` with `fill`, `stroke`, and `color` together, and pair a
dark fill with light text or a light fill with dark text, at least 4.5:1, so the
diagram reads in light and dark themes. Name classes so they cannot clash with
node ids. Never set `style X fill:` alone, and leave unstyled nodes to the theme.

Where the page renders Mermaid, as GitHub Markdown does, the fenced block is the
source. Where the medium needs an image, keep the source as
`diagrams/<name>.mmd` beside the page and render it with
[Mermaid CLI](https://github.com/mermaid-js/mermaid-cli), so a change edits and
re-renders the source.

```mermaid
flowchart TB
    W[Order worker]:::ours -->|1| DB[(Orders database)]:::ours
    DB -->|2| T[[order-created topic]]
    T -->|3| B[Billing service]:::theirs
    classDef ours fill:#1F6FEB,stroke:#0B3D91,color:#FFFFFF
    classDef theirs fill:#F2CC60,stroke:#9A6700,color:#1F2328
```

| # | What moves |
| --- | --- |
| 1 | The worker writes the order and its outbox row in one transaction |
| 2 | The relay publishes the outbox row as an event |
| 3 | The topic delivers the event to billing |

## Check

For a project README, the mechanism is the project's boundary, what runs inside
it, and what it talks to outside. Name the mechanism the diagram must show and
check that a table or prose cannot show it. Render the diagram where the reader
will see it, in light and dark themes, and check that every label is legible at
page width.

Source: TJ Agents core docs:diagram.
