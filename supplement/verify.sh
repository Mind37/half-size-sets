#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
for test in padding structure additions audit screen solve; do
  result=$("${PYTHON:-python3}" -B "$test.py")
  printf '%s\n' "$result" | diff -u "$test.txt" -
  printf '%s passed\n' "$test.py"
done
sh cubic/verify.sh
