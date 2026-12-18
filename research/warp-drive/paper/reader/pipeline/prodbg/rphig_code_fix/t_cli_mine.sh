#!/bin/bash
# R-PHI-G: the CLI's binding of case.txt to the configuration, on tB2, for prodbg.py of directory $1.
#  1. tB2 as rule wrote it                                  -> accepted
#  2. digests.txt with hand-off 1's digest altered (case.txt and its sha unchanged; every block digest unchanged)
#                                                            -> should be refused
#  3. --dir with case.txt and digests.txt only (no element file, no hand-off) -> should be refused
M=$1; W=$(cd "$(dirname "$0")" && pwd); T=$W/cli_tmp; rm -rf $T; mkdir -p $T/bad $T/bare
cp $W/tB2/case.txt $W/tB2/handoff_0*.bin $W/tB2/elem_0*.bin $T/bad/
sed 's/^handoff 1 sha256 7c/handoff 1 sha256 00/' $W/tB2/digests.txt > $T/bad/digests.txt
cp $W/tB2/case.txt $W/tB2/digests.txt $T/bare/
diff $W/tB2/digests.txt $T/bad/digests.txt | head -4
for d in $W/tB2 $T/bad $T/bare; do
  echo "=== $d"
  python3 $M/prodbg.py check --dir $d --cfg $W/tB2.cfg --layout 1A 2>&1 | grep -v "^  block" | tail -4
  echo "exit ${PIPESTATUS[0]}"
done
rm -rf $T
