"""lit_742.py -- item 742: the sums behind LITERATURE-742.md.
READ inputs: wall law of gr-qc/0702138 eq (1); ring-down of 2508.12989 tables 1-3; decay formula of hep-th/0108056.
ASSUMED: the record's sizes (BRIEF.md). Everything else exact. Run: python3 lit_742.py [--selftest]"""
import sys
from math import sqrt, log, pi
import sympy as sp

def L1_wall(t, ell):
    """Strength number L of gr-qc/0702138, Model I, for OUR plane (a=0, even on both sides).
    phi=(L/k)gd(2r/d) so d=2t; warp slope far off = 2L^2/(3d)=1/ell  ->  L^2=3t/ell."""
    return sqrt(3*t/ell)

def L1_check():
    r,d,L,k=sp.symbols('r d L k',positive=True)
    U=-(L**2/3)*sp.log(sp.cosh(2*r/d)); lam=-8*L**4/(3*d**2)
    s=sp.limit(sp.diff(U,r),r,sp.oo)                       # warp slope
    ok1=sp.simplify(-6*s**2-lam)==0                         # Lambda=-6/ell^2 in five dimensions, k=1
    y=sp.symbols('y',positive=True)
    phi=2*L/k*sp.atan(sp.tanh(y)); gd=L/k*2*sp.atan(sp.tanh(y))   # gd(2y)=2 atan(tanh y)
    ok2=abs(float((phi-L/k*sp.asin(sp.tanh(2*y))).subs({y:0.7,L:1,k:1})))<1e-12
    return ok1 and ok2 and sp.simplify(s+2*L**2/(3*d))==0

def L2_exponent(l, dim=5, kind='ours'):
    """test field at rest near a cold throat, x^g: g(g+1)=(AdS2 radius/sphere radius)^2 * l(l+dim-3)"""
    ratio={'ours':1.0,'rn':0.25,'sv':2.0}[kind]   # ours and rn: five dimensions; sv: four
    q=ratio*l*(l+dim-3)
    return (-1+sqrt(1+4*q))/2

def L3_adm():
    R,rh,a=sp.symbols('R r_h a',positive=True)
    h=(1-rh**2/R**2)*(1-a**2/R**2)
    mu=sp.limit((1-h)*R**2,R,sp.oo); Rs=sp.factor(sp.simplify(3/R**2*(2*(1-h)-R*sp.diff(h,R))))
    return sp.expand(mu), Rs

def L4_cool():
    """least sphere a held, hole glows: kappa=sqrt(mu-a^2)/mu; y=mu-a^2; loss ~T^5 (bulk) or T^4 (plane)"""
    x,mu,a=sp.symbols('x mu a',positive=True)
    f=1-mu/(x**2+a**2); k=sp.simplify(sp.diff(f,x).subs(x,sp.sqrt(mu-a**2))/2)
    return sp.simplify(k-sp.sqrt(mu-a**2)/mu)==0, sp.Rational(-1,1)/(sp.Rational(5,2)-1), sp.Rational(-1,1)/(2-1)

def L5_leap(rho):
    lp2=2.612e-70
    return rho**2/lp2      # l rho^2/G5 with G5=G l, hbar=c=1

def L6_warp():
    """flat planes of the right tension, same bulk everywhere: slope of log warp jumps by -2/ell at each, and must be
    +-1/ell in each gap. Two planes: start s, need s, s-2, s-4 all in {1,-1}"""
    return [s for s in (1,-1) if s-2 in (1,-1) and s-4 in (1,-1)], [s for s in (1,-1) if s-2 in (1,-1)]

def L8_cold(mut=False):
    """2608.02908 eq (21), 4D: f = 1 - 2M r^2/(r^3 + 32 M^3/27) has a double zero at 4M/3 for EVERY M.  By us, 5D:
    f = 1 - m r^2/(r^4 + m^2/4) = (r^2 - m/2)^2/(r^4 + m^2/4), cold at r^2 = m/2 for every m, and pulls as m far off"""
    r,M,m=sp.symbols('r M m',positive=True); c=sp.Rational(32,27) if not mut else 1
    f4=1-2*M*r**2/(r**3+c*M**3); f5=1-m*r**2/(r**4+m**2/4)
    cold=lambda f,at: sp.simplify(f.subs(r,at))==0 and sp.simplify(sp.diff(f,r).subs(r,at))==0
    far=sp.limit((1-f5)*r**2,r,sp.oo)==m and sp.limit((1-f4)*r,r,sp.oo)==2*M
    sq=sp.simplify(f5-(r**2-m/2)**2/(r**4+m**2/4))==0
    return bool(cold(f4,4*M/3) and cold(f5,sp.sqrt(m/2)) and far and sq)

def main():
    print("L8 a mouth with no glow at every weight, 4D and 5D:",L8_cold(),"; its room against an empty hole's:",
          round((2/3)**2,3),round(2**-1.5,3))
    print("L1 law check:",L1_check())
    for M,ell in ((2,8.24e-6),(52,8.24e-6),(2,0.667e-9)):
        t=1.97327e-19/M; print(f"L1 M={M} TeV ell={ell:g}: t={t:.2e} m, L={L1_wall(t,ell):.1e}")
    for k,d in (('ours',5),('rn',5),('sv',4)): print("L2",k,d,[round(L2_exponent(l,d,k),3) for l in (1,2,3)])
    w,Rs=L3_adm(); print("L3 weight (ADM) ~",w,"; 16 pi G5 times energy density =",Rs)
    print("L4 kappa ok, y~t^p, p bulk / plane:",*L4_cool())
    print("L5 exponent of a leap:",f"{L5_leap(8.5e-18):.1e} {L5_leap(2.1e-16):.1e}")
    print("L6 starts allowed for two planes / one plane:",*L6_warp())
    for n,w in (('scalar',.256094),('vector',.327523),('tensor',.357537)): print("L7",n,"1/e in clocks",round(1/w,2),
        "; down to 1e-6 in",round(6*log(10)/w,0))

def selftest():
    assert L1_check(); assert abs(L1_wall(1e-19,3e-19)-1)<1e-12
    assert abs(L2_exponent(2,5,'rn')-1)<1e-12 and abs(L2_exponent(2,4,'sv')-3)<1e-12
    mu,Rs=L3_adm(); rh,a,R=sp.symbols('r_h a R',positive=True)
    assert sp.simplify(mu-rh**2-a**2)==0 and sp.simplify(Rs-6*a**2*rh**2/R**6)==0
    ok,p,q=L4_cool(); assert ok and p==sp.Rational(-2,3) and q==-1
    assert L6_warp()==([],[1]); assert L8_cold() and not L8_cold(True)
    # mutants that must fail
    bad=0
    if abs(L2_exponent(2,5,'ours')-1)>1e-3: bad+=1                 # ours read as a charged hole
    if sp.simplify(mu-rh**2)!=0: bad+=1                            # weight taken as pull
    if [s for s in (1,-1) if s-2 in (1,-1) and s in (1,-1)]!=[]: bad+=1   # second plane forgotten
    assert bad==3; print("selftest ok, 4 mutants caught")
if __name__=='__main__': (selftest if '--selftest' in sys.argv else main)()
