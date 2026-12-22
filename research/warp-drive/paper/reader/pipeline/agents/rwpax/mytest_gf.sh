#!/bin/bash
# R-WP-AX: ax under WP-GF's wpd.py (15288c29 v1+gf, 042da6c7 L4+gf) and the fixed axmod on a cpf store; fresh copies.
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpax
P=$R/pilot; J=$R/job.sh; L=$R/logs/store.log; V=$R/run/vm.py
G1=$R/mods/wpdgf1/wpd.py; G4=$R/mods/wpdgf4/wpd.py
AM=$R/code/axmod.py; AMD5=995444fe66510aab0f526104f014d42d; AF=$R/code_fix/axmod.py; AFMD5=$(md5sum $AF | cut -d' ' -f1)
C0=$R/code/axcheck.py; C1=$R/code_fix/axcheck.py
strip() {   # a copy of a store with its ax sidecars and registration removed (this reader's own copy)
  rm -rf $2; cp -a $1 $2; find $2/store -name 'c?????.ax.npz*' -delete
  python3 -c "import json,sys;f=sys.argv[1]+'/config.json';c=json.load(open(f));c['extras'].pop('ax',None);json.dump(c,open(f,'w'),indent=1)" $2; }
gfax() {    # $1 store, $2 wpd.py
  WPAX_RUN=$1 WPAX_NAME=ax bash $J $L 600 python3 $V $2 addq $1 ax $AM A
  python3 -c "import numpy as np,glob,json,sys;fs=sorted(glob.glob(sys.argv[1]+'/store/L??/c?????.ax.npz'));print('ax meta', json.loads(str(np.load(fs[0])['meta'])), len(fs), 'sidecars')" $1 >> $L
  bash $J $L 600 python3 $C0 $1 ax $AMD5 cpl cpf; bash $J $L 600 python3 $C1 $1 ax $AMD5 cpl cpf
  bash $J $L 600 python3 $2 verify $1
  WPAX_RUN=$1 WPAX_NAME=ax bash $J $L 600 python3 $V $2 addq $1 ax $AM A; }
echo "$(date -u +%FT%TZ) mytest_gf start" >> $L
strip $P/tB2 $P/tB2g4; gfax $P/tB2g4 $G4
strip $P/tB2 $P/tB2g1; gfax $P/tB2g1 $G1
strip $P/s2 $P/s2g4; gfax $P/s2g4 $G4
# the fixed axmod 65a3c9af on the cpf (58dc59e4, MMAX=3) store under 042da6c7, NAME axf beside ax
st=$P/tB2g4; WPAX_RUN=$st WPAX_NAME=axf bash $J $L 600 python3 $V $G4 addq $st axf $AF A
bash $J $L 600 python3 $C1 $st axf $AFMD5 cpl cpf; bash $J $L 600 python3 $G4 verify $st
python3 -c "
import numpy as np,glob,sys
d=0
for f in sorted(glob.glob(sys.argv[1]+'/store/L??/c?????.ax.npz')):
    A=np.load(f); B=np.load(f.replace('.ax.','.axf.'))
    for k in A.files:
        if k in ('meta','ax_cpu'): continue
        a=A[k].astype(float); b=B[k].astype(float); fin=np.isfinite(a)&np.isfinite(b)
        d=max(d, float(np.max(np.abs(a[fin]-b[fin])/np.maximum(np.abs(a[fin]),1e-300))) if fin.any() else 0.0)
        assert (np.isfinite(a)==np.isfinite(b)).all(), k
print('fixed vs frozen axmod on tB2g4: largest relative difference', d)" $st >> $L
echo "$(date -u +%FT%TZ) mytest_gf done" >> $L
