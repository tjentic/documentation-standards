#!/bin/sh
# Install what this repository's tools need: Graphviz, for render-diagrams.
set -eu

if command -v dot >/dev/null 2>&1; then
    echo "Graphviz is already installed: $(dot -V 2>&1)"
    exit 0
fi

if [ "$(id -u)" -eq 0 ]; then
    as_root=""
else
    as_root="sudo"
fi

if command -v pacman >/dev/null 2>&1; then
    $as_root pacman -S --needed --noconfirm graphviz
elif command -v apt-get >/dev/null 2>&1; then
    $as_root apt-get install -y graphviz
elif command -v dnf >/dev/null 2>&1; then
    $as_root dnf install -y graphviz
elif command -v brew >/dev/null 2>&1; then
    brew install graphviz
else
    echo "No supported package manager found. Install Graphviz from https://graphviz.org/download/." >&2
    exit 1
fi

dot -V
