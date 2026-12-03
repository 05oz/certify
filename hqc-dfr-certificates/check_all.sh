#!/bin/sh
# The five steps of check_all.py, from a POSIX shell: it runs check_all.py with python -I.
# Exits non-zero if anything fails. On Windows run  python -I check_all.py  instead.
set -e
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"
exec "$PY" -I check_all.py
