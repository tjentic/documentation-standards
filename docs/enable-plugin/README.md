# Enable the documentation plugin

To try the local checkout in Claude Code, start a session in the project whose
README you want to review. Pass the path to this plugin checkout.

```sh
claude --plugin-dir /path/to/documentation-standards
```

Invoke `/documentation:repository-readme` and name the
README you want reviewed.

## Install from the marketplace

Every tjentic plugin is installed from one marketplace, `tjentic/marketplace`,
as `<name>@tjentic`. The marketplace pins the commit of each plugin. This
repository publishes no marketplace of its own. The session hook requires
Python 3 on the host's `python` command, and on Windows the `pythonw`
executable supplied with it.

- **Claude Code.** Register the marketplace once, then install in the
  consuming project:

  ```sh
  claude plugin marketplace add tjentic/marketplace
  claude plugin install documentation@tjentic --scope local
  ```

  Open a fresh session in that project.
- **Codex.** Register the marketplace once, then add the plugin:

  ```sh
  codex plugin marketplace add tjentic/marketplace
  codex plugin add documentation@tjentic
  ```

  For project-only use, set `enabled = false` under
  `[plugins."documentation@tjentic"]` in the user config and
  `enabled = true` under the same table in the trusted project's
  `.codex/config.toml`. Review and trust the plugin hook through the startup
  prompt or `/hooks`. Start or resume a session and select
  `documentation:repository-readme` from the skill picker.

A project can select the plugin in both hosts' project files with
`repo-standards apply . --select documentation` from
[plugin-template](https://github.com/tjentic/plugin-template). Documentation
is never detected from files, because every repository has Markdown, so it is
always selected by name.

New plugins are registered in
[`plugins.toml`](https://github.com/tjentic/marketplace/blob/main/plugins.toml)
in `tjentic/marketplace`.

Each convention lives in full in its [skill](../../skills/), which guides a
README, page layout, diagram, guidance or documentation review change. The
enabled plugin also sends the convention skills' text at session start.
