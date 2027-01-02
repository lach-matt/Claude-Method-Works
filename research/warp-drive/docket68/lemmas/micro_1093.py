#!/usr/bin/env python3.11
# micro_1093.py: a small hole that is there already, as the beginning of the growing way (items 1093 to 1095).
# Own code; own sums first, the record's numbers only to compare. Run: python3.11 -B micro_1093.py [-v] [--tsv]
# Each check mNN runs as it is, and once more with one thing broken (bad=True); the broken copy has to fail.
import math, random, sys
pi=math.pi; hb=1.054571817e-34; c=299792458.; G=6.6743e-11; e=1.602176634e-19; al=1/137.036
GeV=1e9*e; hc=hb*c; lP2=hb*G/c**3; EP=math.sqrt(hb*c**5/G); YR=3.156e7; AGE=13.8e9*YR; L2=math.log(2)
ELL=(0.667e-9,10.607e-6); N0=1.4e28
RECLINE=(2.0e-22,2.4e-20)          # record: the hole that holds one magnetic line
SLIPR=(3.3e-18,2.1e-15)            # record (CHECK-BEND-887): under this width the plane's own push beats the hold
OLDW=(2.5e9,1.8e7); DMW=(6e12,5e10)  # kg, record (OLDHOLES-887)
RHO=0.4*GeV/c**2*1e6; V=2.3e5
# ---------- the bulk's small hole: E=(3pi/8)hc r^2/L^3, room=(pi^2/2ln2)(r/L)^3 bits, T=hc/(2 pi r)
def Lmin(l): return (lP2*l)**(1/3)
def W(l,r): return 3*pi/8*hc*r*r/Lmin(l)**3
def rW(l,E): return math.sqrt(E*8/(3*pi)/hc*Lmin(l)**3)
def room(l,r): return pi*pi/2/L2*(r/Lmin(l))**3
def rroom(l,n): return Lmin(l)*(n*2*L2/pi**2)**(1/3)
def T(r): return hc/(2*pi*r)/GeV
def push(l): return 3*c**4/(4*pi*G*l*l)
# ---------- own glow: waves kept to the plane, h=1-r^-n1, stepped through in the tortoise length
def gam(s,l,w,n1,N=400,hill=1.0):
    def h(r): return 1-r**(-n1)
    def dh(r): return n1*r**(-n1-1)
    def V_(r):
        H=h(r)
        if s==0: return hill*H*(l*(l+1)/r**2+dh(r)/r)
        if s==1: return hill*H*l*(l+1)/r**2
        k=l+.5; q=k*math.sqrt(H)/r; return hill*(q*q+k*(dh(r)/(2*math.sqrt(H))/r-math.sqrt(H)/r**2)*H)
    def hh(x):
        y=math.exp(x); r=1+y; return r,y/-math.expm1(-n1*math.log1p(y))
    x=-14.; x1=math.log(max(60.,40./w*max(1,l))); dx=(x1-x)/N; u=1+0j; v=-1j*w
    def f(x,u,v): r,j=hh(x); return j*v,j*(V_(r)-w*w)*u
    while x<x1-1e-12:
        r,j=hh(x); d=min(dx,.1/(w*j+1e-9),x1-x)
        a,b=f(x,u,v); a2,b2=f(x+d/2,u+d/2*a,v+d/2*b); a3,b3=f(x+d/2,u+d/2*a2,v+d/2*b2); a4,b4=f(x+d,u+d*a3,v+d*b3)
        u+=d/6*(a+2*a2+2*a3+a4); v+=d/6*(b+2*b2+2*b3+b4); x+=d
    r,j=hh(x); k=math.sqrt(max(w*w-V_(r),1e-300)); return (w/k)/abs((u+v/(-1j*k))/2)**2
def power(s,n1,hill=1.0):
    T_=n1/(4*pi); tot=0; n=20; top=14*T_
    for i in range(n):
        w=top*(i+.5)/n; S=0; l=s
        while l<=s+5:
            g=gam(s,l,w,n1,hill=hill); S+=(2*l+1)*g; l+=1
            if g<1e-7: break
        tot+=w*S/(math.exp(w/T_)+(1 if s==.5 else -1))*top/n/(2*pi)
    return tot
PS,PF,PV=2.66e-3,2.319e-3,1.825e-3     # a way to swing, in hb c^2/r^2, five directions (m01 makes them anew)
LANE=1/(48*pi)                         # a lane, two directions, exact: (pi/12)T^2
def kinds(t):
    f=6; b=2; s=0
    for m in (5.1e-4,.106,1.78): f+=4*(m<3*t)
    for m in (.3,.3,.5,1.3,4.2,173): f+=12*(m<3*t)
    b+=16*(t>.15)+9*(t>27); s=1*(t>40)
    return f*PF+b*PV+s*PS
def lanes(t):
    n=sum(q*(m<3*t) for m,q in ((5.1e-4,1),(.106,1),(1.78,1),(.3,2),(.3,1),(.5,1),(1.3,2),(4.2,1),(173,2)))
    return min(n,9) if t>50 else n
def glow(r,n=0): return (kinds(T(r))+lanes(T(r))*n*LANE)*hb*c*c/r**2
def life(l,r,n=0,K=300):
    lo=math.log(r)-7; d=7/K; return sum(3*pi/4*hc*x*x*d/Lmin(l)**3/glow(x,n) for x in (math.exp(lo+(i+.5)*d) for i in range(K)))
def burden(l,r,k): return (room(l,r)*L2)**k*life(l,r)      # print's guess: S^k times longer (2402.14069, eq. 6)
def solve(f,lo,hi):                                          # f rising, in logs
    lo,hi=math.log(lo),math.log(hi)
    for _ in range(70):
        m=(lo+hi)/2
        if f(math.exp(m))<0: lo=m
        else: hi=m
    return math.exp(hi)
def own(l,i): return 3*pi/8*c**4/G/l**3*SLIPR[i]**3          # the own push off: this over r, per unit of shift
def nhold(i,r): return r*math.sqrt(8*al/hc*own(ELL[i],i))    # n^2 hc/(8 al r^3) = own/r
def nbear(l,r): return r*r*math.sqrt(32*pi*al*push(l)/hc)    # the lines' field as dense as the plane's push
def warm(p,q,s=0): a=1-p-s; return a+math.sqrt(a*a+3/q)      # the law of 1073; an old hole counts as s=0 (m05)
PP=math.sqrt(2)-1
# ---------- whole states, by counting over GF(2)
class St:
    def __init__(s): s.n=0; s.x=[]; s.z=[]
    def zero(s): s.n+=1; s.x.append(0); s.z.append(1<<(s.n-1)); return s.n-1
    def h(s,q):
        b=1<<q
        for i in range(s.n):
            if bool(s.x[i]&b)!=bool(s.z[i]&b): s.x[i]^=b; s.z[i]^=b
    def p(s,q):
        b=1<<q
        for i in range(s.n):
            if s.x[i]&b: s.z[i]^=b
    def cx(s,a,t):
        for i in range(s.n):
            if s.x[i]>>a&1: s.x[i]^=1<<t
            if s.z[i]>>t&1: s.z[i]^=1<<a
    def pair(s): a=s.zero(); b=s.zero(); s.h(a); s.cx(a,b); return a,b
    def three(s): a,b=s.pair(); d=s.zero(); s.cx(a,d); s.h(a); return a,b,d   # list's bit, what goes in, n's half
    def stir(s,qs,R,f=3):
        for _ in range(f*len(qs) if len(qs)>1 else 0):
            a,b=R.sample(qs,2)
            for q in (a,b):
                if R.random()<.5: s.h(q)
                if R.random()<.5: s.p(q)
            s.cx(a,b)
    def S(s,A):
        m=sum(1<<q for q in A); piv={}
        for i in range(s.n):
            v=((s.x[i]&m)<<s.n)|(s.z[i]&m)
            while v:
                k=v.bit_length()
                if k in piv: v^=piv[k]
                else: piv[k]=v; break
        return len(piv)-len(A)
    def told(s,A,C): return (s.S(A)+s.S(C)-s.S(A+C))/2
def start(st,M,old):
    H=[];O=[]
    for _ in range(M):
        if old: a,b=st.pair(); H.append(a); O.append(b)
        else: H.append(st.zero())
    return H,O
def onesize(N,old,R):
    st=St(); H,O=start(st,N,old); A=[];P=[]
    for _ in range(N):
        a,b,d=st.three(); A.append(a); P.append(d); H.append(b); st.stir(H,R); H.pop(R.randrange(len(H)))
    return st.told(A,H+P)/N, (st.told(A,H+P+O)/N)
def growing(N,s0,old,more,R,astray=0):
    st=St(); H,O=start(st,s0,old); H+=[st.zero() for _ in range(more)]; A=[];D=[];X=[]
    for k in range(N//3):
        for j in range(3):
            a,b=st.pair(); A.append(a); (X if len(X)<astray and j==0 else H).append(b)
        H+=[st.zero(),st.zero()]; st.stir(H,R); D.append(H.pop(R.randrange(len(H))))
    return st.told(A,H), st.told(A,D+O), st.told(A,X) if X else 0
def roomy(M,N,old,R):
    st=St(); H,O=start(st,M,old); A=[]
    for _ in range(N): a,b=st.pair(); A.append(a); H.append(b)
    st.stir(H,R,5); return [st.told(A,H[:d]) for d in range(1,M+N+1)]
mean=lambda f,k: sum(f() for _ in range(k))/k
near=lambda a,b,t: abs(a/b-1)<t
# ---------- checks
def m01(bad=False):
    "own glow: four directions give print's 7.44e-5, 1.637e-4, 3.35e-5 (1976, from memory); five the three used here"
    h=.8 if bad else 1.
    a=[power(s,1,h) for s in (0,.5,1)]; b=[power(s,2,h) for s in (0,.5,1)]
    ok=near(a[0],4*7.44e-5,.01) and near(a[1],1.637e-4,.01) and near(a[2],2*3.35e-5,.01)
    return ok and near(b[0],PS,.01) and near(b[1],PF,.01) and near(b[2],PV,.01), a+b
def m02(bad=False):
    "sizes: E, r of the README's hole; the least hole has 7.12 bits at any l; weights"
    p=3 if bad else 2; w=lambda l,r: 3*pi/8*hc*r**p/Lmin(l)**(p+1)
    r=[rroom(l,N0) for l in ELL]; o=[w(l,x) for l,x in zip(ELL,r)]; m=[w(l,Lmin(l)) for l in ELL]
    return near(o[0],1.05e19,.01) and near(o[1],4.2e17,.015) and near(r[0],7e-18,.01) and \
        all(near(room(l,Lmin(l)),pi*pi/2/L2,1e-9) for l in ELL), (r,o,m,[x/c**2 for x in m])
def m03(bad=False):
    "the hole that bears one line: field at the edge as dense as the plane's push; its weight is the same at every l"
    f=(lambda l: push(l)*l/ELL[0]) if bad else push
    r=[(hc/(32*pi*al*f(l)))**.25 for l in ELL]; w=[W(l,x)/EP for l,x in zip(ELL,r)]
    fr=[(a/b)**4 for a,b in zip(r,RECLINE)]
    return near(w[0],w[1],1e-9) and near(w[0],3*pi/8/math.sqrt(24*al),1e-9) and 2<w[0]<5,(r,w,fr,[W(l,x)/EP for l,x in zip(ELL,RECLINE)])
def m04(bad=False):
    "fewest lines that hold, from n^2 hc/8 al r^3 against the own push: the record's 43,000; 8,700 at N, as the width"
    f=(lambda i,r: nhold(i,r)*(r/rroom(ELL[i],N0))) if bad else nhold
    a=[f(i,rroom(ELL[i],N0)) for i in (0,1)]; b=[f(i,rroom(ELL[i],N0)/10) for i in (0,1)]
    d=[f(i,RECLINE[i]) for i in (0,1)]
    return near(a[0],43000,.12) and near(a[1],8700,.12) and near(b[0]/a[0],.1,1e-6) and .8<d[0]<1.5, (a,b,d,[nbear(l,x) for l,x in zip(ELL,RECLINE)],[nhold(i,Lmin(ELL[i])) for i in (0,1)])
def m05(bad=False):
    "an old first hole counts as no room: fed at w=(1-p)+sqrt((1-p)^2+3/q) it is just full at each moment"
    w0=[];ok=True
    for s in (1e-3,.3,1.0):
        for p,q in ((0,1),(PP,1),(0,.5)):
            w=warm(p,q,s if bad else 0); n=g=0; R=s; d=1e-4; low=9
            for _ in range(10000):
                n+=d; g+=d/(q*w); R+=(w*d-d/(q*w))/2; low=min(low,R-(s+n*(1-p)+g))
            ok&=abs(low)<2e-4; w0.append((s,p,q,round(w,3),round(R,3)))
    return ok,w0
def m06(bad=False):
    "whole states: at one size with N pairs an old hole tells about half, a blank one all; a small old start tells all"
    R=random.Random(7); N=24; old=not bad
    a=mean(lambda:onesize(N,False,R)[0],5); b=mean(lambda:onesize(N,old,R)[0],5); d=mean(lambda:onesize(N,old,R)[1],5)
    g=mean(lambda:growing(24,4,old,0,R)[0],12)/24; g8=mean(lambda:growing(24,4,True,8,R)[0],12)/24
    return a>.93 and .45<b<.68 and d>.98 and g>.9 and g8>.97,(a,b,d,g,g8)
def m07(bad=False):
    "a roomy old hole lets the README out only with the last of its own stuff, if the old glow isn't at hand"
    R=random.Random(3); M,N=30,4; t=[roomy(M,N,not bad,R) for _ in range(6)]
    m=[sum(x[i] for x in t)/6 for i in range(M+N)]
    return m[M-4]<.3 and m[M+N-1]==N,(m[16],m[M-4],m[M],m[M+N-1])
def m08(bad=False):
    "bare: steady glow over a flash's watts for the same size = p0 (8/3pi)(L/r)^3: 0.9 to 1.6 over the bits"
    out=[];ok=True
    for l in ELL:
        for n in (1e17,1.4e25,N0):
            r=rroom(l,n); x=glow(r)/(W(l,r)*c/r); y=kinds(T(r))*8/(3*pi)*pi*pi/2/L2/(n**(2/3) if bad else n)
            ok&=near(x,y,1e-6); out.append(x*n)
    return ok,out
def m09(bad=False):
    "what lasts: by known law no bare hole from 7 bits to 1e38 bits; with the burden (k=1) from 33; 0.5 g on"
    k=0 if bad else 1; a=[];b=[];b2=[]
    for l in ELL:
        a.append(solve(lambda r:life(l,r)-AGE,1e-20,1e-9)); b.append(solve(lambda r:burden(l,r,k)-AGE,1e-24,1e-9))
        b2.append(solve(lambda r:burden(l,r,2)-AGE,1e-25,1e-9))
    w=[W(l,x)/c**2 for l,x in zip(ELL,a)]; u=[W(l,x)/c**2*1e3 for l,x in zip(ELL,b)]
    return near(w[0],2.5e9,.1) and near(w[1],1.8e7,.15) and 10<u[0]<100 and .1<u[1]<2, \
        (w,[room(l,x) for l,x in zip(ELL,a)],b,u,[room(l,x) for l,x in zip(ELL,b)],[room(l,x) for l,x in zip(ELL,b2)])
def m10(bad=False):
    "the same guess on the README's own hole: after half its weight 0.35 N stays, for S times as long"
    l=ELL; f=.5**(1.5 if not bad else 1); t=[burden(x,rroom(x,N0*f),1)/YR for x in l]
    r=[rroom(x,N0) for x in l]; g=[room(x,rW(x,W(x,y)/2))/N0 for x,y in zip(l,r)]
    return near(g[0],f,1e-6) and t[0]>1e20,(g,t)
def m11(bad=False):
    "how many: one in a cube 45; 15 m wide at hb/cL (the board's), 47; 16 m at W(L); through a square metre"
    v=c if bad else V; o=[]
    for l,x in zip(ELL,OLDW):
        for m in (hb/c/Lmin(l),W(l,Lmin(l))/c**2): n=RHO/m; o.append((m,n**(-1/3),n*v))
    return near(o[0][1],45,.02) and near(o[2][1],15,.03) and near(o[1][2],2.2,.05) ,o
def spots(marks,lens,R):                      # spots with the given lengths, plain straight room (Newton, many starts)
    f=[]; n=len(marks)
    for _ in range(300):
        x=[R.uniform(-2,3) for _ in range(3)]
        for _ in range(60):
            g=[math.dist(x,m)-d for m,d in zip(marks,lens)]; J=[[(x[i]-m[i])/(math.dist(x,m)+1e-12) for i in range(3)] for m in marks]
            # least step: J^T (J J^T + e)^-1 g, or normal equations when n>3
            A=[[sum(J[k][i]*J[k][j] for k in range(n))+(1e-9 if i==j else 0) for j in range(3)] for i in range(3)]
            b=[sum(J[k][i]*g[k] for k in range(n)) for i in range(3)]
            for i in range(3):
                p=max(range(i,3),key=lambda q:abs(A[q][i])); A[i],A[p]=A[p],A[i]; b[i],b[p]=b[p],b[i]
                for q in range(i+1,3):
                    t=A[q][i]/A[i][i]; b[q]-=t*b[i]; A[q]=[u-t*w for u,w in zip(A[q],A[i])]
            y=[0]*3
            for i in (2,1,0): y[i]=(b[i]-sum(A[i][j]*y[j] for j in range(i+1,3)))/A[i][i]
            x=[u-w for u,w in zip(x,y)]
            if max(map(abs,x))>50: break
        if max(map(abs,x))<50 and max(abs(math.dist(x,m)-d) for m,d in zip(marks,lens))<1e-7 and all(math.dist(x,z)>1e-3 for z in f): f.append(x)
    return len(f)
def m12(bad=False):
    "marks along three walls: two leave endless spots, three two, four (not on one sheet) one (949's law, tried)"
    R=random.Random(2); M=[(0,0,0),(1,0,0),(0,1,0),(0,0,1)]; t=(.3,.45,.8)
    if bad: M[3]=(1,1,0)
    o=[spots(M[:k],[math.dist(t,m) for m in M[:k]],R) for k in (2,3,4)]
    return o[0]>50 and o[1]==2 and o[2]==1,o
def m13(bad=False):
    "an open way of radius r owes 4 E of weight below nought; the inside of a hole t old is 0.71 ct long"
    l=ELL[0]; r=7e-18; G5=G*l; turn=1 if bad else 2
    owe=3*2*pi*pi*r*r*turn*c**4/(8*pi*G5)      # -3R''/R over 2 pi^2 R^3, R' goes from -1 to 1
    top=max(R**3*math.sqrt(1/R**2-1) for R in (i/1000 for i in range(1,1000)))
    Rm=max((R**3*math.sqrt(1/R**2-1),R) for R in (i/10000 for i in range(1,10000)))[1]
    return near(owe/W(l,r),4,1e-3) and near(math.sqrt(1/Rm**2-1),math.sqrt(.5),1e-2),(owe,owe/W(l,r),math.sqrt(1/Rm**2-1))
def m14(bad=False):
    "the README's stream astray: n lacks it bit for bit; what the keeper of old tie and glow learns is nearly nothing"
    R=random.Random(11); x=6; g=[growing(24,4,True,4,R,0 if bad else x) for _ in range(10)]
    lost=24-sum(a[0] for a in g)/10; kept=sum(a[1] for a in g)/10; X=sum(a[2] for a in g)/10
    return near(lost,x,.12) and kept<1.5 and X==x,(lost,kept,X)
CH=[m01,m02,m03,m04,m05,m06,m07,m08,m09,m10,m11,m12,m13,m14]
# ---------- the tables
def starts():
    rows=[('i','least size',[Lmin(l) for l in ELL]),('iii','one line',list(RECLINE)),('iv','1e17 bits',[rroom(l,1e17) for l in ELL]),
     ('vi','burdened, k=1',m09()[1][2]),('iv','0.001 N',[rroom(l,N0/1000) for l in ELL]),('iv','N',[rroom(l,N0) for l in ELL]),
     ('v','lightest old',[rW(l,m*c*c) for l,m in zip(ELL,OLDW)]),('v','dark-matter window',[rW(l,m*c*c) for l,m in zip(ELL,DMW)])]
    out=[]
    for k,nm,rs in rows:
        d={}
        for i,(l,r) in enumerate(zip(ELL,rs)):
            n=max(1,nhold(i,r)) if k not in ('i','v') else 0; t=T(r); q=lanes(t)*n*LANE/(lanes(t)*n*LANE+kinds(t)) if n else 1
            w=warm(PP,q); P=glow(r,n)*q*w*w if n else glow(r)*w*w
            m=W(l,r)/c**2; nd=RHO/m
            d[i]=dict(r=r,E=W(l,r),kg=m,bits=room(l,r),ofN=room(l,r)/N0,T=t,glow=glow(r),life=life(l,r) if k!='i' else 0,
              slip=l/c*(r/SLIPR[i])**1.5,lines=nhold(i,r),bear=nbear(l,r),q=q,w=w,quant=1.187*w*t,watts=P,
              hollow=.37*W(l,r)*(r/l)**3/(hc/2/l),dens=P/c**3/(4*pi*r*r),perbeat=P/(1.187*w*t*GeV)*r/c,cube=nd**(-1/3),
              flux=nd*V*YR,earth=nd*V*1.275e14,pole=math.sqrt(rroom(l,N0)/r))
        out.append((k,nm,d))
    return out
def flash():
    o=[]
    for l in ELL:
        r=rroom(l,N0/1000); E=W(l,r); t=2*r/c; o.append(dict(E=E,within=.6*r,time=t,watts=E/t,dens=E/c**2/(4/3*pi*(.6*r)**3)))
    return o
if __name__=='__main__':
    v='-v' in sys.argv; good=caught=0
    for f in CH:
        a,x=f(); b,_=f(True); good+=a; caught+=not b
        print(f.__name__,'ok  ' if a else 'FAIL','| broken copy','caught' if not b else 'NOT CAUGHT','|',f.__doc__)
        if v: print('     ',x)
    print('%d of %d; broken copies caught %d of %d'%(good,len(CH),caught,len(CH)))
    if v or '--tsv' in sys.argv:
        for i,d in enumerate(flash()): print('flash',i,{k:'%.3g'%z for k,z in d.items()})
        for k,nm,d in starts():
            print(k,nm)
            for i in (0,1): print('   ',i,' '.join('%s=%.3g'%z for z in d[i].items()))
        for w in (.3,.4,.5,.57,.7,1.): print('swallowed, best aim, w r/c=',w,[round(gam(s,s,w,2),3) for s in (0,.5,1)])
