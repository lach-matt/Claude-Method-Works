#!/bin/sh
# usage: runX.sh SEED N USTAR VARIANT MU   (G0x: runs levelX.py in the g0x scratchpad at nice 19; G0w's headline settings,
# i.e. G0w's runG.sh variant H: P22NL=1 P22T3=1, one family per face per order, L grid, L0 grid, u0 rule; n rule w from G0V_NWD)
# plus the P-GRD23 switches of the variant. P-GRD21 switches are never set (P21S, P21X, P21PT, P21DIAG unset; P21NL default 1).
echo 10 > /proc/self/autogroup
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0x
cd "$G" || exit 1
S=$1; N=$2; U=$3; V=$4; MU=$5
TH2=0.0003,0.001,0.003,0.01,0.03,0.1; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
SPL=${G0V_SPL:-$SPL}
OMG0=0.8,0.7,0.68,0.66,0.645,0.635,0.62,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378
OMG=0.95,0.9,0.85,$OMG0
if [ "$N" = 4 ]; then TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-4,1e-6; SBW=0.01,1e-3,3e-4,1e-4,1e-6
else TH=1; SB=1e-4,1e-6,1e-8; SBW=1e-3,3e-4,1e-4,1e-6; fi
XLE=0,0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.14,0.17,0.2,0.25,0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.85,0.9,0.95,0.96,0.97,0.98,0.99
LG=${G0V_LGRID:-0,0.3,1,2,3,5,10,30}; LS=${G0V_LSRCH:-3}; NW=${G0V_NWD:-0}
L0G=${G0W_L0GD:-0,0.1,0.3,1}; L0W=${G0W_L0WD:-0.3}; ZZ="G0V_L0=$L0W G0W_L0G=$L0G"
H="G0V_ONE=1 G0V_LG=$LG G0V_LS=$LS P20K0=1 G0V_NW=$NW P22NL=1 P22T3=1 $ZZ"
TF="P23FREE=1 P23SB=1"; T="$TF G0L_XL=$XLE"; R="P23REC=1"; F="P23TH=1"
case "$V" in
  chk)  EXTRA="$H" ;;                                   # all round-23 switches off: must equal G0w's _vH_w5
  cz)   EXTRA="$H $TF $R $F G0X_CZ=1" ;;               # containment (G0w's x grid, s1 = s1^v, x^z, old factor)
  hd)   EXTRA="$H $T $R $F"; SB=$SBW ;;                 # headline: all four changes
  t)    EXTRA="$H $T"; SB=$SBW ;;                       # thresholds alone (eq:tl5-hftheta-s1 and the cap s_flat)
  r)    EXTRA="$H $R" ;;                                # recursion alone (s1 = s1^v)
  f)    EXTRA="$H $F" ;;                                # least factors alone (s1 = s1^v)
  tr)   EXTRA="$H $T $R"; SB=$SBW ;;
  tf)   EXTRA="$H $T $F"; SB=$SBW ;;
  rf)   EXTRA="$H $R $F" ;;
  p_c1k)  EXTRA="$H $T $R $F G0S_C1K=0.5"; SB=$SBW ;;
  p_c1e)  EXTRA="$H $T $R $F G0S_C1E=0.5"; SB=$SBW ;;
  p_cp0)  EXTRA="$H $T $R $F G0T_CP0S=0.5"; SB=$SBW ;;
  p_c1kcp0) EXTRA="$H $T $R $F G0S_C1K=0.5 G0T_CP0S=0.5"; SB=$SBW ;;
  p_ks)   EXTRA="$H $T $R $F G0S_KS=0.5"; SB=$SBW ;;
  p_sf)   EXTRA="$H $T $R $F G0U_SFS=0.5"; SB=$SBW ;;
  p_cvr)  EXTRA="$H $T $R $F G0V_CVRS=0.5"; SB=$SBW ;;
  p_c1r)  EXTRA="$H $T $R $F G0K_C1RS=0.5"; SB=$SBW ;;
  p_csh)  EXTRA="$H $T $R $F G0V_CSHS=0.5"; SB=$SBW ;;
  p_capf) EXTRA="$H $T $R $F G0N_CAPF=2"; SB=$SBW ;;
  p_x)    EXTRA="$H $T $R $F ${G0X_PX:-}"; SB=$SBW ;;
  *) echo "unknown variant $V"; exit 2 ;;
esac
SB=${G0V_SB:-$SB}
TAG=_v$V${G0V_SUF:-}
env $EXTRA ${G0V_ENV:-} G0R_K16=1 G0R_OMG=$OMG G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS= G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  nice -n 19 python3 "$G/levelX.py" "$S" "$N" "$U" "$MU" > "$G/g_s${S}_N${N}_${U}${TAG}.log" 2>&1
echo "$(date +%T) end $S $N $U $V${G0V_SUF:-} rc $?" >> "$G/runs.done"
