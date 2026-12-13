import re
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
L=open(R+'proofs/P-T49.md').read().split('\n')
def parse_block(a,b,pat):
    out={}; cur=None; buf=''
    for ln in L[a-1:b]:
        m=re.match(pat,ln)
        if m:
            if cur is not None: out[cur]=buf
            cur=m.group(1); buf=m.group(2)
        else:
            if ln.strip()=='' : continue
            buf+=' '+ln.strip()
    if cur is not None: out[cur]=buf
    res={}
    for kk,vv in out.items():
        t=vv.replace('−','-').replace(' ','')
        assert re.fullmatch(r'-?\d+',t),(kk,vv)
        res[kk]=int(t)
    return res
D=parse_block(385,402,r'\s+𝔡_(\d) = (.*)$')
D={int(a):b for a,b in D.items()}
S=parse_block(423,474,r'\s+s_\((\d+),(\d)\) = (.*)$'.replace(r'(\d+),(\d)',r'(\d+,\d)'))
S={tuple(map(int,a.split(','))):b for a,b in S.items()}
# check digit grouping: groups of ten from the right
def check_groups(a,b):
    bad=[]
    for n,ln in enumerate(L[a-1:b],start=a):
        if '=' in ln: body=ln.split('=',1)[1]
        else: body=ln
        toks=body.replace('−','').split()
        if not toks: continue
        bad_here=[t for t in toks[1:] if len(t)!=10]
        if bad_here: bad.append((n,bad_here))
    return bad
