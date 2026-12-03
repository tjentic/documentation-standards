---
name: diagram
description: Apply the diagram convention when deciding whether a page needs a diagram, or when drawing or reviewing a Mermaid diagram.
---

# Diagram

Owns whether a page has a diagram and how it is drawn.

Draw a diagram only for what prose or a table cannot show: which parts take
part, where data lives, and what moves between them in order. A linear sequence
of steps, stages, or environments is a table. Boxes in a chain add nothing.

Every diagram is Mermaid in a fenced `mermaid` block that GitHub draws. Never
commit a generated image, and never draw ASCII art. Why: the fenced block is the
source, so a person and an AI read and edit the same text, GitHub draws it in the
reader's theme, and there is no second file to regenerate or let drift. ASCII
boxes break when wrapped and ignore the theme.

Pick the kind by the idea:

- `flowchart TB` for a boundary, a system, or a process: what is inside a box,
  what sits outside it, and what moves between the parts.
- `sequenceDiagram` for messages between parts over time.
- `stateDiagram-v2` for states and their transitions.

Draw one idea per diagram. Show the current design and a proposed one, or two
alternatives, as separate diagrams, because one picture of both reads as if both
run at once.

A project's README always earns one: its boundary, what runs inside, and what it
talks to outside, as the [repository README convention](../repository-readme/SKILL.md)
describes.

## Flowcharts

Start every flowchart with this frontmatter:

```yaml
---
config:
  markdownAutoWrap: false
  flowchart:
    wrappingWidth: 400
---
```

Why: without it GitHub wraps labels in the middle of a word, as "app-" over
"server". Break a long edge label yourself with `<br>`.

Draw the boundary as a `subgraph` with the nodes that run inside it, and start
every edge from a node, never from a subgraph. Why: an edge that starts at a
subgraph can run along its border. Label each edge with what moves and its
number in reading order, and put the detail in a table under the diagram keyed to
the edge numbers. Use `flowchart TB` beyond about four nodes, because viewers
shrink a wide diagram to fit.

Colour is the diagram's one distinction: blue inside the boundary, yellow
outside. Set it through `classDef` with `fill`, `stroke`, and `color` together,
pairing a dark fill with light text or a light fill with dark text at 4.5:1 or
better, so the diagram reads in light and dark themes. Name classes so they
cannot clash with node ids. Never set `style X fill:` alone, and leave unstyled
nodes to the theme. The blue and yellow below pass, at 4.6:1 and 10.2:1.

A two-way arrow's start arrowhead ignores `linkStyle`. Accept it.

## Renderer limits

Don't use the ELK layout, `block-beta`, or `architecture-beta`. Why, tested on
github.com, logged out, in November 2026, where GitHub drew Mermaid 12.3.0:

- ELK, set in `config: layout: elk` or `%%{init}%%`, is silently ignored. The
  output is identical to the default layout, with no error.
- `block-beta` draws its group boxes without titles, runs edges across blocks,
  and overlaps labels.
- `architecture-beta` has no edge labels and no `classDef` colours, and overlaps
  labels.

Plain `flowchart TB` with the frontmatter above draws nested boxes with no
crossings, in light and dark. Revisit this rule when GitHub's version changes,
by drawing the same diagram in each type on GitHub and looking.

## Example

```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    wrappingWidth: 400
---
flowchart TB
    Dev([Developer]):::outside
    subgraph Svc[Order service]
        API[HTTP API]:::inside
        W[Worker]:::inside
        DB[(Orders database)]:::inside
    end
    Bus[[order-created topic]]:::outside
    Bill[Billing service]:::outside

    Dev -->|1 submits<br>an order| API
    API -->|2 queues it| W
    W -->|3 stores it| DB
    W -->|4 publishes<br>an event| Bus
    Bus -->|5 delivers it| Bill

    classDef inside fill:#1F6FEB,stroke:#0B3D91,color:#FFFFFF
    classDef outside fill:#F2CC60,stroke:#9A6700,color:#1F2328
```

| # | What moves |
| --- | --- |
| 1 | The developer submits an order over HTTP |
| 2 | The API queues the order for the worker |
| 3 | The worker writes the order and its outbox row in one transaction |
| 4 | The relay publishes the outbox row as an event |
| 5 | The topic delivers the event to billing |

## Check

For a project README, the mechanism is the project's boundary, what runs inside
it, and what it talks to outside. Name the mechanism the diagram must show and
check that a table or prose cannot show it. Open the page on GitHub, in light and
dark themes, and check that every label is whole, no line crosses a box it does
not touch, and every label is legible at page width. Check that no generated
image was committed for it.

Source: Tommy, 2026-11-30, after testing GitHub's renderer. Diagram colours and
numbered edges: TJ Agents core docs:diagram.
