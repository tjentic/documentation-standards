---
name: review
description: Review a documentation or agent-metadata-only change in one pass for accuracy, contradiction, ownership, concision, dangling references, and followability.
---

# Review a documentation change

Review a change that touches only documentation or agent metadata in one pass:
Markdown, instruction files, plans, `docs/`, and skills. If any changed path
affects runtime or product code, a package manifest or lockfile, migrations, or
CI test selection, review the whole change as code instead. A change whose diff
survives no file, only deletions, has nothing to review. List the surviving
files to find out:

```sh
git diff --diff-filter=ACMRT --name-only "<base>..<head>"
```

Cover each of these in the one pass:

- **Accuracy.** Paths, headings, names, commands, flags, and behaviour match the
  repository.
- **Contradiction.** Changed rules agree with sibling and local guidance.
- **One home.** A durable rule lives with its narrow owner, and hubs only point
  to it, as the [guidance convention](../../conventions/guidance/SKILL.md)
  requires.
- **Concision.** Each addition to an instruction file adds a real constraint
  instead of narration.
- **Dangling references.** Durable guidance never depends on a plan, ticket, or
  scratch file.
- **Followability.** Each instruction has one owner, one action, and one
  condition that shows it is done.
- **Page type.** A README follows the
  [repository README convention](../../conventions/repository-readme/SKILL.md),
  including its opening diagram. A design or decision page follows the
  [page layout convention](../../conventions/page-layout/SKILL.md). A page
  under `docs/` that explains how the project works follows the
  [topic page convention](../../conventions/topic-page/SKILL.md). Every diagram
  follows the [diagram convention](../../conventions/diagram/SKILL.md).

Read the root and changed-path instruction files and the sibling skills that a
changed skill names. A finding about a convention names the rule it breaks. A
finding about accuracy or contradiction cites repository evidence. Leave link
and reachability checks to CI and read their results instead of rerunning them.
Drop rewrites that only express a preference and issues the change did not
touch. Report the findings, the reviewed range, and the rules applied.

Source: TJ Agents core engineering:docs-review.
