#!/bin/sh
# D1: build and run one configuration of section 1 (R-O3 R-team V-O3 V-O2 V-team P-O3 P-O2 P-team) on the three
# parameter sets. Part (b) first within each set, then (a), then (c); every mode is run twice (C6).
# Usage: run_config.sh <config> <work dir from the prepare job> <log dir>
set -eu
CFG=$1; W=$2; LOGS=$3
mkdir -p "$LOGS"
case $CFG in
  R-*) T=$W/tree-F1; ARCH=ref; COL=git-06567cc ;;
  V-*) T=$W/tree-F1; ARCH=avx; COL=git-06567cc ;;
  P-*) T=$W/tree-F2; ARCH=avx; COL=git-85777a6 ;;
  *) echo "unknown config $CFG"; exit 2 ;;
esac
FL=${CFG#*-}
HDR=$LOGS/$CFG-header.txt
{
  echo "config $CFG arch $ARCH flags $FL column $COL"
  echo "date $(date -u '+%Y-%m-%d %H:%M:%S UTC')"
  echo "runner ${ImageOS:-unknown} ${ImageVersion:-unknown}"
  echo "compiler $(gcc-13 --version | head -1)"
  lscpu | grep -E '^Model name:' || true
  if grep -qw avx2 /proc/cpuinfo; then echo "C0 avx2 yes"; else echo "C0 avx2 no"; fi
} > "$HDR"
for SET in hqc-1 hqc-3 hqc-5; do
  B=$W/build/$CFG/$SET
  if ! sh "$W/harness/build.sh" "$T" "$ARCH" "$SET" "$FL" "$B" "$W/harness/harness.c" > "$LOGS/$CFG-$SET-build.txt" 2>&1; then
    echo "BUILD_FAILED $SET" >> "$HDR"; continue
  fi
  if ! python3 -I "$W/harness/check_deps.py" "$B" "$T" "$W/data/SHA256-by-commit.json" "$COL" > "$LOGS/$CFG-$SET-C2.txt" 2>&1; then
    echo "C2_FAILED $SET (stop rule S2: not run)" >> "$HDR"; continue
  fi
  echo "C2_PASSED $SET" >> "$HDR"
  for RUN in 1 2; do
    for MODE in c1k b a t; do
      rc=0
      "$B/harness" "$W/data" "$MODE" > "$LOGS/$CFG-$SET-$MODE-run$RUN.txt" 2>&1 || rc=$?
      [ "$rc" = 0 ] || echo "EXIT $rc $SET $MODE run$RUN" >> "$HDR"
    done
  done
done
echo "done $(date -u '+%Y-%m-%d %H:%M:%S UTC')" >> "$HDR"
