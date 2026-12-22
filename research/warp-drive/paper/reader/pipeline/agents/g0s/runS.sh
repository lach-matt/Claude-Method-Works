#!/bin/sh
# usage: runS.sh SEED N USTAR VARIANT [MU [DG]]  (cds into the g0s scratchpad directory; runs at nice 19). G0r's main grid, y at s = 1 only.
# Every run: round 16 at N = 4 (G0R_K16=1, the refined omega grid of G0r's k16f); round 17 (G0S_N17) at N >= 6 unless switched off.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0s
cd "$G" || exit 1
[ -f "$G/skip_$4" ] && { echo "skipped $*"; exit 0; }
[ -f "$G/skip_${4}_$3" ] && { echo "skipped $*"; exit 0; }
S=$1; N=$2; U=$3; V=$4; MUO=$5; DGO=$6
MU=1e-4,3e-5,1e-5,3e-6,1e-6,3e-7; TH2=0.0003,0.001,0.003,0.01,0.03,0.1; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
OMG=0.8,0.7,0.68,0.66,0.645,0.635,0.62,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378
if [ "$N" = 4 ]; then TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-4,1e-6; else TH=1; SB=1e-4,1e-6,1e-8; fi
HY=""; TAG=_s; EXTRA=""
case "$V" in
  main)  ;;
  smoke) TAG=_ssmoke; MU=$MUO ;;
  smoff) TAG=_ssmoff; MU=$MUO; EXTRA="G0S_N17=0" ;;
  off)   TAG=_soff; MU=$MUO; EXTRA="G0S_N17=0" ;;
  c1k)   TAG=_sc1k; EXTRA="G0S_C1K=0.5" ;;
  ks)    TAG=_sks; EXTRA="G0S_KS=0.5" ;;
  k3)    TAG=_sk3; EXTRA="G0S_K3S=0.5" ;;
  k3sb)  TAG=_sk3sb; EXTRA="G0S_K3S=0.6257"; if [ "$N" = 4 ]; then SB=0.01,1e-3,3e-4,1e-4,1e-6; else SB=1e-3,3e-4,1e-4,1e-6,1e-8; fi ;;
  k3c)   TAG=_sk3c; EXTRA="G0S_K3S=0.6257" ;;
  s1m)   TAG=_ss1m; EXTRA="G0S_S1M=2" ;;
  c1e)   TAG=_sc1e; EXTRA="G0S_C1E=0.5" ;;
  c1kc1e) TAG=_sc1kc1e; EXTRA="G0S_C1K=0.5 G0S_C1E=0.5" ;;
  ksc1e) TAG=_sksc1e; EXTRA="G0S_KS=0.5 G0S_C1E=0.5" ;;
  k1w)   TAG=_sk1w; EXTRA="G0S_K1W=1" ;;
  dg)    TAG=_sdg; MU=$MUO; EXTRA="G0S_DG=$DGO" ;;
  *) echo "unknown variant $V"; exit 2 ;;
esac
env $EXTRA G0R_K16=1 G0R_OMG=$OMG G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS=$HY G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  nice -n 19 python3 "$G/levelS.py" "$S" "$N" "$U" "$MU" > "$G/r_s${S}_N${N}_${U}_${V}.log" 2>&1
