import pickle
from sympy import *
import re
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
L=open(R+'proofs/P-T49.md').read().split('\n')
def block(pat_start, kind):
    out={};cur=None;buf=''
    for ln in L:
        m=re.match(pat_start,ln)
        if m:
            if cur is not None: out[cur]=buf
            cur=m.group(1);buf=m.group(2);continue
        if cur is not None:
            if ln.startswith('            ') and re.fullmatch(r'\s+[\d ]+',ln): buf+=' '+ln.strip(); continue
            out[cur]=buf;cur=None
    if cur is not None: out[cur]=buf
    return {k:int(v.replace('−','-').replace(' ','')) for k,v in out.items()}
D=block(r'\s+𝔡_(\d) = (.*)$','d'); D={int(k):v for k,v in D.items()}
S=block(r'\s+s_\((\d+,\d)\) = (.*)$','s'); S={tuple(map(int,k.split(','))):v for k,v in S.items()}
print(len(D),len(S))
import pickle
dis=Poly(pickle.load(open('disc.pkl','rb'))[0],symbols('kappa'))
print('D==disc/144', all(dis.coeff_monomial(symbols('kappa')**j)==144*D[j] for j in range(10)) and dis.degree()==9)
S_old=pickle.load(open('S.pkl','rb'))
k,kk=symbols('kappa k')
Sp=sum(c*kk**a*k**b for (a,b),c in S.items())
print('S==res/4 (old verified)', expand(Sp-S_old)==0)
rows=[ln for ln in L if re.match(r'\| \d+ \|',ln) and ln.count('|')==8]
print('rows',len(rows))
import math
def lead(v):
    sv=str(abs(v)); return ('−' if v<0 else '')+sv[0]+'.'+sv[1:5]+'…·10'+''.join('⁰¹²³⁴⁵⁶⁷⁸⁹'[int(c)] for c in str(len(sv)-1))
import mpmath
bad=0
for ln in rows:
    c=[x.strip() for x in ln.strip().strip('|').split('|')]
    K=int(c[0]); cub=Poly(expand(Sp.subs(kk,K)),k)
    co=[cub.coeff_monomial(k**j) for j in (3,2,1,0)]
    sig=''.join('+' if x>0 else '−' for x in co)
    r=[x for x in cub.real_roots() if x>0]; assert len(r)==1; r=r[0]
    l=math.isqrt(int(floor(r)))-1
    while (l+1)*(l+3)<r: l+=1
    while l*(l+2)>r: l-=1
    a=cub.eval(l*(l+2)); b=cub.eval((l+1)*(l+3))
    dsig='+' if discriminant(cub)>0 else '−'
    exp=[str(K),sig,str(l),lead(a),lead(b),dsig,mpmath.nstr(mpmath.mpf(str(N(r,30))),10,strip_zeros=False)]
    if c!=exp: bad+=1; print('MISMATCH',c,exp)
print('table bad',bad)
