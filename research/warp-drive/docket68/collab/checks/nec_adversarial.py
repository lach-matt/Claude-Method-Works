"""Adversarial near-hard / near-degenerate / badly scaled cases for the PR #9 pointwise NEC minimiser (issue #7, CW-033).
Run from the collaboration repo root at the PR head; 60-digit mpmath reference on the rescaled problem."""
import sys, math, random; sys.path.insert(0,"computational")
import mpmath as mp
from alcubierre_nec_minimization import minimize_eulerian_null_contraction as M
mp.mp.dps=60
def ref(t00,b,A):
    s=max(1e-300,max(abs(x) for r in A for x in r),max(abs(x) for x in b))
    return _ref(t00/s,[x/s for x in b],[[x/s for x in r] for r in A])*mp.mpf(s)
def _ref(t00,b,A):
    """High-precision reference: global min of q over the sphere via eigen + secular eq. in mpmath (with hard case)."""
    Am=mp.matrix([[mp.mpf(A[i][j]) for j in range(3)] for i in range(3)]); bm=mp.matrix([mp.mpf(x) for x in b])
    E,Q=mp.eigsy(Am); lam=[E[i] for i in range(3)]; order=sorted(range(3),key=lambda i:lam[i]); lam=[lam[i] for i in order]
    Q=mp.matrix([[Q[r,order[c]] for c in range(3)] for r in range(3)]); bp=[sum(Q[j,i]*bm[j] for j in range(3)) for i in range(3)]
    l0=lam[0]; cands=[]
    # regular root (if it exists below l0)
    f=lambda mu: sum(bp[i]**2/(lam[i]-mu)**2 for i in range(3))-1
    lo=l0-1-sum(abs(x) for x in bp); hi=l0
    if any(abs(bp[i])>0 for i in range(3) if lam[i]==l0) or True:
        try:
            for _ in range(400):
                mid=(lo+hi)/2
                if f(mid)>0: hi=mid
                else: lo=mid
            mu=(lo+hi)/2; npv=[-bp[i]/(lam[i]-mu) for i in range(3)]
            n=[sum(Q[i,j]*npv[j] for j in range(3)) for i in range(3)]; nn=mp.sqrt(sum(x*x for x in n)); n=[x/nn for x in n]
            cands.append(mp.mpf(t00)+2*sum(bm[i]*n[i] for i in range(3))+sum(n[i]*sum(Am[i,j]*n[j] for j in range(3)) for i in range(3)))
        except ZeroDivisionError: pass
    # hard-case candidate
    r2=sum(bp[i]**2/(lam[i]-l0)**2 for i in range(1,3) if lam[i]!=l0)
    if r2<=1:
        npv=[mp.sqrt(1-r2)]+[(-bp[i]/(lam[i]-l0) if lam[i]!=l0 else 0) for i in range(1,3)]
        n=[sum(Q[i,j]*npv[j] for j in range(3)) for i in range(3)]
        cands.append(mp.mpf(t00)+2*sum(bm[i]*n[i] for i in range(3))+sum(n[i]*sum(Am[i,j]*n[j] for j in range(3)) for i in range(3)))
    return min(cands)
def rot(seed):
    rng=random.Random(seed); a,b,c=(rng.uniform(0,2*math.pi) for _ in range(3))
    Rz=lambda t:[[math.cos(t),-math.sin(t),0],[math.sin(t),math.cos(t),0],[0,0,1]]; Rx=lambda t:[[1,0,0],[0,math.cos(t),-math.sin(t)],[0,math.sin(t),math.cos(t)]]
    mm=lambda X,Y:[[sum(X[i][k]*Y[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    return mm(mm(Rz(a),Rx(b)),Rz(c))
def conj(R,D): return [[sum(R[i][k]*D[k]*R[j][k] for k in range(3)) for j in range(3)] for i in range(3)]
def apply(R,v): return [sum(R[i][k]*v[k] for k in range(3)) for i in range(3)]
cases=[]
for k,eps in enumerate((1e-3,1e-6,1e-9,1e-12,1e-15,0.0)):      # near-hard: tiny lowest-eigenspace component, regular part of norm < 1
    R=rot(k); cases.append((f"near-hard eps={eps:g}",0.1,apply(R,[eps,0.3,0.2]),conj(R,[1.0,2.0,3.0])))
for k,gap in enumerate((1e-3,1e-8,1e-12,1e-15)):                 # near-degenerate lowest pair, b in the second vector only
    R=rot(10+k); cases.append((f"near-degenerate gap={gap:g}",0.0,apply(R,[0.0,0.2,0.1]),conj(R,[1.0,1.0+gap,4.0])))
for k,gap in enumerate((1e-6,1e-12)):                            # near-degenerate, b in the lowest vector
    R=rot(20+k); cases.append((f"near-degenerate gap={gap:g}, b low",0.0,apply(R,[0.2,0.0,0.1]),conj(R,[1.0,1.0+gap,4.0])))
R=rot(30); cases.append(("boundary hard: regular norm = 1",0.0,apply(R,[0.0,1.0,0.0]),conj(R,[1.0,2.0,5.0])))
for k,(sa,sb) in enumerate(((1e150,1e-150),(1e-150,1e150),(1e-200,1e-200),(1e200,1e100))):   # badly scaled A vs b
    R=rot(40+k); cases.append((f"scale A={sa:g} b={sb:g}",0.0,apply(R,[0.3*sb,-0.2*sb,0.1*sb]),conj(R,[-1.0*sa,0.5*sa,2.0*sa])))
R=rot(50); cases.append(("A spans 1e-100..1e100",0.0,apply(R,[1.0,1.0,1.0]),conj(R,[1e-100,1.0,1e100])))
R=rot(51); cases.append(("negative definite, tiny b",5.0,apply(R,[1e-20,0,0]),conj(R,[-3.0,-3.0,-1.0])))
R=rot(60); cases.append(("b spans 1e-150..1e150",0.0,apply(R,[1e150,1e-150,0.0]),conj(R,[1.0,2.0,3.0])))
R=rot(61); cases.append(("subnormal A and b",0.0,apply(R,[3e-320,1e-320,0.0]),conj(R,[-4e-320,1e-320,2e-320])))
R=rot(62); cases.append(("entries near max float",0.0,apply(R,[1e307,0.0,0.0]),conj(R,[-1e308,5e307,1e308])))
R=rot(63); cases.append(("t00 = 1e300, A,b O(1)",1e300,apply(R,[0.3,0.2,0.1]),conj(R,[1.0,2.0,3.0])))
bad=0
for name,t00,b,A in cases:
    try:
        r=M(t00,b,A); rv=ref(t00,b,A); scale=max(1e-300,max(abs(x) for row in A for x in row),max(abs(x) for x in b),abs(t00))
        err=float(abs(mp.mpf(r["minimum"])-rv))/scale
        flag="" if (r["certificate"] and err<1e-9) else "  <-- CHECK"; bad+= bool(flag)
        print(f"{name:38s} method={r['method']:9s} cert={r['certificate']!s:5s} rel.err={err:.1e} res={r['stationarity_residual']:.1e}{flag}")
    except Exception as e:
        bad+=1; print(f"{name:38s} EXCEPTION {type(e).__name__}: {e}")
print("cases needing attention:", bad)
