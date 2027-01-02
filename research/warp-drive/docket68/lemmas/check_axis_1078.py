#!/usr/bin/env python3.11
"""check_axis_1078.py -- second reader of AXIS-1078.  Own code, nothing taken from the page's program.
  --selftest  k01 to k16      --mutants  one broken copy a check; each has to fail"""
import sys, math, itertools
from fractions import Fraction as F
import numpy as np, sympy as sp
from scipy import integrate, special
MUT=None
def m(k): return MUT==k
V={'1.1':(.4612,0),'1.2':(.651,0),'1.3':(1.21,0),'1.4':(2.845e-122,2),'2.1':(1.025e-17,1),'2.2':(2.017e-17,1),
 '2.3':(.2252,0),'2.4':(.04189,0),'2.5':(.003763,0),'2.6':(1.154,0),'2.7':(.307,0),'2.8':(.533,0),'2.9':(.0217,0),
 '2.10':(3.801,0),'3.1':(1.769e-22,1),'3.2':(3.85e-22,1),'3.3':(1.043e-19,1),'3.4':(7.609e-21,1),'3.5':(1.414e-17,1),
 '3.6':(3.429e-19,1),'4.1':(4.185e-23,1),'4.2':(8.191e-32,1),'4.3':(8.654e-21,1),'4.4':(7.187e-31,1),'4.5':(1.455e-19,1),'4.6':(4.113e-30,1)}
# ---- algebra on exact 6x6 tables
g=[-1,1,1,1,1,-1]
def J(a,b):
    M=sp.zeros(6); M[a,b]=g[b]; M[b,a]=-g[a]; return M
br=lambda a,b:a*b-b*a
P=[J(i,4)+J(i,5) for i in range(4)];K=[J(i,4)-J(i,5) for i in range(4)];D=-J(4,5);R=[J(a,b) for a,b in itertools.combinations(range(4),2)]
rk=lambda L:sp.Matrix([list(x) for x in L]).rank()
def span(L):
    L=list(L)
    while True:
        k=[]
        for x in L+[br(a,b) for a,b in itertools.combinations(L,2)]:
            if rk(k+[x])>len(k): k.append(x)
        if len(k)==rk(L): return len(k)
        L=k
def k01():
    ok=all(br(D,p)==p for p in P) and all(br(D,k)==-k for k in K) and all(br(D,r)==sp.zeros(6) for r in R)
    ok&=all(br(a,b)==sp.zeros(6) for a in P for b in P) and all(br(a,b)==sp.zeros(6) for a in K for b in K)
    ok&=all(br(K[i],P[i]) in (2*D,-2*D) for i in range(4))
    s=(span(P+R),span(P+R+[D]),span(P+R+[K[2]]),span(P+R+K+[D]))
    return ok and s==((10,11,15,15) if not m('k01') else (10,12,15,15)), f"brackets right; ten, +size, +one partner, all: {s}"
def k02():
    """flat sky, one way in, any pace e^A(y): f(x) = the part along y of a move. d_mu d_nu f e^(-2A) = A'' f eta_mn.
    On a trial f up to second order: a solution other than 0 only if A''=0 -> 15, else 10"""
    def count(Ayy):
        X=sp.symbols('t x y z'); c=sp.symbols('c0:15'); mon=[1,*X,*[a*b for a,b in itertools.combinations_with_replacement(X,2)]]
        f=sum(a*b for a,b in zip(c,mon)); e=sp.diag(-1,1,1,1); eq=[]
        for i in range(4):
            for j in range(4): eq+=sp.Poly(sp.expand(sp.diff(f,X[i],X[j])-Ayy*f*e[i,j]),*X).coeffs()
        return 10+15-sp.linear_eq_to_matrix(eq,c)[0].rank()
    s=(count(0),count(sp.Rational(-1,3)))
    return s==((15,10) if not m('k02') else (15,11)), f"moves with an even way, with an uneven one: {s}"
def k03():
    """four crossing sheets, pace 1/(1+y/l+sum z/a): a change of size about y=-l keeps the shape and the three other sheets"""
    y,l,a,la=sp.symbols('y l a la',positive=True); z=sp.symbols('z1:4',positive=True)
    W=lambda y,z:1/(1+y/l+sum(z)/a)
    moved=W(la*(y+l)-l,[la*q for q in z])*la
    if m('k03'): moved=W(la*(y+l)-l,[q for q in z])*la
    same=sp.simplify(moved-W(y,z))==0
    other=sp.simplify(W(la*y,[la*(z[0]+a)-a,la*z[1],la*z[2]])*la-W(y,z))==0
    lean=sp.simplify((1/l)/sp.sqrt(1/l**2+3/a**2)).subs({a:1,l:1})
    return same and other and lean==sp.Rational(1,2), "size is a motion along EACH of the four ways in, if only that way's own sheet is cut; off the sheets size falls fastest aslant (60 degrees from each, four alike)"
def k04():
    """several ways to go: W=e^s over a flat line phi; d_s + c d_phi - x d_x is a motion for every c: one measure, many ways"""
    s,x,ph,c,e=sp.symbols('s x phi c e',real=True)
    ds2=lambda s:sp.exp(2*s)+(s if m('k04') else 0)
    ok=sp.simplify(ds2(s+e)*sp.exp(-2*e)-ds2(s))==0   # phi -> phi + c e changes nothing in e^{2s}dx2+ds2+dphi2
    return ok, "the direction isn't one, the measure is"
def k05():
    """a smaller given: ONE change of size is a step.  pace e^(y+0.1 sin 2 pi y): y->y+1 is a motion, the way isn't even, room inward ends"""
    A=lambda y:y+.1*math.sin(2*math.pi*y)
    one=all(abs(A(y+1)-A(y)-1)<1e-12 for y in np.linspace(-3,3,50))
    half=max(abs(A(y+.5)-A(y)-.5) for y in np.linspace(-3,3,50))
    room=integrate.quad(lambda y:math.exp(-2*(y+.1*math.sin(2*math.pi*y))),0,40,limit=400)[0]
    return one and (half>.1 if not m('k05') else half<.1) and 0<room<1, f"one factor e is a motion, others aren't (off by {half:.2f}); room a side {room:.3f} l"
def k06():
    n=[sum(1 for v in V.values() if v[1]==p) for p in (1,2,0)]
    return n==([14,1,11] if not m('k06') else [15,1,10]) and len(V)==26, f"once, twice, not: {n}"
def S(t,j):
    if t==1: return (1,j%4+1)
    if t==2: return (2,j) if j<3 else (2,3+(j-3+1)%4) if j<7 else (2,7+(j-7+1)%4)
    return (7-t,(j+1)%6+1)
def k07():
    """Theorem 1 backwards with S alone: one free factor a loop"""
    X=[tuple(map(int,k.split('.'))) for k in V]; seen=set(); loops=[]
    for x in X:
        if x in seen: continue
        c=[]; 
        while x not in seen: seen.add(x); c.append(x); x=S(*x)
        loops.append(c)
    w=[c for c in loops if any(V[f'{t}.{j}'][1]==1 for t,j in c)]
    return sorted(map(len,loops))==[1,1,4,4,4,6,6] and len(loops)==(7 if not m('k07') else 1) and len(w)==4, f"{len(loops)} loops, {len(w)} of them hold weights, never one with another"
def dens(x): return 2/(math.pi**2*x*(special.j1(x)**2+special.y1(x)**2))
def pot(r): h=lambda w:dens(w/r)*math.exp(-w)/r*4/3; return integrate.quad(h,1e-9,1,limit=300)[0]+integrate.quad(h,1,45,limit=300)[0]
def push(r): h=lambda w:dens(w/r)*(1+w)*math.exp(-w)/r*4/3; return integrate.quad(h,1e-9,1,limit=300)[0]+integrate.quad(h,1,45,limit=300)[0]
def num(f): 
    a=f(1e-4)*1e-4; return f(3000.)*9e6/a**2
def k08():
    q,p=num(pot),num(push); w=9*math.pi**2/32 if not m('k08') else 3*math.pi**2/8
    return abs(q-3*math.pi**2/8)<.02 and abs(p-w)<.02, f"by the depth of the pull {q:.3f} (3 pi^2/8 = {3*math.pi**2/8:.3f}); by the push, which a balance weighs, {p:.3f} (9 pi^2/32 = {9*math.pi**2/32:.3f})"
def k09():
    r=[push(x/2)/push(x) for x in np.logspace(-2.5,2,16)]
    return min(r)>2 and max(r)<(4.001 if not m('k09') else 3), f"halving, by the push: {min(r):.3f} to {max(r):.3f}"
def k10():
    """places: only under hbar/lc; by the two measured splittings alone, normal and inverted order"""
    out=[]
    for l in (.667e-9,10.607e-6):
        cap=1.97327e-7/l*1e3; c=set()
        for m1 in np.linspace(0,40,400):
            a=math.sqrt(m1**2+76); b=math.sqrt(m1**2+76+2445); c.add(sum(x<cap for x in (m1,a,b)))
            i1=math.sqrt(m1**2+2520-76); i2=math.sqrt(m1**2+2520); c.add(sum(x<cap for x in (m1,i1,i2)))
        out.append((round(cap,1),sorted(c)))
    return out[0][1]==[3] and out[1][1]==([0,1,2] if not m('k10') else [2]), f"meV, how many neutrinos: {out}"
LP=1.616255e-35
def k11():
    """Higgs or README: floor with l>=10 r; does a way that bends steeply at the top and gently by us do better?"""
    N=2.5e28; x=2.017e-17; c=4*N*math.log(2)/(2*math.pi**2)
    floor=math.sqrt(1000*c)*LP/x; roof=52e-6*(.4*x*x/2.5)**(1/6)
    star=3300.                                  # most of l1/x^2, from the page's star: 2e17 x 7e-15 m x 3 pi/4
    even=-math.log((math.sqrt(1000*c)*LP/star)**(1/3))
    easing=-math.log((22.4*LP/star)**(1/3))
    return floor>1e6*roof and abs(even-18)<.6 and (27.5<easing<29 if not m('k11') else easing>38.4), f"even: under {roof:.1e}, over {floor:.1e} m, {even:.1f} steps; easing inward (asks stuff below nought) {easing:.1f}; never 38.4"
def k12():
    X=[tuple(map(int,k.split('.'))) for k in V]; le=lambda a,b:a[0]<=b[0] and a[1]<=b[1]
    u=sum(not le(a,b) and not le(b,a) for a,b in itertools.combinations(X,2))
    w=[x for x in X if V['%d.%d'%x][1]==1]; pr=[(a,b) for a in w for b in w if a!=b and le(a,b)]
    h=sum(V['%d.%d'%b][0]>V['%d.%d'%a][0] for a,b in pr)
    return (u,h,len(pr))==(111,30,74 if not m('k12') else 75), f"{u} of 325 without order; heavier up in {h} of {len(pr)}"
def k13():
    """a loose wave has a sharp weight and lies at no one place: its share between depth z and 2z doesn't die"""
    sh=lambda a:integrate.quad(lambda z:z*special.jv(2,z)**2,a,2*a,limit=800)[0]
    s=(sh(50.)/50,sh(200.)/200)
    return abs(s[0]-s[1])<.02 and (s[1]>.2 if not m('k13') else s[1]<.01), f"as much in each stretch, without end: {s[0]:.3f}, {s[1]:.3f}"
def k14():
    """in a sky that grows evenly a change of size of SPACE is a step in time: dt2 - e^(2Ht)dx2"""
    t,H,k=sp.symbols('t H k',positive=True)
    return sp.simplify(sp.exp(2*H*(t-sp.log(k)/H))*k**(3 if m('k14') else 2)-sp.exp(2*H*t))==0, "exact, in our own four"
def k15():
    """loose waves' start: (3/2)H squared over 3H2"""
    return F(9,4)/3==(F(3,4) if not m('k15') else 1), "3 : 4"
def k16():
    e=-math.log(V['4.1'][0]); d=-math.log(V['1.4'][0]/(8*math.pi))/4; h=-math.log(V['2.2'][0])
    return abs(e-51.5)<.05 and abs(h-38.4)<.06 and abs(d-70.8)<(.05 if not m('k16') else 1e-9), f"{e:.2f} {h:.2f} {d:.2f}"
CH=[globals()[f'k{i:02d}'] for i in range(1,17)]
if __name__=='__main__':
    if '--mutants' in sys.argv:
        miss=[]
        for f in CH:
            MUT=f.__name__
            if f()[0]: miss.append(MUT)
        print(len(CH)-len(miss),'of',len(CH),'caught; missed',miss); sys.exit(bool(miss))
    bad=0
    for f in CH:
        ok,t=f(); bad+=not ok; print(f.__name__,'ok ' if ok else 'BAD',t)
    print(len(CH)-bad,'of',len(CH),'ok'); sys.exit(bool(bad))
