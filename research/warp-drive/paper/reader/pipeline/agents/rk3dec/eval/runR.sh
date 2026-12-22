#!/bin/sh
# COMB27: pgrd27/runM.sh with G = comb27 and the program from C27_PY (default levelM_dz.py); settings unchanged (pgrd27, peak RSS logged, one thread): usage: runK.sh SEED N USTAR VARIANT MU   (P-GRD24: levelM.py in p24n at nice 19; round 23 q_d settings, plus SCOPE-D switches)
# Every run: G0u main (P-GRD19 both routes, the rebalanced weights) plus the P-GRD20 switches of the variant.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rk3dec/eval
cd "$G" || exit 1
S=$1; N=$2; U=$3; V=$4; MU=$5
TH2=0.0003,0.001,0.003,0.01,0.03,0.1; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
SPL=${G0V_SPL:-$SPL}
OMG0=0.8,0.7,0.68,0.66,0.645,0.635,0.62,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378
OMG=0.95,0.9,0.85,$OMG0
if [ "$N" = 4 ]; then TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-3,3e-4,1e-4,1e-6; else TH=1; SB=1e-3,3e-4,1e-4,1e-6; fi   # round 24 (p24n chainA/chainX G0V_SB)
SB=${G0V_SB:-$SB}
TH=${G0V_TH:-$TH}; TH2=${G0V_TH2:-$TH2}   # SCOPE-K: restricted runs
case "$S$U" in
  1-2.0) KM1=0.70767; KM0=0.79412 ;;
  2-2.0) KM1=0.71214; KM0=0.79746 ;;
  1-1.1) KM1=0.62257; KM0=0.72911 ;;
  2-1.1) KM1=0.62728; KM0=0.73278 ;;
esac
XLF=0,0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.14,0.17,0.2,0.25,0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.85,0.9,0.95
XLX=0,0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.14,0.17,0.2,0.25,0.3,0.35,0.45
LG=${G0V_LGRID:-0,0.3,1,2,3,5,10,30}; LS=${G0V_LSRCH:-3}; NW=${G0V_NWD:-0.5}; L0=${G0V_L0D:-0.3}
L0G=${G0W_L0GD:-0,0.1,0.3,1}; L0W=${G0W_L0WD:-0.3}; ZZ="G0V_L0=$L0W G0W_L0G=$L0G"
ONE="G0V_ONE=1"; FF="G0V_LG=$LG G0V_LS=$LS"; KK="P20K0=1"; CC="G0V_NW=$NW"
case "$V" in
  chk)    EXTRA="$ONE $FF $KK $CC" ;;
  cz)     EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 G0W_XZ=1" ;;
  Z)      EXTRA="$ONE $FF $KK $CC P22NL=1" ;;
  T)      EXTRA="$ONE $FF $KK $CC P22T3=1" ;;
  Z3)     EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1" ;;
  FL)     EXTRA="$ONE $FF $KK $CC $ZZ" ;;
  ZL)     EXTRA="$ONE $FF $KK $CC P22NL=1 $ZZ" ;;
  TL)     EXTRA="$ONE $FF $KK $CC P22T3=1 $ZZ" ;;
  H)      EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ" ;;
  Hu)     EXTRA="$ONE $FF $KK $CC P22NL=1 P22NLS=0 P22T3=1 $ZZ" ;;
  Z3z)    EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 G0V_L0=$L0W" ;;
  p_k3)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_K3S=0.5 G0W_XCAP=0.45 G0L_XL=$XLX" ;;
  p_k3sb) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_K3S=0.5 G0W_SBF=1 G0W_XCAP=0.45 G0L_XL=$XLX" ;;
  p_xl)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0W_XCAP=0.45 G0L_XL=$XLX" ;;
  p_cp0)  EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0T_CP0S=0.5" ;;
  p_csh)  EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0V_CSHS=0.5" ;;
  p_c1k)  EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_C1K=0.5" ;;
  p_c1e)  EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_C1E=0.5" ;;
  p_ks)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_KS=0.5" ;;
  p_sf)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0U_SFS=0.5" ;;
  p_cvr)  EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0V_CVRS=0.5" ;;
  p_c1r)  EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0K_C1RS=0.5" ;;
  p_capf) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0N_CAPF=2" ;;
  p_x1)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ ${G0W_PX:-}" ;;
  p_x2)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ ${G0W_PX2:-}" ;;
  q_a)    EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ P23FREE=1 G0L_XL=$XLF" ;;
  q_b)    EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ P23FREE=1 P23SB=1 G0L_XL=$XLF" ;;
  q_c)    EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ P23FREE=1 P23SB=1 P23TH=1 G0L_XL=$XLF" ;;
  q_d)    EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ P23FREE=1 P23SB=1 P23TH=1 P23REC=1 G0L_XL=$XLF" ;;
  q_dDK)  EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ P23FREE=1 P23SB=1 P23TH=1 P23REC=1 G0L_XL=$XLF SD_DIR=1 SD_K1=1" ;;
  q_dD)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ P23FREE=1 P23SB=1 P23TH=1 P23REC=1 G0L_XL=$XLF SD_DIR=1" ;;
  q_dK)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ P23FREE=1 P23SB=1 P23TH=1 P23REC=1 G0L_XL=$XLF SD_K1=1" ;;
  q_t)    EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ P23TH=1" ;;
  q_ar)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ P23FREE=1 P23REC=1 G0L_XL=$XLF" ;;
  q_e)    EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ P23FREE=1 P23TH=1 G0L_XL=$XLF" ;;
  q_f)    EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ P23FREE=1 P23TH=1 P23REC=1 G0L_XL=$XLF" ;;
  *) echo "unknown variant $V"; exit 2 ;;
esac
TAG=_v$V${G0V_SUF:-}
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 $EXTRA ${G0V_ENV:-} G0R_K16=1 G0R_OMG=$OMG G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS= G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  timeout ${PT:-5700} nice -n 19 python3 "$G/${C27_PY:-levelM_dz.py}" "$S" "$N" "$U" "$MU" > "$G/j_s${S}_N${N}_${U}${TAG}.log" 2>&1 &
PY=$!; echo "$(date +%T) pid $PY $S $N $U $V${G0V_SUF:-}" >> "$G/runs.done"
H=0; while kill -0 $PY 2>/dev/null; do c=$(pgrep -P $PY | head -1); h=$(awk '/VmHWM/ {print $2}' /proc/${c:-$PY}/status 2>/dev/null); [ -n "$h" ] && H=$h; [ "${H:-0}" -gt 2500000 ] && { echo "$(date +%T) RSS $H kB > 2.5 GB: killing $PY" >> "$G/runs.done"; kill $PY; }; sleep 10; done
wait $PY; RC=$?
echo "$(date +%T) end $S $N $U $V${G0V_SUF:-} rc $RC peakRSS_MB $((H / 1024))" >> "$G/runs.done"
