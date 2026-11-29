# Page layout

Lay out a design, decision, or revision page so a reader can scan it, stop with
the main point, and come back for detail. A repository README and its task
guides follow the [repository README convention](repository-readme.md)
instead.

Open with a table of the facts a reader checks first, such as status, owner,
scope, and date. Follow it with an "In 30 seconds" list of three to five
bullets. A reader who stops there has the point.

Give each subject a numbered `##` section, separate sections with a `---` rule,
and number subsections `### 2.1`. Numbers let a reader say "see 4.2". Wherever
the page sends a reader to another section or page, link it there, with the
destination's subject as the link text.

Put items with the same shape, such as options, problems, decisions, risks, or
owners, in a table whose headers name the comparison, such as
`Problem | Effect | Fixed by`. Use bullets for short independent points, and
break any paragraph longer than three lines. Put option detail, change logs, and
question-and-answer pairs in `<details>` blocks, each summarised by its question
or topic. Draw any flow by the [diagram convention](diagram.md).

Say whether each change is proposed, agreed, or shipped, and when. List open
questions as a task list with an owner each. Keep the glossary as the last
section, then end with the sources and the date they were read.

```markdown
# Order service redesign

| Fact | Value |
| --- | --- |
| Status | Agreed 21 Oct 2026 |
| Owner | Payments team |

### In 30 seconds

- Orders are keyed by one id across services.
- Journal retention is open; see [open questions](#2-open-questions).

---

## 1. Why it changed

| Problem | Effect | Fixed by |
| --- | --- | --- |
| Two id maps | Duplicate orders | One order id across services |

---

## 2. Open questions

- [ ] Retention period for the event journal (owner: Ana)
```
