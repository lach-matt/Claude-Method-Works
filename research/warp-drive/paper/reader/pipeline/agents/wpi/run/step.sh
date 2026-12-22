#!/bin/bash
# S5 (WP-I): one job of the S5 run, under the run rules: autogroup 10, oom_score_adj 800, nice 19, one thread,
# python3 -I -B (-I ignores PYTHONDONTWRITEBYTECODE, hence -B), VmRSS guard 2.4 GB, more than 4,000 MB available at the
# start, timeout 95 min, and every code file equal to code/code.md5.
#
#   step.sh scan 21       element (2,1)'s majorant at each candidate rho of plan.tsv (M, N, nodes per rho)
#   step.sh own 21        element (2,1)'s own part (rho, tol3 and N from plan.tsv; rho "best" = the scanned rho with
#                         the fewest nodes, its majorant sums reused); resumable
#   step.sh region 4      strip region 4 (0..4; s5layout.strip_regions order)
#   step.sh agg 21        Lambda on every strip of element (2,1) (needs the regions of its strips)
#   step.sh gphi          copy p1A's element records (2 G^rho_ij) into out/gphi/ (read only at the source; no job)
#   step.sh partial 21    preliminary reading of element (2,1) alone (s5sum --elements), with the targets of targets.txt
#   step.sh sum           the certificates of all four elements, with the coverage check and the targets
#
# The run directory is out/ unless S5_OUT names another (one directory per case row and p: its run.json names case.txt,
# digests.txt, their sha256, the row and p, and every output is bound to them); S5_PLAN and S5_TARGETS replace
# plan.tsv and targets.txt (without a targets file s5sum takes the row's printed targets).
#
# Exit status: 0 the step's output exists; 2 refused (binding, element, coverage or resume mismatch: read the log);
# 3 not started (memory); 70 stopped by the memory guard; 124 stopped by the timeout (run the same step again to resume);
# anything else: an error (read the log).  Each invocation appends to out/logs/<step>.log.
set -u
RUN="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CODE="$(cd "$RUN/../code" && pwd)"
OUT="${S5_OUT:-$RUN/out}"
PLAN="${S5_PLAN:-$RUN/plan.tsv}"
TARGETS="${S5_TARGETS:-$RUN/targets.txt}"
TMO=${S5_TIMEOUT:-5700}
NEED_MB=${S5_NEED_MB:-4000}
export S5_MEM_LIMIT_MB=${S5_MEM_LIMIT_MB:-2400}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
echo 10 > /proc/self/autogroup 2>/dev/null
echo 800 > /proc/self/oom_score_adj
kind=${1:?step kind}; arg=${2:-}
mkdir -p "$OUT/logs"
LOG="$OUT/logs/${kind}${arg:+_$arg}.log"
GPHI_SRC=${S5_GPHI_SRC:-$(cd "$RUN/../.." && pwd)/wpdp/runs/p1A/store/gphi}
if [ "$kind" = gphi ]; then
  mkdir -p "$OUT/gphi"
  n=0
  for f in "$GPHI_SRC"/el_[12]_[12].npz; do
    [ -f "$f" ] && [ -f "$f.sha256" ] || continue
    cp -p "$f" "$f.sha256" "$OUT/gphi/" && n=$((n + 1))
  done
  echo "$(date -u +%FT%TZ) gphi: $n element records copied from $GPHI_SRC" | tee -a "$LOG"
  ( cd "$OUT/gphi" && sha256sum -c --quiet el_*.npz.sha256 ) >> "$LOG" 2>&1 || { echo "gphi: a copied record fails its sha256" | tee -a "$LOG"; exit 2; }
  exit 0
fi
avail=$(free -m | awk '/^Mem:/{print $7}')
if [ "$avail" -le "$NEED_MB" ]; then
  echo "$(date -u +%FT%TZ) $kind $arg not started: $avail MB available, need more than $NEED_MB" | tee -a "$LOG"
  exit 3
fi
if ! ( cd "$CODE" && md5sum -c --quiet code.md5 ) >> "$LOG" 2>&1; then
  echo "$(date -u +%FT%TZ) $kind $arg not started: a code file differs from code/code.md5" | tee -a "$LOG"
  exit 2
fi
targets=""; [ -f "$TARGETS" ] && targets=$(grep -v '^#' "$TARGETS" | tr '\n' ' ')
[ -d "$OUT/gphi" ] && targets="$targets --gphi $OUT/gphi"
py() { timeout "$TMO" nice -n 19 python3 -I -B "$@" >> "$LOG" 2>&1; }
echo "$(date -u +%FT%TZ) start $kind $arg ($avail MB available, code.md5 $(md5sum "$CODE/code.md5" | cut -c1-12))" >> "$LOG"
plan() { awk -v e="$arg" -v c="$1" '!/^#/ && $1 == e {print $c}' "$PLAN"; }
case $kind in
  scan)
    [ -n "$(plan 2)" ] || { echo "element $arg not in $PLAN" | tee -a "$LOG"; exit 2; }
    py "$CODE/s5own.py" scan "$OUT" "${arg:0:1}" "${arg:1:1}" $(plan 2 | tr ';' ' ') --tol3 "$(plan 3)"; rc=$?
    want="$OUT/scan_$arg.json" ;;
  own)
    [ -n "$(plan 2)" ] || { echo "element $arg not in $PLAN" | tee -a "$LOG"; exit 2; }
    rho=$(plan 4); tol3=$(plan 3); N=$(plan 5)
    nopt=""; [ "$N" != "auto" ] && nopt="--N $N"
    py "$CODE/s5own.py" run "$OUT" "${arg:0:1}" "${arg:1:1}" --rho "$rho" --tol3 "$tol3" $nopt; rc=$?
    want="$OUT/own_$arg.json" ;;
  region)
    py "$CODE/s5ovl.py" region "$OUT" "$arg"; rc=$?; want="$OUT/region_$arg.json" ;;
  agg)
    py "$CODE/s5ovl.py" agg "$OUT" "${arg:0:1}" "${arg:1:1}"; rc=$?; want="$OUT/ovl_$arg.json" ;;
  partial)
    py "$CODE/s5sum.py" "$OUT" --elements "$arg" $targets; rc=$?; want="$OUT/partial_$arg.json" ;;
  sum)
    py "$CODE/s5sum.py" "$OUT" $targets; rc=$?; want="$OUT/certificates.json" ;;
  *) echo "unknown step $kind"; exit 2 ;;
esac
echo "$(date -u +%FT%TZ) end $kind $arg: exit $rc" >> "$LOG"
if [ "$rc" -eq 0 ] && [ -f "$want" ]; then
  if [ "$kind" = own ] && [ "${KEEP_CHUNKS:-0}" != 1 ]; then
    rm -rf "$OUT/own_$arg/chunks" && echo "$(date -u +%FT%TZ) chunk files of $arg removed (own_$arg.json written)" >> "$LOG"
  fi
  exit 0
fi
[ "$rc" -eq 0 ] && rc=1
exit $rc
