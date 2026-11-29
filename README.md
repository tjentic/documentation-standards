# Documentation standards

Write and review the pages people read in a repository: the root README and its
task guides, design and decision pages, guidance documents, and the diagrams on
them.

```mermaid
flowchart TB
    Host[Claude Code or Codex]:::outside -->|1 starts a session| Hook
    subgraph Plugin[documentation plugin]
        Hook[Session hook]:::inside -->|2 reads| Conv[Conventions]:::inside
        Skills[Skills]:::inside -->|4 point to| Conv
    end
    Hook -->|3 supplies them as context| Host
    Host -->|5 runs on request| Skills
    Host -->|6 writes and reviews| Docs[The project's pages]:::outside
    classDef inside fill:#1F6FEB,stroke:#0B3D91,color:#FFFFFF
    classDef outside fill:#F2CC60,stroke:#9A6700,color:#1F2328
```

| Convention | Skill |
| --- | --- |
| [Repository README](standards/convention/repository-readme.md) | `documentation:repository-readme` |
| [Page layout](standards/convention/page-layout.md) | `documentation:page-layout` |
| [Diagram](standards/convention/diagram.md) | `documentation:diagram` |
| [Guidance documents](standards/convention/guidance.md) | `documentation:guidance` |
| Documentation review (a skill only) | [`documentation:review`](skills/review/SKILL.md) |

In a project with the plugin enabled, ask Claude Code or Codex to review the
root README using `documentation:repository-readme`.
[Enable the plugin](docs/enable-plugin/README.md) · [Read the skills](skills/)
