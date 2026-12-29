"""CHECK-FIT-927: a second reader's own likelihood for the one hint with the smear of the rings free. Own skies, own
reading of the raw files, own road to the
South Pole's errors (its chi-square as a surface in the free numbers), own way to the best point (a general
minimiser; errors from the profile). Reads check_fit_927.npz.
  --selftest   every check (c01 ...)      --mutants   every check with one thing broken      --words   the page's old
  words stand once each
  --full       all the fits of the second reader, into CHECK-FIT-927.tsv"""
import sys, os, time
sys.dont_write_bytecode = True
import numpy as np
from scipy.optimize import minimize
from math import erfc, sqrt, pi, exp
HERE = os.path.dirname(os.path.abspath(__file__)); Z = dict(np.load(os.path.join(HERE, 'data', 'check_fit_927.npz')))
N = ['ob', 'oc', 'th', 'lA', 'ns', 'tau', 'Og', 'A', 'm', 'b', 'h', 'Ap', 'Pa', 'Tc', 'Ec']; IX = {k: i for i,
    k in enumerate(N)}
X0 = np.r_[Z['P0'], 1., 1., 1., 1.006]; SC = np.array([1.2e-4, 8e-4, 2.5e-4, .013, .0032, .006, .0024, .03, .04, .3,
    .03, .0025, .003, .0027, .0035])
LOW, HIGH = (1000, 601, 601), (1825, 1075, 825); PR = [tuple(p) for p in Z['prs']]; BR = set()
def sym(t, n, s=None):
    C = np.zeros((n,
        n)); C[np.triu_indices(n)] = t; C = C+C.T-np.diag(np.diag(C)); return C if s is None else C*np.outer(s, s)
PC, AC = sym(Z['pc'].astype('f8'), 613, Z['ps']), sym(Z['ac'], 135, Z['as'])
def mpl(c): return np.r_[Z['ph'] <= c[0], Z['ph'][:199] <= c[1], Z['ph'][:199] <= c[2]]
def mac(c): return np.concatenate([L >= q for L, q in zip(Z['al'].reshape(3, 45), c)])
def tab(k): T = Z['T_'+k].astype('f8').copy(); T[0] = Z.get('V_'+k, T[0]); return T
def mono(x):
    """1, steps, third step of Og, products; and their slopes"""
    d = x[:11]-X0[:11]; f = np.r_[1., d, d[6]**3, [d[i]*d[j] for i, j in PR]]; J = np.zeros((11,
        len(f))); J[np.arange(11), 1+np.arange(11)] = 1; J[6, 12] = 3*d[6]**2
    for q, (i, j) in enumerate(PR): J[i, 13+q] += d[j]; J[j, 13+q] += d[i]
    return f, J
class Gauss:
    """a data set whose errors are gauss-shaped, boiled down to three small tables; loudness: overall power, and the
    second one's power per kind of spectrum"""
    def __init__(s, T, d, C, m, loud=(), grp=None, cut_ties=False):
        C = C[np.ix_(m,
            m)]; W = np.diag(1
                /np.diag(C)) if cut_ties else np.linalg.inv(C); s.W, s.d, s.m = W, d[m], m; g = np.zeros(len(d),
                    int) if grp is None else grp; s.n = g.max()+1; s.loud = loud
        s.T = np.concatenate([np.where(g[m] == q, T[:, m],
            0.) for q in range(s.n)]); s.K, s.k, s.q = s.T@W@s.T.T, s.T@W@s.d, s.d@W@s.d; s.hart = 1.
    def __call__(s, x, f, J):
        c = np.ones(s.n); dc = []
        for i, pw in s.loud: p = np.array(pw)[:s.n]; c = c*x[i]**-p; dc.append((i, p))
        F = (c[:,
            None]*f).ravel(); r = s.K@F-s.k; v = (s.q+F@(s.K@F)-2*F@s.k)*s.hart; g = np.zeros(15); R = r.reshape(s.n,
                -1)*2*s.hart; g[:11] = (c[:, None]*R).sum(0)@J.T
        for i, p in dc: g[i] = ((-p/x[i]*c)*(R@f)).sum()
        return v, g
_c = {}
def G(kind, m, opt=None):
    key = (kind, m.tobytes(), opt, 'ties' in BR and kind == 'pl', 'typo' in BR and kind == 'ba')
    if key in _c: return _c[key]
    if kind == 'pl': o = Gauss(tab('pl'), Z['pd'], PC, m, ((11, (2,)),), cut_ties='ties' in BR)
    elif kind == 'ac': o = Gauss(tab('ac'), Z['ad'], AC, m, ((11, (2, 2, 2)), (12, (0, 1, 2))), np.repeat([0, 1, 2], 45))
    elif kind == 'sp': o = Gauss(tab('sp'), Z['sd'], np.diag(Z['ss']**2), m, ((13, (2, 2, 2)), (14, (0, 1, 2))),
        np.repeat([0, 1, 2], Z['sn']))
    elif kind == 'le': o = Gauss(tab('le') if opt != 'simple' else tab('ls'), Z['ld'],
        Z['lC'] if opt != 'simple' else Z['lCm'], m); o.hart = (400-m.sum()-2)/399.
    elif kind == 'ba': d, C = desi(); o = Gauss(tab('ba'), d*(1.01 if 'typo' in BR else 1), C, m)
    _c[key] = o; return o
def desi():
    """the 13 distances as I read them back from DESI's own public chains, one kind of galaxy at a time"""
    b = Z['ba_back']; d = [b[0]]; C = np.zeros((13, 13)); C[0, 0] = b[1]
    for i in range(6): q = b[2+5*i:7+5*i]; j = 1+2*i; d += [q[0], q[1]]; C[j, j], C[j, j+1], C[j+1, j], C[j+1,
        j+1] = q[2], q[3], q[3], q[4]
    return np.array(d), C
# the South Pole's tie of Og and smear, on no chain: its own surface leaves only -0.45 to -0.35 (c05)
TW = -.42
def south(x, tw=None):
    """the South Pole's chi-square as a second-order surface in the numbers themselves; no band power in it"""
    u = np.r_[x[:8], x[13],
        x[14]]; S, Y = Z['sp_S'], Z['sp_X0']; w = (u
            -Y)/S; w[7] *= -1 if 'smear_turned' in BR else 1; w[8] = -.5*(u[8]**-2-1)/S[8]; w[9] = -(1/u[9]-1
                /1.006)/S[9]; H = Z['sp_H'].copy(); H[6, 7] = H[7,
                    6] = 2*(0. if 'tie_zero' in BR else TW if tw is None else tw)
    g = Z['sp_g']+H@w; dw = np.r_[1/S[:8], u[8]**-3/S[8],
        u[9]**-2/S[9]]; o = np.zeros(15); o[:8], o[13], o[14] = (g*dw)[:8], (g*dw)[8], (g
            *dw)[9]; return float(Z['sp_c']+Z['sp_g']@w+w@H@w/2), o
iCC = np.linalg.inv(Z['cC'])
def wide(D):
    """Planck's widest warm-and-cold angles, l 2 to 29"""
    t, y, y2 = Z['cx'][0].astype('f8'), Z['cx'][1].astype('f8'), Z['cx'][2].astype('f8'); x = np.zeros(28); s = 0
    for i in range(28): k = int(np.clip(np.searchsorted(t[i], D[i], 'right')-1, 0, 998)); h = t[i, k+1]-t[i,
        k]; b = (D[i]-t[i, k])/h; a = 1-b; x[i] = a*y[i, k]+b*y[i, k+1]+h*h/6*((a**3-a)*y2[i, k]+(b**3-b)*y2[i,
            k+1]); s += np.log((y[i, k+1]-y[i, k])/h+h/6*((3*b*b-1)*y2[i, k+1]-(3*a*a-1)*y2[i, k]))
    x -= Z['cm']; return x@iCC@x-2*s
W0 = wide(Z['cs']); TCO = tab('co')
def low(x, f, J):
    v = f@TCO/x[11]**2; c = wide(v)-W0; e = 1e-4*v; gv = np.array([(wide(v+np.eye(28)[i]*e[i])-wide(v-np.eye(28)[i]
        *e[i]))/2/e[i] for i
            in range(28)]); g = np.zeros(15); g[:11] = J@(TCO@gv)/x[11]**2; g[11] = -2/x[11]*(gv@v); return c, g
def fogdata(x):
    t = (x[5]-.06)/.01; w = (x[3]-2*x[5]-2.93)/.01; q = x[6]/.005; n = (x[4]-.97)/.004; a = (x[11]-1)/.003; c = (x[1]
        -.118)/.001
    return float(np.array([1, t, t**2, t**3, t**4, t**5, w, w*t, w*t*t, w*w, q, q*t, q*t*t, q*q, n, n*t, n*t*t, a,
        a*t, a*t*t, c, c*t, c*t*t, q*q*t, w*w*t, q*n, q*w])@Z['fog'])
def fog(x):
    g = np.zeros(15)
    for i in (1, 3, 4, 5, 6, 11): e = np.zeros(15); e[i] = .02*SC[i]; g[i] = (fogdata(x+e)-fogdata(x-e))/2/e[i]
    return fogdata(x), g
def chi2(x, D, parts=False):
    x = x.copy(); feel = D.get('feel',
        0.)*('deaf_map' not in BR); x[10] = feel*x[7]; f, J = mono(x); o = {}; g = np.zeros(15); cut = D.get('cut')
    def put(k, r): o[k] = r[0]; g[:] += r[1]
    if D.get('pl', 1) and cut: put('pl', G('pl', mpl(cut))(x, f, J))
    if D.get('ac', 1) and cut: put('ac', G('ac', mac(cut if not D.get('acfull') else (600, 600, 600)))(x, f, J))
    s = D.get('sp', 'surface') if 'sp_stuck' not in BR else 'surface'
    if s == 'surface': put('sp', south(x, D.get('tw')))
    elif s: put('sp', G('sp', np.ones(196, bool))(x, f, J))
    if D.get('co', 1): put('co', low(x, f, J))
    if type(D.get('ba', 1)) is np.ndarray or D.get('ba', 1): put('ba', G('ba', np.ones(13, bool) if type(D.get('ba',
        1)) in (int, bool) else D['ba'])(x, f, J))
    if D.get('le', 1): L = D.get('le', 1); put('le', G('le', np.ones(35, bool),
        'simple' if L == 'simple' else None)(x, f, J))
    F = D.get('fog', 'pr4') if 'fog_stuck' not in BR else 'pr4'
    if F == 'pr4': put('fog', fog(x))
    elif F: e = np.zeros(15); e[5] = 2*(x[5]-F[0])/F[1]**2; put('fog', (((x[5]-F[0])/F[1])**2, e))
    if D.get('loud', 1) or 'always_loud' in BR:
        e = np.zeros(15); e[11] = 2*(x[11]-1)/.003**2; v = ((x[11]-1)/.003)**2 if (D.get('pl', 1) or D.get('ac',
            1)) else 0.; e[11] *= bool(v)
        if s: v += ((x[13]-1)/.0036)**2; e[13] = 2*(x[13]-1)/.0036**2
        put('loud', (v, e))
    g[7] += feel*g[10]
    return o if parts else (sum(o.values()), g)
def fit(D, free='', fix={}, x=None):
    on = [0, 1, 2, 3, 4, 5]+[IX[k] for k in free.split()]+([11] if D.get('pl', 1) or D.get('ac', 1) or D.get('co',
        1) else [])+([12] if D.get('ac', 1) and D.get('cut') else [])+([13, 14] if D.get('sp',
            1) else []); on = [i for i in on if N[i] not in fix]
    if 'no_smear' in BR: on = [i for i in on if i != 7]
    z = X0.copy() if x is None else x.copy()
    for i in range(6, 11):
        if i not in on: z[i] = X0[i]
    for k, v in fix.items(): z[IX[k]] = v
    def f(u): y = z.copy(); y[on] = z[on]+u*SC[on]; c, g = chi2(y, D); return c, g[on]*SC[on]
    def hess(u): n = len(u); return np.array([(f(u+.05*np.eye(n)[i])[1]-f(u-.05*np.eye(n)[i])[1])/.1 for i in range(n)])
    # first guess of the errors only; the walk itself is BFGS
    u = np.zeros(len(on)); H = hess(u); H = (H+H.T)/2; w, V = np.linalg.eigh(H); Hi = (V/np.maximum(w, 1e-2))@V.T
    s = minimize(f, u, jac=True, method='BFGS', options=dict(hess_inv0=(Hi+Hi.T)/2, gtol=1e-4,
        maxiter=300)); y = z.copy(); y[on] = z[on]+s.x*SC[on]; H = hess(s.x); C = np.linalg.inv((H+H.T)
            /4); C = C*np.outer(SC[on], SC[on]); e = np.sqrt(np.diag(C))
    return dict(x=y, on=on, C=C, chi=s.fun, err={N[i]: e[q] for q, i in enumerate(on)}, D=D, free=free,
        val=dict(zip(N, y)))
def tie(r, a, b): i, j = r['on'].index(IX[a]), r['on'].index(IX[b]); return r['C'][i, j]/np.sqrt(r['C'][i,
    i]*r['C'][j, j])
def profile(D, free, k='Og'):
    """the error the slow way: the two places where the best chi-square with this number held has risen by 1"""
    r = fit(D, free); rest = ' '.join(q for q in free.split() if q != k); o = []
    for s in (-1, 1):
        a, b = 0., 2.5*r['err'][k]
        for _ in range(9):
            m = (a+b)/2; c = fit(D, rest, {k: r['val'][k]+s*m}, r['x'])['chi']-r['chi']; a, b = (m,
                b) if c < (4 if 'two_errors' in BR else 1) else (a, m)
        o.append((a+b)/2)
    return r['val'][k], o[0], o[1], r
def test(cut, **k): D = dict(cut=cut, **k); return [fit(D, f) for f in ('', 'Og', 'A', 'Og A')]
def rule(o, b):
    R = b['val']['Og']/o['val']['Og']; s = abs(b['val']['Og'])/b['err'][
        'Og']; return R, s, 'goes' if R < 1/3 else 'half goes' if R < 2/3 else 'stays' if s >= 2 else 'stays, too weak'

# ---- how good is the rule? mock data drawn from the errors, both cuts from one sky, straight-line readers
ON = [0, 1, 2, 3, 4, 5, 6, 7, 11, 12, 13, 14]; n = len(ON)
def slopes(o, x):
    f, J = mono(x); c = np.ones(o.n)
    for i, p in o.loud: c = c*x[i]**-np.array(p)[:o.n]
    T = o.T.reshape(o.n, len(f), -1); D = np.zeros((15, T.shape[2])); D[:11] = sum(c[q]*J@T[q] for q in range(o.n))
    for i, p in o.loud: D[i] = sum(-p[q]/x[i]*c[q]*f@T[q] for q in range(o.n))
    return D[ON]*SC[ON][:, None]
def readers(x):
    """the six readings (Og with the smear held, Og and smear with both free; low cut, high cut) as straight lines in
    the noise: their mean for a given truth, and their ties"""
    X = np.zeros((2*n, 2*n)); A = [np.zeros((n, n)), np.zeros((n, n))]; cuts = (LOW, HIGH)
    for kind, C, msk in (('pl', PC, mpl), ('ac', AC, mac)):
        g = [G(kind, msk(c)) for c in cuts]; J = [slopes(q, x) for q in g]; B = [j@q.W for j, q in zip(J, g)]
        for a in (0, 1):
            A[a] += B[a]@J[a].T
            for b in (0, 1): X[a*n:a*n+n, b*n:b*n+n] += B[a]@C[np.ix_(g[a].m, g[b].m)]@B[b].T
    com = np.zeros((n, n))
    for kind, m in (('ba', np.ones(13, bool)), ('le', np.ones(35, bool))): g = G(kind, m); J = slopes(g,
        x); com += J@g.W@J.T*g.hart
    H = Z['sp_H']/2; H = H.copy(); H[6, 7] = H[7, 6] = TW; ix = [0, 1, 2, 3, 4, 5, 6, 7, 10,
        11]; s = SC[ON][ix]/Z['sp_S']; com[np.ix_(ix, ix)] += H*np.outer(s, s)
    gl = lambda y: low(y,
        *mono(y))[1][ON]*SC[ON]/2; L = np.array([(gl(x+np.eye(15)[i]*.05*SC[i])-gl(x-np.eye(15)[i]*.05*SC[i]))/.1
            for i in ON]); com += (L+L.T)/2; com[5, 5] += (SC[5]/.0062)**2; com[8, 8] += (SC[11]/.003)**2; com[10,
                10] += (SC[13]/.0036)**2
    for a in (0, 1):
        A[a] += com
        for b in (0, 1): X[a*n:a*n+n, b*n:b*n+n] += com
    fx = [i for i in range(n) if i != 7]; R = np.zeros((6, 2*n))
    for a in (0, 1): I = np.linalg.inv(A[a]); R[3*a, a*n+np.array(fx)] = np.linalg.inv(A[a][np.ix_(fx,
        fx)])[6]; R[3*a+1, a*n:a*n+n] = I[6]; R[3*a+2, a*n:a*n+n] = I[7]
    u = np.array([SC[6], SC[6], SC[7]]*2)
    def mean(og, sm): t = np.zeros(n); t[6], t[7] = og/SC[6], sm/SC[7]; return R@np.r_[A[0]@t, A[1]@t]*u
    return mean, R@X@R.T*np.outer(u, u)
def rows(E, a, se):
    r = E[:, 3*a+1]/E[:, 3*a]; s = np.abs(E[:, 3*a+1])/se; o = np.full(len(E),
        2); o[(r >= 2/3) & (s < 2)] = 3; o[r < 2/3] = 1; o[r < 1/3] = 0; return o
def share(E, C):
    """goes, half goes, stays, too weak: both cuts together, the weaker of the two"""
    v = [rows(E, a, np.sqrt(C[3*a+1, 3*a+1])) for a in (0, 1)]; w = np.where((v[0] == 0) | (v[1] == 0), 0,
        np.where((v[0] == 1) | (v[1] == 1), 1, np.where((v[0] == 3) | (v[1] == 3), 3,
            2))); return np.array([np.mean(w == k) for k in range(4)])
SEEN = np.array([-.0067, -.0074])
def power(og, sm, K=300000, seed=3):
    """share of each verdict when the truth is (og, 1 + sm): (a) among mock skies that show a hint of 2 errors in
    both cuts; (b) given the hint as it was already known when the rule was written"""
    mean, C = readers(power.x); rng = np.random.default_rng(seed); m = mean(og, sm); E = m+rng.normal(size=(K,
        6))@np.linalg.cholesky(C+1e-16*np.eye(6)).T; h = (E[:, 0] < -2*np.sqrt(C[0, 0])) & (E[:, 3] < -2*np.sqrt(C[3,
            3]))
    i, j = [0, 3], [1, 2, 4, 5]; B = C[np.ix_(j, i)]@np.linalg.inv(C[np.ix_(i, i)]); Q = np.zeros((K, 6)); Q[:,
        i] = SEEN; Q[:, j] = m[j]+B@(SEEN-m[i])+rng.normal(size=(K, 4))@np.linalg.cholesky(C[np.ix_(j,
            j)]-B@C[np.ix_(i, j)]+1e-16*np.eye(4)).T
    if 'blind' in BR: Q = E
    return h.mean(), share(E[h], C), share(Q, C)
power.x = np.r_[.02247, .1171, 1.0416, 3.052, .9716, .0583, -.0057, .04, .06, 0, 0, 1.001, 1.002, .9985, 1.0075]
# ---- DESI's distances, own way
CL = 299792.458; _g, _w = np.polynomial.legendre.leggauss(40); _q, _v = np.polynomial.legendre.leggauss(
    120); _q = 15*(_q+1); _v = _v*15*_q**2/(np.exp(_q)+1)
def distance(z, Om, hr, h=.6736):
    """how far (across, along) in rulers, in DESI's own plain sky: one neutrino of 0.06 eV, two without weight"""
    per = 2.4728e-5*7/8*(4/11)**(4/3)*3.044/3; T = 2.7255*(4/11)**(1/3)*(3.044/3)**.25; mT = .06/(8.617333e-5
        *T); I0 = (_v*_q).sum(); nu = lambda y: per*(1+y)**4*(_v*np.sqrt(_q**2+(mT/(1+np.atleast_1d(y)[:,
            None]))**2)).sum(1)/I0
    def E(y): y = np.atleast_1d(y); c = Om[:,
        None]*h*h-nu(0.); r = lambda t: (2.4728e-5+2*per)*(1+t)**4+nu(t); return np.sqrt((c*(1+y)**3+r(y)+h*h-c-r(0.))
            /h/h)
    s = z/2*(_g+1); return CL/hr*((1/E(s))@(_w*z/2)), CL/hr/E(z)[:, 0]
ZE = (.295, .510, .706, .934, 1.321, 1.484, 2.330)
TYPED = (7.94167639, 5.78998687e-03, 13.58758434, 21.86294686, 2.83473742e-02, -3.26062007e-02, 1.83928040e-01,
    17.35069094, 19.45534918, 3.23752442e-02, -2.37445646e-02, 1.11469198e-01, 21.57563956, 17.64149464,
        2.61732816e-02, -1.12938006e-02, 4.04183878e-02,
         # as typed in the fit
         27.60085612, 14.17602155, 1.05336516e-01, -2.90308418e-02, 5.04233092e-02, 30.51190063, 12.81699964,
             5.83020277e-01, -1.95215562e-01, 2.68336193e-01, 38.988973961958784, 8.631545674846294, 0.282685779,
                 -0.0231395685, 0.0102136194)
# weaker G against none, Og flat over the hint's own span, -0.1 to 0.1
def odds(m, s, width=.2): width = .02 if 'narrow' in BR else width; return 1/width/(exp(-.5*(m/s)**2)/sqrt(2*pi)/s)
near = lambda a, b, t: abs(a-b) <= t
# ---- the checks
def c01():
    ("DESI: the 32 numbers the fit typed from memory, against those I read back from DESI's own public chains; "
     "and the typed ones against the chains' chi-square column")
    t = np.array(TYPED).copy(); t[7] *= 1.0005 if 'typo' in BR else 1; r = np.abs(t/Z['ba_back']-1).max(); w = 0
    for i, z in enumerate(ZE):
        om, hr, c = Z['ba_rows'][i].T; m, h = distance(z, om, hr); k = c < 60
        if i == 0: q = ((z*m*m*h)**(1/3)-t[0])**2/t[1]
        else: a = t[2+5*(i-1):7+5*(i-1)]; W = np.linalg.inv([[a[2], a[3]], [a[3], a[4]]]); d = np.stack([m-a[0],
            h-a[1]]); q = np.einsum('ik,ij,jk->k', d, W, d)
        w = max(w, np.abs(q-c)[k].max())
    return r < 3e-6 and w < 2e-4, 'largest unlikeness %.1e; chi-square off by at most %.1e' % (r, w)
def c02():
    ("my chi-square against the hint's own columns, 50 points of its chain with the map (a file the fit didn't "
     "use), low cut")
    d = np.array([[float(o[k]) for k in ('pl', 'ac', 'sp', 'co', 'ba', 'fog', 'le')] for o in (chi2(z, dict(cut=LOW),
        True) for z
            in Z['r1_z'])])-Z['r1_c']; m = d.mean(0); return np.abs(m).max() < .5 and d.std(0).max(
                ) < .35, 'mean %s, spread %s' % (m.round(2), d.std(0).round(2))
def c03():
    "the same at 50 points of the southern group's chain, smear free, its own cuts"
    o = [chi2(z, dict(cut=(1000, 600, 600), acfull=1, ba=0, le=0, fog=None),
        True) for z in Z['r2_z']]; d = np.array([[float(q[k]) for k in ('pl', 'ac', 'sp',
            'co')] for q in o])-Z['r2_c']; return np.abs(d[:,
                2]).max() < .4 and np.abs(d.mean(0)).max() < 1., 'mean %s, spread %s' % (d.mean(0).round(2),
                    d.std(0).round(2))
def c04():
    "THE TEST ROW by my own likelihood, both cuts: the rule's own row, 'stays', in both"
    s = []; ok = True
    for c, w in ((LOW, (-.0057, .0022, 1.038, .029)), (HIGH, (-.0058, .0022, 1.058,
        .028))): p, o, a, b = test(c); R, e, v = rule(o, b); q = (b['val']['Og'], b['err']['Og'], 1+b['val']['A'],
            b['err'].get('A', 0.)); ok &= all(near(x, y, t) for x, y, t in zip(q, w, (2e-4, 1e-4, 3e-3,
                1e-3))) and v == 'stays' and p['chi']-b['chi'] > 10; s.append(
                    'Og %.4f(%.4f) smear %.3f(%.3f) share %.2f, %.2f errors, %s; gains %.1f %.1f %.1f' % (q+(R, e, v,
                        p['chi']-o['chi'], p['chi']-a['chi'], p['chi']-b['chi'])))
    return ok, ' | '.join(s)
def c05():
    ("the South Pole's tie of Og and smear, on no chain: its own surface allows only -0.45 to -0.35 (else a "
     "chi-square below nought somewhere); worth under 0.05 errors")
    def e(t): H = Z['sp_H']/2; H = H.copy(); H[6, 7] = H[7, 6] = t; return np.linalg.eigvalsh(H)[0]
    a, b = (fit(dict(cut=LOW, tw=t), 'Og A') for t in (-.45,
        -.35)); w = abs(a['val']['Og']
            -b['val']['Og'])/a['err']['Og']; t0 = 0. if 'tie_zero' in BR else TW; return e(t0) > -.002 and e(
                -.55) < -.02 and e(
                    -.25) < -.015 and w < .06, (
                        'lowest curvature at -0.42: %.4f, at -0.55: %.3f, at -0.25: %.3f; Og moves by %.2f errors'
                        ' between the ends' % (e(t0), e(-.55), e(-.25), w))
def c06():
    "errors the slow way (profile): the same"
    v, a, b, r = profile(dict(cut=LOW), 'Og A'); return near(a, r['err']['Og'], 1e-4) and near(b, r['err']['Og'],
        1e-4), 'Og %.5f -%.5f +%.5f (curvature: %.5f)' % (v, a, b, r['err']['Og'])
def c07():
    "without the South Pole, and with its printed errors only: nothing changes"
    s = []; ok = True
    for c in (LOW, HIGH):
        for q, w in ((None, (-.0061, -.0063)), ('D', (-.0064, -.0064))): r = fit(dict(cut=c, sp=q),
            'Og A'); ok &= near(r['val']['Og'], w[c == HIGH],
                2e-4) and r['chi'] < (650 if c == HIGH else 500) + (110 if q
                    else 0); s.append('%s: %.4f(%.4f), smear %.3f(%.3f)' % ('left out' if q is None
                        else 'printed errors', r['val']['Og'], r['err']['Og'], 1+r['val']['A'], r['err']['A']))
    return ok, ' | '.join(s)
def c08():
    "the rule tried on mock skies: how often it says goes, half, stays, too weak"
    T = (('plain law, smear 1', 0, 0), ('all smear, 1.07', 0, .07), ('smear that makes it all, 1.27', 0, .27),
        ('half, and smear 1.13', -.0035, .13), ('weaker G alone', -.007, 0), ('as measured', -.0057,
            .05)); R = {k: power(o, a) for k, o, a in T}
    ok = R['all smear, 1.07'][2][2] > .6 and .1 < R['all smear, 1.07'][1][2] < .25 and R['smear that makes it all, '
        '1.27'][2][0] > .99 and R['half, and smear 1.13'][2][1] > .8 and R['weaker G alone'][1][2] > .9
    return ok, ' | '.join('%s: hint seen %.0f, then %s; hint as known: %s' % (k, 100*h,
        '/'.join('%.0f' % (100*q) for q in a), '/'.join('%.0f' % (100*q) for q in b)) for k, (h, a, b) in R.items())
def c09():
    ("with the map in, a smear reads as very little weaker G: 1.10 as -0.0025; the whole hint would need 1.27, "
     "some 8 errors off what is measured")
    m, C = readers(power.x); l = m(0, 1.)[[0,
        3]]; l = l*(3 if 'big_leak' in BR else 1); need = SEEN/l; off = (need-np.array([.038,
            .058]))/np.sqrt(np.diag(C))[[2, 5]]; return near(need[0], .27, .02) and near(need[1], .275,
                .02) and off.min() > 7, 'needed smear %.2f, %.2f; %.1f and %.1f errors above the measured' % (1
                    +need[0], 1+need[1], *off)
def c10():
    "the fog: 0.074 leaves half (1.5 errors); without its data the plain law asks 0.089 and 0.093"
    a, b = fit(dict(cut=LOW, fog=(.074, .006)), 'Og A'), fit(dict(cut=HIGH, fog=(.074, .006)),
        'Og A'); t = [fit(dict(cut=c, fog=None)) for c in (LOW, HIGH)]; return near(a['val']['Og'], -.0034,
            2e-4) and near(b['val']['Og'], -.0034, 2e-4) and near(t[0]['val']['tau'], .089,
                .002) and near(t[1]['val']['tau'], .093,
                    .002), '%.4f(%.4f), %.4f(%.4f); fog %.3f(%.3f), %.3f(%.3f)' % (a['val']['Og'], a['err']['Og'],
                        b['val']['Og'], b['err']['Og'], *[q for r in t for q in (r['val']['tau'], r['err']['tau'])])
def c11():
    ("a lens-shaped blur the map feels by half takes half; felt in full (more lensing everywhere) the value stays "
     "and the error grows, 1.4 errors")
    s = []; ok = True
    for c, w in ((LOW, (-.0040, -.0054)), (HIGH, (-.0032, -.0052))):
        for f, v in zip((.5, 1.), w): r = fit(dict(cut=c, feel=f), 'Og A'); ok &= near(r['val']['Og'], v,
            3e-4) and r['err']['Og'] > .0029; s.append('felt %.1f: %.4f(%.4f)' % (f, r['val']['Og'], r['err']['Og']))
    return ok, ' | '.join(s)
def c12():
    ("the 'slip': loudness rule counted on both sides the gain is 13, on neither 4 to 6; the printed 8.6 is "
     "neither, and the file's plain point is best by neither")
    g = [fit(dict(cut=HIGH, le=0, sp=s, loud=l))['chi']-fit(dict(cut=HIGH, le=0, sp=s, loud=l), 'Og')['chi'] for s,
        l in (('surface', 1), ('D', 0), (None, 0))]; return near(g[0], 13.1,
            .4) and 4 < g[1] < 7 and 3.5 < g[
                2] < 6, (
                    'counted %.1f; left out %.1f (printed errors for the South Pole), %.1f (no South Pole)' % tuple(g))
def c13():
    ("chance and odds: 1 in 75 to 95 only if named beforehand; among 5 to 10 like it, 1 in 8 to 19; by the hint's "
     "own yardstick (Og flat over -0.1 to 0.1) its 24 to 1 falls to about 0.7 to 1")
    p = [erfc(s/sqrt(2)) for s in (2.47, 2.55)]; q = [1/(1-(1-a)**k) for a in p for k in (5, 10)]; o = [odds(-.0091,
        .0025), odds(-.00572, .00231), odds(-.0058, .0022)]; return near(np.log(o[0]), 3.2,
            .2) and .5 < o[1] < .9 and .5 < o[2] < 1.1 and min(q) > 7 and max(
                q) < 20, (
                    'one named: 1 in %.0f, %.0f; of 5 or 10: 1 in %s; odds: hint as printed %.0f (ln %.2f, print 3.2),'
                    ' test row %.2f, mine %.2f' % (1/p[0], 1/p[1], ', '.join('%.0f' % a for a in q), o[0],
                        np.log(o[0]), o[1], o[2]))
CH = [(c01, 'typo'), (c02, 'ties'), (c03, 'smear_turned'), (c04, 'no_smear'), (c05, 'tie_zero'), (c06, 'two_errors'),
    (c07, 'sp_stuck'), (c08, 'blind'), (c09, 'big_leak'), (c10, 'fog_stuck'), (c11, 'deaf_map'), (c12, 'always_loud'),
        (c13, 'narrow')]
def selftest():
    t = time.time(); k = 0
    for f, _ in CH: ok, s = f(); k += bool(ok); print('%s %s  %s\n      %s' % (f.__name__, 'ok  ' if ok else 'FAIL',
        f.__doc__, s), flush=True)
    print('%d of %d, %.0f s' % (k, len(CH), time.time()-t)); return k == len(CH)
def mutants():
    t = time.time(); k = 0
    for f, b in CH:
        BR.clear(); BR.add(b)
        try: ok, s = f()
        except Exception as x: ok, s = False, type(x).__name__
        BR.clear(); k += not ok; print('%s broken by %-12s %s  %s' % (f.__name__, b, 'NOT CAUGHT' if ok else 'caught',
            s[:110]), flush=True)
    print('%d of %d broken copies caught, %.0f s' % (k, len(CH), time.time()-t)); return k == len(CH)
def full():
    t = time.time(); T = [
        'data\tfree\tOg\terror\tsmear\terror\tneutrino_eV\terror\tfog\terror\tchi2'
        '\tgain_over_plain\tthe_fits_own_Og\tthe_fits_own_error']; own = {}
    p = os.path.join(HERE, '..', 'FIT-927.tsv')
    if os.path.exists(p):
        for l in open(p).read().split('\n')[1:]: q = l.split('\t'); own[tuple(q[:2])] = q[2:4] if len(q) > 3 else None
    def row(nm, D, frees, fix={}, twin=None):
        b = None
        for f in frees:
            r = fit(D, f,
                fix); b = r['chi'] if b is None and f == '' else b; g = lambda k, d, o=0.: ('%.*f\t%.*f' % (d,
                    r['val'][k]+o, d, r['err'][k])) if k in r['err'] else '-\t-'; tw = own.get((twin,
                        f or 'plain law')) or ['-', '-']
            T.append('\t'.join([nm, f or 'plain law', g('Og', 5), g('A', 4, 1.), g('m', 3), g('tau', 4),
                '%.2f' % r['chi'], '-' if b is None else '%.2f' % (b-r['chi'])]+tw))
    Y = ('', 'Og', 'A', 'Og A'); W = ('Og', 'Og A')
    for n, c in (('low cut', LOW), ('high cut', HIGH)):
        D = dict(cut=c); B = n+' + map + DESI'
        row(B+' [THE TEST]', D, Y, twin=B+' [THE TEST]'); row(n+' + DESI', dict(D, le=0), Y,
            twin=n+' + DESI'); row(n+' + map', dict(D, ba=0), Y, twin=n+' + map'); row(n+', light alone', dict(D,
                le=0, ba=0), Y, twin=n+', light alone')
        row(B+', without South Pole', dict(D, sp=None), Y, twin=B+', without South Pole'); row(B+', South Pole by its '
            'printed errors', dict(D, sp='D'), Y, twin=B+', South Pole errors independent'); row(B+', map with its '
                'simple table', dict(D, le='simple'), W, twin=B+', map with its simple table')
        for q in ('pl', 'ac', 'co'): row(B+', without '+dict(pl='Planck above l 30', ac='Atacama', co='low l')[q],
            dict(D, **{q: 0}), W, twin=B+', without '+dict(pl='Planck above l 30', ac='Atacama', co='low l')[q])
        row(B+', without fog data', dict(D, fog=None), Y, twin=B+', without fog data')
        for q in ((.0544, .0073), (.051, .006), (.060, .006), (.074, .006)): row(B+', fog %.4f(%.4f)' % q, dict(D,
            fog=q), ('Og A',), twin=B+', fog %.4f(%.4f)' % q)
        for i, g in enumerate(('BGS', 'LRG1', 'LRG2', 'LRG3+ELG1', 'ELG2', 'QSO', 'Lya')): k = np.ones(13,
            bool); k[[0] if i == 0 else [2*i-1, 2*i]] = 0; row(B+', DESI without '+g, dict(D, ba=k), ('Og A',),
                twin=B+', DESI without '+g)
        row(B+', lens-shaped blur felt by the map by half', dict(D, feel=.5), ('A', 'Og A'), twin=B+', lens-shaped '
            'blur felt by the map by half'); row(B+', more lensing in rings and map alike', dict(D, feel=1.), ('A',
                'Og A'))
        for m in (0., .10): row(B+', neutrino weight %.2f eV (S. Pole by printed errors)' % m, dict(D, sp='D'),
            ('Og A',), {'m': m}, twin=B+', neutrino weight %.2f eV' % m)
        row(B+', neutrino weight free (no S. Pole)', dict(D, sp=None), ('', 'm', 'Og m'))
    row('high cut + DESI, loudness rule left out, no S. Pole', dict(cut=HIGH, le=0, sp=None, loud=0), ('',
        'Og')); row('high cut + DESI, loudness rule left out, S. Pole by printed errors', dict(cut=HIGH, le=0, sp='D',
            loud=0), ('', 'Og'))
    T.append('# the rule on mock skies: truth (Og, smear)\thint of 2 errors seen, share\tthen goes/half/stays/too '
             'weak\thint as known beforehand: goes/half/stays/too weak')
    for o, a in ((0, 0), (0, .04), (0, .07), (0, .10), (0, .27), (-.0035, .07), (-.0035, .13), (-.007, 0), (-.0057,
        .05)): h, u, v = power(o, a); T.append('mock (%.4f, %.2f)\t%.3f\t%s\t%s' % (o, 1+a, h,
            '/'.join('%.3f' % q for q in u), '/'.join('%.3f' % q for q in v)))
    open(os.path.join(HERE, '..', 'CHECK-FIT-927.tsv'), 'w').write('\n'.join(T)+'\n'); print(len(T)-1,
        'rows, %.0f s' % (time.time()-t))
def words():
    """the changes are worked in: each new wording stands once, each old one is gone or stands inside its new one"""
    import re
    flat = lambda s: ' '.join(s.replace('¦', '|').replace('⏎', ' ').split())
    page = {'': flat(open(os.path.join(HERE, '..', 'FIT-927.md')).read())}
    page['py'] = flat(re.sub(r'''(['"])\s*\n\s*\1''', '', open(os.path.join(HERE, 'fit_927.py')).read()))
    k = b = 0
    for l in open(os.path.join(HERE, '..', 'CHECK-FIT-927.md')):
        if not l.startswith('|') or '«old words»' in l: continue
        q = [flat(x) for x in re.findall('«(.*?)»', l)]
        if len(q) != 2 or q[0].startswith(('**For M', 'No second reader')): continue
        c = page['py' if 'fit_927.py' in l.split('«')[0] else '']; k += 1
        bad = c.count(q[1]) != 1 or c.count(q[0]) > q[1].count(q[0]); b += bad
        if bad: print(c.count(q[1]), c.count(q[0]), q[0][:80])
    print(k, 'changes worked in,', b, 'wrong')
    return b == 0 and k == 13
if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']
    if '--selftest' in a: sys.exit(not selftest())
    if '--mutants' in a: sys.exit(not mutants())
    if '--words' in a: sys.exit(not words())
    if '--full' in a: full()
