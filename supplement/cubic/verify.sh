#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
run_check() {
    result=$("${PYTHON:-python3}" -B "$1")
    printf '%s\n' "$result" | diff -u "$2" -
    printf '%s passed\n' "$1"
}
run_check test_cubic.py checks.txt
run_check certificate.py certificate.txt
run_check split_check.py original.txt
run_check global_sat.py global.txt
