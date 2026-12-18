#!/bin/bash
# R-WP-GF chain 3, one job at a time (waits for chain 2)
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpgf
cd $R
while [ ! -f $R/out/chain2.done ]; do sleep 15; done
J=$R/scripts/job.sh; E="env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1"
# 1. one failed letter cell (784, c26 pos 0) through v1 wpd.letters_cells, original then fixed blend
$J 1500 $R/out/letters_784.out python3 -I $R/scripts/letters1.py 784
# 2. Lambda_4's jet route at N = 6 on the same cell
$J 1500 $R/out/jets6_784.out python3 -I $R/scripts/jets6.py 784 6
# 3. C_f's route (cmd_cf with phic_fast) on (1,2) cover cell 128, original then fixed
$J 1500 $R/out/cf_12_128_orig.out python3 -I $R/scripts/cf_small.py 1 2 128 orig
$J 2400 $R/out/cf_12_128_fix.out python3 -I $R/scripts/cf_small.py 1 2 128 fix
# 4. selftests
$J 1800 $R/out/selftest_gf.out python3 -I $R/gfcopy/fix/gf/selftest_gf.py $R/srun
(cd $R/tree_gf && $J 1800 $R/out/selftest_v1gf.out python3 -I $R/tree_gf/wpd.py selftest)
(cd $R/gf4 && $J 2400 $R/out/selftest_l4gf.out python3 -I $R/gf4/wpd.py selftest)
# 5. a standing residue chunk with the largest cold residue k3 (c39) rewritten under the fix
AS_MB=3500 $J 2000 $R/out/work_c39.out $E python3 -I $R/tree_gf/wpd.py work $R/srun 0 39
python3 -I $R/scripts/cmp_chunk.py 39 >> $R/out/work_c39.out 2>&1
# 6. the three failing batches under the fix, plain gphi_cells (no Robust): completes = no halving needed
for e in "1 2 8" "2 1 62" "2 2 4"; do set -- $e; $J 1500 $R/out/rerun_g_$1_$2_$3_fix.out python3 -I $R/scripts/rerun_g.py $1 $2 $3 fix; done
echo chain3 done $(date -u +%FT%TZ) >> $R/out/chain3.done
