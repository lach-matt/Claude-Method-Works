#!/bin/sh
# RIG-S1 dense node set (dense2: 96 x 73 x 31, G0w's nodes included, u = -2 a node, |x| = 1 - 1e-6 at the axes).
# Each part runs at autogroup nice 10 + nice 19, resumable, well under 100 minutes per call; run the parts in order.
#   dense.sh prep S [B0 B1]   per-node data (cdb, exactm) for seed S, blocks of 4 t-nodes (24 blocks; assembled when all done)
#   dense.sh zf S             |D Z|, |D^2 Z|, frak z on the node set
#   dense.sh run S U MU TAG [ENV...]   levelS on the node set; ENV are extra RIG_* settings (the saved G0w choices are loaded)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig || exit 1
echo 10 > /proc/self/autogroup
D=${RIG_DENSE:-dA2}
case "$1" in
  prep) nice -n 19 python3 prep_nodes.py $2 $D 4 >> $D/prep_s$2.log 2>&1 ;;
  zf)   nice -n 19 python3 zfields.py $2 $D/grid.npz $D/zf_s$2.npz 7 >> $D/zf_s$2.log 2>&1 ;;
  run)  S=$2; U=$3; MU=$4; T=$5; shift 5
        env RIG_GRID=$D RIG_LOAD=save_s${S}_${U}_${MU}.npz RIG_Z=$D/zf_s$S.npz G0V_NWD=0.5 G0V_SUF=_${D}_$T "$@" ./runL.sh $S 4 $U H $MU ;;
esac
echo "$(date +%T) dense $* rc $?" >> runs.done
