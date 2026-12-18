#!/bin/bash
# R-WP-GF chain 2: bit-for-bit reruns and the residue-chunk rerun, one job at a time
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpgf
cd $R
$R/scripts/job.sh 2000 $R/out/rerun_g_1_1_111_fix.out python3 -I $R/scripts/rerun_g.py 1 1 111 fix
AS_MB=3500 $R/scripts/job.sh 1500 $R/out/work_c11.out env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 -I $R/tree_gf/wpd.py work $R/srun 0 11
python3 -I $R/scripts/cmp_chunk.py 11 >> $R/out/work_c11.out 2>&1
$R/scripts/job.sh 2400 $R/out/rerun_g_2_1_54_fix.out python3 -I $R/scripts/rerun_g.py 2 1 54 fix
AS_MB=3500 $R/scripts/job.sh 2000 $R/out/work_c36.out env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 -I $R/tree_gf/wpd.py work $R/srun 0 36
python3 -I $R/scripts/cmp_chunk.py 36 >> $R/out/work_c36.out 2>&1
echo chain2 done $(date -u +%FT%TZ) >> $R/out/chain2.done
