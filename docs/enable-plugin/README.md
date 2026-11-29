# Enable the documentation plugin

To try the local checkout in Claude Code, start a session in the project whose
README you want to review. Pass the path to this plugin checkout.

```sh
claude --plugin-dir /path/to/documentation-standards
```

Invoke `/documentation:repository-readme` and name the
README you want reviewed.

## Install from a registered marketplace

Use the name of a marketplace that lists this plugin in place of `MARKETPLACE`.
The session hook requires Python 3 on the host's `python` command.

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

The enabled plugin supplies its [conventions](../../standards/convention/)
at session start. Its [skills](../../skills/) guide a README, page layout,
diagram, guidance or documentation review change.
