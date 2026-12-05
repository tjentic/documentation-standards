---
name: review
description: Review a documentation or agent-metadata-only change in one pass for accuracy, contradiction, ownership, concision, dangling references, and followability.
---

# Review a documentation change

Review a change that touches only documentation or agent metadata, such as Markdown, instruction files, plans, `docs/` and skills, in one pass. Review a change to runtime or product code, a package manifest or lockfile, migrations or CI test selection as code instead. A change that only deletes files has nothing to review; list the surviving files to find out:

```sh
git diff --diff-filter=ACMRT --name-only "<base>..<head>"
```

Cover each of these:

- **Accuracy.** Paths, headings, names, commands, flags and behaviour match the repository.
- **Contradiction.** Changed rules agree with sibling and local guidance.
- **One home.** A durable rule lives with its narrow owner, and hubs only point to it, as the [guidance convention](../../conventions/guidance/SKILL.md) requires.
- **Concision.** Each addition to an instruction file or skill is a rule or a short example, without narration, and an addition to a skill is also without rationale or sources. A requirements, design or decision page stays within the length [`design:approach`](https://github.com/tjentic/design-standards/blob/main/plugins/design/skills/conventions/approach/SKILL.md) sets, and an addition past it replaces or cuts text. Fix a finding on such a page within that length.
- **Dangling references.** Durable guidance stands without a plan, ticket or scratch file.
- **Followability.** Each instruction has one owner, one action, and one condition that shows it is done.
- **Page type.** A README follows the [repository README convention](../../conventions/repository-readme/SKILL.md), a vision, requirements, design or decision page the [page layout convention](../../conventions/page-layout/SKILL.md), a `docs/` page the [topic page convention](../../conventions/topic-page/SKILL.md), and every diagram the [diagram convention](../../conventions/diagram/SKILL.md).

Read the root and changed-path instruction files and the sibling skills a changed skill names. Name the rule each convention finding breaks, and cite repository evidence for each accuracy or contradiction finding. Read CI's link and reachability results instead of rerunning them. Report the findings, the reviewed range and the rules applied, limited to issues the change touched and to more than a preference.
