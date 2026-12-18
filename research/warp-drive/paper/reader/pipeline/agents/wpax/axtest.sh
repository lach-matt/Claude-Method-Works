#!/bin/bash
# WP-AX: axmod.py under the store's wpd.py (1477e3e6, a copy in mods/wpdlike) on copies of the pilot stores (S/wpax/pilot),
# one job at a time.  Stores:
#   s1xf, s1f, s2f: copies of WP-CPF's test copies S/wpcpf/pilot/{s1x,s1,s2} (themselves copies of S/rwpcpl/fixrun/pilot/s1x
#     and S/wpd/pilot/{s1,s2} carrying cpfmod 58dc59e4's cpf sidecars, m <= 2; s1x also R-WP-CPL's cpl, cplmod 2367c21d);
#   tB2: a copy of S/wpd/pilot/tB2 (production background), no extras;  s2: a copy of S/wpd/pilot/s2, no extras;
#   s1xd: s1xf with one cpf sidecar's sha256 overwritten (a damaged input).
# A missing input is made here first: cpl by cplmod 2d86d7dd (the long run's, mods/cpl = S/wpz/run/code), cpf by cpfmod
# 58dc59e4 (mods/cpf = S/wpcpf/code).
# usage: axtest.sh PART   (PART: s1xf | s1f | s2f | tB2 | refuse)
X=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpax
P=$X/pilot; A=$X/mods/wpdlike/wpd.py; V=$X/run/vm.py; J=$X/job.sh; L=$X/logs/axtest.log
CM=$X/mods/cpl/cplmod.py; FM=$X/mods/cpf/cpfmod.py; AM=$X/code/axmod.py
AMD5=$(md5sum $AM | cut -d' ' -f1)
cd $X
snap() { (find $1 -type f | sort | xargs md5sum) | md5sum | cut -d' ' -f1; }
has() { python3 -c "import json,sys; sys.exit(0 if '$2' in json.load(open('$1/config.json')).get('extras',{}) else 1)"; }
inputs() {   # store: cpl and cpf, each unless the store has it; then their own checkers
  local st=$1
  if ! has $st cpl; then
    WPCPL_RUN=$st WPCPL_NAME=cpl bash $J $L 3000 python3 $V $A addq $st cpl $CM both
  fi
  local cmd5=$(python3 -c "import json; print(json.load(open('$st/config.json'))['extras']['cpl']['md5'])")
  bash $J $L 600 python3 $X/mods/cpl/cplcheck.py $st cpl $cmd5
  if ! has $st cpf; then
    WPCPF_RUN=$st WPCPF_NAME=cpf WPCPF_MMAX=2 bash $J $L 3000 python3 $V $A addq $st cpf $FM F
  fi
  bash $J $L 600 python3 $X/mods/cpf/cpfcheck.py $st cpf $(md5sum $FM | cut -d' ' -f1) 2 2
}
ax() {
  local st=$1
  WPAX_RUN=$st WPAX_NAME=ax bash $J $L 600 python3 $V $A addq $st ax $AM A
  bash $J $L 600 python3 $V $X/code/axcheck.py $st ax $AMD5 cpl cpf
  bash $J $L 600 python3 $A verify $st
  WPAX_RUN=$st WPAX_NAME=ax bash $J $L 600 python3 $V $A addq $st ax $AM A     # resume: 0 chunks
}
refuse() {  # store, label, env...; the addq args after RUN in ARGS
  local st=$1 lab=$2; shift 2
  local before=$(snap $st)
  env "$@" bash $J $L 600 python3 $A addq $st ${ARGS[@]}; rc=$?
  local after=$(snap $st)
  [ $rc = 9 ] && echo "REFUSE [$lab] NOT RUN (job.sh memory refusal)" >> $L && return
  echo "REFUSE [$lab] rc=$rc unchanged=$([ "$before" = "$after" ] && echo yes || echo NO)" >> $L
}
echo "$(date -u +%FT%TZ) axtest $1 start, axmod md5 $AMD5" >> $L
case $1 in
  s1xf|s1f|s2f|tB2) inputs $P/$1; ax $P/$1 ;;
  refuse)
    st=$P/s1xf
    ARGS=(ax $AM A)
    refuse $st "no env" -u WPAX_RUN -u WPAX_NAME
    refuse $st "NAME mismatch" WPAX_RUN=$st WPAX_NAME=other
    refuse $st "RUN mismatch" WPAX_RUN=$P/s1f WPAX_NAME=ax
    refuse $st "NAME = an input name" WPAX_RUN=$st WPAX_NAME=ax WPAX_CPL=ax
    refuse $st "input not registered" WPAX_RUN=$st WPAX_NAME=ax WPAX_CPF=nope
    refuse $st "cpl input written by a module not accepted (cpfmod)" WPAX_RUN=$st WPAX_NAME=ax WPAX_CPL=cpf
    refuse $st "cpf input written by a module not accepted (cplmod)" WPAX_RUN=$st WPAX_NAME=ax WPAX_CPF=cplc
    refuse $st "cpf input with cpf_mmax 0" WPAX_RUN=$st WPAX_NAME=ax WPAX_CPF=cpf0
    ARGS=(ax $AM B)
    refuse $st "function B" WPAX_RUN=$st WPAX_NAME=ax
    ARGS=(ax $AM A)
    refuse $P/s1xd "damaged input sidecar (sha256)" WPAX_RUN=$P/s1xd WPAX_NAME=ax
    ARGS=(ax2 $AM A)
    refuse $P/s2 "store without inputs" WPAX_RUN=$P/s2 WPAX_NAME=ax2
    ;;
esac
echo "$(date -u +%FT%TZ) axtest $1 done" >> $L
