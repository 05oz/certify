#!/bin/sh
# run_qcdfs.sh: one logged run of the second program. POSIX shell; not needed for any check.
#   Build once:   cc -O2 -o qcdfs qcdfs.c
#   Usage:        sh run_qcdfs.sh <log file> <matrix file> <Z> <wmax> [more qcdfs options]
#   Example:      sh run_qcdfs.sh core6_Z384_w13.log core6.tri 384 13
# Run it in the directory that holds the qcdfs binary and the matrix files written by mk_tri.py and
# mk_punct_tri.py. The option "-d -1" (the convention of arXiv:2607.04716) is always added.
# The log holds the start time, the command, the program's output, the resource use and the exit status.
set -u
log=$1; shift
mat=$1; Z=$2; W=$3; shift 3
sum() { if command -v shasum >/dev/null 2>&1; then shasum -a 256 "$1" | cut -d' ' -f1; else sha256sum "$1" | cut -d' ' -f1; fi; }
case "$(uname)" in Darwin) tflag=-l ;; *) tflag=-v ;; esac
{
  echo "# start $(date '+%Y-%m-%d %H:%M:%S %Z')"
  echo "# binary sha256 $(sum ./qcdfs) ; matrix $mat sha256 $(sum "$mat")"
  echo "# command: nice -n 15 ./qcdfs $mat $Z $W -d -1 $*"
  /usr/bin/time $tflag nice -n 15 ./qcdfs "$mat" "$Z" "$W" -d -1 "$@" 2>&1
  echo "# exit $? end $(date '+%Y-%m-%d %H:%M:%S %Z')"
} > "$log" 2>&1
