# Check links in CI

`check-docs` checks a repository's Markdown, as the
[guidance convention](../../plugins/documentation/skills/conventions/guidance/SKILL.md) asks:

- Every relative link, image and `@` import resolves to a file in the
  repository, and a link to a heading names one that exists. Code spans and
  fenced blocks are ignored.
- No link is root-absolute, because it would resolve against the filesystem
  root instead of the repository.
- Every instruction file is reachable from a file Claude Code or Codex loads
  (`AGENTS.md`, `CLAUDE.md` or `SKILL.md`) by a chain of links or imports. An
  instruction file is Markdown inside a skill's folder or an `agents/` folder.
- No page under the top-level `docs/` is a design, as the
  [topic page convention](../../plugins/documentation/skills/conventions/topic-page/SKILL.md)
  asks. A page is a design when a table above its first heading after the
  title has a `Status` body row, as in a facts table under `| Fact | Value |`,
  whose value starts with one of the five statuses `design:approach` defines:
  Proposed, Accepted, Built, Superseded or Withdrawn. The older words Agreed and
  Shipped count too, as aliases. The error names the line; move the page to `designs/`.

A problem in `plans/` or `reviews/` is a warning, because those working
documents are deleted once spent. Every other problem is an error. The command
reads the files Git tracks or would track, so ignored output is skipped.

Run it from the repository root. It exits 0 when there are no errors, 1 when
there are, and 2 when it cannot run, for example outside a Git repository.

```sh
uv tool run --from "git+https://github.com/tjentic/documentation-standards.git@COMMIT#subdirectory=packages/check-docs" check-docs --root .
```

Replace `COMMIT` with a full commit hash from this repository's `main`, and
run the same command as a step in the project's CI workflow.

To work on the checker, run the gate from this checkout.

```sh
uv sync --locked
uv run --locked ruff format --check
uv run --locked ruff check
uv run --locked mypy
uv run --locked pytest
uv run --locked check-docs
```
