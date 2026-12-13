import os, re, sys, glob
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/notes'
def strip(t): return re.sub(r'[ \n]','',t)
def blocks(t):
    out=[];cur=None
    for l in t.split('\n'):
        if l.lstrip().startswith('```'):
            if cur is None: cur=[]
            else: out.append(cur); cur=None
            continue
        if cur is not None: cur.append(l.rstrip())
    return out
# index scratch md files by stripped hash
import hashlib
idx={}
for root,dirs,files in os.walk(S):
    if '/save' in root or 'runs' in root.split('/')[-1]: pass
    for f in files:
        if not f.endswith('.md'): continue
        p=os.path.join(root,f)
        try:
            if os.path.getsize(p)>3_000_000: continue
            t=open(p,encoding='utf-8').read()
        except Exception: continue
        idx.setdefault(hashlib.md5(strip(t).encode()).hexdigest(),[]).append(p)
bad=[];nofound=[];ok=0;nofence=0
for sub in ('reports','reviews'):
    for p in sorted(glob.glob(f'{R}/{sub}/*.md')):
        t=open(p,encoding='utf-8').read()
        if '```' not in t: nofence+=1; continue
        cands=[c for c in idx.get(hashlib.md5(strip(t).encode()).hexdigest(),[]) if '/save/' not in c]
        if not cands: nofound.append(p.split('notes/')[1]); continue
        bt=blocks(t)
        if any(blocks(open(c,encoding='utf-8').read())==bt for c in cands): ok+=1
        else: bad.append((p.split('notes/')[1], cands[0]))
print('no fences',nofence,'fences ok',ok)
print('DAMAGED',len(bad)); [print(' ',b) for b in bad]
print('no original found',len(nofound)); [print(' ',n) for n in nofound]
