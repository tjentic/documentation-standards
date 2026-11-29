# Documentation standards

Write and review the pages people read in a repository: the root README and its
task guides, design and decision pages, guidance documents, and the diagrams on
them.

![The documentation plugin: Claude Code or Codex starts a session, and the plugin's session hook reads the skills and supplies their full text. The host runs a skill on request and writes and reviews the project's pages.](diagrams/plugin-light.svg#gh-light-mode-only)
![The documentation plugin: Claude Code or Codex starts a session, and the plugin's session hook reads the skills and supplies their full text. The host runs a skill on request and writes and reviews the project's pages.](diagrams/plugin-dark.svg#gh-dark-mode-only)

| # | What moves |
| --- | --- |
| 1 | The host starts a session |
| 2 | The hook reads the skills |
| 3 | The hook supplies their full text to the host |
| 4 | The host runs one skill on request |
| 5 | The host writes and reviews the project's pages |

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
[Check links in CI](docs/check-links/README.md) ·
[Render diagrams](docs/render-diagrams/README.md)

## Update the session hook

`hooks/hooks.json` names the skills the hook sends, in groups that each fit the
client's 10,000-character limit. The launcher, loader and Codex manifest come
from [plugin-tools](https://github.com/tjentic/plugin-tools). From a
plugin-tools checkout at the revision pinned in CI, run
`python bundle.py /path/to/documentation-standards` and commit the generated
files. CI fails a group that would be truncated.
