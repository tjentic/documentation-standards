---
name: page-layout
description: Apply the page layout convention when writing, restructuring, or reviewing a vision, requirements, design, or decision page.
---

# Page layout

Owns the layout of a vision, requirements, design or decision page, as the [document kinds index](../document-kinds/SKILL.md) names them, so a reader can scan it, stop with the main point, and come back for detail.

- Open with a table of the facts a reader checks first, such as status, owner, scope and date, then an "In 30 seconds" list of three to five bullets that carry the point.
- Give each subject a numbered `##` section, separate sections with a `---` rule, and number subsections `### 2.1`. Link every cross-reference where it appears, with the destination's subject as the link text.
- Put items of the same shape, such as options, problems, decisions, risks, steps or owners, in a table whose headers name the comparison. Use bullets for short independent points, and break any paragraph or bullet longer than three lines. Put option detail, change logs and question-and-answer pairs in `<details>` blocks, each summarised by its question or topic. Draw any flow by the [diagram convention](../diagram/SKILL.md).
- Lay out a full design as below. A brief is one page, with numbered sections or a glossary only where it needs them, as [`design:approach`](https://github.com/tjentic/design-standards/blob/main/plugins/design/skills/conventions/approach/SKILL.md) says.
- Give each requirements, design or decision page one of the five statuses `design:approach` owns, with the date it took it. The vision carries none: its changes are dated decisions.
- List open questions as a task list with an owner each. Put the glossary last, then the sources and the date they were read.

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

Check that the opening table and "In 30 seconds" list alone carry the point, that no paragraph or bullet runs past three lines, and that each section link lands on its heading in the rendered page.
