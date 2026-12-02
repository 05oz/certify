#!/bin/sh
# Single entry point: self-test of the building blocks, then both certificates.
# Exits non-zero if anything fails. POSIX shell; on Windows run the three python commands by hand.
set -e
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"
"$PY" verify_hqc_lb.py --selftest
"$PY" verify_hqc_lb.py cert/HQC-1.cert.json
"$PY" verify_hqc_lb.py cert/HQC-5.cert.json
echo "check_all: self-test passed and both certificates accepted"
