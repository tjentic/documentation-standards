---
name: page-layout
description: Use when writing, restructuring or reviewing a vision, requirements, design or decision page.
---

# Page layout

Owns the layout of a vision, requirements, design or decision page, as the [document kinds index](../document-kinds/SKILL.md) names them, so a reader can scan it, stop with the main point, and come back for detail.

- Open with a table of the facts a reader checks first, such as status, owner, scope and date, then an "In 30 seconds" list of three to five bullets that carry the point.
- Give each subject a numbered `##` section, separate sections with a `---` rule, and number subsections `### 2.1`. Link every cross-reference where it appears, with the destination's subject as the link text.
- Write a design's high-level sections step by step, shallow before deep: the main diagram first where the design has what the [diagram convention](../diagram/SKILL.md) says only a diagram shows, and none otherwise, then a worked example as numbered steps with nested bullets, then the detail. Define each term where it first appears, and keep code names out of the sections above the detail.
- Show one example each of what the reader will see: the output, the saved data or the command.
- Put items of the same shape, such as options, problems, decisions, risks or owners, in a table whose headers name the comparison. Use bullets for short independent points, and break any paragraph or bullet longer than three lines. Put option detail and question-and-answer pairs in `<details>` blocks, each summarised by its question or topic. Draw any flow by the [diagram convention](../diagram/SKILL.md).
- Lay out a full design as below. A brief is one page, with numbered sections or a glossary only where it needs them, as [`design:approach`](https://github.com/tjentic/design-standards/blob/main/plugins/design/skills/conventions/approach/SKILL.md) says.
- Give each requirements, design or decision page in the repository one of the statuses `design:approach` owns, Proposed or Accepted, with the date it took it; one in an employer home takes the status its team's lifecycle gives. The vision carries none: its changes are dated decisions.
- List open questions as a task list with an owner each. Put the glossary last, then the sources and the date they were read.

````markdown
# Order service redesign

| Fact | Value |
| --- | --- |
| Status | Accepted 21 Oct 2026 |
| Owner | Payments team |

### In 30 seconds

- Orders are keyed by one id across services.
- Journal retention is open; see [open questions](#4-open-questions).

---

## 1. How an order moves

(Where the diagram convention calls for one, the boundary diagram, drawn by `draw-diagram`.)

1. **The developer submits an order.**
   - The API answers `202 Accepted` with `{"order": "ord_81"}`.
2. **The worker stores it once.**
   - A retry with `ord_81` changes nothing.

---

## 2. Why it changed

| Problem | Effect | Fixed by |
| --- | --- | --- |
| Two id maps | Duplicate orders | One order id across services |

---

## 3. Options

<details>
<summary>Why retain an event journal?</summary>

| Option | Recovery | Decision |
| --- | --- | --- |
| Durable journal | Replay missed events | Chosen |
| Direct delivery | Caller retries each failure | Rejected: a caller loses events it doesn't retry |

</details>

---

## 4. Open questions

- [ ] Retention period for the event journal (owner: Ana)

Sources: [Order event contract](./order-event-contract.md), read 23 Oct 2026.
````

## Check

Check that the opening table and "In 30 seconds" list alone carry the point, that a design's high-level sections lead with the main diagram where it has what the diagram convention says only a diagram shows, and then with a worked example, before the detail, that every term is defined where it first appears, that the page shows what the reader will see, that no paragraph or bullet runs past three lines, and that each section link lands on its heading in the rendered page.
