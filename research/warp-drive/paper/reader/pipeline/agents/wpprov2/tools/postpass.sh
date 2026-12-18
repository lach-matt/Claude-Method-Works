#!/bin/bash
# WP-PROV2 pilot only: wpd's own worker to DONE, then the post-passes in the order WP-GF / R-WP-CPF2 / R-WP-AX give for
# p1A (cpl addq, WP-L4 enable + its L4 jobs by the worker, cpf2 addq, ax addq), each repeated to 0 chunks, each checked.
# usage: postpass.sh RUN PHASE   PHASE: work | cpl | l4enable | l4work | cpf2 | ax | checks | all0 | allk
# Never run on S/wpdp.  The frozen modules are run read only from their directories (PYTHONDONTWRITEBYTECODE=1).
set -u
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
W=$S/wpprov2; E=$W/eng; RUN=$(cd $1 && pwd); PH=$2
case "$RUN" in *wpdp*|*/p1A) echo "refused: $RUN is not a pilot"; exit 2;; esac
LOG=$W/logs/post_$(basename $RUN).log
CPL=$S/cplmod_p1A/code; CPFD=$S/cpfmod2gf_p1A; CPF=$CPFD/code; AX=$S/axmod_p1A
SPLIT=10.2,7.35,0,16,0.6,11
log() { echo "$(date -u +%FT%TZ) $*" >> $LOG; }
freeok() { free -m | awk '/^Mem:/ {exit !($7 > 4000)}'; }
rep() {  # repeat an addq line until its output says "0 chunks written" (at most 6 passes)
  local name=$1; shift
  for i in 1 2 3 4 5 6; do
    freeok || { log "free memory under 4000 MB: wait"; sleep 60; continue; }
    out=$(timeout 5000 nice -n 19 python3 $W/prov_p1A2/cpurun.py "$@" 2>&1); rc=$?
    echo "$out" >> $LOG; log "$name pass $i rc $rc"
    [ $rc -ne 0 ] && return $rc
    echo "$out" | grep -q "extra $name: 0 chunks written" && return 0
  done
  return 1
}
work() {
  mkdir -p $RUN/workers
  freeok || { log "free memory under 4000 MB: not started"; return 9; }
  log "worker start"
  WPD_NICE=19 timeout 5400 nice -n 19 bash $E/run/worker.sh $RUN 0; rc=$?
  log "worker exit rc $rc; next says: $(python3 $E/wpd.py next $RUN 0 2>&1 | head -1)"
  return $rc
}
do_cpl() { WPCPL_RUN=$RUN WPCPL_NAME=cpl rep cpl python3 $E/wpd.py addq $RUN cpl $CPL/cplmod.py both || return 1
           python3 $CPL/cplcheck.py $RUN cpl 2d86d7ddae457d524ffc2a8708bc6b09 >> $LOG 2>&1; log "cplcheck rc $?"; }
do_l4enable() { python3 $E/wpd.py enable $RUN --l4 0 >> $LOG 2>&1; log "enable --l4 0 rc $?"; }
do_cpf2() { WPCPF_RUN=$RUN WPCPF_NAME=cpf2 WPCPF_MMAX=3 WPCPF_IMAX=0 WPCPF_SPLIT=$SPLIT WPCPF_MEMCAP_MB=2400 \
              rep cpf2 python3 $CPFD/vm.py $E/wpd.py addq $RUN cpf2 $CPF/cpfmod2.py F || return 1
            python3 $CPF/cpfcheck2.py $RUN cpf2 c097ac5a65143d1109d0bce12a11d4bf 3 0 $SPLIT >> $LOG 2>&1; log "cpfcheck2 rc $?"; }
do_ax() { WPAX_RUN=$RUN WPAX_NAME=ax WPAX_CPL=cpl WPAX_CPF=cpf2 WPAX_MEMCAP_MB=2400 \
            rep ax python3 $E/wpd.py addq $RUN ax $AX/axmod.py A || return 1
          python3 $AX/axcheck_fix.py $RUN ax f99b623619acc2a2b02d8f0e7ea0701b cpl cpf2 >> $LOG 2>&1; log "axcheck_fix rc $?"
          python3 $AX/axcheck.py $RUN ax f99b623619acc2a2b02d8f0e7ea0701b cpl cpf2 >> $LOG 2>&1; log "axcheck rc $?"; }
do_checks() { python3 $E/wpd.py verify $RUN >> $LOG 2>&1; log "verify rc $?"; python3 $E/wpd.py progress $RUN >> $LOG 2>&1; }
log "phase $PH on $RUN (wpd $(md5sum < $E/wpd.py | cut -c1-8))"
case $PH in
  work) work ;;
  cpl) do_cpl ;;
  l4enable) do_l4enable ;;
  cpf2) do_cpf2 ;;
  ax) do_ax ;;
  checks) do_checks ;;
  all0) work && do_cpl && do_l4enable && work && do_cpf2 && do_ax; do_checks ;;   # pass 0: level 0 and every install
  allk) work && do_cpl && do_cpf2 && do_ax; do_checks ;;                          # after refine-named: the new level
esac
log "phase $PH end rc $?"
