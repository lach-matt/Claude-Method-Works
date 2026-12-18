#!/bin/bash
# R-WP-GF chain 5: code_fix supersede.py (--all-residue, copy-check-record-remove) and the revised rollback.sh on srun3
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpgf
RUN=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A/store/L00
J=$R/scripts/job.sh; S3=$R/srun3; O=$R/out; CF=$R/code_fix/gf/supersede.py
SUP="python3 -I $CF"; CK="python3 -I $R/scripts/check_sup.py"
$J 900 $O/cf_list.out $SUP $S3
$J 900 $O/cf_list_all.out $SUP $S3 --all-residue
mkdir $S3/claims/L00/c00024
$J 900 $O/cf_refuse_claim.out $SUP $S3 --move --all-residue
rmdir $S3/claims/L00/c00024
$J 900 $O/cf_crash.out python3 -I $R/scripts/crash_sup.py $S3 $CF
$CK $S3 > $O/cf_state_after_crash.out 2>&1
$J 900 $O/cf_move_rest.out $SUP $S3 --move --all-residue
$CK $S3 > $O/cf_state_after_move.out 2>&1
$J 900 $O/cf_list_after.out $SUP $S3 --all-residue
bash $R/scripts/rollback.sh $S3 > $O/cf_rollback1.out 2>&1; echo "rc $?" >> $O/cf_rollback1.out
$CK $S3 $RUN > $O/cf_state_after_rb1.out 2>&1
$J 900 $O/cf_move2.out $SUP $S3 --move --all-residue
$CK $S3 > $O/cf_state_after_move2.out 2>&1
bash $R/scripts/rollback.sh $S3 > $O/cf_rollback2.out 2>&1; echo "rc $?" >> $O/cf_rollback2.out
$CK $S3 $RUN > $O/cf_state_after_rb2.out 2>&1
$J 900 $O/cf_move_default.out $SUP $S3 --move
$CK $S3 > $O/cf_state_after_move_default.out 2>&1
echo chain5 done $(date -u +%FT%TZ) >> $O/chain5.done
