---
name: diagram
description: Apply the diagram convention when deciding whether a page needs a diagram, or when drawing or reviewing a Graphviz or Mermaid diagram.
---

# Diagram

Draw a diagram only for what prose or a table cannot show: which parts take
part, where data lives, and what moves between them in order. A linear sequence
of steps, stages, or environments is a table. Boxes in a chain add nothing.

Never draw ASCII art. Text boxes break when wrapped, ignore the reader's theme,
and cannot be edited as a diagram. Pick the tool by the picture:

- **Mermaid** for `sequenceDiagram`, messages between parts over time, and
  `stateDiagram-v2`, states and their transitions. The fenced block is the
  source, and GitHub renders it in the reader's theme.
- **Graphviz** for a boundary, a system, or a process: what is inside a box,
  what sits outside it, and what moves between the parts. Mermaid's automatic
  layout cannot nest one box in another and keep the lines apart. Graphviz's
  `dot` can, so the picture reads at a glance.

Draw one idea per diagram, so the current design and the proposed one are two
diagrams. A project's README always earns one: its boundary, what runs inside,
and what it talks to outside, as the [repository README
convention](../repository-readme/SKILL.md) describes.

## Graphviz

The source is `diagrams/<name>.dot` beside the page that shows it. The command
`render-diagrams` writes `<name>-light.svg` and `<name>-dark.svg` next to it, and
both SVGs are committed. Install Graphviz (`dot` on `PATH`), then run it from the
repository root, with a full commit hash from `tjentic/documentation-standards`
in place of `COMMIT`:

```sh
uv tool run --from "git+https://github.com/tjentic/documentation-standards.git@COMMIT#subdirectory=packages/render-diagrams" render-diagrams --root .
```

Add `--check` in CI. It writes nothing and fails when a committed SVG is missing
or differs from a fresh render, ignoring coordinates, which vary with the
installed fonts and Graphviz release. The page embeds both SVGs, tagged for the
theme that shows each:

```markdown
![What the diagram shows](diagrams/orders-light.svg#gh-light-mode-only)
![What the diagram shows](diagrams/orders-dark.svg#gh-dark-mode-only)
```

Why two tagged images: GitHub hides the one that does not match the reader's
theme setting, including a setting that differs from the operating system's.
Checked on github.com in November 2026: its stylesheet hides the tagged image by
the page's `data-color-mode`, which the theme setting sets. A `<picture>` with
`prefers-color-scheme`, and CSS inside one SVG, follow only the browser's
setting, so a reader who picked Light on GitHub while the system is dark would
see the wrong picture. The cost is that a viewer other than GitHub ignores the
tag and shows both images. Give both the same alt text, a sentence on what the
diagram shows.

Colour is the diagram's one distinction: blue inside the boundary, yellow
outside. Assign it through classes, never a fill on one node. The source sets the
light colours once, in the defaults above the nodes, and `render-diagrams` adds
the dark theme's sheet to the dark SVG.

| Class | On | Light colours |
| --- | --- | --- |
| `inside` | Nodes in the boundary | Fill `#1F6FEB`, outline `#0B3D91`, text `#FFFFFF` |
| `outside` | Nodes outside it | Fill `#F2CC60`, outline `#9A6700`, text `#1F2328` |
| `boundary` | The boundary's `cluster` | Fill `#DDF4FF`, outline and text `#0B3D91` |
| `group` | A box inside the boundary that groups nodes | Fill `#FFFFFF`, outline `#57606A`, text `#1F2328` |
| `flow` | Every edge | Line `#6E7781`, label `#57606A` |

Every pair is a light fill with dark text or a dark fill with light text, at
least 4.5:1, and the dark sheet keeps that in both themes. Draw the boundary as
`subgraph cluster_<name>` with `class=boundary`, label every edge with what moves
and its number in reading order, and write the label left-aligned with leading
spaces (`"  1 submits an order\l"`) so the text clears the line. Set `pad=0.25`
and `bgcolor=transparent`, and lay out top to bottom (`rankdir=TB`) beyond about
four nodes, because viewers shrink a wide picture to fit. Keep labels to a few of the reader's words and put the
detail in a table under the diagram keyed to the edge numbers. Look at the
render: no crossing lines where one can be avoided, and every label legible at
page width.

![An order service: a developer submits an order to the HTTP API, which queues it for the worker. The worker stores it in the orders database and publishes an event to a topic, which delivers it to billing.](diagrams/order-service-light.svg#gh-light-mode-only)
![An order service: a developer submits an order to the HTTP API, which queues it for the worker. The worker stores it in the orders database and publishes an event to a topic, which delivers it to billing.](diagrams/order-service-dark.svg#gh-dark-mode-only)

| # | What moves |
| --- | --- |
| 1 | The developer submits an order over HTTP |
| 2 | The API queues the order for the worker |
| 3 | The worker writes the order and its outbox row in one transaction |
| 4 | The relay publishes the outbox row as an event |
| 5 | The topic delivers the event to billing |

[The source](diagrams/order-service.dot) shows each class in use.

## Mermaid

Never use a Mermaid `flowchart`: a boundary, system, or process is Graphviz. Keep
a sequence or state diagram to a few participants or states, and put the detail
in a table under it. When colour helps, set it through
`classDef` with `fill`, `stroke`, and `color` together, with the same 4.5:1
pairs. Name classes so they cannot clash with node ids. Never set `style X fill:`
alone, and leave unstyled nodes to the theme.

## Check

For a project README, the mechanism is the project's boundary, what runs inside
it, and what it talks to outside. Name the mechanism the diagram must show and
check that a table or prose cannot show it. Run `render-diagrams --check` so the
committed SVGs match their sources, render the page where the reader will see it
in both themes, and check that every label is legible at page width.

Source: TJ Agents core docs:diagram.
