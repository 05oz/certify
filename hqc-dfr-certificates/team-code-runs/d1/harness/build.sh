#!/bin/sh
# D1: compile the HQC team's translation units for one configuration (section 1 of the predictions) and link harness.c.
# Usage: build.sh <tree> <ref|avx> <hqc-1|hqc-3|hqc-5> <O3|O2|team> <build dir> <harness.c>
# Include directories as in the team's src/CMakeLists.txt; flags as in section 1 (F9 for -team).
set -eu
T=$1; ARCH=$2; SET=$3; FL=$4; B=$5; H=$6
mkdir -p "$B"
if [ "$ARCH" = ref ]; then
  AC=src/ref; PD=src/ref; VD=src/ref/$SET
  SRC="src/common/code.c src/common/crypto_memset.c src/ref/reed_muller.c src/ref/reed_solomon.c src/ref/gf.c"
else
  AC=src/x86_64/common; PD=src/x86_64/avx256; VD=src/x86_64/avx256/$SET
  SRC="src/common/code.c src/common/crypto_memset.c src/x86_64/avx256/reed_muller.c $VD/reed_solomon.c src/x86_64/avx256/gf.c"
fi
INC="-I$T/src/common -I$T/src/common/$SET -I$T/$AC -I$T/$AC/$SET -I$T/$PD -I$T/$VD -I$T/lib/fips202"
WARN="-Wall -Werror -Wextra -Wmissing-prototypes -Wpedantic -Wredundant-decls"
X86="-mavx -mavx2 -mbmi -mpclmul"
case $FL in
  team) F="-std=c99 -O3 $WARN"; if [ "$ARCH" = avx ]; then F="$F -funroll-all-loops $X86"; fi ;;
  O3) F="-std=c99 -O3"; if [ "$ARCH" = avx ]; then F="$F $X86"; fi ;;
  O2) F="-std=c99 -O2 $WARN"; if [ "$ARCH" = avx ]; then F="$F -funroll-all-loops $X86"; fi ;;
  O2nw) F="-std=c99 -O2 -Wall -Wextra -Wmissing-prototypes -Wpedantic -Wredundant-decls"; if [ "$ARCH" = avx ]; then F="$F -funroll-all-loops $X86"; fi ;;  # extra, recorded only: -O2 without -Werror
  *) echo "unknown flags $FL"; exit 2 ;;
esac
CC=${CC:-gcc-13}
echo "compiler: $($CC --version | head -1)"
echo "team flags: $F"
for s in $SRC; do
  n=$(echo "$s" | tr '/' '_')
  echo "compile $s"
  $CC $F $INC -MD -MF "$B/$n.d" -c "$T/$s" -o "$B/$n.o"
done
echo "compile harness.c: -std=gnu11 -O2"
$CC -std=gnu11 -O2 $INC -MD -MF "$B/harness.d" -c "$H" -o "$B/harness.o"
$CC -o "$B/harness" "$B"/*.o
echo "linked $B/harness"
