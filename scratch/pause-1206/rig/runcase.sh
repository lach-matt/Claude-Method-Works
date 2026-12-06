#!/bin/sh
# RIG-S1: the G0w-grid levelS runs of one case.  usage: runcase.sh SEED USTAR MU [LIST]   (sequential, one job at a time)
# LIST (comma separated) from: base lam z zpt tilt tilt1 d all alld ld thr gres mex allP allPd (tilt: TILT=1 = LP on tau since 10:25) (default: base,lam,z,tilt,d,all,alld,ld)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig || exit 1
S=$1; U=$2; MU=$3; L=${4:-base,lam,z,tilt,d,all,alld,ld}
LAM="lamexc/s${S}_sub2*_c*.npz|sub2f.npz"; ZF=zf_s${S}_g0w.npz; GR="gres/s${S}_sub2x_c*.npz|sub2x.npz"; MX="mexact/s${S}_sub2f_c*.npz|sub2f.npz"
for v in $(echo $L | tr ',' ' '); do
  case $v in
    base) G0V_NWD=0.5 G0V_SUF=_w5base RIG_SAVE=save_s${S}_${U}_${MU}.npz ./runL.sh $S 4 $U H $MU ;;
    lam)  G0V_NWD=0.5 G0V_SUF=_w5lam RIG_LAM="$LAM" ./runL.sh $S 4 $U H $MU ;;
    z)    G0V_NWD=0.5 G0V_SUF=_w5z RIG_Z=$ZF ./runL.sh $S 4 $U H $MU ;;
    tilt) G0V_NWD=0.5 G0V_SUF=_w5tilt RIG_TILT=1 RIG_ADM=1 ./runL.sh $S 4 $U H $MU ;;
    d)    for d in 0.001 0.005 0.01; do G0V_NWD=0.5 G0V_SUF=_w5d$d RIG_DELTA=$d ./runL.sh $S 4 $U H $MU; done ;;
    all)  G0V_NWD=0.5 G0V_SUF=_w5all RIG_LAM="$LAM" RIG_Z=$ZF RIG_TILT=1 RIG_ADM=1 ./runL.sh $S 4 $U H $MU ;;
    alld) G0V_NWD=0.5 G0V_SUF=_w5alld0.005 RIG_LAM="$LAM" RIG_Z=$ZF RIG_TILT=1 RIG_DELTA=0.005 ./runL.sh $S 4 $U H $MU ;;
    ld)   G0V_NWD=0.5 G0V_SUF=_w5ld RIG_LOAD=save_s${S}_${U}_${MU}.npz ./runL.sh $S 4 $U H $MU ;;
    zpt)  G0V_NWD=0.5 G0V_SUF=_w5zpt RIG_Z=$ZF RIG_ZPT=1 ./runL.sh $S 4 $U H $MU ;;
    tilt1) G0V_NWD=0.5 G0V_SUF=_w5tilt1 RIG_TILT=1 RIG_ADM=1 RIG_SAVE=save_s${S}_${U}_${MU}_tilt.npz ./runL.sh $S 4 $U H $MU ;;
    thr)  G0V_NWD=0.5 G0V_SUF=_w5thr RIG_THR=1 ./runL.sh $S 4 $U H $MU ;;
    gres) G0V_NWD=0.5 G0V_SUF=_w5gres RIG_GRES="$GR" ./runL.sh $S 4 $U H $MU ;;
    mex)  G0V_NWD=0.5 G0V_SUF=_w5mex RIG_LAM="$LAM" RIG_MEX="$MX" ./runL.sh $S 4 $U H $MU ;;
    allP) G0V_NWD=0.5 G0V_SUF=_w5allP RIG_LAM="$LAM" RIG_MEX="$MX" RIG_Z=$ZF RIG_ZPT=1 RIG_TILT=1 RIG_ADM=1 RIG_THR=1 RIG_GRES="$GR" ./runL.sh $S 4 $U H $MU ;;
    allPd) for d in 0.001 0.005 0.01; do G0V_NWD=0.5 G0V_SUF=_w5allPd$d RIG_LAM="$LAM" RIG_MEX="$MX" RIG_Z=$ZF RIG_ZPT=1 RIG_TILT=1 RIG_THR=1 RIG_GRES="$GR" RIG_DELTA=$d ./runL.sh $S 4 $U H $MU; done ;;
  esac
done
echo "$(date +%T) case $S $U $MU [$L] done" >> runs.done
