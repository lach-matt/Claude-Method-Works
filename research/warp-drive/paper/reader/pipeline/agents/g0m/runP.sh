#!/bin/sh
# usage: runP.sh SEED N USTAR VARIANT   (cds into the g0m scratchpad directory; runs at nice 19)
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0m
cd "$G" || exit 1
S=$1; N=$2; U=$3; V=$4
# G0l's main grid (validations) ...
MU=3e-4,1e-4,3e-5,1e-5,3e-6,1e-6,3e-7; TH2=0.001,0.003,0.01,0.03,0.1,0.2; T1F=1e-4; RB=0.003,0.01,0.03,0.1; CR=1,0.1
SPL=0.999,0.99,0.9,0.7,0.5,0.3,0.1,0.03,0.01,0.001,0.0001
if [ "$N" = 4 ]; then TH=0.25,0.375,0.5,0.625,0.75,0.875,1; else TH=1; fi
HY=""; TAG=_p; EXTRA=""; SB=""
case "$V" in
  v0)   TAG=_pv0; EXTRA="G0M_P=0"; MU=1e-5 ;;
  diag) TAG=_pdiag; MU=1e-4,1e-5,1e-6; TH=0.75; TH2=0.003; RB=0.003; CR=1; SPL=0.9; SB=1e-4; EXTRA="G0M_YS=0,1" ;;
  voff) TAG=_pvoff; EXTRA="G0M_SHARP=0 G0M_FAM=0 G0M_SPLITC=0 G0M_ZP=0 G0M_MU1=1 G0M_TT=0 G0M_YS=0"; MU=1e-5 ;;
  main|tlin|c1h|hy|noy|nofam|nosplit|smq|base)
        # ... and the P-GRD10 grid, narrowed around G0l's optima and widened where P-GRD10 moves them
        MU=1e-4,3e-5,1e-5,3e-6,1e-6,3e-7; TH2=0.0003,0.001,0.003,0.01,0.03; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
        SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
        if [ "$N" = 4 ]; then TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-4,1e-6; else SB=1e-4,1e-6,1e-8; fi
        case "$V" in
          tlin) TAG=_ptlin; EXTRA="G0M_TLIN=1" ;;
          c1h)  TAG=_pc1h; EXTRA="G0I_C1S=0.5" ;;
          hy)   TAG=_phy; HY=",nw,c9" ;;
          noy)  TAG=_pnoy; EXTRA="G0M_YS=0" ;;
          nofam) TAG=_pnofam; EXTRA="G0M_FAM=0" ;;
          nosplit) TAG=_pnosplit; EXTRA="G0M_SPLITC=0" ;;
          smq)  TAG=_psmq; EXTRA="G0M_SMQ=1" ;;
          base) TAG=_pbase; EXTRA="G0M_P=0" ;;
        esac ;;
  *) echo "unknown variant $V"; exit 2 ;;
esac
env $EXTRA G0M_SB=$SB G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS=$HY G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  nice -n 19 python3 "$G/levelP.py" "$S" "$N" "$U" "$MU" > "$G/p_s${S}_N${N}_${U}_${V}.log" 2>&1
