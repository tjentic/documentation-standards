---
name: topic-page
description: Apply the topic page convention when writing, updating, or reviewing a page under docs/ that explains how the project works, such as docs/<topic>/README.md.
---

# Topic page

Owns the pages under `docs/` that explain how the project works.

Write each page under `docs/` for a reader, a person or an AI, learning how the project works today. A vision, requirements, design or decision page follows the [page layout convention](../page-layout/SKILL.md), and the root README the [repository README convention](../repository-readme/SKILL.md).

A page takes one of two shapes, after [Diátaxis](https://diataxis.fr/). A task guide, such as `docs/<task>/README.md`, walks a reader through one task: prerequisites, commands, expected output and troubleshooting. An explanation says how a part works and why, with its mechanism and current limits. Keep the shapes on separate pages, with at most a line of the other shape on each.

Describe what the default branch does, in the present tense.

Leave status, decisions, options, open questions, change logs and delivery tables to the design. State a current limit as a fact, such as "Export skips archived orders". Where a reader needs to know why it works this way, say so in a short section and link the design for the options considered.

Update the page in the pull request that changes what it describes. For a change built from a design, each step's pull request writes what that step shipped, starting from the design's plan, as `design:approach` says.

````markdown
# Export

The export job writes each order to a CSV file once. A failed export retries
from the last order written, so a retry never writes an order twice.

Export skips archived orders.

## Why it retries in place

Retrying in place keeps one file per run. The
[export retries design](../../designs/export-retries.md) records the queue and
dead-letter options it rejected.
````

## Check

Read each sentence and check that it is true of the default branch today. Check that the page has no status, decision, option, open-question, change-log or delivery section, and that it links a design rather than repeating its options. `check-docs`, published by documentation-standards, fails a page under `docs/` in CI when its opening facts table has a design status, such as a `Status` row of `Proposed` under `| Fact | Value |`.
