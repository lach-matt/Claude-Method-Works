#!/bin/bash
# R-WP-PROV2: the affected tests on the fixed tree wfix, one after another (each through j.sh), and t_rowc on both trees
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov2
J=$R/tools/j.sh; F=$R/wfix; L=$R/logs; export TMPDIR=$R/tmp
for x in final_prov_snap2 final_prov_45 final_h_conv final_hbind final_t_bind2 final_s1file final_precheck final_rn final_drun t_rowc t_rowc_fix t_clamp t_clamp_fix; do
  [ -e $L/$x.log ] && { echo "$L/$x.log exists"; exit 8; }
done
(cd $F/prov && WPPROV_P1ASNAP=$R/snap2 bash $J $L/final_prov_snap2.log 900 python3 selftest.py)
(cd $F/prov && WPPROV_P1ASNAP=$R/p1Asnap45 bash $J $L/final_prov_45.log 900 python3 selftest.py)
bash $J $L/final_h_conv.log 900 python3 $F/cons/wph/h_conv.py selftest
bash $J $L/final_hbind.log 1800 python3 $F/cons/wph/hbind.py selftest
bash $J $L/final_t_bind2.log 1800 python3 $R/tools/t_bind2.py $F
bash $J $L/final_s1file.log 600 python3 $F/prov/s1file.py selftest
bash $J $L/final_precheck.log 600 python3 $F/prov/precheck.py selftest
rm -rf $R/tmp/rnf; bash $J $L/final_rn.log 900 python3 $F/prov/refine_named.py --selftest $R/eng $R/tmp/rnf
bash $R/tools/drun_test_fix.sh > $L/final_drun.log 2>&1; echo "end rc $?" >> $L/final_drun.log
bash $J $L/t_rowc.log 900 python3 $R/tools/t_rowc.py $R/w
bash $J $L/t_rowc_fix.log 900 python3 $R/tools/t_rowc.py $F
bash $J $L/t_clamp.log 600 python3 $R/tools/test_clamp.py $R/w
bash $J $L/t_clamp_fix.log 600 python3 $R/tools/test_clamp.py $F
for x in final_prov_snap2 final_prov_45 final_h_conv final_hbind final_t_bind2 final_s1file final_precheck final_rn final_drun; do
  echo "== $x: $(grep -E 'checks|failed|^[0-9]+/[0-9]+' $L/$x.log | tail -1) $(grep -c '^FAIL' $L/$x.log) FAIL lines; $(grep '^CPURUN' $L/$x.log | tail -1 | cut -c1-60)"
done
cat $L/t_rowc.log $L/t_rowc_fix.log $L/t_clamp.log $L/t_clamp_fix.log | grep -v '^start\|^end'
