# Documentation standards

Write and review the pages people read in a repository: the root README and its
task guides, design and decision pages, guidance documents, and the diagrams on
them.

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
        Hook[Session hook]:::inside
        Skills[Skills]:::inside
    end
    Docs[The project's pages]:::outside

    Host -->|1 starts a session| Hook
    Hook -->|2 reads| Skills
    Hook -->|3 supplies their<br>full text| Host
    Host -->|4 runs one<br>on request| Skills
    Host -->|5 writes and reviews| Docs

    classDef inside fill:#1F6FEB,stroke:#0B3D91,color:#FFFFFF
    classDef outside fill:#F2CC60,stroke:#9A6700,color:#1F2328
```

Each convention lives in full in the skill that applies it, so invoking the
skill loads the whole rule. The session hook sends the same skill text at
startup.

| Convention | Skill |
| --- | --- |
| Repository README | [`documentation:repository-readme`](skills/repository-readme/SKILL.md) |
| Page layout | [`documentation:page-layout`](skills/page-layout/SKILL.md) |
| Diagram | [`documentation:diagram`](skills/diagram/SKILL.md) |
| Guidance documents | [`documentation:guidance`](skills/guidance/SKILL.md) |
| Documentation review (on request, not at startup) | [`documentation:review`](skills/review/SKILL.md) |

In a project with the plugin enabled, ask Claude Code or Codex to review the
root README using `documentation:repository-readme`.
[Enable the plugin](docs/enable-plugin/README.md) · [Read the skills](skills/) ·
[Check links in CI](docs/check-links/README.md)

## Update the session hook

`hooks/hooks.json` names the skills the hook sends, in groups that each fit the
client's 10,000-character limit. The launcher, loader and Codex manifest come
from [plugin-tools](https://github.com/tjentic/plugin-tools). From a
plugin-tools checkout at the revision pinned in CI, run
`python bundle.py /path/to/documentation-standards` and commit the generated
files. CI fails a group that would be truncated.
