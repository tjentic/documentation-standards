---
name: repository-readme
description: Apply the repository README convention when writing or reviewing a root README, or moving setup instructions and examples into task guides.
---

# Repository README

Owns the root README and the task guides it links to.

Write the root `README.md` for a first-time visitor, a person or an AI. Open
with the title and one sentence on what the project does. Directly under them,
before any other section, draw the project as a [diagram](../diagram/SKILL.md): its
boundary, what runs inside it, and what it talks to outside it.

Show the boundary as a named `subgraph`, the parts that run inside it as nodes
in it, and the people, services, and stores it talks to outside it. Label each
edge with what moves, so a reader sees which side starts the exchange. Name each
box by the word the prose and the code use. Colour inside against outside as the
diagram's one distinction. Update the diagram in the same change that moves the
boundary or adds or removes a part or an outside dependency.

Why: a reader who sees only the diagram should get the project's shape right
before reading any detail. A wrong first picture misleads everything after it,
and an AI builds its model of the project from what it reads first. Mermaid
source is text, so a person and an AI see the same shape.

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

    Dev -->|1 submits an order| API
    API -->|2 queues it| W
    W -->|3 stores it| DB
    W -->|4 publishes<br>an event| Bus

    classDef inside fill:#1F6FEB,stroke:#0B3D91,color:#FFFFFF
    classDef outside fill:#F2CC60,stroke:#9A6700,color:#1F2328
```

After the diagram, give the shortest useful way to start, such as a command and
what the visitor should see. Link to the guides they are likely to need next,
using link text that names the task.

Put detailed installation variants, configuration, worked examples, reference,
and troubleshooting in the relevant `docs/<topic>/README.md`, written by the
[topic page convention](../topic-page/SKILL.md). When moving a how-to, keep the
prerequisites, commands, and examples a reader needs to finish the task. Link to
its new home from the overview and update links affected by the move. Use
relative links for destinations within the repository.

Check relative link targets mechanically, including any heading anchors. In
review, read the overview as a first-time visitor. Cover everything but the
diagram: can you say what the project is, what runs inside it, and what it talks
to? Then uncover the rest: can you take the first step, and find the guide for
your next task?

## Check

Cover everything but the opening diagram and check that it alone shows the
project's boundary, what runs inside it, and what it talks to outside. Identify
what a new visitor can try first. When splitting a README, follow each moved
procedure from the root link to its final step and check that its commands,
prerequisites, and examples are still usable.

Source: house. The opening diagram is Tommy's rule of 29 Nov 2026.
