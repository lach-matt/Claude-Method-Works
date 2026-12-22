#!/bin/bash
# S5 (WP-I): where the run stands.  Reads files only (no job).  The binding check of every output against case.txt and
# the run's row and p, and the check that each element has one own part and one overlap file holding each of its strips
# once, is s5sum's (step.sh sum, or step.sh partial 21 for (2,1) alone); this lists what exists and what is in flight,
# for the row named in run.json (S5_OUT names another run directory than out/).
RUN="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="${S5_OUT:-$RUN/out}"
read -r ROW P ELS NREG <<< "$(python3 -I -B -c "
import json, sys; sys.path.insert(0, sys.argv[2]); import s5layout
c = json.load(open(sys.argv[1])); s5layout.use_row(c['row'])
print(c['row'], c['p'], ','.join('%d%d' % (i + 1, j + 1) for i, j in s5layout.elements()), len(s5layout.strip_regions()))
" "$OUT/run.json" "$RUN/../code")"
echo "run directory $OUT: row $ROW, p = $P, elements $ELS, $NREG strip regions"
for k in $(seq 0 $((NREG - 1))); do printf '%-16s %s\n' "region_$k.json" "$([ -f $OUT/region_$k.json ] && echo present || echo MISSING)"; done
for e in ${ELS//,/ }; do
  for f in scan own ovl; do printf '%-16s %s\n' "${f}_$e.json" "$([ -f $OUT/${f}_$e.json ] && echo present || echo MISSING)"; done
  if [ ! -f "$OUT/own_$e.json" ] && [ -f "$OUT/own_$e/config.json" ]; then
    n1=$(python3 -I -B -c "import json,sys; print(json.load(open(sys.argv[1]))['N'][0] + 1)" "$OUT/own_$e/config.json")
    done_=$(ls "$OUT/own_$e/chunks" 2>/dev/null | grep -c '^c_[0-9]\{4\}_[0-9]\{4\}\.npz$')
    echo "  own_$e in flight: $done_ chunk files of $(( (n1 + 1) / 2 )) (t-nodes $n1), $(du -sh "$OUT/own_$e" | cut -f1)"
  fi
done
stray=$(ls -A "$OUT" | grep -v -E '^(run\.json|logs|gphi|scan_[0-9]{2}\.json|own_[0-9]{2}(\.json)?|ovl_[0-9]{2}\.json|region_[0-9]+\.json|partial_[0-9_]+\.(json|txt)|certificates\.(json|txt)|core_[AB]\.log|\.sum\.lock)$')
[ -n "$stray" ] && echo "stray in $OUT (s5sum refuses own_??/ovl_?? files of no element): $stray"
[ -f "$OUT/certificates.txt" ] && cat "$OUT/certificates.txt"
exit 0
