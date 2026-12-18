#!/bin/bash
# R-WP-GF chain 4: supersede, rollback, seed, complete (1,1), mixed-store verify, all on my copy srun2 (waits for chain 3)
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpgf
while [ ! -f $R/out/chain3.done ]; do sleep 15; done
J=$R/scripts/job.sh; S2=$R/srun2; O=$R/out
SUP="python3 -I $R/gfcopy/fix/gf/supersede.py"; GG="python3 -I $R/tree_gf/gf/gphi_gf.py"
md5sum $S2/gphi/*.json > $O/srun2_ckpt_md5_before.txt
$J 900 $O/sup_list.out $SUP $S2
mkdir $S2/claims/L00/c00025
$J 900 $O/sup_refuse_claim.out $SUP $S2 --move
rmdir $S2/claims/L00/c00025
( exec -a "python3 wpd.py work $S2 0 25" sleep 300 ) & DPID=$!
sleep 2
$J 900 $O/sup_refuse_worker.out $SUP $S2 --move
kill $DPID
ls $S2/store/L00/*.sha256 | wc -l > $O/sup_counts.out
$J 900 $O/sup_move.out $SUP $S2 --move
{ echo "after move: sha256 $(ls $S2/store/L00/*.sha256 | wc -l), ledger lines $(wc -l < $S2/superseded_gf/superseded.tsv), superseded npz $(ls $S2/superseded_gf/L00/*.npz | wc -l)"; } >> $O/sup_counts.out
$J 900 $O/sup_list_after.out $SUP $S2
bash $R/scripts/rollback.sh $S2 > $O/rollback.out 2>&1; echo "rc $?" >> $O/rollback.out
( cd $S2/store/L00 && for f in c*.npz; do [ "$(sha256sum < $f | cut -d' ' -f1)" = "$(cut -d' ' -f1 $f.sha256)" ] || echo "BAD $f"; done; echo "after rollback: sha256 $(ls *.sha256 | wc -l)" ) >> $O/rollback.out
$J 900 $O/sup_move2.out $SUP $S2 --move
echo "after second move: sha256 $(ls $S2/store/L00/*.sha256 | wc -l), ledger lines $(wc -l < $S2/superseded_gf/superseded.tsv)" >> $O/sup_counts.out
$J 900 $O/seed_12.out $GG seed $S2 1 2 --seed keep --redo 7
$J 900 $O/seed_21.out $GG seed $S2 2 1 --seed keep --redo 53
$J 900 $O/seed_22.out $GG seed $S2 2 2 --seed keep --redo 3
$J 900 $O/seed_12_again.out $GG seed $S2 1 2 --seed keep --redo 7
md5sum $S2/gphi/el_?_?.json > $O/srun2_ckpt_md5_after.txt
$J 1500 $O/complete_11.out $GG complete $S2 1 1
for c in 11 36 39; do f=$(printf 'c%05d.npz' $c); [ -e $R/srun/store/L00/$f.sha256 ] && cp -p $R/srun/store/L00/$f $S2/store/L00/$f.tmpcp && mv $S2/store/L00/$f.tmpcp $S2/store/L00/$f && cp -p $R/srun/store/L00/$f.sha256 $S2/store/L00/$f.sha256; done
$J 1500 $O/verify_gf.out python3 -I $R/tree_gf/wpd.py verify $S2
$J 1500 $O/verify_v1.out python3 -I $R/tree/wpd.py verify $S2
$J 900 $O/progress_gf.out python3 -I $R/tree_gf/wpd.py progress $S2
$J 900 $O/status_gf.out $GG status $S2 2 1
echo chain4 done $(date -u +%FT%TZ) >> $O/chain4.done
