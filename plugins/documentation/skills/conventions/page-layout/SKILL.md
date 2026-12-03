---
name: page-layout
description: Apply the page layout convention when writing, restructuring, or reviewing a vision, requirements, design, or decision page.
---

# Page layout

Owns the layout of vision, requirements, design and decision pages.

Lay out a vision, requirements, design, or decision page, as the
[document kinds index](../document-kinds/SKILL.md) names them, so a reader can
scan it, stop with the main point, and come back for detail. A repository README and its task
guides follow the [repository README convention](../repository-readme/SKILL.md)
instead, and a page under `docs/` that explains how the project works follows
the [topic page convention](../topic-page/SKILL.md).

Open with a table of the facts a reader checks first, such as status, owner,
scope, and date. Follow it with an "In 30 seconds" list of three to five
bullets. A reader who stops there has the point.

Give each subject a numbered `##` section, separate sections with a `---` rule,
and number subsections `### 2.1`. Numbers let a reader say "see 4.2" and let an
index link to stable anchors. Wherever the page sends a reader to another
section or page, link it there, with the destination's subject as the link text.

Put items with the same shape, such as options, problems, decisions, risks,
steps, or owners, in a table whose headers name the comparison, such as
`Problem | Effect | Fixed by` or `Choice | Chosen | Rejected because`. Use
bullets for short independent points, and break any paragraph longer than three
lines. Put option detail, change logs, and question-and-answer pairs in
`<details>` blocks, each summarised by its question or topic. Draw any flow by
the [diagram convention](../diagram/SKILL.md).

Scale the layout by the change's level. A brief is one page and needs no
numbered sections or glossary unless the page needs them, as
[`design:approach`](https://github.com/tjentic/design-standards/blob/main/plugins/design/skills/conventions/approach/SKILL.md)
says. The numbered layout below suits a full design.

Give each requirements, design, or decision page one of the five statuses,
Proposed, Accepted, Built, Superseded or Withdrawn, which `design:approach`
owns, and say when it took it. The vision is living and carries none: its
changes are dated decisions. List open
questions as a task list with an owner each. Keep the glossary as the last
section, then end with the sources and the date they were read.

````markdown
# Order service redesign

| Fact | Value |
| --- | --- |
| Status | Accepted 21 Oct 2026 |
| Owner | Payments team |

### In 30 seconds

- Orders are keyed by one id across services.
- Journal retention is open; see [open questions](#3-open-questions).

---

## 1. Why it changed

| Problem | Effect | Fixed by |
| --- | --- | --- |
| Two id maps | Duplicate orders | One order id across services |

---

## 2. Options

<details>
<summary>Why retain an event journal?</summary>

| Option | Recovery | Decision |
| --- | --- | --- |
| Durable journal | Replay missed events | Chosen 21 Oct 2026 |
| Direct delivery | Caller retries each failure | Rejected 21 Oct 2026 |

</details>

---

## 3. Open questions

- [ ] Retention period for the event journal (owner: Ana)

Sources: [Order event contract](./order-event-contract.md), read 23 Oct 2026.
````

## Check

Read the opening table and "In 30 seconds" list alone and check that they carry
the point. Follow each section link in the rendered page and check that it lands
on the named heading.

Source: TJ Agents core docs:layout.
