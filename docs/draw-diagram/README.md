# Draw a diagram

- `draw-diagram` turns a short TOML spec into the Markdown for a page.
- It prints a Mermaid block, and for a boundary diagram the table keyed to its
  numbered arrows. The same spec always gives the same text.
- The [diagram convention](../../plugins/documentation/skills/conventions/diagram/SKILL.md)
  says which kind a page needs.

| Kind | Shows | Drawn as |
| --- | --- | --- |
| `decision-flow` | Questions, their answers, steps and outcomes | Plain boxes, top to bottom, answers on the arrows |
| `boundary` | Parts inside a system, parts outside, what moves between them | Blue inside a box, yellow outside, numbered arrows and a key table |

## Run it

You need [uv](https://docs.astral.sh/uv/) and Git. Write the spec to a file, or pipe
it in with `-`, and paste what it prints into the page:

```sh
uvx --from "git+https://github.com/tommystandards/documentation-standards#subdirectory=packages/draw-diagram" draw-diagram spec.toml
```

- It runs the builder from `main`. If a change there breaks a page, add
  `@<commit>` after the repository address to pin a working commit.
- It exits 0 when it drew the diagram.
- It exits 1 with the reason when it couldn't, such as an answer leading to a
  node that doesn't exist, or a path that never reaches an outcome.

## A decision flow

- `start` is where the flow begins; `then` names the node it goes to first.
- `[questions.<id>]` has `text` and `answers`, each answer naming the node it
  leads to, drawn in the order written.
- `[steps.<id>]` has `text` and `then`. `[outcomes.<id>]` has only `text`.
- An id is a letter, then letters, digits or `_`. The start must reach every
  node, and every node must reach an outcome. A path may loop back.

```toml
kind = "decision-flow"
start = { text = "A pull request is pushed", then = "checks" }

[questions.checks]
text = "Do the checks pass?"
answers = { yes = "reviewed", no = "fix" }

[questions.reviewed]
text = "Has the review passed?"
answers = { yes = "merge", no = "fix" }

[steps.fix]
text = "The author fixes it and pushes again"
then = "checks"

[outcomes.merge]
text = "Merge it"
```

This prints the block below, which GitHub draws:

```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    wrappingWidth: 400
---
flowchart TB
    start(["A pull request is pushed"])
    checks{"Do the checks pass?"}
    reviewed{"Has the review passed?"}
    fix["The author fixes it<br>and pushes again"]
    merge("Merge it")

    start --> checks
    checks -->|"yes"| reviewed
    checks -->|"no"| fix
    reviewed -->|"yes"| merge
    reviewed -->|"no"| fix
    fix --> checks
```

## A boundary diagram

- `name` is the boundary's label. `[inside.<id>]` and `[outside.<id>]` hold
  the parts, each with a `name` and a `kind`: `service` (the default),
  `person`, `store` or `queue`.
- Each `[[moves]]` entry has `source`, `target`, `what` for the arrow and
  `detail` for the table. Arrows are numbered in the order written, and parts
  are placed in the order the moves reach them.

```toml
kind = "boundary"
name = "Order service"

[inside.api]
name = "HTTP API"

[inside.worker]
name = "Worker"

[inside.orders]
name = "Orders database"
kind = "store"

[outside.developer]
name = "Developer"
kind = "person"

[outside.topic]
name = "order-created topic"
kind = "queue"

[outside.billing]
name = "Billing service"

[[moves]]
source = "developer"
target = "api"
what = "submits an order"
detail = "The developer submits an order over HTTP"

[[moves]]
source = "api"
target = "worker"
what = "queues it"
detail = "The API queues the order for the worker"

[[moves]]
source = "worker"
target = "orders"
what = "stores it"
detail = "The worker writes the order and its outbox row in one transaction"

[[moves]]
source = "worker"
target = "topic"
what = "publishes an event"
detail = "The relay publishes the outbox row as an event"

[[moves]]
source = "topic"
target = "billing"
what = "delivers it"
detail = "The topic delivers the event to billing"
```

This prints the block and its table below:

```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    wrappingWidth: 400
---
flowchart TB
    developer(["Developer"]):::outside
    subgraph boundary["Order service"]
        api["HTTP API"]:::inside
        worker["Worker"]:::inside
        orders[("Orders database")]:::inside
    end
    topic[["order-created topic"]]:::outside
    billing["Billing service"]:::outside

    developer -->|"1 submits an order"| api
    api -->|"2 queues it"| worker
    worker -->|"3 stores it"| orders
    worker -->|"4 publishes an event"| topic
    topic -->|"5 delivers it"| billing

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

## Work on it

The package is `packages/draw-diagram/`, in this repository's uv workspace.
Run the gate from the repository root:

```sh
uv sync --locked
uv run --locked ruff format --check
uv run --locked ruff check
uv run --locked mypy
uv run --locked pytest
```
