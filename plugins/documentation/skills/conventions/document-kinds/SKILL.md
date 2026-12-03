---
name: document-kinds
description: Apply the document kinds convention when deciding which kind of document a piece of writing is, where it lives, who owns its rules, or when it is deleted or frozen.
---

# Document kinds

Owns the list of document kinds, each one's purpose, home, lifecycle and owning convention, and the line between `docs/` and every other home. It is the topic index the [guidance convention](../guidance/SKILL.md) asks for: find the kind here, then follow the link to the skill that owns its rules. This page never restates those rules.

## Agreed

### The kinds

- Write each document as one of these kinds, and follow its owner. A brief holds a requirements half and a design half in one page, and each half follows its own owner. Why: a document that mixes kinds, such as a proposal in a how-to guide, reads as fact and goes stale in a way no owner checks. Source: Tommy, 2026-12-02.

| Kind | Purpose | Repository home | Employer home | Lifecycle | Owner |
| --- | --- | --- | --- | --- | --- |
| Repository README | The front door for a first-time visitor | `README.md` | The team's README, changed only as part of a change | Living | [`documentation:repository-readme`](../repository-readme/SKILL.md) |
| Technical docs: explanation | How the system works now | `docs/<topic>/README.md` | The repository's `docs/` or the team's wiki | Living, updated in the pull request that changes what it describes | [`documentation:topic-page`](../topic-page/SKILL.md) |
| Technical docs: task guide | How to do one task: install, configure, recover | `docs/<task>/README.md` | The same as an explanation | Living, the same rule | [`documentation:topic-page`](../topic-page/SKILL.md) |
| Code docs | What a module or item owns, beside the code | In the code | In the code | Changes in the same commit as the code | Each stack's code-style convention, and [`dev:comments`](https://github.com/tjentic/dev-standards/blob/main/plugins/dev/skills/conventions/comments/SKILL.md) |
| Vision | What the product is, who it is for, its principles and non-goals | `VISION.md` at the root | The product owner's vision or PRD, linked and never copied | Living: changes only by its owner's dated decision | [`design:requirements`](https://github.com/tjentic/design-standards/blob/main/plugins/design/skills/conventions/requirements/SKILL.md) for content, [`documentation:page-layout`](../page-layout/SKILL.md) for layout |
| Requirements | What and why for one change | A brief's first half, in `designs/<change>.md`, or `designs/<change>/requirements.md` | Where the employer's layer says, linking the product owner's PRD | Proposed, accepted, then frozen with its design once built | [`design:requirements`](https://github.com/tjentic/design-standards/blob/main/plugins/design/skills/conventions/requirements/SKILL.md), with level and location by [`design:levels`](https://github.com/tjentic/design-standards/blob/main/plugins/design/skills/conventions/levels/SKILL.md) |
| Design | How one change is built | A brief's second half, in `designs/<change>.md`, or `designs/<change>/design.md` | Where the employer's layer says | Proposed, accepted, then built and frozen, or superseded or withdrawn | [`design:approach`](https://github.com/tjentic/design-standards/blob/main/plugins/design/skills/conventions/approach/SKILL.md), [`documentation:page-layout`](../page-layout/SKILL.md) and the stack's design checklist |
| Decision record | One decision, its options and its reason | Inside the design's decisions section, or in the owning rule's "Source:" line for a standing rule | The team's decision log, if it keeps one | Frozen when decided; a new record supersedes it | [`design:approach`](https://github.com/tjentic/design-standards/blob/main/plugins/design/skills/conventions/approach/SKILL.md), and [`documentation:guidance`](../guidance/SKILL.md) for standing rules |
| Plan and checkpoint | Where multi-step work stands, so another session can resume | `plans/<name>/PLAN.md` | Never in the employer's repository or tracker, unless the layer says | Working: updated each milestone, deleted once the work is done | [`dev:delivery`](https://github.com/tjentic/dev-standards/blob/main/plugins/dev/skills/conventions/delivery/SKILL.md) |
| Contributor and agent guidance | How to work in this repository today | `AGENTS.md`, with a `CLAUDE.md` that holds only `@AGENTS.md` | The team's own files, left as they are | Living, one home per rule | [`agent:instruction-files`](https://github.com/tjentic/agent-standards/blob/main/plugins/agent/skills/conventions/instruction-files/SKILL.md) and [`documentation:guidance`](../guidance/SKILL.md) |
| Standards | The rules work follows, and the procedures that need judgement | A publisher repository | The employer's own publisher | Living, versioned by the marketplace pin | [`template:plugin-scope`](https://github.com/tjentic/plugin-template/blob/main/plugins/template/skills/conventions/plugin-scope/SKILL.md) and [`documentation:guidance`](../guidance/SKILL.md) |
| Tracker item | The unit of work | The repository's tracker | The employer's tracker | Open, then closed | [`dev:work-items`](https://github.com/tjentic/dev-standards/blob/main/plugins/dev/skills/conventions/work-items/SKILL.md) |
| Incident record | What failed, the evidence, the cause and the fix | A tracker issue, with the regression test | The employer's incident process | Closed when the test lands | [`documentation:guidance`](../guidance/SKILL.md) and [`dev:delivery`](https://github.com/tjentic/dev-standards/blob/main/plugins/dev/skills/conventions/delivery/SKILL.md) |
| Pull request description | Why, what and verification for one change | The pull request | The pull request | Frozen at merge | [`dev:pull-requests`](https://github.com/tjentic/dev-standards/blob/main/plugins/dev/skills/conventions/pull-requests/SKILL.md) |
| Working notes | Research, review notes and handoffs | The project's working folder, such as `reviews/`, or the scratchpad | The scratchpad, never committed | Deleted once spent | [`documentation:guidance`](../guidance/SKILL.md) |

### What `docs/` holds

- Put technical documentation, and only that, under `docs/`: how the code works, as an explanation or a task guide. Never put requirements, designs, plans or proposals there. Why: a reader takes a page under `docs/` as true of the default branch today, and a proposal there reads as fact. Source: Tommy, 2026-12-01 and 2026-12-02.
- Keep the vision in the root `VISION.md`, not under `designs/` or `docs/`. Why: it is the one requirements page that stays living, so it is neither a frozen design nor a description of the code. Source: Tommy, 2026-12-02.

### Choosing and changing a kind

- When a piece of writing fits two kinds, split it and link the parts, so each follows one owner. Why: the owners' rules differ, such as living against frozen. Source: Tommy, 2026-12-02.
- Add a kind here, with its owner, in the change that needs it, and link the owner's skill rather than copying its rules. Why: a second copy of a rule drifts from its owner. Source: Tommy, 2026-12-02; [guidance convention](../guidance/SKILL.md).

## Check

For a document, name its kind from the table and check that it sits in that kind's home and follows its owner's rules. Check that nothing under `docs/` is a requirements, design, plan or proposal page, and that the vision is `VISION.md`. Check that each row of the table links an owner that exists, and that no rule is copied into it.
