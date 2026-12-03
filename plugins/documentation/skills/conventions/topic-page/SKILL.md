---
name: topic-page
description: Apply the topic page convention when writing, updating, or reviewing a page under docs/ that explains how the project works, such as docs/<topic>/README.md.
---

# Topic page

Owns pages under `docs/` that explain how the project works today.

- Write for a reader, a person or an AI, in the present tense, describing what the default branch does.
- Give each page one of two shapes, after [Diátaxis](https://diataxis.fr/). A task guide, such as `docs/<task>/README.md`, walks through one task: prerequisites, commands, expected output and troubleshooting. An explanation says how a part works and why: its mechanism and current limits. Keep each shape on its own page, with at most a line of the other.
- Leave status, decisions, options, open questions, change logs and delivery tables to the design. State a current limit as a fact, such as "Export skips archived orders". Where a reader needs the why, give it in a short section and link the design for the options considered.
- Update the page in the pull request that changes what it describes. For a change built from a design, each step's pull request writes what that step shipped, as `design:approach` says.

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

Check that each sentence is true of the default branch today and that the page links its design instead of holding its status, decisions, options, open questions, change log or delivery; `check-docs` fails a `docs/` page whose facts table has a design status.
