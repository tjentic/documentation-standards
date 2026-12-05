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
    Host[Claude Code or Codex]:::outside
    subgraph Plugin[documentation plugin]
        Conventions[Convention skills]:::inside
        Tasks[Review task]:::inside
    end
    Docs[The project's pages]:::outside

    Host -->|1 loads a convention<br>when it applies| Conventions
    Host -->|2 runs the review<br>on request| Tasks
    Host -->|3 writes and reviews| Docs

    classDef inside fill:#1F6FEB,stroke:#0B3D91,color:#FFFFFF
    classDef outside fill:#F2CC60,stroke:#9A6700,color:#1F2328
```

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
