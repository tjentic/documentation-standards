# Documentation standards

Write and review the pages people read in a repository: the root README and its
task guides, the pages that explain how the project works, vision, requirements, design and
decision pages, guidance documents, and the diagrams on them.

```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    wrappingWidth: 400
---
flowchart TB
    host(["Claude Code or Codex"]):::outside
    subgraph boundary["documentation plugin"]
        conventions["Convention skills"]:::inside
        tasks["Review task"]:::inside
    end
    pages[("The project's pages")]:::outside

    host -->|"1 loads a convention<br>when it applies"| conventions
    host -->|"2 runs the review<br>on request"| tasks
    host -->|"3 writes and reviews"| pages

    classDef inside fill:#1F6FEB,stroke:#0B3D91,color:#FFFFFF
    classDef outside fill:#F2CC60,stroke:#9A6700,color:#1F2328
```

| # | What moves |
| --- | --- |
| 1 | The agent loads the convention whose description matches what it is writing |
| 2 | Asked for a documentation review, the agent runs the review task |
| 3 | The agent writes and reviews the project's pages by those rules |

<details>
<summary>Diagram spec</summary>

```toml
kind = "boundary"
name = "documentation plugin"
inside.conventions = { name = "Convention skills" }
inside.tasks = { name = "Review task" }
outside.host = { name = "Claude Code or Codex", kind = "person" }
outside.pages = { name = "The project's pages", kind = "store" }
moves = [
    { source = "host", target = "conventions", what = "loads a convention when it applies", detail = "The agent loads the convention whose description matches what it is writing" },
    { source = "host", target = "tasks", what = "runs the review on request", detail = "Asked for a documentation review, the agent runs the review task" },
    { source = "host", target = "pages", what = "writes and reviews", detail = "The agent writes and reviews the project's pages by those rules" },
]
```

</details>

Each convention lives in full in the skill that applies it, so invoking the
skill loads the whole rule. The plugin sends nothing at session start.

| Skill | What it is |
| --- | --- |
| [`documentation:repository-readme`](plugins/documentation/skills/conventions/repository-readme/SKILL.md) | Convention: the repository README |
| [`documentation:document-kinds`](plugins/documentation/skills/conventions/document-kinds/SKILL.md) | Convention: the kinds of document, each with its purpose, home, lifecycle and owner |
| [`documentation:topic-page`](plugins/documentation/skills/conventions/topic-page/SKILL.md) | Convention: pages that explain how the project works |
| [`documentation:page-layout`](plugins/documentation/skills/conventions/page-layout/SKILL.md) | Convention: page layout |
| [`documentation:diagram`](plugins/documentation/skills/conventions/diagram/SKILL.md) | Convention: diagrams |
| [`documentation:guidance`](plugins/documentation/skills/conventions/guidance/SKILL.md) | Convention: guidance documents |
| [`documentation:review`](plugins/documentation/skills/tasks/review/SKILL.md) | Task: documentation review, run on request |

In a project with the plugin enabled, ask Claude Code or Codex to review the
root README using `documentation:repository-readme`.
[Enable the plugin](docs/enable-plugin/README.md) ·
[Read the skills](plugins/documentation/skills/) ·
[Check links in CI](docs/check-links/README.md) ·
[Draw a diagram](docs/draw-diagram/README.md)

## Where things live

The plugin is `plugins/documentation/`, with its conventions in
`skills/conventions/` and its task in `skills/tasks/`. Both manifests list the
two folders. The link checker is the package in `packages/check-docs/`, run in
CI, and the diagram builder is the package in `packages/draw-diagram/`.
