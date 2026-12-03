---
name: diagram
description: Apply the diagram convention when deciding whether a page needs a diagram, or when drawing or reviewing a Mermaid diagram.
---

# Diagram

Owns whether a page has a diagram and how it is drawn.

Draw a diagram only for what prose or a table cannot show: which parts take part, where data lives, and what moves between them in order. A linear sequence of steps, stages or environments is a table.

Every diagram is Mermaid in a fenced `mermaid` block that GitHub draws; the block is the only source, so no generated image or ASCII art is committed.

Pick the kind by the idea:

- `flowchart TB` for a boundary, a system, or a process: what is inside a box, what sits outside it, and what moves between the parts.
- `sequenceDiagram` for messages between parts over time.
- `stateDiagram-v2` for states and their transitions.

Draw one idea per diagram; show the current design and a proposed one, or two alternatives, as separate diagrams.

A project's README always earns one: its boundary, what runs inside, and what it talks to outside, as the [repository README convention](../repository-readme/SKILL.md) describes.

## Flowcharts

Start every flowchart with this frontmatter, and break a long edge label yourself with `<br>`:

```yaml
---
config:
  markdownAutoWrap: false
  flowchart:
    wrappingWidth: 400
---
```

Draw the boundary as a `subgraph` with the nodes that run inside it, and start every edge from a node. Label each edge with what moves and its number in reading order, and put the detail in a table under the diagram keyed to the edge numbers. Use `flowchart TB` beyond about four nodes.

Colour is the diagram's one distinction: blue inside the boundary, yellow outside. Set it through `classDef` with `fill`, `stroke` and `color` together, pairing a dark fill with light text or a light fill with dark text at 4.5:1 or better, so the diagram reads in light and dark themes. Name classes so they cannot clash with node ids, and leave unstyled nodes to the theme. The blue and yellow below pass, at 4.6:1 and 10.2:1.

A two-way arrow's start arrowhead ignores `linkStyle`; accept it.

## Renderer limits

Use plain `flowchart TB`; GitHub (Mermaid 12.3.0) ignores the ELK layout and draws `block-beta` and `architecture-beta` badly.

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

For a project README, the mechanism is the project's boundary, what runs inside it, and what it talks to outside. Name the mechanism the diagram must show and check that a table or prose cannot show it. Open the page on GitHub, in light and dark themes, and check that every label is whole, no line crosses a box it does not touch, and every label is legible at page width.
