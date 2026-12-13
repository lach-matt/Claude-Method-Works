#!/bin/bash
# WP-G1 post-pass: G's Phi, R_rho, R_0 on ONE store digest and ONE s1, then the row constants into H's case file.
#
#   [NAMES=0,phi] run_g1.sh STORE S1.json OUTDIR CINF_RHO[:LABEL] CINF_0[:LABEL] CASE.json [C0TABLE.npz] [K]
#
# NAMES    G's rows in order (default 0,phi: R_0 first, it is on eta_0's critical path; R_rho = C_(inf,rho) Phi comes
#          from rowc; add rho for the per-cell R_rho with the base's C_(P,rho)^v, about 300 CPU-s more on the store)
# STORE    a copy of the store holding complete chunks only (each .npz with its .sha256), never the live run
# S1.json  WP-PROV2's s1 file (schema WPPROV-S1/1) with its .sha256 sidecar; G refuses unless it equals the dumps' k_s1
# CINF_*   sup C_(inf,rho) = sup C_(P,rho)^v and sup C_(inf,0) = sup C_(P,0)^v from F's side (WP-F1), value[:label]
# CASE     the WPH/1 case file H reads (rows at several theta; only G's theta 0.6875 is set)
# C0TABLE  c0table.py's table (optional; without it f0, f1 are the stub's, FLOAT)
# Checks, each fatal: code.md5 and data/SOURCE.md5 hold; the s1 file hashes to its sidecar; free memory > 4000 MB;
# the store digest is the same before and after G (g1run.py exits 1 otherwise) and rowc/hconv re-read it and refuse on
# a different digest or s1.  Outputs in OUTDIR: G1_store_K$K.json (+ .log), rowc.json, case_rowc.json, SHA256SUMS.
# R-WP-G1 additions (each fatal): STORE must not be, or lie under, LIVE_ROOT (default S/wpdp) nor be the run its own
# config.json names; EXPECT_DIGEST (the pass digest D_k of WP-PROV2's step 1) must equal the copy's digest, with no
# incomplete file (ALLOW_NO_DIGEST=1 skips this, for tests only); after G, m1_stats must show outside, nobox, branch_open
# and j_not 0 and no letter may have fallen back to the stub (ALLOW_FALLBACK=1 records instead of stopping; REQUIRE_L4=1
# adds Lk4, LR4, H0-H3); CINF_JSON=PATH:SHA256 (WP-F1's cinf_k.json) is checked and recorded; K0=FILE (k0check.py) goes
# to rowc --k0.  Make the copy with copy_store.sh SRC DEST.
set -euo pipefail
C=$(cd "$(dirname "$0")" && pwd)
LIVE_ROOT=$(readlink -m "${LIVE_ROOT:-$C/../../wpdp}")
for P_ in "$(readlink -m "$1")" "$(readlink -m "$3")"; do        # R-WP-G1: neither read from nor write under the live root
  case "$P_/" in "$LIVE_ROOT"/*) echo "$P_ lies under the live root $LIVE_ROOT: copy the store first (copy_store.sh)"; exit 2;; esac
done
STORE=$(cd "$1" && pwd); S1=$(readlink -f "$2"); OUT=$(mkdir -p "$3" && cd "$3" && pwd)
CR=$4; C0=$5; CASE=$(readlink -f "$6"); C0T=${7:-}; K=${8:-50}
CRUN=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1])).get("run",""))' "$STORE/config.json")
if [ -n "$CRUN" ] && [ -e "$CRUN" ] && [ "$(readlink -f "$CRUN")" = "$STORE" ]; then echo "STORE is the run its config names: not a copy"; exit 2; fi
ulimit -v 2500000
cd "$C"
md5sum --quiet -c code.md5
(cd ../data && md5sum --quiet -c SOURCE.md5.check)
[ "$(sha256sum "$S1" | cut -d' ' -f1)" = "$(cut -d' ' -f1 "$S1.sha256")" ] || { echo "s1 file does not hash to its sidecar"; exit 2; }
AV=$(free -m | awk 'NR==2{print $7}'); [ "$AV" -gt 4000 ] || { echo "only $AV MB available"; exit 2; }
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
date -u +"start %FT%TZ" > "$OUT/run_g1.log"
DIG=$(python3 -c 'import sys; sys.path.insert(0, "vendor/prov"); import rundigest as r; d = r.store_digest(sys.argv[1]); print(d["digest"], len(d["incomplete"]))' "$STORE")
echo "store $STORE digest ${DIG% *} incomplete ${DIG#* }" >> "$OUT/run_g1.log"
if [ "${ALLOW_NO_DIGEST:-0}" != 1 ]; then
  [ "${DIG#* }" = 0 ] || { echo "the copy holds incomplete files"; exit 2; }
  [ "${DIG% *}" = "${EXPECT_DIGEST:-none}" ] || { echo "copy digest ${DIG% *} is not EXPECT_DIGEST ${EXPECT_DIGEST:-unset}"; exit 2; }
fi
if [ -n "${CINF_JSON:-}" ]; then
  [ "$(sha256sum "${CINF_JSON%:*}" | cut -d' ' -f1)" = "${CINF_JSON##*:}" ] || { echo "CINF_JSON does not hash to its sha256"; exit 2; }
  echo "cinf ${CINF_JSON}" >> "$OUT/run_g1.log"
fi
ARGS=(--s1 "$S1" --K "$K" --store "$STORE" --names "${NAMES:-0,phi}" --out "$OUT/G1_store_K$K.json")
[ -n "$C0T" ] && ARGS+=(--c0 "$C0T")
timeout 5700 nice -n 19 python3 g1run.py "${ARGS[@]}" > "$OUT/G1_store_K$K.log" 2>&1
python3 - "$OUT/G1_store_K$K.json" "${REQUIRE_L4:-0}" "${ALLOW_FALLBACK:-0}" >> "$OUT/run_g1.log" <<'PY' || exit 4
import json, sys
o = json.load(open(sys.argv[1])); st = o.get('m1_stats', {}); fb = o['store_account']['fell_back_cell_pieces']
L = ['Lk1', 'Lk2', 'Lk3', 'LR0', 'LR1', 'LR2', 'LR3'] + (['Lk4', 'LR4', 'H0', 'H1', 'H2', 'H3'] if sys.argv[2] == '1' else [])
bad = {k: st.get(k) for k in ('outside', 'nobox', 'branch_open', 'j_not') if st.get(k)}
bad.update({k: fb.get(k) for k in L if fb.get(k)})
print('post-G check:', 'clean' if not bad else 'NOT CLEAN %s' % bad, '| m1_labels', o.get('m1_labels'))
sys.exit(1 if bad and sys.argv[3] != '1' else 0)
PY
nice -n 19 python3 rowc.py assemble --G "$OUT/G1_store_K$K.json" --s1 "$S1" --store "$STORE" \
    --cinf-rho "$CR" --cinf-0 "$C0" --case "$CASE" --out "$OUT/rowc.json" ${K0:+--k0 "$K0"} >> "$OUT/run_g1.log"
nice -n 19 python3 rowc.py hconv "$CASE" "$OUT/rowc.json" "$OUT/case_rowc.json" --store "$STORE" --s1 "$S1" >> "$OUT/run_g1.log"
(cd "$OUT" && sha256sum G1_store_K$K.json rowc.json case_rowc.json > SHA256SUMS)
date -u +"end %FT%TZ" >> "$OUT/run_g1.log"
