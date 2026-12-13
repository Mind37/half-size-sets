#!/bin/sh
set -eu
cd "$(dirname "$0")"
pandoc -f markdown+tex_math_single_backslash half-size-sets.md --standalone --number-sections -o half-size-sets.tex
tectonic "$@" half-size-sets.tex
