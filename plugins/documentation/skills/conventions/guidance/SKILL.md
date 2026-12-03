---
name: guidance
description: Apply the guidance convention when writing or reviewing standards, contributor guides, or agent instruction files, or when deciding which document should own a rule.
---

# Guidance documents

Owns how standards, contributor guides and agent instruction files state their rules, and which document owns each rule.

Write guidance, such as standards, contributor guides and agent instruction files, so each rule has one owner and a reader can act on a case the author never saw.

State the responsibility a rule assigns, the evidence that selects it, and its normal lifecycle. Repair an unclear boundary in the rule's existing owner. Keep incident details in tests, commit messages or the issue tracker. Reserve hard prohibitions for material invariants.

Give each rule exactly one home and link to it everywhere else.

- Put a doc at the lowest node that fully contains its concern. Keep a topic index that maps each topic to its owner, and check it before writing a rule. The [document kinds index](../document-kinds/SKILL.md) maps each kind of document to its owner.
- Let a generic rule state the shape, and the consuming project hold its roster.
- Import a doc or summarise it, one or the other.
- Record violations in the issue tracker, and write each rule's content to stand on its own, without violation sites or transient artefacts such as a plan, phase or ticket.
- Check the code before writing a rule down, so the rule describes what is true.
- Where delivery must copy a rule across a package boundary, generate every copy from one source and fail a check when a copy drifts.
- Name third-party types, libraries and diagnostics as their owners do; paraphrase only the product's own vocabulary.
- Move a hook or check with the rule it enforces, and an open question with its section.

Let tools enforce what tools can. When an analyser, linter or formatter enforces a rule, the doc gets one line naming the rule and its diagnostic. Check mechanically that every instruction file is reachable by link or import from something that loads it, and that guidance links only existing files. Link with repo-relative paths, since a root-absolute link resolves against the filesystem root. A dead link in a plan or review note is a warning, because those are working docs deleted once spent. Give a concrete example wherever a label could mean several things. Review a guidance change once, with the [review skill](../../tasks/review/SKILL.md).

Sort a rule by the cost of missing it:

| Rule | Home |
| --- | --- |
| Generic, consulted while doing the work | A shared skill loaded on demand |
| Project-specific and expensive to miss silently | The project's always-loaded instructions |
| Cross-project and always applicable | The owning publisher |

Keep scratch analyses, investigation prompts and handoff notes where the project puts working files, and delete each once spent. A lasting rule goes in a document, not agent memory.

## Check

For each rule in the change, name the one document that owns it and check that every other mention links to it. Check that no durable rule depends on a plan, phase or ticket for its content, and that every instruction file is reachable by link or import from something that loads it. `check-docs`, published by documentation-standards, checks reachability and dead links in CI.
