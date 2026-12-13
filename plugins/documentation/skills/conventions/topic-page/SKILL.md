---
name: topic-page
description: Use when writing, updating or reviewing a page under docs/, such as docs/[topic]/README.md, that explains how the project works or walks through a task.
---

# Topic page

Owns pages under `docs/` that explain how the project works today.

- Write for a reader, a person or an AI, in the present tense, describing what the default branch does.
- Give each page one of two shapes, after [Diátaxis](https://diataxis.fr/). A task guide, such as `docs/<task>/README.md`, walks through one task: prerequisites, commands, expected output and troubleshooting. An explanation says how a part works and why: its mechanism and current limits. Keep each shape on its own page, with at most a line of the other.
- Open an explanation with its main diagram where it has what the [diagram convention](../diagram/SKILL.md) says only a diagram shows, drawn to what shipped, then follow the step-by-step order the [page layout convention](../page-layout/SKILL.md) gives a design. Write in tables, bullets and code blocks; a sentence of prose may introduce them, and no paragraph runs past three lines.
- Hold only how the project works now and why, linking no design. State a current limit as a fact, such as "Export skips archived orders". Where a reader needs the why, give it in a few bullets on the page itself.
- Update the page in the pull request that changes what it describes. For a change built from a design, each step's pull request writes what that step shipped, as `design:approach` says.

````markdown
# Export

(The decision flow of what shipped, drawn by `draw-diagram`.)

1. **The job writes each order to `orders.csv` once.**
2. **A failed run retries from the last order written.**
   - A retry never writes an order twice.

Export skips archived orders.

## Why it retries in place

- A retry keeps one file per run.
- A dead-letter queue would split one run's orders across two files.
````

## Check

Check that each sentence is true of the default branch today, that an explanation with what the diagram convention says only a diagram shows opens with that diagram as shipped, that no paragraph runs past three lines, that the page holds no status, options table, open questions, change log or delivery, and links no design; `check-docs` fails a `docs/` page whose facts table has a design status.
