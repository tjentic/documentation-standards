# Install what this repository's tools need: Graphviz, for render-diagrams.
$ErrorActionPreference = 'Stop'

if (Get-Command dot -ErrorAction SilentlyContinue) {
    Write-Output "Graphviz is already installed: $(& dot -V 2>&1)"
    exit 0
}

if (Get-Command winget -ErrorAction SilentlyContinue) {
    winget install --exact --id Graphviz.Graphviz --accept-package-agreements --accept-source-agreements
} elseif (Get-Command choco -ErrorAction SilentlyContinue) {
    choco install graphviz --yes
} else {
    Write-Error 'Neither winget nor Chocolatey is installed. Install Graphviz from https://graphviz.org/download/.'
}

if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Output 'Graphviz is installed. Open a new terminal so that dot is on PATH.'
