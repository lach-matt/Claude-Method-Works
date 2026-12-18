#!/bin/sh
# N-S06 checks. Writes only under $N (never $S/merge/tree, never the repository).
#  1. copy the base (built by `sh $S/merge/run.sh $N/base`) to $N/work and apply patches.json there, each old exactly once,
#     with the house rules on every new line;
#  2. the same through the merge's own apply_all.py, with run.sh's lists and patches.json as the last --extra, into
#     $N/merged; it must report 0 conflicts and agree with $N/work file for file;
#  3. assemble.py --check and lint.py --chapters in $N/tree (copies of the paper's assemble.py, lint.py, STYLE.md,
#     OUTLINE.md beside chapters/ = $N/work), and the same on the unpatched base in $N/tree-base;
#  4. negative controls: re-applying the patches must conflict; a broken label must make lint and assemble report it;
#     a long line, a wrapped "- " / "3. " start and a file name must be caught by the rule check;
#  5. residue: none of the old gaps or the old t_(*,-) choices is left in Chapter 16; the gap arithmetic (gaps.py).
S=/tmp/claude-0/s/973586964190/scratchpad; N=$S/fullread/N-S06; C=$N/checks
RD=/home/user/Claude-Method-Works/research/warp-drive/paper/reader
PY=python3
fail=0

echo "== 1. apply to a copy of the base"
rm -rf $N/work && cp -r $N/base $N/work
$PY $C/apply_patches.py $N/work $N/patches.json > $C/apply.log 2>&1; rc=$?
cat $C/apply.log | tail -4; echo "apply rc=$rc"; [ $rc -eq 0 ] || fail=1

echo "== 2. through apply_all.py after every list of run.sh"
$PY $S/merge/apply_all.py $N/merged \
  --skip RR01-r2-1 \
  --skip HIN23A-LOC \
  --extra $S/pubaudit/ref-r/patches.json \
  --extra $S/merge/extra/cpf-m4.json \
  --extra $S/fullread/R2-M/xunit.json \
  --extra $S/fullread/R2-L/xunit-34.json \
  --extra $S/fullread/R2-V/xunit.json \
  --extra $S/fullread/C-W12/patches.final.json \
  --extra $S/fullread/N-S04/patches.final.json \
  --extra $S/fullread/C-NS04/patches.final.json \
  --extra $S/fullread/R-W-RR49/patches.final.json \
  --extra $S/merge/extra/rr32-note.json \
  --extra $S/merge/extra/xopen-rename.json \
  --extra $N/patches.json > $C/merge.log 2>&1
grep -c '^APPLIED' $C/merge.log | sed 's/^/applied lines: /'
grep '^CONFLICT' $C/merge.log || echo "no CONFLICT lines"
grep 'N-S06' $C/merge.log | cut -f1,3,4 | tr '\n' ' '; echo
tail -1 $C/merge.log
if diff -r $N/merged $N/work > /dev/null; then echo "merged == work: identical"; else echo "merged != work"; fail=1; fi
diff -u $N/base/25-s06-regularity.md $N/work/25-s06-regularity.md > $C/base-vs-patched.diff
diff -u $N/base/28-s09-forward.md $N/work/28-s09-forward.md >> $C/base-vs-patched.diff
echo "diff lines: $(wc -l < $C/base-vs-patched.diff)"

echo "== 3. assemble.py --check and lint.py --chapters"
for T in tree tree-base; do
  rm -rf $N/$T && mkdir -p $N/$T && cp $RD/assemble.py $RD/lint.py $RD/STYLE.md $RD/OUTLINE.md $N/$T/
  if [ $T = tree ]; then cp -r $N/work $N/$T/chapters; else cp -r $N/base $N/$T/chapters; fi
  (cd $N/$T && $PY assemble.py --check > $C/$T.assemble.out 2>&1; echo "$T assemble rc=$?"; tail -1 $C/$T.assemble.out)
  (cd $N/$T && $PY lint.py --chapters > $C/$T.lint.out 2>&1; echo "$T lint rc=$?"; tail -1 $C/$T.lint.out)
done
grep -q 'problems 0$' $C/tree.assemble.out || fail=1
grep -q ' 0 hit(s)$' $C/tree.lint.out || fail=1

echo "== 4. negative controls"
# NC1: the patches, re-applied to the patched text, must all conflict (their old text is gone)
rm -rf $N/nc1 && cp -r $N/work $N/nc1
$PY $C/apply_patches.py $N/nc1 $N/patches.json > $C/nc1.log 2>&1; rc=$?
echo "NC1 re-apply: rc=$rc, $(grep -c '^CONFLICT' $C/nc1.log) conflicts of $(grep -c '"id"' $N/patches.json)"
[ $rc -ne 0 ] || fail=1
# NC2: a broken cross-reference in the new Step 6 must be reported by lint and by assemble
rm -rf $N/nc2 && cp -r $N/tree $N/nc2
sed -i 's/\[\[prop:ii-d-3-6\]\] with t_(\*,−) := 1 and ω_0 := η_0\/2/[[prop:ii-d-3-6-broken]] with t_(*,−) := 1 and ω_0 := η_0\/2/' \
  $N/nc2/chapters/25-s06-regularity.md
grep -c 'prop:ii-d-3-6-broken' $N/nc2/chapters/25-s06-regularity.md | sed 's/^/NC2 injected: /'
(cd $N/nc2 && $PY lint.py --chapters > $C/nc2.lint.out 2>&1; echo "NC2 lint rc=$? : $(tail -1 $C/nc2.lint.out)")
(cd $N/nc2 && $PY assemble.py --check > $C/nc2.assemble.out 2>&1; echo "NC2 assemble rc=$? : $(tail -1 $C/nc2.assemble.out)")
grep -q ' 0 hit(s)$' $C/nc2.lint.out && fail=1
grep -q 'problems 0$' $C/nc2.assemble.out && fail=1
# NC3: the rule check must catch a 121-character line, wrapped lines starting "- " and "3. ", and a file name
printf '%s\n%s\n%s\n%s\n%s\n' "Text that opens a paragraph and goes on," "- a wrapped line starting with a dash," \
  "3. a wrapped line starting with a number and a full stop," "and a line naming lint.py in the text." \
  "$(printf 'x%.0s' $(seq 1 121))" > $C/nc3.txt
$PY $C/apply_patches.py --rules-only $C/nc3.txt > $C/nc3.log 2>&1; rc=$?
echo "NC3 rule check: rc=$rc (expect 4): $(tr '\n' ' ' < $C/nc3.log | cut -c1-200)"
[ $rc -eq 4 ] || fail=1

echo "== 5. residue and arithmetic"
F=$N/work/25-s06-regularity.md
for pat in 't_(\*,−) := ½' 't_(\*,−) ≤ ½' '⅜' 't_(\*,−) − ½' 't_(\*,−) − ¼' '{t_\*^♭ ≥ ½}' '{t_\*^♭ ≤ ½}' 'λ ∈ (0, ⅛]'; do
  n=$(grep -c -- "$pat" $F); echo "residue '$pat': $n"; [ "$n" -eq 0 ] || fail=1
done
for pat in 'ω_0' 'η_0' 'P^ext'; do echo "now in Ch16: '$pat' on $(grep -c -- "$pat" $F) lines (base: $(grep -c -- "$pat" $N/base/25-s06-regularity.md))"; done
$PY $C/gaps.py > $C/gaps.out 2>&1; rc=$?; cat $C/gaps.out; [ $rc -eq 0 ] || fail=1
echo "repository reader tree untouched: $(cd /home/user/Claude-Method-Works && git status --porcelain -- research/warp-drive/paper/reader | wc -l) changed paths"

echo "== overall: $( [ $fail -eq 0 ] && echo PASS || echo FAIL )"
exit $fail
