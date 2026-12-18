# S5 (WP-I): sourced by core_A.sh and core_B.sh.
# until_done KIND ARG: run step.sh KIND ARG until its output exists.  A timeout (124) resumes at once; too little
# memory (3) waits 10 minutes and tries again; a refusal (2), the memory guard (70) or an error stops this core's
# sequence with a message, since each of those needs reading before anything is run again.
RUN="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="${S5_OUT:-$RUN/out}"
out_of() {
  case $1 in scan) echo "$OUT/scan_$2.json" ;; own) echo "$OUT/own_$2.json" ;; region) echo "$OUT/region_$2.json" ;; agg) echo "$OUT/ovl_$2.json" ;;
             partial) echo "$OUT/partial_$2.json" ;; sum) echo "$OUT/certificates.json" ;; esac
}
until_done() {
  local kind=$1 arg=${2:-} n=0 rc
  while [ ! -f "$(out_of "$kind" "$arg")" ]; do
    n=$((n + 1))
    if [ $n -gt ${S5_MAX_TRIES:-12} ]; then echo "$(date -u +%FT%TZ) $kind $arg: given up after $((n - 1)) tries"; return 1; fi
    "$RUN/step.sh" "$kind" "$arg"; rc=$?
    case $rc in
      0) ;;
      124) echo "$(date -u +%FT%TZ) $kind $arg: timeout, resuming" ;;
      3) sleep 600 ;;
      *) echo "$(date -u +%FT%TZ) $kind $arg: exit $rc, stopping this core (see out/logs/)"; return 1 ;;
    esac
  done
  echo "$(date -u +%FT%TZ) $kind $arg: done"
}
have() { local f; for f in "$@"; do [ -f "$OUT/$f" ] || return 1; done; }
try_partial_21() { have own_21.json ovl_21.json && "$RUN/step.sh" gphi && until_done partial 21; return 0; }
try_sum() {
  have own_11.json own_12.json own_21.json own_22.json ovl_11.json ovl_12.json ovl_21.json ovl_22.json || return 0
  ( flock 9; "$RUN/step.sh" gphi; until_done sum ) 9> "$OUT/.sum.lock"
}
