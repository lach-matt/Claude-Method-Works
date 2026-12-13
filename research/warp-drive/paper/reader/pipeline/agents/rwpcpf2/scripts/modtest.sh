#!/bin/bash
# R-WP-CPF: cpfmod.py (58dc59e4) under wpd.py addq on MY fresh copies of the pilot stores, one job at a time.
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
W=$S/rwpcpf2; P=$W/pilot; A=$W/w/addq/wpdlike/wpd.py; V=$W/w/addq/vm.py; M=$W/w/code/cpfmod.py; C=$W/w/code/cpfcheck.py
L=$W/logs/modtest.log; J=$W/job.sh
MD5=$(md5sum $M | cut -d' ' -f1)
snap() { find $1 -type f | sort | xargs md5sum | md5sum | cut -c1-12; }
cfgm() { md5sum $1/config.json | cut -c1-12; }
log() { echo "$(date -u +%FT%TZ) $*" >> $L; }
refuse() {  # store label env... ; ARGS = addq args after RUN
  local st=$1 lab=$2; shift 2
  local b=$(snap $st)
  env "$@" $J $L 600 python3 $V $A addq $st ${ARGS[@]}; rc=$?
  local a=$(snap $st)
  log "REFUSE [$lab] rc=$rc tree unchanged=$([ "$b" = "$a" ] && echo yes || echo NO)"
}
rm -rf $P; mkdir -p $P
cp -a $S/wpd/pilot/s1 $S/wpd/pilot/tB2 $S/rwpcpl/fixrun/pilot/s1x $P/
cp -a $P/s1x $P/s1xp; cp -a $P/s1x $P/s1xk
log "modtest start, module $MD5, wpd.py $(md5sum $A | cut -c1-8)"
# 1. refusals at import, before addq writes config.json
ARGS=(cpf $M F)
refuse $P/s1 "no env" -u WPCPF_RUN -u WPCPF_NAME
refuse $P/s1 "NAME mismatch" WPCPF_RUN=$P/s1 WPCPF_NAME=cpfx
refuse $P/s1 "RUN mismatch" WPCPF_RUN=$P/s1x WPCPF_NAME=cpf
refuse $P/s1 "MMAX 4" WPCPF_RUN=$P/s1 WPCPF_NAME=cpf WPCPF_MMAX=4
refuse $P/s1 "FINE > MMAX" WPCPF_RUN=$P/s1 WPCPF_NAME=cpf WPCPF_MMAX=0 WPCPF_FINE=1
refuse $P/s1 "BATCH 0" WPCPF_RUN=$P/s1 WPCPF_NAME=cpf WPCPF_BATCH=0
ARGS=(cpf $M G)
refuse $P/s1 "function G" WPCPF_RUN=$P/s1 WPCPF_NAME=cpf
# engine record changed in the copy's config.json (one code/ md5 altered)
python3 - $P/s1 <<'PY'
import sys, json; f = sys.argv[1] + '/config.json'; c = json.load(open(f)); c['engine']['code/eng/tmk.py'] = '0' * 32
open(f, 'w').write(json.dumps(c, indent=1))
PY
ARGS=(cpf $M F)
refuse $P/s1 "engine record differs" WPCPF_RUN=$P/s1 WPCPF_NAME=cpf
# 2. memguard: a cap below the need stops the run (exit 86); nothing half-written; then resume
log "s1xk: memguard cap 100 MB"
WPCPF_RUN=$P/s1xk WPCPF_NAME=cpf WPCPF_MMAX=0 WPCPF_MEMCAP_MB=100 $J $L 900 python3 $V $A addq $P/s1xk cpf $M F; log "memguard run rc=$?"
log "s1xk after memguard: $(ls $P/s1xk/store/L0?/ | grep -c 'cpf\.npz$') cpf sidecars, tmp files: $(find $P/s1xk -name '*tmp*' | wc -l), extras: $(python3 -c "import json;print(sorted(json.load(open('$P/s1xk/config.json'))['extras']))")"
WPCPF_RUN=$P/s1xk WPCPF_NAME=cpf WPCPF_MMAX=0 $J $L 1800 python3 $V $A addq $P/s1xk cpf $M F; log "resume rc=$?"
$J $L 300 python3 $C $P/s1xk cpf $MD5 0 0; log "cpfcheck s1xk rc=$?"
# 3. settings mismatch on resume, refused at import
ARGS=(cpf $M F)
refuse $P/s1xk "settings mismatch (MMAX 1 over MMAX 0 sidecars)" WPCPF_RUN=$P/s1xk WPCPF_NAME=cpf WPCPF_MMAX=1
# 4. run-time refusal: the child's parent sidecar not bound (its meta background altered, sha256 rewritten)
cp -a $P/s1xk $P/s1xt
python3 - $P/s1xt <<'PY'
import sys, glob, json, hashlib, os, numpy as np
run = sys.argv[1]
for f in glob.glob(run + '/store/L01/c?????.cpf.npz*'):
    os.remove(f)
L1 = np.load(run + '/levels/L01.npz'); L0 = np.load(run + '/levels/L00.npz')
pid = int(L1['parent'][0]); ch = int(L0['chunk'][pid])
f = run + '/store/L00/c%05d.cpf.npz' % ch
E = dict(np.load(f)); m = json.loads(str(E['meta'])); m['background'] = m['background'][:-4] + 'beef'
E['meta'] = np.array(json.dumps(m)); np.savez(f[:-4], **E)
open(f + '.sha256', 'w').write(hashlib.sha256(open(f, 'rb').read()).hexdigest() + '  ' + os.path.basename(f) + '\n')
print('tampered', f)
PY
b=$(cfgm $P/s1xt)
WPCPF_RUN=$P/s1xt WPCPF_NAME=cpf WPCPF_MMAX=0 $J $L 900 python3 $V $A addq $P/s1xt cpf $M F; rc=$?
log "tampered parent: rc=$rc, L01 sidecars written: $(ls $P/s1xt/store/L01/ | grep -c 'cpf\.npz$'), config.json unchanged=$([ "$b" = "$(cfgm $P/s1xt)" ] && echo yes || echo NO)"
# 5. the store's verify on the finished copy
$J $L 300 python3 $A verify $P/s1xk; log "verify s1xk rc=$?"
# 6. the patched wpd.py (WP-L4 fixed, c0bb1c5a) on a second copy: does anything refuse, and are the values the same?
D4=$W/wpdp4; rm -rf $D4; mkdir -p $D4; cp -a $S/rwpl4/code_fix/wpdp/wpd.py $S/rwpl4/code_fix/wpdp/code $S/rwpl4/code_fix/wpdp/l4 $D4/
log "patched wpd.py $(md5sum $D4/wpd.py | cut -c1-8)"
WPCPF_RUN=$P/s1xp WPCPF_NAME=cpf WPCPF_MMAX=0 $J $L 1800 python3 $V $D4/wpd.py addq $P/s1xp cpf $M F; log "patched-wpd addq rc=$?"
$J $L 300 python3 $C $P/s1xp cpf $MD5 0 0; log "cpfcheck s1xp rc=$?"
python3 - $P/s1xk $P/s1xp >> $L <<'PY'
import sys, glob, os, numpy as np
a, b = sys.argv[1:]
n = 0; d = 0
for f in sorted(glob.glob(a + '/store/L0?/c?????.cpf.npz')):
    g = b + f[len(a):]
    A, B = np.load(f), np.load(g)
    for k in A.files:
        if k in ('meta', 'cpf_cpu'):
            continue
        n += 1; d += not np.array_equal(A[k], B[k])
print('v1 against patched wpd.py: %d arrays compared, %d differ' % (n, d))
PY
$J $L 300 python3 $D4/wpd.py verify $P/s1xp; log "patched verify s1xp rc=$?"
# 7. production: tB2 (one complete chunk of 2 cells), MMAX 0
WPCPF_RUN=$P/tB2 WPCPF_NAME=cpf WPCPF_MMAX=0 $J $L 900 python3 $V $A addq $P/tB2 cpf $M F; log "tB2 addq rc=$?"
$J $L 300 python3 $C $P/tB2 cpf $MD5 0 0; log "cpfcheck tB2 rc=$?"
log "originals untouched since 03:09: $(find $S/wpd/pilot/s1 $S/wpd/pilot/tB2 $S/rwpcpl/fixrun/pilot/s1x -newermt '2026-12-12 03:09' | wc -l) newer files"
log "modtest done"
