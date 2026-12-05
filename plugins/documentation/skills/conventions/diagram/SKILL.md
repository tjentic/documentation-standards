---
name: diagram
description: Apply the diagram convention when deciding whether a page needs a diagram, or when drawing or reviewing a Mermaid diagram.
---

# Diagram

Owns when a page gets a diagram and how it is drawn.

A page gets a diagram wherever it shows which parts take part, where data lives, or what moves between parts in order. This includes a requirements page's problem, a design's plan, a topic page and a README.

Put a linear sequence inside one part, such as steps, stages or environments, in a table instead.

A project's README always gets one, as the [repository README convention](../repository-readme/SKILL.md) says.

Write each diagram in a fenced `mermaid` block, its only source. Use one of these kinds, with Mermaid's default layout:

- `flowchart` for a boundary, system or process: what is inside, what is outside, and what moves between them.
- `sequenceDiagram` for messages between parts over time.
- `stateDiagram-v2` for states and their transitions.

Draw one idea per diagram: a current and a proposed design, or two alternatives, are separate diagrams.

## Flowcharts

Start every flowchart with the example's frontmatter, and break a long edge label with `<br>`. Draw the boundary as a `subgraph` holding the nodes that run inside it, and start every edge from a node. Label each edge with what moves and its number in reading order, and key a table under the diagram to those numbers for the detail. Use `flowchart TB` beyond about four nodes; a flowchart of up to about four nodes may use `flowchart LR`.

Colour is the one distinction: blue inside the boundary, yellow outside. Give each `classDef` a `fill`, `stroke` and `color` with 4.5:1 contrast or better, as the example's do. Name classes so they cannot clash with node ids, and leave unstyled nodes to the theme. Leave a two-way arrow's start arrowhead as it draws; `linkStyle` cannot reach it.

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

Check that every page showing parts interacting, data placement or a sequence across parts has a diagram. Name what each diagram shows that a table cannot, then open it on GitHub in light and dark themes and check that every label is whole and legible at page width and no line crosses a box it does not touch.
