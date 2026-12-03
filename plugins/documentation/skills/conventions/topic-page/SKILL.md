---
name: topic-page
description: Apply the topic page convention when writing, updating, or reviewing a page under docs/ that explains how the project works, such as docs/<topic>/README.md.
---

# Topic page

Owns the pages under `docs/` that explain how the project works.

Write each page under `docs/` for a reader, a person or an AI, learning how the
project works today. A vision, requirements, design, or decision page follows the
[page layout convention](../page-layout/SKILL.md) instead, and the root README
the [repository README convention](../repository-readme/SKILL.md).

A page takes one of two shapes, after
[Diátaxis](https://diataxis.fr/). A task guide, such as `docs/<task>/README.md`,
walks a reader through one task: prerequisites, commands, expected output and
troubleshooting. An explanation says how a part works and why, with its
mechanism and current limits. Keep the shapes on separate pages, and keep
anything beyond a line of the other shape out of each.

Describe only what the default branch does, in the present tense. A reader takes
a page under `docs/` as true, so a plan or proposal there reads as fact.

Give the page no status, decisions, options, open questions, change log, or
delivery table: those belong to the design. State a current limit as a fact,
such as "Export skips archived orders", never as a plan. Where a reader needs to
know why it works this way, say so in a short section and link the design for
the options considered. A page that carries the proposal's history buries how
the thing works under how it was decided.

Update the page in the pull request that changes what it describes. For a
change built from a design, each step's pull request writes what that step
shipped, starting from the design's plan, as `design:approach` says. A page that
lags the code misleads the reader it exists for.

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

Read each sentence and check that it is true of the default branch today. Check
that the page has no status, decision, option, open-question, change-log, or
delivery section, and that it links a design rather than repeating its options.
`check-docs`, published by documentation-standards, fails a page under `docs/`
in CI when its opening facts table has a design status, such as a `Status` row
of `Proposed` under `| Fact | Value |`.

Source: Tommy, 2026-12-01;
[PEP 1](https://peps.python.org/pep-0001/) ("Formal documentation of the
expected behavior should be maintained elsewhere");
[Diátaxis](https://diataxis.fr/) (explanation and how-to guides).
