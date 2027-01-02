"""matter_run_1043.py -- the long sums under matter_1043.py --run (item 1043, part E): needs pyscf 2.15.1 and a few hours on one thread
All lengths in the place's own atom widths, energies in its own atom energies.  Each step saves what it has under WORK and can be taken up again;
`collect` gathers it into matter_1043_saved.tsv.  Run: matter_run_1043.py STEP ... (names at the end), or nothing for all, one after the other.
The names come from the record's table_998.py, read only."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import warnings; warnings.filterwarnings("ignore")
import ast, itertools, json, math, pickle, re, signal, sys, time
import numpy as np
from pyscf import gto, scf, dft, cc, mp, lib, fci
from pyscf.hessian import thermo
C0 = 137.035999084; A0 = .529177210903
T4 = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]) / 3 ** .5
rad = math.radians


# ---- shapes told by few numbers (widths, degrees), as far as their evenness goes
def h2(r): return "H H", [(0, 0, 0), (0, 0, r)]
def bent(z): return lambda r, a: (z + " H H", [(0, 0, 0), (0, r * math.sin(rad(a) / 2), r * math.cos(rad(a) / 2)), (0, -r * math.sin(rad(a) / 2), r * math.cos(rad(a) / 2))])
def nh3(r, a):
    """a: angle H-N-H"""
    s = math.sin(rad(a) / 2) * 2 / 3 ** .5; h = math.sqrt(max(0, 1 - s * s))
    return "N H H H", [(0, 0, 0)] + [(r * s * math.cos(k * 2 * math.pi / 3), r * s * math.sin(k * 2 * math.pi / 3), r * h) for k in range(3)]
def nh3up(r, b):
    """b: angle of each N-H over the flat, 0 is flat"""
    return "N H H H", [(0, 0, 0)] + [(r * math.cos(rad(b)) * math.cos(k * 2 * math.pi / 3), r * math.cos(rad(b)) * math.sin(k * 2 * math.pi / 3), r * math.sin(rad(b))) for k in range(3)]
def ch4(r): return "C H H H H", [(0, 0, 0)] + [tuple(r * v) for v in T4]
def h2o2(R, r, a, t):
    """t: the twist H-O-O-H; over nought for one hand, under it for the other"""
    s, c = math.sin(rad(a)), math.cos(rad(a)); u = rad(t) / 2
    return "O O H H", [(0, 0, -R / 2), (0, 0, R / 2), (r * s * math.cos(-u), r * s * math.sin(-u), -R / 2 + r * c), (r * s * math.cos(u), r * s * math.sin(u), R / 2 - r * c)]
def two(a, b): return lambda r: (a + " " + b, [(0, 0, 0), (0, 0, r)])
SHAPE = dict(H2=h2, H2O=bent("O"), NH3=nh3, CH4=ch4, H2O2=h2o2, H2S=bent("S"), HI=two("I", "H"), I2=two("I", "I"))


def mol(names, X, basis, charge=0, spin=0, unc=False, sym=False, nuc=None):
    b = {a: gto.uncontract(gto.basis.load(basis, a)) for a in set(names.split())} if unc else basis
    return gto.M(atom=[(a, tuple(p)) for a, p in zip(names.split(), X)], unit="B", basis=b, charge=charge, spin=spin, verbose=0, symmetry=sym, nucmod=nuc or {})


def field(m, xc="b3lyp", light=None, fit=False, old=None):
    """the mean field.  light: light's strength over ours (None: none at all, charges slow); xc None: Hartree and Fock"""
    lib.param.LIGHT_SPEED = C0 / light if light else C0
    f = (dft.KS(m).set(xc=xc) if xc else scf.HF(m))
    if fit: f = f.density_fit()
    if light: f = f.sfx2c1e()
    f.conv_tol = 1e-10; f.max_cycle = 150; f.kernel(old)
    if not f.converged: f = f.newton(); f.kernel()
    return f


def best(m, light=None, frozen=None):
    """coupled clusters with threes on a Hartree-Fock field"""
    f = field(m, None, light); n = frozen if frozen is not None else core(m)
    q = cc.CCSD(f, frozen=n or None); q.conv_tol = 1e-9; q.max_cycle = 100; q.kernel()
    return float(q.e_tot + q.ccsd_t())


def core(m):
    return sum(0 if z < 3 else 1 if z < 11 else 5 if z < 19 else 14 if z < 37 else 23 for z in m.atom_charges())


def rest(f, p0, step, curve=None, rounds=6):
    """where f(p) is least, by Newton on central slopes.  curve: second slopes from a cheaper sum (else worked out here)"""
    p = np.array(p0, float); h = np.array(step, float); n = len(p); memo = {}; U = np.eye(n) * h; H = None if curve is None else np.outer(h, h) * np.array(curve)

    def g(q):
        k = tuple(np.round(q, 10))
        if k not in memo: memo[k] = f(*q)
        return memo[k]
    for it in range(rounds):
        e0 = g(p); ab = [(g(p + u), g(p - u)) for u in U]; G = np.array([(a - b) / 2 for a, b in ab])
        if H is None:
            H = np.diag([a + b - 2 * e0 for a, b in ab])
            for i, j in itertools.combinations(range(n), 2): H[i, j] = H[j, i] = (g(p + U[i] + U[j]) - g(p + U[i] - U[j]) - g(p - U[i] + U[j]) + g(p - U[i] - U[j])) / 4
        w, V = np.linalg.eigh(H); w = np.maximum(abs(w), 1e-7); d = -V @ ((V.T @ G) / w); d = np.clip(d, -4, 4); p = p + d * h
        if np.abs(d).max() < 3e-2: break
    return p, e0 + G @ d / 2, H / np.outer(h, h)


def sink(names, X, e_and_g, most=.25, tol=3e-4, steps=200):
    """let go at X: BFGS with short steps, so that it stays in the hollow where it was set free.  Gives X, energy, steps"""
    X = np.array(X, float); n = X.size; H = np.eye(n) * 1.5; e, g = e_and_g(X); g = g.ravel()
    for k in range(steps):
        d = -H @ g; top = np.abs(d).max(); d *= min(1, most / (top + 1e-15))
        if d @ g > 0: H = np.eye(n) * 1.0; d = -g; d *= min(1, most / (np.abs(d).max() + 1e-15))
        Y = X + d.reshape(X.shape); e2, g2 = e_and_g(Y); g2 = g2.ravel()
        if e2 > e + 1e-7:                                            # too far: a shorter step, and begin the curvature anew
            most = max(most / 2, 1e-3); H = np.eye(n) * .7
            if most < 2e-3: return X, e, k
            continue
        s, y = d, g2 - g; sy = s @ y
        if sy > 1e-10: r = 1 / sy; I = np.eye(n); H = (I - r * np.outer(s, y)) @ H @ (I - r * np.outer(y, s)) + r * np.outer(s, s)
        X, e, g = Y, e2, g2; most = min(most * 1.1, .3)
        if np.abs(g).max() < tol: return X, e, k + 1
    return X, e, steps


def pull(names, basis, xc="b3lyp", light=None, charge=0, fit=False, unc=False, keep=None):
    """energy and its slopes"""
    last = [None]

    def f(X):
        m = mol(names, X, basis, charge, 0, unc); q = field(m, xc, light, fit, None); g = q.nuc_grad_method(); g.verbose = 0
        if xc: g.grid_response = True
        return float(q.e_tot), g.kernel()
    return f


def swings(names, X, basis, xc, light=None, mass=None, unc=False):
    """smooth shaking: waves per cm by our own rule (electron's weight ours), the swings, the second slopes, the dipole in e x width"""
    m = mol(names, X, basis, unc=unc); q = field(m, xc, light); h = q.Hessian(); h.verbose = 0; H = h.kernel()
    return H, np.array(q.dip_moment(unit="AU", verbose=0))


EMU = 1822.888486; CM = 219474.63136
WEIGHT = dict(H=1.00782503, D=2.01410178, C=12.0, N=14.0030740, O=15.9949146, F=18.9984032, S=31.9720707, Cl=34.9688527, Br=78.9183376, I=126.904472)


def waves(names, X, H, weight=None, mu=1.0):
    """harmonic waves in 1/cm of the place's own energy unit: root of the slopes over the cores' weights beside the electron's"""
    w = np.array([(weight or WEIGHT)[a] for a in names.split()]) * EMU / mu; n = len(w); F = H.transpose(0, 2, 1, 3).reshape(3 * n, 3 * n)
    s = np.repeat(w ** -.5, 3); F = F * np.outer(s, s); X = np.array(X, float); c = X - (w[:, None] * X).sum(0) / w.sum()
    B = [np.tile(np.eye(3)[k], n) / s for k in range(3)] + [np.cross(np.eye(3)[k], c).ravel() / s for k in range(3)]
    U, S, _ = np.linalg.svd(np.array(B).T, full_matrices=True); k = (S > 1e-6 * S[0]).sum(); Q = U[:, k:]
    v, L = np.linalg.eigh(Q.T @ F @ Q); return np.sign(v) * np.sqrt(abs(v)) * CM, (Q @ L) * s[:, None]


WORK = os.environ.get("WORK1043", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tmp", "")); HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
for _d in (HERE, "/home/user/Claude-Method-Works/research/warp-drive/docket68/lemmas"):
    if os.path.exists(os.path.join(_d, "table_998.py")): sys.path.insert(0, _d); break


def _names():
    """the record's table, and a thing's name by it"""
    import types
    import table_998 as T, code_939 as K
    WIDE = 10 ** 6

    def drawing(names, X): return T.Drawing([T.NUM[a] for a in names.split()], [[round(WIDE * float(c)) for c in p] for p in X], WIDE)

    def name(names, X):
        """the string, or why there is none"""
        try: return T.string(drawing(names, X))
        except T.OnWall as e: return "WALL"
        except NotImplementedError: return "STOPS"

    def joined(names, X):
        """who is joined to whom, and the ties"""
        G = T.joins(drawing(names, X))[0]; return G.strong, G.ties

    def piece(names, X):
        """the same thing for the record's short code: atoms, joins, hands at four arms"""
        D = drawing(names, X); W = T.words_of(D); p = K.Piece(); p.Z = list(D.Z); p.strong = list(W.G.strong); p.weak = list(W.G.ties)
        p.hand = {v: tuple(W.hand[v]) for v, sort, _ in W.G.hands if sort == "4"}
        return p

    def bits(names, X):
        p = piece(names, X); b, order = K.write(p); q = K.read(b); assert K.same(p, q, order); return len(b)

    return types.SimpleNamespace(T=T, K=K, name=name, joined=joined, bits=bits)


def step_home():
    """home, light things: resting shapes by two methods, shaking by two, dipoles"""
    OUT=WORK+'home.txt'
    def say(*a):
        print(*a,flush=True); open(OUT,'a').write(' '.join(map(str,a))+'\n')
    P0=dict(H2=([1.4],[.05]),H2O=([1.81,104.5],[.03,2.]),NH3=([1.915,106.5],[.03,2.]),CH4=([2.055],[.03]),H2O2=([2.75,1.82,100.,113.],[.03,.03,2.,8.]),H2S=([2.53,92.3],[.04,2.]))
    show=lambda q:[round(float(v),5) for v in q]
    for k,(p,h) in P0.items():
        t=time.time(); b='def2-tzvpp'
        q,e,H=rest(lambda *a:float(field(mol(*SHAPE[k](*a),b)).e_tot),p,h); say(k,'rest','B3LYP/def2-TZVPP',show(q),e,round(time.time()-t,1))
        n,X=SHAPE[k](*q); F,d=swings(n,X,b,'b3lyp'); w,_=waves(n,X,F); say(k,'waves','B3LYP/def2-TZVPP',show(w),'dip',round(float(np.linalg.norm(d)),5),round(time.time()-t,1))
        q2,e,_=rest(lambda *a:float(field(mol(*SHAPE[k](*a),'cc-pvtz'),'pbe0').e_tot),q,h,H); say(k,'rest','PBE0/cc-pVTZ',show(q2),e)
        n,X=SHAPE[k](*q2); F,d=swings(n,X,'cc-pvtz','pbe0'); w,_=waves(n,X,F); say(k,'waves','PBE0/cc-pVTZ',show(w),'dip',round(float(np.linalg.norm(d)),5),round(time.time()-t,1))
        q3,e,_=rest(lambda *a:best(mol(*SHAPE[k](*a),'cc-pvtz')),q,h,H,rounds=3); say(k,'rest','CCSD(T)/cc-pVTZ',show(q3),e,round(time.time()-t,1))


def step_home2():
    """home, light things: resting shapes by two methods, shaking by two, dipoles"""
    OUT=WORK+'home.txt'
    def say(*a):
        print(*a,flush=True); open(OUT,'a').write(' '.join(map(str,a))+'\n')
    P0=dict(H2=([1.4],[.05]),H2O=([1.81,104.5],[.03,2.]),NH3=([1.915,106.5],[.03,2.]),CH4=([2.055],[.03]),H2O2=([2.75,1.82,100.,113.],[.03,.03,2.,8.]),H2S=([2.53,92.3],[.04,2.]))
    show=lambda q:[round(float(v),5) for v in q]
    for k,(p,h) in P0.items():
        if k not in('H2O2','H2S'): continue
        t=time.time(); b='def2-tzvpp'
        if k=='H2O2':
            q=np.array([2.74102,1.82528,100.59545,115.13704]); _,_,H=rest(lambda *a:float(field(mol(*SHAPE[k](*a),'def2-svp')).e_tot),q,h,rounds=1)
            q3,e,_=rest(lambda *a:best(mol(*SHAPE[k](*a),'cc-pvtz')),q,h,H,rounds=1); say(k,'rest','CCSD(T)/cc-pVTZ',show(q3),e,round(time.time()-t,1)); continue
        q,e,H=rest(lambda *a:float(field(mol(*SHAPE[k](*a),b)).e_tot),p,h); say(k,'rest','B3LYP/def2-TZVPP',show(q),e,round(time.time()-t,1))
        n,X=SHAPE[k](*q); F,d=swings(n,X,b,'b3lyp'); w,_=waves(n,X,F); say(k,'waves','B3LYP/def2-TZVPP',show(w),'dip',round(float(np.linalg.norm(d)),5),round(time.time()-t,1))
        q2,e,_=rest(lambda *a:float(field(mol(*SHAPE[k](*a),'cc-pvtz'),'pbe0').e_tot),q,h,H); say(k,'rest','PBE0/cc-pVTZ',show(q2),e)
        n,X=SHAPE[k](*q2); F,d=swings(n,X,'cc-pvtz','pbe0'); w,_=waves(n,X,F); say(k,'waves','PBE0/cc-pVTZ',show(w),'dip',round(float(np.linalg.norm(d)),5),round(time.time()-t,1))
        q3,e,_=rest(lambda *a:best(mol(*SHAPE[k](*a),'cc-pvtz')),q,h,H,rounds=1 if k=='H2O2' else 3); say(k,'rest','CCSD(T)/cc-pVTZ',show(q3),e,round(time.time()-t,1))


def step_h2():
    """hydrogen's join, both electrons in full, from near to far"""
    OUT=WORK+'h2.txt'
    def say(*a): print(*a,flush=True); open(OUT,'a').write(' '.join(map(str,a))+'\n')
    for b in ('aug-cc-pvqz','cc-pvtz'):
        say(b,'atom',scf.UHF(gto.M(atom='H',basis=b,spin=1,verbose=0)).run(conv_tol=1e-12).e_tot)
        for r in (.4,.5,.6,.7,.8,.9,1.,1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,2.,2.2,2.4,2.6,2.8,3.,3.3,3.6,4.,4.5,5.,6.,7.,8.5,10.):
            t=time.time(); m=mol(*h2(r),b); f=scf.RHF(m).run(conv_tol=1e-11); q=cc.CCSD(f); q.conv_tol=1e-10; q.conv_tol_normt=1e-7; q.max_cycle=200; q.kernel()
            if q.converged: e=q.e_tot; how='ccsd, which is all there is for two'
            else: how='full'; h=f.mo_coeff.T@f.get_hcore()@f.mo_coeff; e,_=fci.direct_spin0.kernel(h,ao2mo.kernel(m,f.mo_coeff),h.shape[0],2); e+=m.energy_nuc()
            say(b,r,'%.10f'%e,how.split(',')[0],round(time.time()-t,1))


def step_flip():
    """ammonia turned inside out, peroxide's turn: the ridge told point by point, by coupled clusters on shapes relaxed by a cheaper sum"""
    OUT=WORK+'flip.txt'
    def say(*a): print(*a,flush=True); open(OUT,'a').write(' '.join(map(str,a))+'\n')
    b0='aug-cc-pvtz'
    for b in (0,4,8,12,16,20,22.5,25,29,34):
        t=time.time(); f=lambda r:float(field(mol(*nh3up(r,b),'def2-tzvpp')).e_tot)
        q,e,_=rest(f,[1.90],[.04]); r=float(q[0]); m=mol(*nh3up(r,b),b0); say('NH3',b,round(r,5),'B3LYP/def2-TZVPP',e,'CCSD(T)/aug-cc-pVTZ',best(m),'CCSD(T)/cc-pVTZ',best(mol(*nh3up(r,b),'cc-pvtz')),round(time.time()-t,1))
    p=[2.75,1.82,100.]; H=None
    for tw in (180,160,140,122,110,95,75,50,25,0):
        t=time.time(); f=lambda R,r,a:float(field(mol(*h2o2(R,r,a,tw),'def2-tzvpp')).e_tot)
        q,e,H=rest(f,p,[.03,.03,2.],H); p=q; m=mol(*h2o2(*q,tw),'cc-pvtz'); say('H2O2',tw,[round(float(v),5) for v in q],'B3LYP/def2-TZVPP',e,'CCSD(T)/cc-pVTZ',best(m),round(time.time()-t,1))


def step_ala():
    """alanine, one hand and the other: rest, shaking, and how wrong a drawing may be"""
    N=_names()
    OUT=WORK+'ala.txt'
    def say(*a): print(*a,flush=True); open(OUT,'a').write('\t'.join(map(str,a))+'\n')
    NM='N C C O O C H H H H H H H'
    # places in angstrom, a rough drawing by hand of the lowest lie: N-H2 leaning on C=O, the acid's H on the side of =O
    S=[(-1.25,1.05,-.25),(-.55,-.20,.05),(.92,.05,.0),(1.43,1.13,.10),(1.62,-1.10,-.10),(-1.0,-1.30,-.93),(-1.05,1.75,.45),(-1.0,1.42,-1.15),(-.78,-.50,1.08),(2.56,-.85,-.10),(-.50,-2.23,-.70),(-2.07,-1.47,-.83),(-.78,-1.05,-1.97)]
    X=np.array(S)/A0
    def g(b,xc): 
        def f(X):
            m=gto.M(atom=[(a,tuple(p)) for a,p in zip(NM.split(),X)],unit='B',basis=b,verbose=0); q=(dft.RKS(m).set(xc=xc) if xc else scf.RHF(m)).density_fit(); q.conv_tol=1e-9; q.kernel(); d=q.nuc_grad_method(); d.verbose=0
            if xc: d.grid_response=True
            return float(q.e_tot),d.kernel()
        return f
    def tell(t,X):
        d=lambda i,j:round(float(np.linalg.norm(X[i]-X[j]))*A0,4)
        def a(i,j,k): u,v=X[i]-X[j],X[k]-X[j]; return round(math.degrees(math.acos(u@v/np.linalg.norm(u)/np.linalg.norm(v))),2)
        say(t,'N-Ca',d(0,1),'Ca-C',d(1,2),'C=O',d(2,3),'C-O',d(2,4),'Ca-Cb',d(1,5),'O-H',d(4,9),'N-Ca-C',a(0,1,2),'O=C-O',a(3,2,4),'Cb-Ca-C',a(5,1,2),'name',N.name(NM,X),'mirror',N.name(NM,X*[1,1,-1]))
    t=time.time(); X,e,st=sink(NM,X,g('3-21g',None)); tell('HF/3-21G %d %.0f s'%(st,time.time()-t),X)
    t=time.time(); Y,e,st=sink(NM,X,g('6-31g**','b3lyp')); tell('B3LYP/6-31G** %.6f %d %.0f s'%(e,st,time.time()-t),Y)
    Z,e2,st=sink(NM,Y*[1,1,-1],g('6-31g**','b3lyp'),steps=3); tell('the other hand %.6f'%e2,Z)
    np.savez(OUT[:-3]+'npz',quick=X,b3=Y)


def step_iodine():
    """iodine: joins at five strengths of light, spins' pull left out and put in, two sets of functions; and one with coupled clusters"""
    OUT=WORK+'iodine.txt'
    done=set(l.split(' = ')[0] for l in open(OUT)) if os.path.exists(OUT) else set()
    VAL={l.split(' = ')[0]:float(l.split(' = ')[1]) for l in open(OUT)} if os.path.exists(OUT) else {}
    def keep(k,f):
        if k not in VAL:
            t=time.time(); VAL[k]=float(f()); open(OUT,'a').write('%s = %.10f\n'%(k,VAL[k])); print(k,VAL[k],round(time.time()-t,1),flush=True)
        return VAL[k]
    def prim(name,a,most): return [s for s in gto.uncontract(gto.basis.load(name,a)) if s[0]<=most]
    SETS=dict(A=dict(I=prim('anorcc','I',3),H=prim('anorcc','H',2)),B=dict(I=prim('dyall-v3z','I',3)+[[3,[.18,1.]]],H=prim('dyall-v3z','H',2)))
    SETS['L']=SETS['A']      # the same functions, another field: L is B3LYP, A and B are PBE0
    SETS['S']=dict(I=prim('dyall-v2z','I',2)+[[3,[.3,1.]]],H=prim('dyall-v2z','H',1))      # smaller, for what the spins' pull changes
    def M(names,X,s,spin=0): return gto.M(atom=[(a,tuple(p)) for a,p in zip(names.split(),X)],unit='B',basis=SETS[s],spin=spin,verbose=0)
    def energy(names,X,s,light,so):
        xc='b3lyp' if s=='L' else 'pbe0'
        lib.param.LIGHT_SPEED=C0/light if light else C0
        spin=sum(gto.charge(a) for a in names.split())%2; m=M(names,X,s,spin)
        if so: f=dft.GKS(m).density_fit().set(xc=xc).x2c1e()
        else:
            f=dft.KS(m).density_fit().set(xc=xc)
            if light: f=f.sfx2c1e()
        f.grids.level=3; f.conv_tol=1e-9; f.max_cycle=100
        if so and spin: f.init_guess='atom'
        f.kernel()
        if not f.converged: f.conv_tol=1e-8; f.max_cycle=300; f.level_shift=.3; f.kernel()
        return f.e_tot
    R=dict(HI=[2.85,2.95,3.04,3.13,3.25],I2=[4.85,4.95,5.05,5.15,5.30])
    NM=dict(HI='I H',I2='I I')
    MID=dict(HI=[2.85,3.04,3.25],I2=[4.85,5.05,5.30])
    for s,so,lights in (('A',0,(1,.3,.65,1.25)),('S',0,(1,.3,1.25)),('S',1,(1,.3,1.25))):
        for light in lights:
            keep('I %s so%d %s'%(s,so,light),lambda:energy('I',[(0,0,0)],s,light,so))
            if not so: keep('H %s so0 %s'%(s,light),lambda:energy('H',[(0,0,0)],s,light,0))
            for k in ('HI','I2'):
                for r in (MID if s=='S' else R)[k]: keep('%s %s so%d %s %.2f'%(k,s,so,light,r),lambda:energy(NM[k],[(0,0,0),(0,0,r)],s,light,so))


def step_light():
    """what light's strength does to light things: how far the resting place moves, and the stiffness there"""
    OUT=WORK+'light.txt'
    def say(*a): print(*a,flush=True); open(OUT,'a').write(' '.join(map(str,a))+'\n')
    P0=dict(H2=([1.4],[.08]),H2O=([1.81,104.5],[.05,4.]),NH3=([1.915,106.5],[.05,4.]),CH4=([2.055],[.06]),H2O2=([2.75,1.82,100.,113.],[.06,.05,4.,12.]),H2S=([2.53,92.3],[.06,4.]))
    for xc,b in ((None,'cc-pvtz'),):
        for k,(p,h) in P0.items():
            if xc and k not in('H2O','NH3'): continue
            t=time.time(); n=len(p); U=np.eye(n)*np.array(h)
            E0=lambda light,a: field(mol(*SHAPE[k](*a),b,unc=True),xc,light).e_tot
            q,e,H=rest(lambda *a:float(E0(None,a)),p,np.array(h)/1.5); q=np.array(q)
            base=E0(None,q); AB0=[(E0(None,q+u),E0(None,q-u)) for u in U]
            for light in (.3,.65,1.,1.25):
                c=E0(light,q); AB=[(E0(light,q+u),E0(light,q-u)) for u in U]
                G=np.array([((a-a0)-(d-d0))/2/s for (a,d),(a0,d0),s in zip(AB,AB0,h)]); K=np.array([((a-a0)+(d-d0)-2*(c-base))/s/s for (a,d),(a0,d0),s in zip(AB,AB0,h)])
                say(k,'light',light,xc or 'HF',b,'rest',[round(float(v),5) for v in q],'moved',['%.3e'%v for v in -np.linalg.solve(H,G)],'slope2',['%.5e'%v for v in np.diag(H)],'its change',['%.3e'%v for v in K],round(time.time()-t,1))


def step_an():
    """a(n): an electron of half a step.  Exact: {Z} with electrons of -1/2 is {2Z} with ours, all lengths 4 times, energies 1/16.  So each list is run with doubled cores"""
    N=_names()
    OUT=WORK+'an.txt'
    def say(*a): print(*a,flush=True); open(OUT,'a').write('\t'.join(map(str,a))+'\n')
    P=json.load(open(WORK+'rest_b3.json'))
    TW=dict(H='He',C='Mg',N='Si',O='S',S='Ge')
    def f(nm,spin=0):
        def g(X):
            m=gto.M(atom=[(a,tuple(p)) for a,p in zip(nm.split(),X)],unit='B',basis='def2-svp',spin=spin,verbose=0); q=dft.KS(m).set(xc='pbe0'); q.conv_tol=1e-9; q.max_cycle=100; q.kernel()
            if not q.converged: q=q.newton(); q.kernel()
            d=q.nuc_grad_method(); d.verbose=0; return float(q.e_tot),d.kernel()
        return g
    def one(z): 
        m=gto.M(atom=z,basis='def2-svp',spin=gto.charge(z)%2 if z not in('S','Si','Ge') else 2,verbose=0); return float(dft.UKS(m).set(xc='pbe0').run(conv_tol=1e-9).e_tot)
    AT={z:one(z) for z in ('He','Mg','Si','S','Ge')}
    LIST={k:SHAPE[k](*P[k]) for k in ('H2','H2O','NH3','CH4','H2O2','H2S')}
    LIST.update(N2=('N N',[(0,0,0),(0,0,2.08)]),O2=('O O',[(0,0,0),(0,0,2.28)]),CO=('C O',[(0,0,0),(0,0,2.13)]),CO2=('O C O',[(0,0,-2.2),(0,0,0),(0,0,2.2)]))
    for k,(nm,X) in LIST.items():
        t=time.time(); d=' '.join(TW[a] for a in nm.split()); X=np.array(X,float)*(1.75 if k in('N2','O2','CO','CO2') else 1.45); spin=2 if k in('O2','N2') else 0
        if k=='CO2': X=X+np.random.default_rng(1).normal(0,.1,X.shape)
        Y,e,st=sink(d,X,f(d,spin),most=.3,steps=70); D=np.sqrt(((Y[:,None]-Y[None])**2).sum(-1)); pairs=[(nm.split()[i]+nm.split()[j],round(float(D[i,j]),3)) for i in range(len(Y)) for j in range(i)]
        say(k,d,'electrons',sum(gto.charge(a) for a in d.split()),'over its atoms apart, hartree',round(e-sum(AT[a] for a in d.split()),5),'steps',st,'lengths',pairs,'joined by the table',[tuple(x) for x in N.joined(nm,Y)[0]],'s',round(time.time()-t))


def step_round():
    """from the list to places, let go there, named again; how wrong the drawing may be"""
    N=_names()
    OUT=WORK+'round.txt'
    done={tuple(l.split('\t')[:3]) for l in open(OUT)} if os.path.exists(OUT) else set()
    P=json.load(open(WORK+'rest_b3.json'))
    def quick(nm):
        b='6-31g**'
        if 'I' in nm.split(): b={'I':'3-21g','H':'6-31g**'}
        def f(X):
            m=gto.M(atom=[(a,tuple(p)) for a,p in zip(nm.split(),X)],unit='B',basis=b,verbose=0); q=scf.RHF(m); q.conv_tol=1e-9; q.max_cycle=80; q.kernel()
            if not q.converged: q=q.newton(); q.kernel()
            g=q.nuc_grad_method(); g.verbose=0; return float(q.e_tot),g.kernel()
        return f
    def near(X):
        X=np.array(X); d=np.sqrt(((X[:,None]-X[None])**2).sum(-1)); return d[np.triu_indices(len(X),1)].min()
    class Late(Exception): pass
    def late(*a): raise Late()
    signal.signal(signal.SIGALRM,late)
    for k in ('H2O','H2O2','NH3','CH4','H2S'):
        nm,X0=SHAPE[k](*P[k]); X0=np.array(X0,float); f=quick(nm); X1,e1,_=sink(nm,X0,f); S0=N.name(nm,X1); J0=N.joined(nm,X1)[0]; M0=N.name(nm,X1*[1,1,-1]) 
        if (k,'list','0') not in done:
            D=N.T.draw(S0); Y=np.array(D.X,float)/D.width; order=[N.T.SYM[z] for z in D.Z]; Z,e,st=sink(' '.join(order),Y,f if order==nm.split() else quick(' '.join(order)))
            s=N.name(' '.join(order),Z); open(OUT,'a').write('\t'.join(map(str,(k,'list',0,int(s==S0),int(s in(S0,M0)),round(e-e1,6),st,len(S0),N.bits(nm,X1))))+'\n')
        rnd=np.random.default_rng(1043)
        for off in (.5,.8,1.1,1.5,2.0,'thrown'):
            for i in range(8):
                if off=='thrown':
                    while True:
                        X=rnd.normal(0,1,(len(X0),3)); X=X/np.linalg.norm(X,axis=1)[:,None]*3.0*rnd.random((len(X0),1))**(1/3)
                        if near(X)>1.0: break
                else:
                    while True:
                        X=X1+rnd.normal(0,off/3**.5,X1.shape)            # off: how far each atom is off, root of the mean square
                        if near(X)>.6: break
                if (k,str(off),str(i)) in done: continue
                t=time.time()
                try: signal.alarm(90); e0=f(X)[0]; Z,e,st=sink(nm,X,f); signal.alarm(0); s=N.name(nm,Z); J=N.joined(nm,Z)[0]
                except (Late,Exception) as ex: signal.alarm(0); e0=e=float('nan'); s='-'; J=None; st=-1
                lab=[sorted(tuple(sorted(x)) for x in q) for q in (J0,J or [])]
                open(OUT,'a').write('\t'.join(map(str,(k,off,i,int(s==S0),int(s in(S0,M0)),round(e-e1,6),st,round(e0-e1,5),int(lab[0]==lab[1]),round(time.time()-t,1))))+'\n')
        print(k,'done',flush=True)


def step_cores():
    """the cores aren't at rest while the electrons settle: the first share of that, on Hartree-Fock, from overlaps"""
    OUT=WORK+'cores.txt'
    def say(*a): print(*a,flush=True); open(OUT,'a').write(' '.join(map(str,a))+'\n')
    def occ(names,X,b): 
        m=mol(names,X,b); f=scf.HF(m); f.conv_tol=1e-13; f.conv_tol_grad=1e-8; f.kernel(); return m,f.mo_coeff[:,f.mo_occ>0],f
    def unrest(names,X,b,d=2e-3):
        """for each core: sum over the three ways of <d/dX|d/dX> of the electrons' whole state"""
        X=np.array(X,float); out=[]
        for a in range(len(X)):
            s=0
            for k in range(3):
                Y=X.copy(); Y[a,k]+=d; m1,c1,f1=occ(names,Y,b); Y[a,k]-=2*d; m2,c2,f2=occ(names,Y,b)
                o=c1.T@gto.intor_cross('int1e_ovlp',m1,m2)@c2; s+=(1-abs(np.linalg.det(o))**2)/(2*d*d)
            out.append(s)
        return np.array(out)
    def hatom(b,d=2e-3):
        m1=gto.M(atom=[('H',(d,0,0))],unit='B',basis=b,spin=1,verbose=0); m2=gto.M(atom=[('H',(-d,0,0))],unit='B',basis=b,spin=1,verbose=0)
        c=[]
        for m in (m1,m2): f=scf.UHF(m).run(conv_tol=1e-13); c.append(f.mo_coeff[0][:,:1])
        return 3*(1-abs((c[0].T@gto.intor_cross('int1e_ovlp',m1,m2)@c[1])[0,0]))/(2*d*d)
    say('H atom',hatom('cc-pvtz'),'should be 1')
    P=json.load(open(WORK+'rest_b3.json')); ST=dict(H2=[.1],H2O=[.08,5.],NH3=[.08,5.],CH4=[.08],H2O2=[.1,.08,5.,15.],H2S=[.1,5.])
    for k in ('H2','H2O','H2S','NH3','CH4','H2O2'):
        t=time.time(); p=np.array(P[k]); b='cc-pvtz' if k in ('H2','H2O') else 'def2-svp'; U=np.eye(len(p))*ST[k]
        say(k,b,'at rest',[float('%.6f'%v) for v in unrest(*SHAPE[k](*p),b)])
        for i,u in enumerate(U): say(k,b,'along',i,ST[k][i],[float('%.7f'%v) for v in (unrest(*SHAPE[k](*(p+u)),b)-unrest(*SHAPE[k](*(p-u)),b))/2/ST[k][i]],round(time.time()-t,1))


def step_break():
    """the strength of one join: what comes apart, each part at rest"""
    OUT=WORK+'break.txt'
    done={l.split(' = ')[0] for l in open(OUT)} if os.path.exists(OUT) else set()
    def say(k,f):
        if k in done: return
        t=time.time(); v=f(); open(OUT,'a').write('%s = %.9f\n'%(k,v)); print(k,v,round(time.time()-t,1),flush=True)
    def ub(names,X,b,spin):
        m=mol(names,X,b,spin=spin); f=scf.UHF(m); f.conv_tol=1e-10; f.kernel()
        if m.nelectron==1: return f.e_tot
        q=cc.UCCSD(f,frozen=core(m) or None); q.conv_tol=1e-8; q.max_cycle=100; q.kernel(); return q.e_tot+(q.ccsd_t() if m.nelectron-2*core(m)>2 else 0)
    def planar(r): return 'C H H H',[(0,0,0)]+[(r*math.cos(k*2*math.pi/3),r*math.sin(k*2*math.pi/3),0) for k in range(3)]
    def pyr(r,b): return nh3up(r,b)
    a=1/A0
    WH=dict(H2=h2(1.4010),H2O=SHAPE['H2O'](.9575*a,104.5),NH3=nh3(1.0118*a,106.7),CH4=ch4(1.0865*a),H2O2=h2o2(1.453*a,.9627*a,99.9,112.5),H2S=SHAPE['H2S'](1.336*a,92.1))
    PT=dict(H=('H',[(0,0,0)],1),OH=('O H',[(0,0,0),(0,0,.9697*a)],1),NH2=(*bent('N')(1.0245*a,103.3),1),CH3=(*planar(1.0767*a),1),SH=('S H',[(0,0,0),(0,0,1.3409*a)],1))
    for b in ('cc-pvtz',):
        for k,v in PT.items(): say('part %s %s'%(k,b),lambda:ub(v[0],v[1],b,v[2]))
        for k,v in WH.items():
            say('whole %s %s'%(k,b),lambda:best(mol(*v,b)))
    # the smooth shaking of whole and parts, to take the lowest level off
    for k,v in PT.items():
        if k=='H': continue
        def w(v=v):
            m=mol(v[0],v[1],'def2-tzvpp',spin=v[2]); f=dft.UKS(m).set(xc='b3lyp').run(conv_tol=1e-10); h=f.Hessian(); h.verbose=0; x,_=waves(v[0],v[1],h.kernel()); return float(x[x>0].sum()/2)
        say('half waves of %s'%k,w)
    # what light's strength changes in a join's strength, on Hartree and Fock
    for light in (None,.3,1.,1.25):
        lib.param.LIGHT_SPEED=C0/light if light else C0
        def hf(v,spin):
            m=mol(v[0],v[1],'cc-pvtz',spin=spin,unc=True); f=scf.UHF(m) if spin else scf.RHF(m); f=f.sfx2c1e() if light else f; f.conv_tol=1e-10; return float(f.kernel())
        for k,v in PT.items(): say('light %s part %s'%(light,k),lambda:hf(v,v[2]))
        for k,v in WH.items(): say('light %s whole %s'%(light,k),lambda:hf(v,0))


def step_alaround():
    """alanine from wrong drawings: does its name come back, its joins, its hand"""
    N=_names()
    D=WORK; OUT=D+'alaround.txt'; NM='N C C O O C H H H H H H H'; z=NM.split()
    done={tuple(l.split('\t')[:2]) for l in open(OUT)} if os.path.exists(OUT) else set()
    X0=np.load(D+'ala.npz')['quick']
    def f(X):
        m=gto.M(atom=[(a,tuple(p)) for a,p in zip(z,X)],unit='B',basis='3-21g',verbose=0); q=scf.RHF(m).density_fit(); q.conv_tol=1e-8; q.max_cycle=60; q.kernel()
        if not q.converged: q=q.newton(); q.kernel()
        d=q.nuc_grad_method(); d.verbose=0; return float(q.e_tot),d.kernel()
    hand=lambda X:np.sign(np.linalg.det([X[0]-X[1],X[2]-X[1],X[5]-X[1]])); e0=f(X0)[0]; S0=N.name(NM,X0); J0=sorted(N.joined(NM,X0)[0])
    rnd=np.random.default_rng(10432)
    for off in (.5,.8,1.1,1.5):
        for i in range(5):
            while True:
                X=X0+rnd.normal(0,off/3**.5,X0.shape); d=np.sqrt(((X[:,None]-X[None])**2).sum(-1))[np.triu_indices(13,1)]
                if d.min()>.6: break
            if (str(off),str(i)) in done: continue
            t=time.time(); e1=f(X)[0]; Y,e,k=sink(NM,X,f,tol=8e-4,steps=120); s=N.name(NM,Y); J=N.joined(NM,Y)[0]; same=sorted(tuple(sorted(x)) for x in J)==sorted(tuple(sorted(x)) for x in J0)
            open(OUT,'a').write('\t'.join(map(str,(off,i,int(s==S0),int(same),int(same and hand(Y)==hand(X0)),round(e-e0,6),round(e1-e0,4),k,round(time.time()-t,1))))+'\n'); print(off,i,s==S0,same,k,round(time.time()-t,1),flush=True)


def step_mean():
    """third slopes, from the second slopes a little off the resting place: how shaking moves the mean length"""
    OUT=WORK+'mean_%s.npz'
    P=json.load(open(WORK+'rest_b3.json'))
    def fine(m):
        f=dft.RKS(m).set(xc='b3lyp'); f.grids.level=3; f.conv_tol=1e-11; f.kernel(); h=f.Hessian(); h.verbose=0; return h.kernel()
    for k in ('H2O','NH3','H2S'):
        if os.path.exists(OUT%k): continue
        t=time.time(); b='6-311g**'; ST=dict(H2O=[.03,2.],NH3=[.03,2.],CH4=[.03],H2O2=[.03,.03,2.,8.],H2S=[.04,2.])[k]
        def en(*a):
            f=dft.RKS(mol(*SHAPE[k](*a),b)).set(xc='b3lyp'); f.grids.level=4; f.conv_tol=1e-10; return float(f.kernel())
        p,_,_=rest(en,P[k],ST); n,X=SHAPE[k](*p); X=np.array(X); H=fine(mol(n,X,b)); w,Q=waves(n,X,H)
        D=[]; step=.35
        for i in range(len(w)):
            d=(Q[:,i]/math.sqrt(max(w[i],300)/CM)*step).reshape(-1,3); a,c=fine(mol(n,X+d,b)),fine(mol(n,X-d,b)); D.append((a-c)/2)
            print(k,i,round(w[i],1),round(time.time()-t),flush=True)
        np.savez(OUT%k,X=X,H=H,w=w,Q=Q,D=np.array(D),step=step)


def step_shelf():
    """the shelf: small lists, each drawn from its list alone, let go at home and at three other strengths of light, named again"""
    N=_names()
    D=WORK; OUT=D+'shelf.txt'; PK=D+'shelf.pkl'
    st=pickle.load(open(PK,'rb')) if os.path.exists(PK) else {}
    T=N.T; Zs=lambda s:[T.NUM[a] for a in s.split()]
    def prims(a,b): return gto.uncontract(gto.basis.load(b,a))
    DD={'Br':[[2,[.45,1.]]],'I':[[2,[.35,1.]]]}
    QB={a:(prims(a,'6-31g**') if a not in DD else prims(a,'3-21g')+DD[a]) for a in ('H','C','N','O','F','S','Cl','Br','I')}
    QC={a:('6-31g**' if a not in DD else QB[a]) for a in QB}
    def f(nm,light):
        big=len(nm.split())>6
        def g(X):
            lib.param.LIGHT_SPEED=C0/light if light else C0
            m=gto.M(atom=[(a,tuple(p)) for a,p in zip(nm.split(),X)],unit='B',basis={a:(QB if light else QC)[a] for a in set(nm.split())},verbose=0); q=scf.RHF(m)
            if big: q=q.density_fit()
            if light: q=q.sfx2c1e()
            q.conv_tol=1e-9; q.kernel()
            d=q.nuc_grad_method(); d.verbose=0; return float(q.e_tot),d.kernel()
        return g
    def line(s,swap=None):
        Z,S=T.line(s); Z=list(Z)
        for i,z in (swap or {}).items(): Z[i]=T.NUM[z]
        return Z,S
    SH=[('H2',(Zs('H H'),[(0,1)]),1),('H2O',line('O'),1),('NH3',line('N'),1),('CH4',line('C'),1),('H2O2',line('OO'),1),('H2S',line('S'),1),('HI',(Zs('I H'),[(0,1)]),1),('I2',(Zs('I I'),[(0,1)]),1),('ICl',(Zs('I Cl'),[(0,1)]),1),
     ('CH3I',line('CCl',{1:'I'}),1),('CHFClBr',line('C(F)(Cl)Br'),2),('CHFClI',line('C(F)(Cl)Br',{3:'I'}),2),('ethanol',line('CCO'),1),('dimethyl ether',line('COC'),1),('HCN',line('C#N'),1),('HNC',(Zs('N C H'),[(0,1),(0,2)]),1),
     ('N2H2',line('N=N'),2),('HCOOH',line('C(=O)O'),2),('H2S2',line('SS'),1),('FCH2CH2F',line('FCCF'),3),('CO',(Zs('C O'),[(0,1)]),1),('CO2',line('O=C=O'),1),('N2',line('N#N'),1),('H2CO',line('C=O'),1),('HCOH',(Zs('C O H H'),[(0,1),(0,2),(1,3)]),1),
     ('CHF=C=CHF',line('FC=C=CF'),2),('NHFCl',line('N(F)Cl'),2)]
    ala=np.load(D+'ala.npz')['b3']
    def go(lab,nm,X,light):
        t=time.time(); Y,e,k=sink(nm,X,f(nm,light),tol=5e-4); return Y,e,k,N.name(nm,Y),round(time.time()-t,1)
    for lab,(Z,S),want in SH:
        got=st.setdefault(lab,{}); 
        if lab=='alanine':
            nm='N C C O O C H H H H H H H'; starts=[(nm,ala),(nm,ala*[1,1,-1])]
        else: starts=None
        seed=0; tries=0
        while len(got)<want and tries<14*want:
            tries+=1
            if starts: nm,X=starts[tries-1]; s0=N.name(nm,X)
            else:
                try:
                    W=T.settled(Z,S,seed=tries) if want>1 else T.settled(Z,S,seed=0); s0=T.least(W); dr=T.found(W,s0)
                except Exception as ex: print(lab,tries,'no drawing',type(ex).__name__,ex,flush=True); continue
                nm=' '.join(T.SYM[z] for z in dr.Z); X=np.array(dr.X,float)/dr.width
            if s0 in got or any(v['first']==s0 for v in got.values()): continue
            X=X+np.random.default_rng(tries).normal(0,.03,X.shape); Y,e,k,s,sec=go(lab,nm,X,None)
            open(OUT,'a').write('\t'.join(map(str,(lab,'home, charges slow',tries,'came back' if s==s0 else 'OTHER NAME' if s not in('WALL','STOPS') else s,'%.6f'%e,k,len(s),sec)))+'\n'); print(lab,tries,s==s0,round(e,5),k,sec,flush=True)
            if s==s0 and s not in got: got[s]=dict(first=s0,nm=nm,X=Y,e=e,at={}); pickle.dump(st,open(PK,'wb'))
    for lab in sorted(st,key=lambda l:len(list(st[l].values())[0]['nm'].split())+(0 if {'I'}&set(list(st[l].values())[0]['nm'].split()) else 3)):
        for s,v in st[lab].items():
            for light in (1.,1.25,.65,.3):
                if light in v['at'] or lab in('CHFClI','CHFClBr') and s!=list(st[lab])[0] or light==.65 and not {'I','Br'}&set(v['nm'].split()) or lab in('alanine','FCH2CH2F') and light==.3: continue
                Y,e,k,s2,sec=go(lab,v['nm'],v['at'].get(1.,(v['X'],))[0],light); v['at'][light]=(Y,e,s2); pickle.dump(st,open(PK,'wb'))
                dd=lambda A:np.sqrt(((A[:,None]-A[None])**2).sum(-1)); far=float(np.abs(dd(Y)-dd(v['at'][1.][0])).max())
                open(OUT,'a').write('\t'.join(map(str,(lab,'light %s'%light,'-','came back' if s2==s else 'OTHER NAME' if s2 not in('WALL','STOPS') else s2,'%.6f'%e,k,len(s2),sec,'lengths off home by at most %.2e'%far)))+'\n'); print(lab,light,s2==s,k,sec,'%.2e'%far,flush=True)


def step_brute():
    """the rule tried by force: an electron of its own weight and a light of its own strength put into the sums, the functions not moved along"""
    OUT=WORK+'brute.txt'
    def say(*a): print(*a,flush=True); open(OUT,'a').write(' '.join(map(str,a))+'\n')
    def wide(a):
        """a row of even steps for each kind of cloud, wide enough for every place, moved along with none"""
        B=[]
        for l,(x,y,g) in enumerate(((.02,2.5e3,2.6),(.08,60.,3.),(.25,16.,4.)) if a=='H' else ((.04,4e5,2.6),(.05,600.,2.6),(.25,16.,4.))):
            n=int(round(math.log(y/x)/math.log(g)))+1; B+=[[l,[float(x*(y/x)**(i/(n-1))),1.]] for i in range(n)]
        return B
    BAS={a:wide(a) for a in 'HO'}
    def parts(nm,X): 
        m=gto.M(atom=[(a,tuple(p)) for a,p in zip(nm.split(),X)],unit='B',basis=BAS,verbose=0); return m
    def pair(r,mu,a,qe=-1.,qn=1.):
        """H2, both electrons worked out in full: for two, singles and doubles are all there is.  lengths and energies in HOME units"""
        m=parts('H H',[(0,0,0),(0,0,r)]); f=scf.RHF(m); h=m.intor('int1e_kin')/mu+(-qe*qn)*a*m.intor('int1e_nuc'); f.get_hcore=lambda *_:h; f._eri=m.intor('int2e',aosym='s8')*(qe*qe*a); f.energy_nuc=lambda *_:qn*qn*a/r; f.conv_tol=1e-12
        e,c=scf.hf.eig(h,m.intor('int1e_ovlp')); f.kernel(dm0=f.make_rdm1(c,np.where(np.arange(len(e))<1,2.,0.))); q=cc.CCSD(f); q.conv_tol=1e-10; q.conv_tol_normt=1e-7; q.max_cycle=150; q.kernel(); assert q.converged; return float(q.e_tot)
    def hf(nm,X,mu,a):
        m=parts(nm,X); f=scf.RHF(m); f.get_hcore=lambda *_:m.intor('int1e_kin')/mu+a*m.intor('int1e_nuc'); f._eri=m.intor('int2e',aosym='s8')*a; f.energy_nuc=lambda *_:a*m.energy_nuc(); f.conv_tol=1e-10; f.max_cycle=200
        s=m.intor('int1e_ovlp'); e,c=scf.hf.eig(f.get_hcore(),s); f.kernel(dm0=f.make_rdm1(c,np.where(np.arange(len(e))<m.nelectron//2,2.,0.)))
        return f.e_tot
    for mu,a,qe,qn,t in ((1,1,-1.,1.,'home'),(1,1,1.,-1.,'c(n): all signs turned'),(1,.65,-1.,1.,'2.1'),(2.3,1.25,-1.,1.,'5.1'),(3.5,.3,-1.,1.,'7.1')):
        t0=time.time(); L=1/(mu*a); q,e,H=rest(lambda r:pair(r,mu,a,qe,qn),[1.40*L],[.06*L]); E1=-mu*a*a/2
        say('H2 in full',t,'light',a,'electron',mu,'length in home widths %.8f'%q[0],'by the rule back %.8f'%(q[0]/L),'strength in home units %.9f'%(2*E1-e),'back %.9f'%((2*E1-e)/(mu*a*a)),'stiffness back %.6f'%(H[0,0]*L*L/(mu*a*a)),round(time.time()-t0,1))
    for mu,a,t in ((1,1,'home'),(1,.65,'2.1'),(2.3,1.25,'5.1'),(3.5,.3,'7.1')):
        t0=time.time(); L=1/(mu*a); q,e,H=rest(lambda r,w:hf(*SHAPE['H2O'](r*L,w),mu,a)/(mu*a*a),[1.78,106.],[.05,4.]); say('H2O, Hartree and Fock',t,'light',a,'electron',mu,'length back %.7f'%q[0],'angle %.5f'%q[1],'energy back %.8f'%e,'slopes back',[float('%.6g'%v) for v in H.ravel()],round(time.time()-t0,1))


def collect():
    """gathers what the steps left into matter_1043_saved.tsv"""
    D = WORK
    R = {}
    L = lambda f: open(D + f, encoding="utf-8").read().splitlines() if os.path.exists(D + f) else []
    for l in L("home.txt"):
        m = re.match(r"(\S+) (rest|waves) (\S+) (\[.*?\])(.*)", l); k = "home/%s/%s/%s" % (m[1], m[3], m[2]); R[k] = ast.literal_eval(m[4])
        if m[2] == "waves": R["home/%s/%s/dip" % (m[1], m[3])] = float(m[5].split()[1])
    for l in L("h2.txt"):
        w = l.split()
        if w[1] == "atom": R["h2/%s/atom" % w[0]] = float(w[2])
        else: R.setdefault("h2/" + w[0], []).append([float(w[1]), float(w[2])])
    for l in L("brute.txt"):
        m = re.match(r"(H2 in full|H2O, Hartree and Fock) (.*?) light (\S+) electron (\S+) (.*)", l); n = [float(x) for x in re.findall(r"-?\d+\.\d+(?:e[-+]\d+)?|(?<=\[)-?\d+|(?<=, )-?\d+(?:\.\d+)?(?:e[-+]\d+)?", m[5])]
        R["brute/%s/%s" % ("H2" if m[1][2] == " " else "H2O", m[2].split(":")[0])] = [float(m[3]), float(m[4])] + n
    for l in L("flip.txt"):
        w = l.split()
        if w[0] == "NH3": R.setdefault("flip/NH3", []).append([float(w[1]), float(w[2]), float(w[4]), float(w[6]), float(w[8])])
        else:
            m = re.match(r"H2O2 (\S+) (\[.*?\]) \S+ (\S+) \S+ (\S+)", l); R.setdefault("flip/H2O2", []).append([float(m[1])] + ast.literal_eval(m[2]) + [float(m[3]), float(m[4])])
    for l in L("iodine.txt"): k, v = l.split(" = "); R["iodine/" + k] = float(v)
    for l in L("light.txt"):
        m = re.match(r"(\S+) light (\S+) (\S+) (\S+) rest (\[.*?\]) moved (\[.*?\]) slope2 (\[.*?\]) its change (\[.*?\])", l)
        R["light/%s/%s/%s" % (m[1], m[3], m[2])] = [[float(x) for x in ast.literal_eval(m[i])] for i in (5, 6, 7, 8)]
    for l in L("break.txt"): k, v = l.split(" = "); R["break/" + k] = float(v)
    for l in L("cores.txt"):
        if l.startswith("H atom"): R["cores/atom"] = float(l.split()[2]); continue
        m = re.match(r"(\S+) (\S+) (at rest|along (\d+) (\S+)) (\[.*?\])", l); R["cores/%s/%s" % (m[1], "rest" if m[3] == "at rest" else m[4])] = ast.literal_eval(m[6])
    for l in L("round.txt"):
        w = l.split("\t"); R.setdefault("round/%s/%s" % (w[0], w[1]), []).append([float(x) for x in w[3:]])
    for l in L("ala.txt"): w = l.split("\t"); R["ala/" + w[0]] = w[1:]
    for l in L("alaround.txt"): w = l.split("\t"); R.setdefault("alaround/%s" % w[0], []).append([float(x) for x in w[2:]])
    for l in L("shelf.txt"): w = l.split("\t"); R.setdefault("shelf/" + w[0], []).append(w[1:])
    for l in L("ridge.txt"): w = l.split("\t"); R.setdefault("ridge/" + w[0], []).append(w[1:])
    for l in L("an.txt"): w = l.split("\t"); R["an/" + w[0]] = w[1:]
    if os.path.exists(D + "shelf.pkl"):
        st = pickle.load(open(D + "shelf.pkl", "rb"))
        for lab in st:
            for i, (s, v) in enumerate(st[lab].items()):
                R["place/%s/%d" % (lab, i)] = dict(nm=v["nm"], name=s, home=np.round(v["X"], 5).tolist(), at={str(a): [np.round(q[0], 5).tolist(), q[2] == s] for a, q in v["at"].items()})
    # the mean length, shaken by quanta alone: first order in the third slopes
    AM = dict(H=1.00782503, C=12.0, N=14.0030740, O=15.9949146, S=31.9720707); HEAVY = dict(H=2.01410178); TWICE = dict(H=1.00782503, C=18.0, N=21.0, O=24.0, S=48.0); U = 1822.888486; CM = 219474.63136
    NAMES = dict(H2O="O H H", NH3="N H H H", CH4="C H H H H", H2O2="O O H H", H2S="S H H")
    for k, nm in NAMES.items():
        if not os.path.exists(D + "mean_%s.npz" % k): continue
        z = np.load(D + "mean_%s.npz" % k); X, H, w0, Q0, Dq = z["X"], z["H"], z["w"], z["Q"], z["D"]; n = len(X); F = H.transpose(0, 2, 1, 3).reshape(3 * n, 3 * n); nm = nm.split()
        for tag, tab in (("plain", {}), ("heavy hydrogen", HEAVY), ("twice the neutrons", TWICE)):
            m = np.array([tab.get(a, AM[a]) for a in nm]) * U; s = np.repeat(m ** -.5, 3); G = F * np.outer(s, s); c = X - (m[:, None] * X).sum(0) / m.sum()
            B = np.array([np.tile(np.eye(3)[i], n) / s for i in range(3)] + [np.cross(np.eye(3)[i], c).ravel() / s for i in range(3)]).T; P = np.linalg.svd(B, full_matrices=True)[0][:, 6:]
            v, V = np.linalg.eigh(P.T @ G @ P); w = np.sqrt(np.maximum(v, 1e-12)); Q = (P @ V) * s[:, None]; R["mean/%s/%s/waves" % (k, tag)] = np.round(w * CM, 2).tolist()
            M0 = np.repeat(np.array([AM[a] for a in nm]) * U, 3)
            # slopes of the second slopes along each new swing, put together from those along the old ones
            C = Q0.T @ (M0[:, None] * Q); d = np.array([np.sqrt(max(x, 300) / CM) / float(z["step"]) * y.transpose(0, 2, 1, 3).reshape(3 * n, 3 * n) for x, y in zip(w0, Dq)])
            use = w * CM > 600 if k == "H2O2" else w * CM > 100                # peroxide's turn is no small swing: left out
            phi = np.array([[Q[:, j] @ np.tensordot(C[:, i], d, 1) @ Q[:, j] for j in range(len(w))] for i in range(len(w))]); q = np.array([-sum(phi[i, j] / (2 * w[j]) for j in range(len(w)) if use[j]) / (2 * w[i] ** 2) if use[i] else 0 for i in range(len(w))])
            Y = X + (Q @ q).reshape(n, 3); cov = sum(np.outer(Q[:, j], Q[:, j]) / (2 * w[j]) for j in range(len(w)) if use[j]); pairs = dict(H2O=(0, 1), NH3=(0, 1), CH4=(0, 1), H2S=(0, 1), H2O2=(0, 2))
            def mean(a, b):
                e = X[b] - X[a]; r = np.linalg.norm(e); g = np.zeros(3 * n); g[3 * b:3 * b + 3] = e / r; g[3 * a:3 * a + 3] = -e / r; p = (np.eye(3) - np.outer(e, e) / r / r) / r; h = np.zeros((3 * n, 3 * n))
                for i, si in ((a, -1), (b, 1)):
                    for j, sj in ((a, -1), (b, 1)): h[3 * i:3 * i + 3, 3 * j:3 * j + 3] += si * sj * p
                return r, g @ (Q @ q) + np.trace(h @ cov) / 2
            R["mean/%s/%s/join" % (k, tag)] = [round(float(x), 7) for x in mean(*pairs[k])]
            if k == "H2O2": R["mean/%s/%s/O-O" % (k, tag)] = [round(float(x), 7) for x in mean(0, 1)]
    with open(os.path.join(HERE, "matter_1043_saved.tsv"), "w", encoding="utf-8") as f:
        for k in sorted(R): f.write(k + "\t" + json.dumps(R[k], separators=(",", ":"), ensure_ascii=False) + "\n")
    print(len(R), "lines")


# where the shapes begin for the steps round, cores, mean (B3LYP, rounded)
START = dict(H2=[1.40527], H2O=[1.81613, 104.90061], NH3=[1.91484, 107.02964], CH4=[2.0555], H2O2=[2.745, 1.825, 100.3, 113.], H2S=[2.535, 92.4])
STEPS = dict(home=step_home, home2=step_home2, h2=step_h2, flip=step_flip, ala=step_ala, iodine=step_iodine, light=step_light, an=step_an, round=step_round, cores=step_cores, alaround=step_alaround, mean=step_mean, shelf=step_shelf, brute=step_brute, collect=collect); STEPS["break"] = step_break
if __name__ == "__main__":
    os.makedirs(WORK, exist_ok=True)
    if not os.path.exists(WORK + "rest_b3.json"): json.dump(START, open(WORK + "rest_b3.json", "w"))
    for s in sys.argv[1:] or [k for k in STEPS if k != "collect"] + ["collect"]: STEPS[s]()
