#!/bin/bash
# WP-D worker loop: claims chunks of RUN one at a time (wpd.py next), computes each in a fresh process (wpd.py work), which
# writes the chunk atomically (temp file, fsync, rename, then its .sha256) or nothing.  One log line per chunk goes to
# RUN/chunks.log (written by wpd.py work) and to RUN/workers/wWID.log.  A chunk abandoned by a crash, a stop or a restart
# keeps its claim directory only until the next start, which releases claims whose worker is gone.
#   usage: worker.sh RUN WID          (started by wpd_run.sh, in its own session)
#   env:   WPD_NICE (10), WPD_AUTOGROUP (10), WPD_MINFREE_MB (4000), WPD_CHUNK_TIMEOUT (14400 s), WPD_MEMLIM_MB (2400, per
#          process).  WPD_NICE is added to the nice of the shell that ran wpd_run.sh; WPD_AUTOGROUP is the nice of the
#          worker's own autogroup (its session), which is what the scheduler weighs against other sessions.
#   WP-L4: also L4 (Lambda_4 of a chunk) and CF (a slice of C_f's inputs) jobs, which next hands out after every letters
#          and G^rho job (by default only once the letters are DONE); their claims are RUN/claims/l4_Lxx/cNNNNN and
#          RUN/claims/cf/el_I_J
set -u
RUN=$1; WID=$2
W=$(cd "$(dirname "$0")/.." && pwd)
PY="python3 $W/wpd.py"
echo ${WPD_AUTOGROUP:-10} > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj 2>/dev/null
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export WPD_MEMLIM_MB=${WPD_MEMLIM_MB:-2400}
NICE=${WPD_NICE:-10}; MINFREE=${WPD_MINFREE_MB:-4000}; CTO=${WPD_CHUNK_TIMEOUT:-14400}
LOG=$RUN/workers/w$WID.log
log() { echo "$(date -u +%FT%TZ) w$WID $*" >> $LOG; }
log "worker start (pid $$, nice $NICE, autogroup $(cat /proc/self/autogroup 2>/dev/null | tr -s ' '), min free $MINFREE MB, chunk timeout $CTO s)"
while true; do
  if [ -f $RUN/STOP ]; then log "STOP file present: exit"; exit 0; fi
  AV=$(free -m | awk '/^Mem:/ {print $7}')
  if [ "$AV" -le "$MINFREE" ]; then log "only $AV MB available: waiting"; sleep 60; continue; fi
  NX=$($PY next $RUN $WID 2>>$LOG)
  set -- $NX
  case "${1:-}" in
    WORK)
      LEV=$2; CH=$3; CL=$RUN/claims/$(printf 'L%02d/c%05d' $LEV $CH)
      echo "$$ $(date -u +%FT%TZ)" > $CL/worker 2>/dev/null
      B=0; rc=1
      for try in 1 2 3; do
        if [ $B -gt 0 ]; then BA="--batch $B"; else BA=""; fi
        timeout $CTO nice -n $NICE $PY work $RUN $LEV $CH $BA >> $LOG 2>&1; rc=$?
        [ $rc -eq 0 ] && break
        if [ $rc -eq 3 ]; then                                   # over the memory limit: halve the batch and retry
          cur=$B; [ $cur -eq 0 ] && cur=$(python3 -c "import json;print(json.load(open('$RUN/config.json'))['batch'])")
          B=$(( cur / 2 )); [ $B -lt 1 ] && B=1
          log "chunk L$LEV/$CH over the memory limit: retry with batch $B"
        else
          log "chunk L$LEV/$CH failed rc=$rc (try $try)"; sleep 30
        fi
      done
      [ $rc -ne 0 ] && log "chunk L$LEV/$CH given up after 3 tries (rc=$rc): its claim is kept; see the log, then remove $CL and start again"
      [ $rc -eq 0 ] && rm -rf $CL
      ;;
    GPHI)
      I=$2; J=$3; CL=$RUN/claims/gphi/el_${I}_${J}; rc=1
      for try in 1 2 3 4 5; do                                   # checkpointed per batch: a retry resumes
        timeout ${WPD_GPHI_TIMEOUT:-0} nice -n $NICE $PY gphi $RUN $I $J >> $LOG 2>&1; rc=$?
        [ $rc -eq 0 ] && break
        [ $rc -eq 3 ] && { log "gphi ($I,$J) over the memory limit: given up (the checkpoint fixes the batch size; lower gphi_batch in a new run)"; break; }
        log "gphi ($I,$J) failed rc=$rc (try $try): resuming"; sleep 30
      done
      [ $rc -eq 0 ] && rm -rf $CL
      [ $rc -ne 0 ] && log "gphi ($I,$J) given up (rc=$rc): its claim is kept"
      ;;
    L4)                                                          # WP-L4: Lambda_4, Lambda^R_4 of one letters chunk
      LEV=$2; CH=$3; CL=$RUN/claims/$(printf 'l4_L%02d/c%05d' $LEV $CH)
      echo "$$ $(date -u +%FT%TZ)" > $CL/worker 2>/dev/null
      B=0; rc=1
      for try in 1 2 3; do
        if [ $B -gt 0 ]; then BA="--batch $B"; else BA=""; fi
        timeout $CTO nice -n $NICE $PY l4 $RUN $LEV $CH $BA >> $LOG 2>&1; rc=$?
        [ $rc -eq 0 ] && break
        if [ $rc -eq 3 ]; then
          cur=$B; [ $cur -eq 0 ] && cur=$(python3 -c "import json;print(json.load(open('$RUN/config.json'))['l4']['batch'])")
          B=$(( cur / 2 )); [ $B -lt 1 ] && B=1
          log "l4 L$LEV/$CH over the memory limit: retry with batch $B"
        else
          log "l4 L$LEV/$CH failed rc=$rc (try $try)"; sleep 30
        fi
      done
      [ $rc -ne 0 ] && log "l4 L$LEV/$CH given up after 3 tries (rc=$rc): its claim is kept; see the log, then remove $CL and start again"
      [ $rc -eq 0 ] && rm -rf $CL
      ;;
    CF)                                                          # WP-L4: C_f's inputs, one slice of batches of element (I,J)
      I=$2; J=$3; CL=$RUN/claims/cf/el_${I}_${J}; rc=1
      for try in 1 2 3; do                                       # checkpointed per batch: a retry resumes
        timeout ${WPD_CF_TIMEOUT:-0} nice -n $NICE $PY cf $RUN $I $J >> $LOG 2>&1; rc=$?
        [ $rc -eq 0 ] && break
        [ $rc -eq 3 ] && { log "cf ($I,$J) over the memory limit: given up (the checkpoint fixes the batch size)"; break; }
        log "cf ($I,$J) failed rc=$rc (try $try): resuming"; sleep 30
      done
      [ $rc -eq 0 ] && rm -rf $CL                                # a finished slice: next hands the element out again until it is written
      [ $rc -ne 0 ] && log "cf ($I,$J) given up (rc=$rc): its claim is kept"
      ;;
    REFINE)
      LEV=$2
      nice -n $NICE $PY refine $RUN $LEV >> $LOG 2>&1; rc=$?
      log "refine level $LEV rc=$rc"
      [ $rc -eq 0 ] && rm -rf $RUN/claims/$(printf 'refine_L%02d' $LEV)
      [ $rc -ne 0 ] && { log "refine failed: worker stops"; exit 1; }
      ;;
    DONE) log "run complete (DONE.json): exit"; exit 0 ;;
    WAIT|*) sleep 30 ;;
  esac
done
