# Enable the documentation plugin

To try the local checkout in Claude Code, start a session in the project whose
README you want to review. Pass the path to this plugin checkout.

```sh
claude --plugin-dir /path/to/documentation-standards/plugins/documentation
```

Invoke `/documentation:repository-readme` and name the
README you want reviewed.

## Install from the marketplace

Every tjentic plugin is installed from one marketplace, `tommystandards/marketplace`,
as `<name>@tjentic`. The marketplace pins the commit of each plugin. This
repository publishes no marketplace of its own, and its plugin lives at
`plugins/documentation/`.

- **Claude Code.** Register the marketplace once, then install in the
  consuming project:

  ```sh
  claude plugin marketplace add tommystandards/marketplace
  claude plugin install documentation@tjentic --scope local
  ```

  Open a fresh session in that project.
- **Codex.** Register the marketplace once, then add the plugin:

  ```sh
  codex plugin marketplace add tommystandards/marketplace
  codex plugin add documentation@tjentic
  ```

  For project-only use, set `enabled = false` under
  `[plugins."documentation@tjentic"]` in the user config and
  `enabled = true` under the same table in the trusted project's
  `.codex/config.toml`. Start or resume a session and select
  `documentation:repository-readme` from the skill picker.

A project can select the plugin in both hosts' project files with
`repo-standards apply . --select documentation` from
[plugin-template](https://github.com/tommystandards/plugin-template). Documentation
is never detected from files, because every repository has Markdown, so it is
always selected by name.

New plugins are registered in
[`plugins.toml`](https://github.com/tommystandards/marketplace/blob/main/plugins.toml)
in `tommystandards/marketplace`.

Each convention lives in full in its [skill](../../plugins/documentation/skills/),
which guides a README, page layout, diagram, guidance or documentation review
change.
