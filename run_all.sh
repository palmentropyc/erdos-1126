#!/bin/sh
# Reproduces the tests (about 15 seconds). Needs Python 3 with numpy: PYTHON=/path/to/python sh run_all.sh
set -e
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
mkdir -p logs
"$PY" check.py > logs/check.log 2>&1 || { cat logs/check.log; echo "check.py FAILED"; exit 1; }
"$PY" attack.py > logs/attack.log 2>&1 || { cat logs/attack.log; echo "attack.py FAILED"; exit 1; }
cat logs/check.log logs/attack.log
echo "ALL TESTS PASSED"
