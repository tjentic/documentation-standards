# Render diagrams

`render-diagrams` renders a repository's Graphviz diagrams, as the
[diagram convention](../../skills/diagram/SKILL.md) asks. Each source,
`diagrams/<name>.dot`, becomes two committed SVGs beside it:
`<name>-light.svg` and `<name>-dark.svg`. The dark one is the light render plus a
stylesheet for the classes the convention names.

## Install Graphviz

The command runs Graphviz's `dot`. From a checkout of this repository, the
installer adds it with the machine's package manager (`pacman`, `apt-get`, `dnf`
or Homebrew) and skips it when `dot` is already installed.

```sh
./install.sh
```

On Windows, run `./install.ps1` in PowerShell. It uses `winget`, or Chocolatey
when `winget` is missing, and a new terminal then finds `dot`.

## Render and check

Run both from the repository root. The first writes the SVGs, and the second
writes nothing and exits 1 when one is missing or differs from a fresh render. It
exits 2 when it cannot run, for example when `dot` is not installed.

```sh
uv tool run --from "git+https://github.com/tjentic/documentation-standards.git@COMMIT#subdirectory=packages/render-diagrams" render-diagrams --root .
uv tool run --from "git+https://github.com/tjentic/documentation-standards.git@COMMIT#subdirectory=packages/render-diagrams" render-diagrams --root . --check
```

Replace `COMMIT` with a full commit hash from this repository's `main`, and run
the second command as a step in the project's CI workflow after installing
Graphviz there.

The check compares everything except the coordinates and the generator's
comment. Graphviz measures text with the fonts installed and lays out a little
differently between releases, so a render on one machine never matches another
byte for byte. A changed label, class, colour or node fails the check. A change
that only moves the layout, such as `nodesep`, does not, so render again and
commit whenever you change a source.

To work on the command, run the gate from this checkout with Graphviz installed.

```sh
uv sync --locked
uv run --locked ruff format --check
uv run --locked ruff check
uv run --locked mypy
uv run --locked pytest packages
uv run --locked render-diagrams --check
```
