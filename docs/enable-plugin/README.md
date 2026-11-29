# Enable the documentation plugin

To try the local checkout in Claude Code, start a session in the project whose
README you want to review. Pass the path to this plugin checkout.

```sh
claude --plugin-dir /path/to/documentation-standards
```

Invoke `/documentation:repository-readme` and name the
README you want reviewed.

## Install from a registered marketplace

This repository publishes the `tjentic-documentation` marketplace for both
hosts. Register it with `claude plugin marketplace add tjentic/documentation-standards`
or `codex plugin marketplace add https://github.com/tjentic/documentation-standards.git`,
or use another marketplace that lists this plugin, in place of `MARKETPLACE`.
The session hook requires Python 3 on the host's `python` command, and on
Windows the `pythonw` executable supplied with it.

- **Claude Code.** In the consuming project, run
  `claude plugin install documentation@MARKETPLACE --scope local`.
  Open a fresh session in that project.
- **Codex.** Run `codex plugin add documentation@MARKETPLACE`.
  For project-only use, set `enabled = false` under
  `[plugins."documentation@MARKETPLACE"]` in the user config and
  `enabled = true` under the same table in the trusted project's
  `.codex/config.toml`. Review and trust the plugin hook through the startup
  prompt or `/hooks`. Start or resume a session and select
  `documentation:repository-readme` from the skill picker.

Each convention lives in full in its [skill](../../skills/), which guides a
README, page layout, diagram, guidance or documentation review change. The
enabled plugin also sends the convention skills' text at session start.
