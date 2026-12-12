---
name: guidance
description: Use when writing, editing or reviewing a standard, skill, contributor guide, agent instruction file or working note such as a handoff, or a rule in one, or deciding which document owns a rule.
---

# Guidance documents

Owns where a rule lives and how it is written so a reader can act on a case its author never saw.

- State the responsibility a rule assigns, the evidence that selects it, and its normal lifecycle.
- Check the code first, so the rule is true.
- Give each rule one home, at the lowest node that fully contains its concern, and link to it everywhere else. Repair an unclear boundary in that owner.
- Keep a topic index of each topic's owner, and check it before writing a rule. The [document kinds index](../document-kinds/SKILL.md) maps each kind of document to its owner.
- Let a generic rule state the shape, and the consuming project hold its roster.
- Either import a doc or summarise it.
- Write each rule to stand alone, without violation sites, plans, phases or tickets. Record violations in the tracker, and incident details in tests, commit messages or the tracker.
- Where delivery copies a rule across a package boundary, generate every copy from one source and fail a check when a copy drifts.
- Name third-party types, libraries and diagnostics as their owners do; paraphrase only the product's own vocabulary.
- Move a hook or check with the rule it enforces, and an open question with its section.
- Enforce a material invariant with a tool or check, and give a tool-enforced rule one line naming its diagnostic.
- Give a concrete example wherever a label could mean several things.
- Link with repo-relative paths. Run `check-docs` from documentation-standards in CI: it fails a dead link or an instruction file nothing that loads instructions reaches, and only warns for a dead link in a plan or review note.
- Review a guidance change once: with the review command the agent's tooling provides where there is one, otherwise with the [review skill](../../tasks/review/SKILL.md).
- Keep scratch analyses, investigation prompts and handoff notes in the project's working folder, and delete each once spent. Put a lasting rule in a document rather than agent memory.

Sort a rule by the cost of missing it:

| Rule | Home |
| --- | --- |
| Generic, consulted while doing the work | A shared skill loaded on demand |
| Project-specific and expensive to miss silently | The project's always-loaded instructions |
| Cross-project and always applicable | The owning publisher |

## Check

For each changed rule, name its one owner and check that every other mention links to it and that it depends on no plan, phase or ticket.
