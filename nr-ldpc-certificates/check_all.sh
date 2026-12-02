#!/bin/sh
# check_all.sh: single entry point (POSIX shell). It only starts check_all.py, which holds the list of
# checks and runs on any system with Python 3.10 or later:
#     sh check_all.sh [<table>] [--more]         same as:  python3 check_all.py [<table>] [--more]
# <table> is the 6 x 28 table file built by bg1tab.py; see README.md, "Run it".
cd "$(dirname "$0")" || exit 2
exec "${PYTHON:-python3}" -I -B check_all.py "$@"
