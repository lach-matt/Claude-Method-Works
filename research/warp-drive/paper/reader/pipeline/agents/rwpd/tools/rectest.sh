#!/bin/bash
# record tests on a copy of the finished harness run (original wpd.py unless said)
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
O="python3 $S/rwpd/w/wpd.py"; F="python3 $S/rwpd/code_fix/wpd.py"; R=$S/rwpd/runs/s1x
rm -rf $R; cp -a $S/rwpd/runs/s1 $R; rm -rf $R/pack $R/ckpt_clone
python3 - <<PY
import json; p='$R/config.json'; c=json.load(open(p)); c['run']='$R'; open(p,'w').write(json.dumps(c, indent=1))
PY
cd $S/rwpd/w
echo "== A. baseline verify and validate (original)"; $O verify $R | tail -4; $O validate $R | tail -6
C=$R/store/L01/c00001.npz; cp $C $S/rwpd/c1.bak; cp $C.sha256 $S/rwpd/c1sha.bak
echo "== B. one byte flipped in L01/c00001 (original verify)"
python3 -c "b=bytearray(open('$C','rb').read()); b[len(b)//2]^=1; open('$C','wb').write(bytes(b))"; $O verify $R | grep -E "c00001|problems"
cp $S/rwpd/c1.bak $C
echo "== C. addq, then a chunk rewritten under a fresh checksum"
$O addq $R tw $S/rwpd/tools/xq.py tw 2>&1 | tail -1; $O verify $R | grep -E "extras|problems"
cp $R/store/L01/c00000.npz $S/rwpd/c0.bak; cp $R/store/L01/c00000.npz.sha256 $S/rwpd/c0sha.bak
python3 - <<PY
import sys, numpy as np; sys.path.insert(0, '$S/rwpd/w'); sys.argv=['wpd.py']; import wpd
f='$R/store/L01/c00000.npz'; Z=dict(np.load(f)); Z['L1']=Z['L1']*1.0000001; wpd.atomic_savez(f, **Z); print('rewritten, complete:', wpd.complete(f))
PY
$O verify $R | grep -E "extras|problems"
cp $S/rwpd/c0.bak $R/store/L01/c00000.npz; cp $S/rwpd/c0sha.bak $R/store/L01/c00000.npz.sha256
echo "   restored:"; $O verify $R | grep -E "extras|problems"
echo "== D. L01/c00001 missing (with DONE.json present)"
mv $C $C.sha256 $S/rwpd/; ls $R/DONE.json
echo "-- original verify:"; $O verify $R | tail -5
echo "-- fixed verify:"; $F verify $R | tail -6
echo "-- original k3at:"; $O k3at $R 1A --sb 1e-4 --mu 1e-5 --theta 11/16 2>&1 | tail -1
mv $S/rwpd/c00001.npz $S/rwpd/c00001.npz.sha256 $R/store/L01/
echo "== E. k3at, original and fixed; DONE.json"
tr -d '\n' < $R/DONE.json | cut -c1-300; echo
$O k3at $R 1A --sb 1e-4 --mu 1e-5 --theta 11/16; $F k3at $R 1A --sb 1e-4 --mu 1e-5 --theta 11/16
echo "-- after retol 0.0 and refine of level 1 at maxlev 1 (hot leaves left):"
$O retol $R 0.0; $O refine $R 1 | tail -1; tr -d '\n' < $R/DONE.json | cut -c1-300; echo
$O k3at $R 1A --sb 1e-4 --mu 1e-5 --theta 11/16; $F k3at $R 1A --sb 1e-4 --mu 1e-5 --theta 11/16
$F verify $R | tail -3
rm -f $S/rwpd/c1.bak $S/rwpd/c1sha.bak $S/rwpd/c0.bak $S/rwpd/c0sha.bak
