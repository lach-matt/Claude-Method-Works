# copy complete p1A chunks (sha256 of the .npz equals its .sha256) into S/rscopep/p1Acopy; read only on the source
import hashlib, os, shutil, sys, glob
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
SRC=S+'/wpdp/runs/p1A/store/L00'; DST=S+'/rscopep/p1Acopy/store/L00'
os.makedirs(DST, exist_ok=True)
ok=bad=0
for f in sorted(glob.glob(SRC+'/c*.npz')):
    b=os.path.basename(f)
    if not os.path.exists(f+'.sha256'): continue
    data=open(f,'rb').read(); exp=open(f+'.sha256').read().split()[0]
    if hashlib.sha256(data).hexdigest()!=exp: bad+=1; print('incomplete',b); continue
    open(DST+'/'+b,'wb').write(data); open(DST+'/'+b+'.sha256','w').write(open(f+'.sha256').read())
    if hashlib.sha256(open(DST+'/'+b,'rb').read()).hexdigest()!=exp: print('copy mismatch',b); bad+=1; continue
    ok+=1
print('ok',ok,'bad',bad)
