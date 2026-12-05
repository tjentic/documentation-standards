---
name: topic-page
description: Apply the topic page convention when writing, updating, or reviewing a page under docs/ that explains how the project works, such as docs/<topic>/README.md.
---

# Topic page

Owns pages under `docs/` that explain how the project works today.

- Write for a reader, a person or an AI, in the present tense, describing what the default branch does.
- Give each page one of two shapes, after [Diátaxis](https://diataxis.fr/). A task guide, such as `docs/<task>/README.md`, walks through one task: prerequisites, commands, expected output and troubleshooting. An explanation says how a part works and why: its mechanism and current limits. Keep each shape on its own page, with at most a line of the other.
- Write an explanation in the step-by-step order the [page layout convention](../page-layout/SKILL.md) gives a design. Where its design has a main diagram, open with it, drawn again to what shipped. Write in tables, bullets and code blocks; a sentence of prose may introduce them, and no paragraph runs past three lines.
- Leave status, decisions, options, open questions, change logs and delivery tables to the design. State a current limit as a fact, such as "Export skips archived orders". Where a reader needs the why, give it in a few bullets and link the design for the options considered.
- Update the page in the pull request that changes what it describes. For a change built from a design, each step's pull request writes what that step shipped, as `design:approach` says.

````markdown
# Export

(The decision flow from the design, drawn again by `draw-diagram`.)

1. **The job writes each order to `orders.csv` once.**
2. **A failed run retries from the last order written.**
   - A retry never writes an order twice.

Export skips archived orders.

## Why it retries in place

- A retry keeps one file per run.
- The [export retries design](../../designs/export-retries.md) records the queue
  and dead-letter options it rejected.
````

## Check

Check that each sentence is true of the default branch today, that an explanation follows the page layout's step-by-step order and, where its design has a main diagram, opens with it as shipped, that no paragraph runs past three lines, and that the page links its design instead of holding its status, decisions, options, open questions, change log or delivery; `check-docs` fails a `docs/` page whose facts table has a design status.
