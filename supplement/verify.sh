#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
out=$(mktemp -d)
trap 'rm -f "$out"/padding.txt "$out"/structure.txt "$out"/additions.txt "$out"/solve.txt; rmdir "$out"' EXIT
for test in padding structure additions solve; do
  "${PYTHON:-python3}" -B "$test.py" > "$out/$test.txt"
  diff -u "$test.txt" "$out/$test.txt"
  cat "$out/$test.txt"
done
