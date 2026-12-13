---
name: document-kinds
description: Use when creating a Markdown document, or deciding which kind of document a piece of writing is, where it lives, who owns its rules, or when to delete or freeze it.
---

# Document kinds

Owns the kinds of document: each one's purpose, home, lifecycle and owning convention, and what `docs/` holds. It is the topic index the [guidance convention](../guidance/SKILL.md) asks for.

- Write each document as one of these kinds, and follow its owner. A brief holds a requirements half and a design half in one page, each following its own owner.
- Split writing that fits two kinds into linked parts, each following one owner.
- Put only technical documentation under `docs/`: explanations and task guides, true of the default branch today. Keep the vision in the root `VISION.md`.
- Add a kind here, with its owner, in the change that needs it, and link the owner's skill instead of copying its rules.

| Kind | Purpose | Repository home | Employer home | Lifecycle | Owner |
| --- | --- | --- | --- | --- | --- |
| Repository README | Front door for a first-time visitor | `README.md` | The team's README, changed only as part of a change | Living | [`documentation:repository-readme`](../repository-readme/SKILL.md) |
| Technical docs: explanation | How the system works now | `docs/<topic>/README.md` | The repository's `docs/` or the team's wiki | Living, updated in the pull request that changes what it describes | [`documentation:topic-page`](../topic-page/SKILL.md) |
| Technical docs: task guide | How to do one task: install, configure, recover | `docs/<task>/README.md` | As an explanation | As an explanation | [`documentation:topic-page`](../topic-page/SKILL.md) |
| Code docs | What a module or item owns, beside the code | In the code | In the code | Changes in the same commit as the code | Each stack's code-style convention, and [`dev:comments`](https://github.com/tommystandards/dev-standards/blob/main/plugins/dev/skills/conventions/comments/SKILL.md) |
| Vision | What the product is, who it is for, its principles and non-goals | `VISION.md` at the root | The product owner's vision or PRD, linked and never copied | Living: changes only by its owner's dated decision | [`design:requirements`](https://github.com/tommystandards/design-standards/blob/main/plugins/design/skills/conventions/requirements/SKILL.md) for content, [`documentation:page-layout`](../page-layout/SKILL.md) for layout |
| Requirements | What and why for one change | A brief's first half in `designs/<change>.md`, or `designs/<change>/requirements.md` | Where the employer's layer says, linking the product owner's PRD | Proposed, then accepted; in the repository, deleted with its design, or when abandoned; in an employer home, as the team's lifecycle says | [`design:requirements`](https://github.com/tommystandards/design-standards/blob/main/plugins/design/skills/conventions/requirements/SKILL.md), with level and location by [`design:levels`](https://github.com/tommystandards/design-standards/blob/main/plugins/design/skills/conventions/levels/SKILL.md) |
| Design | The plan of how one change will work, for the user to accept before the build | A brief's second half in `designs/<change>.md`, or `designs/<change>/design.md` | Where the employer's layer says | Proposed, then accepted, and rewritten whenever the plan changes; in the repository, deleted by the pull request that completes it, once `docs/` says how it works, or when abandoned; in an employer home, as the team's lifecycle says | [`design:approach`](https://github.com/tommystandards/design-standards/blob/main/plugins/design/skills/conventions/approach/SKILL.md), [`documentation:page-layout`](../page-layout/SKILL.md) and the stack's design checklist |
| Decision record | One decision, its options and its reason | The design's decisions section, or for a standing rule the owning rule's commit and pull request | The team's decision log, if it keeps one | In a design, deleted with it; a standing rule's stays in its commit and pull request; a team's log follows the team's lifecycle | [`design:approach`](https://github.com/tommystandards/design-standards/blob/main/plugins/design/skills/conventions/approach/SKILL.md), and [`documentation:guidance`](../guidance/SKILL.md) for standing rules |
| Plan and checkpoint | Where multi-step work stands, for another session to resume | `plans/<name>/PLAN.md` | Outside the employer's repository and tracker, unless the layer says | Working: updated each milestone, deleted once the work is done | [`dev:delivery`](https://github.com/tommystandards/dev-standards/blob/main/plugins/dev/skills/conventions/delivery/SKILL.md) |
| Contributor and agent guidance | How to work in this repository today | `AGENTS.md`, with a `CLAUDE.md` that holds only `@AGENTS.md` | The team's own files, left as they are | Living, one home per rule | [`agent:instruction-files`](https://github.com/tommystandards/agent-standards/blob/main/plugins/agent/skills/conventions/instruction-files/SKILL.md) and [`documentation:guidance`](../guidance/SKILL.md) |
| Standards | The rules work follows, and the procedures that need judgement | A publisher repository | The employer's own publisher | Living, versioned by the marketplace pin | [`template:plugin-scope`](https://github.com/tommystandards/plugin-template/blob/main/plugins/template/skills/conventions/plugin-scope/SKILL.md) and [`documentation:guidance`](../guidance/SKILL.md) |
| Tracker item | The unit of work | The repository's tracker | The employer's tracker | Open, then closed | [`dev:work-items`](https://github.com/tommystandards/dev-standards/blob/main/plugins/dev/skills/conventions/work-items/SKILL.md) |
| Incident record | What failed, the evidence, the cause and the fix | A tracker issue, with the regression test | The employer's incident process | Closed when the test lands | [`documentation:guidance`](../guidance/SKILL.md) and [`dev:delivery`](https://github.com/tommystandards/dev-standards/blob/main/plugins/dev/skills/conventions/delivery/SKILL.md) |
| Pull request description | Why, what and verification for one change | The pull request | The pull request | Frozen at merge | [`dev:pull-requests`](https://github.com/tommystandards/dev-standards/blob/main/plugins/dev/skills/conventions/pull-requests/SKILL.md) |
| Working notes | Research, review notes and handoffs | The project's working folder, such as `reviews/`, or the scratchpad | The scratchpad, uncommitted | Deleted once spent | [`documentation:guidance`](../guidance/SKILL.md) |

## Check

Name the document's kind and check that it sits in that kind's home and follows its owner, that `docs/` holds only technical documentation, and that each row links an owner that exists without copying its rules.
