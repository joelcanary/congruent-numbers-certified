#!/bin/sh
# Check every Lean file of a directory with the Lean kernel, one at a time, and require of each:
#   * exit code 0 and no "error" in the output;
#   * the definition block byte for byte equal to the one in lean/Witness.lean;
#   * as many lines "does not depend on any axioms" as theorems in the file.
# A file whose Lean process grows past MAX_KB of resident memory is stopped and reported.
# One line per file in check_lean.log:  file  ok|ERROR|MEMORY  seconds  peak_kb  theorems  axiom_free
#
# Usage: sh scripts/check_lean.sh DIR [MAX_KB]
set -u
DIR=$1
MAX_KB=${2:-8000000}
HERE=$(cd "$(dirname "$0")/.." && pwd)
LOG=check_lean.log
def_of() { sed -n '/^-- BEGIN DEFINITION$/,/^-- END DEFINITION$/p' "$1"; }
WANT=$(def_of "$HERE/lean/Witness.lean")
: > "$LOG"
bad=0
for f in "$DIR"/*.lean; do
  t0=$(date +%s)
  lean "$f" > "$f.out" 2>&1 &
  pid=$!
  peak=0; state=ok
  while kill -0 $pid 2>/dev/null; do
    kb=$(ps -o rss= -p $pid 2>/dev/null | tr -d ' ')
    if [ -n "$kb" ]; then
      [ "$kb" -gt "$peak" ] && peak=$kb
      if [ "$kb" -gt "$MAX_KB" ]; then kill $pid; state=MEMORY; fi
    fi
    sleep 1
  done
  wait $pid; rc=$?
  thms=$(grep -c '^theorem ' "$f")
  free=$(grep -c "does not depend on any axioms" "$f.out")
  if [ "$state" = ok ]; then
    if [ "$rc" != 0 ] || grep -q "error" "$f.out" || [ "$thms" != "$free" ] || [ "$(def_of "$f")" != "$WANT" ]; then
      state="ERROR(rc=$rc)"
    fi
  fi
  [ "$state" = ok ] || bad=$((bad + 1))
  echo "$(basename "$f") $state $(( $(date +%s) - t0 )) $peak $thms $free" >> "$LOG"
done
echo "END files_not_ok=$bad" >> "$LOG"
[ "$bad" = 0 ]
