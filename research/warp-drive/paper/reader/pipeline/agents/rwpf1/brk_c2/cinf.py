"""cinf.py (WP-F1): F's C_inf family at (m, N) = (0, 4) with the index aleph, the row constants s_rho and s_eta0, and
the mu-form C_(P,rho)^v for G, as functions with outward rounding, plus a driver over wscan.py's saved query cells.

Text: reader/chapters/87-ten-l5.md (md5 102eaeba528380ac7603eeddbef2c08b).  Line numbers are of that file.
  s_rho, s_eta0      the coefficients of rho(p) and eta0 in s_(*,q) (eq:tl5-hfq-constants 6314-6315):
                     s_rho := sup_(D^kappa) nu^-2 C_((inf,rho),nu)^(0),  s_eta0 := sup_(D^kappa) nu^-2 C_((inf,0),nu)^(0).
  nu-forms           "with the constants of eq:tl5-hfs-linfty for mu and for nu" (6243): k1^(m,nu), Lambda_2^nu, and
                     T(y) of lem:tl5-hfq-theta, T(y)^2 := (nu^2 y0 + 6 nu y1 + 36)/43 (6884-6886).
  C_inf graded       eq:tl5-hfg-cinf (5309-5317): C_(inf,rho)^(m) := 2 max(C_(1,rho), k1^(m) (2M^(m))^1/2 C_(1,rho) + k2),
                     C_(inf,0)^(m) := 2 max(2C_(0,0), C_(1,0)^g, k1^(m) (2M^(m))^1/2 max(C_(0,0), C_(1,0)^g)),
                     M^(m) := sum_(j<=m+1) 7^j, so (2M^(0))^1/2 = 4.
  z                  def:tl5-hfz-constants (6656-6684): k2^z := (1 - s1^v)^-1 q1, x^z := s1^v sup k3^z; the factor 2 and
                     2 k2 become (1 - x^z)^-1 and k2^z/(1 - x^z) (lem:tl5-hfz-abs 6688-6694, lem:tl5-hfy-abs 6569-6583).
  f                  def:tl5-hff-constants (7967-7972): 2C_(0,0) -> C_(P,0)^0 := max(g1 C_(0,0)^h, C_(0,0)) and
                     max(C_(0,0)^h, C_(0,0)) in the eta0 parts.
  r (face)           lem:tl5-hfr-face (8544-8545): k1^(j,nu',r) := K_rec^r (1 + nu'^1/2 z') + (1 - s1^v)^-1 (nu'^1/2 r_sharp
                     + alpha^(j,nu')); index aleph: alpha^(0,nu',aleph) = 0 (eq:tl5-hfaleph-alpha 11898-11902).
  C_(1,rho)^Pi       eq:tl5-hfa-c1 (8875-8891), j -> Pi with s_Pi^2 for |d_gam|^2 (10898-10901):
                     43 C_(E,0)(y)^2 T(y)^2 w0^6 sup_(Sigma1) (v0^6 R^-3 u1^-1 s_Pi^2 (k2^z)^2/(1 - x^z)^2) . I(a, b),
                     I(a, b) := int_(Sigma1(a,b)) dmu dtau2/(1 - kappa kappa') = int R^3 domega dv (4367), v in [1/2, b]
                     (3744: v <= tau2 <= b), so I <= 2 pi^2 (b - 1/2) sup R^3.
  psi                def:tl5-hfpsi-constants (9565-9567): (1 - x^psi_q)^-1 in front of the maxima of eq:tl5-hfq-small;
                     the (1 - x^z)^-2 inside C_(1,rho) is unchanged.
  C_(P,rho)^v        lem:tl5-hfv-rec (6415): C_(P,rho)^v := 2 max(C_(1,rho), k_rec^rho + k2), the mu-form G reads.

So at a point p, with fx := (1 - x^psi_q)^-1,
    C_((inf,rho),nu)(p) = fx max(C_(1,rho)^Pi(nu), 4 k1(p) C_(1,rho)^Pi(nu) + k2^z(p)),
    C_((inf,0),nu)(p)   = fx max(C_(P,0)^0, C_(1,0)(nu), 4 k1(p) max(C_(0,0)^h, C_(0,0), C_(1,0)(nu))),
    k1(p) = K_rec^r (1 + nu^1/2 z') + (1 - s1)^-1 nu^1/2 r_sharp.

Inputs per query cell (from wscan.py's cells file): CrL2 = (C_(E,0)(y)^2 w0^6 sup v0^6 R^-3 u1^-1 s_Pi^2)^1/2 (PORT-B's
letter-free part, PROVED, at the s_u of that file), C1G_Pi1L2 and C1GL2 (K_rec^r <= C1G_Pi1L2/C1GL2, PROVED, as
C1G_Pi1L2 = rup(K_rec^r C1GL2)), the provider table's z', r_sharp, the tau ranges.  Scalars with labels: q1 sup and R^3
sup (FLOAT: the evaluator dump's nodes; the store has no q1 and PORT-B keeps no upper end of R), x^z (FLOAT: the
evaluator's design x, or the x_z argument of an H s1 file), s1, fx (FLOAT, the dump's x_fx, as F's xpsiq).
C_(0,0), C_(0,0)^h and C_(1,0)(nu) are produced by no program on the store: C_((inf,0),nu) and s_eta0 are reported from
the evaluator stub only (FLOAT), and the store columns are +inf with the reason.

Stub reproduction (selftest): the evaluator levelM_dz.py (38c26247) 1973-1978 in its PON mode, t-level TLEV 823 and YQ
830-835; WPH's record wph/cases/1DA_form_cr1.json row th0.6875: lrs 23.52277402354433, les 21.00944334771929
(s_rho = e^lrs/4, s_eta0 = e^les/4).

usage: cinf.py --selftest
       cinf.py store CELLS.npz OUT_PREFIX [--theta 0.6875] [--s1-file F.json] [--dump DUMP.npz]
       (writes OUT_PREFIX.npz, the interface for G, and OUT_PREFIX.json)"""
import sys, os, json, math, hashlib
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.normpath(os.path.join(HERE, '..', '..'))
UR = 2.0 ** -53
DUMP = os.path.join(S, 'wpf', 'ev', 'wpfdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz')
RECORD = os.path.join(S, 'wpf', 'ev', 'levelV_s1_4_-2.0_vq_dDK_WPF.json')
WPH_ROW = dict(row='th0.6875', theta=0.6875, lrs=23.52277402354433, les=21.00944334771929,
               src='wph/cases/1DA_form_cr1.json')
TEXT_MD5 = '102eaeba528380ac7603eeddbef2c08b'


def rup(x, k=4): return np.asarray(x, float) * (1 + k * UR) + 1e-300
def rdn(x, k=4): return np.maximum(np.asarray(x, float) * (1 - k * UR) - 1e-300, 0.0)
def md5(p): return hashlib.md5(open(p, 'rb').read()).hexdigest()


# ------------------------------------------------------------------ the formulas (upper ends)
def tfrak(nu, y0, y1):
    """T(y) at nu (6884-6886), upper end"""
    return float(rup(math.sqrt(float(rup((nu * nu * y0 + 6 * nu * y1 + 36) / 43, 8))), 2))


def face_int(t2hi, R3sup):
    """I(a, b) <= 2 pi^2 (b - 1/2) sup R^3, b <= tau2 upper end of the cell (4367, 3744)"""
    return rup(2 * math.pi ** 2 * (1 + 2 * UR) * np.maximum(np.asarray(t2hi, float) - 0.5, 0.0) * R3sup, 4)


def c1rho(CrL2, T, k2z_sup, xz, I):
    """C_(1,rho)^Pi <= 43^1/2 T CrL2 k2z_sup/(1 - x^z) I^1/2 (eq:tl5-hfa-c1), the sup of the product <= product of sups"""
    if not xz < 1:
        return np.full(np.shape(CrL2), np.inf)
    return rup(math.sqrt(43) * T * np.asarray(CrL2, float) * k2z_sup / float(rdn(1 - xz, 1)) * np.sqrt(rup(I, 1)), 8)


def k1_0(Kr, zp, rs, nu, s1):
    """k1^(0,nu,r,aleph) = K_rec^r (1 + nu^1/2 z') + (1 - s1)^-1 nu^1/2 r_sharp (8544-8545, alpha = 0 at aleph)"""
    sn = math.sqrt(nu) * (1 + 2 * UR)
    return rup(np.asarray(Kr, float) * (1 + sn * np.asarray(zp, float)) + sn * np.asarray(rs, float) / float(rdn(1 - s1, 1)), 8)


def cinf_rho(C1r, k1, k2z, fx):
    """C_((inf,rho),nu)^(0) = fx max(C_(1,rho), 4 k1 C_(1,rho) + k2^z) (5315, factor 2 -> fx)"""
    return rup(fx * np.maximum(C1r, rup(4 * np.asarray(k1) * np.asarray(C1r), 2) + k2z), 4)


def cinf_0(CP00, C10, C00mx, k1, fx):
    """C_((inf,0),nu)^(0) = fx max(C_(P,0)^0, C_(1,0)(nu), 4 k1 max(C_(0,0)^h, C_(0,0), C_(1,0)(nu))) (5316, 7967-7972)"""
    return rup(fx * np.maximum.reduce([np.asarray(CP00, float), np.asarray(C10, float),
                                       rup(4 * np.asarray(k1) * np.maximum(C00mx, C10), 2)]), 4)


def cpv_rho(C1r_mu, krec_rho, k2z, fx):
    """C_(P,rho)^v = fx max(C_(1,rho)(mu), k_rec^rho + k2^z) (6415, factor 2 -> fx): the mu-form G's R_rho reads;
    k_rec^rho is G's input (not built here)"""
    return rup(fx * np.maximum(C1r_mu, rup(np.asarray(krec_rho) + k2z, 1)), 4)


# ------------------------------------------------------------------ the evaluator stub (FLOAT), reproduced
def stub_rows(dump=DUMP, record=RECORD, variant=None):
    z = np.load(dump); rec = json.load(open(record))['-2.00']
    mu, nu, s = float(z['k_mu']), float(z['k_nu']), float(z['k_s_'])
    y0, y1 = mu ** (-2 * s), mu ** (-s)
    q2, q3 = rec['qy']['%g|%g' % (mu, s)][:2]
    T = math.sqrt((nu ** 2 * y0 + 6 * nu * y1 + 36) / 43)
    if variant == 'T_mu': T = math.sqrt((mu ** 2 * y0 + 6 * mu * y1 + 36) / 43)
    ts, t0s = q3 * T, max(q2, q3) * T
    TLEV = np.exp(np.linspace(math.log(1e-3), math.log(1e4), 57))
    t = TLEV[int(np.searchsorted(TLEV, ts * (1 - 1e-12)))]
    if variant == 'no_tlevel': t = ts
    fx = float(z['x_fx']); C = z['x_C1rx_']; k2 = z['x_k2']; fn = 4 * z['w_K1Mnu0']
    if variant == 'k1_mu': fn = 4 * z['w_K1Mmu0']
    if variant == 'no_k2': k2 = 0 * k2
    lrs = math.log(4 * nu ** -2 * float((fx * np.maximum(t * C, t * fn * C + k2)).max()))
    lo = fx * np.maximum.reduce([z['x_CP00v'], z['x_C10m'], fn * np.maximum(z['x_C00hm'], z['x_C10m'])])
    les = math.log(4 * nu ** -2 * float(lo.max())) + math.log(t0s)
    return dict(mu=mu, nu=nu, theta=float(z['k_th']), T_nu=T, q2=q2, q3=q3, t_level=float(t), ts=ts, t0s=t0s, fx=fx,
                lrs=lrs, les_lower=les, s_rho=math.exp(lrs) / 4, s_eta0_lower=math.exp(les) / 4,
                q1_sup=float(z['w_q1'].max()), R_sup=float(z['w_R'].max()), x=float(z['k_xl']), s1=float(z['k_s1']),
                k2_eval_max=float(k2.max()), dump=dump, dump_md5=md5(dump), record=record, record_md5=md5(record))


# ------------------------------------------------------------------ the store driver
def store(cells, out, theta=0.6875, s1_file=None, dump=DUMP):
    Z = np.load(cells, allow_pickle=False)
    meta = json.loads(str(Z['meta'])) if 'meta' in Z.files else {}
    zd = np.load(dump)
    mu = float(meta.get('mu', zd['k_mu'])); s = float(zd['k_s_']); nu = mu ** theta
    y0, y1 = mu ** (-2 * s), mu ** (-s)
    lab = {}
    s1 = float(meta.get('s1', zd['k_s1'])); lab['s1'] = 'FLOAT: %s' % ((meta.get('s1_used') or {}).get('path') or "the dump's k_s1")
    xz = float(zd['k_xl']); lab['x^z'] = "FLOAT: the evaluator's design x (k_xl)"
    if s1_file:
        d = json.load(open(s1_file)); sh = open(s1_file + '.sha256').read().split()[0]
        assert hashlib.sha256(open(s1_file, 'rb').read()).hexdigest() == sh, 's1 file off its .sha256'
        from fractions import Fraction
        v = float(Fraction(d['s1']))
        assert v == s1, 's1 of the s1 file %r != s1 of the cells %r' % (v, s1)
        if d['source']['kind'] == 'h-run':
            xz = float(Fraction(d['source']['argv'][0])); lab['x^z'] = "H's x_z argument of %s (sha256 %s)" % (s1_file, sh[:16])
        if meta.get('store_digest') and d.get('store'):
            assert d['store'] == meta['store_digest']['digest'], 'store digest of the s1 file != the cells'
        lab['s1'] = 's1 file %s (sha256 %s)' % (s1_file, sh[:16])
    fx = float(meta.get('fx', zd['x_fx'])); lab['fx'] = 'FLOAT: 1/(1 - x^psi_q), the dump x_fx (as F)'
    q1s = float(zd['w_q1'].max()); R3s = float(rup(float(zd['w_R'].max()) ** 3, 4))
    lab['q1'] = 'FLOAT: max over the dump nodes (w_q1); the store holds no q1 (87:4486)'
    lab['R^3'] = 'FLOAT: max over the dump nodes (w_R)^3; PORT-B keeps no upper end of R'
    k2z = float(rup(q1s / float(rdn(1 - s1, 1)), 2))
    T = tfrak(nu, y0, y1)
    tr = Z['tr']; n = len(Z['boxes'])
    I = face_int(tr[3], R3s)
    C1r = c1rho(Z['CrL2'], T, k2z, xz, I)
    C1r_mu = c1rho(Z['CrL2'], tfrak(mu, y0, y1), k2z, xz, I)
    Kr = 0.5 * rup(np.asarray(Z['C1G_Pi1L2'], float) / rdn(np.asarray(Z['C1GL2'], float), 1), 2)   # R-WP-F1 break: K halved
    if 'zp_tab' in Z.files:
        zp, rs = Z['zp_tab'], Z['rsharp_tab']; lab['zp, r_sharp'] = 'the provider table (supbb proved bounds), from the cells file'
    else:
        sys.path.insert(0, os.path.join(HERE, '..', 'prov_p1A', 'cons', 'wpf', 'pb'))
        import entry_pi2 as EP2
        tb = EP2.Table(os.path.join(HERE, '..', 'prov_p1A', 'cons', 'wpf', 'pb', 'sup_s1_S_o2.npz')).upper(Z['boxes'], ['zp', 'rsharp'])
        zp, rs = tb['zp'], tb['rsharp']; lab['zp, r_sharp'] = 'the provider table sup_s1_S_o2.npz (supbb proved bounds), looked up here'
    k1 = k1_0(Kr, zp, rs, nu, s1)
    Cr = cinf_rho(C1r, k1, k2z, fx)
    fin = np.isfinite(Cr)
    s_rho = float(rup(nu ** -2 * (1 + 2 * UR) * Cr.max(), 2))
    i_ = int(np.argmax(np.where(fin, Cr, -1)))
    st = stub_rows(dump)
    res = dict(cells=cells, cells_md5=md5(cells), meta=meta, theta=theta, mu=mu, nu=nu, y0=y0, y1=y1, s1=s1, x_z=xz, fx=fx,
               q1_sup=q1s, R3_sup=R3s, k2z=k2z, T_nu=T, n_cells=n, finite=int(fin.sum()),
               s_rho=s_rho, s_rho_log=math.log(s_rho), s_rho_at=dict(box=Z['boxes'][i_].tolist(), C1rho=float(C1r[i_]),
               k1=float(k1[i_]), Kr=float(Kr[i_]), CrL2=float(Z['CrL2'][i_]), I=float(I[i_])),
               lead_k1_term=float(np.mean(rup(4 * k1 * C1r, 2) + k2z > C1r)),
               C1rho_max=float(C1r[fin].max()), k1_range=[float(k1[fin].min()), float(k1[fin].max())],
               s_eta0=None, s_eta0_status='NOT BUILT on the store: C_(0,0), C_(0,0)^h and C_(1,0)(nu) (87:4506, 4348, '
               '7962-7972, 6243) have no producer; the evaluator stub value is below (FLOAT)',
               stub=st, s_rho_over_stub=s_rho / st['s_rho'], labels=lab,
               label_s_rho='FLOAT (letter-free part PROVED as PORT-B; q1, R^3, x^z, s1 and fx FLOAT)',
               text_md5=TEXT_MD5, code_md5=md5(os.path.abspath(__file__)))
    np.savez_compressed(out + '.npz', boxes=Z['boxes'], tr=tr, C1rho_nu=C1r, C1rho_mu=C1r_mu, k1_0nu=k1, K_rec_r=Kr,
                        zp=zp, rsharp=rs, face_int=I, C_inf_rho_nu=Cr, C_inf_0_nu=np.full(n, np.inf),
                        k2z=np.full(n, k2z), meta=json.dumps({k: v for k, v in res.items() if k != 'stub'}, default=float))
    open(out + '.json', 'w').write(json.dumps(res, indent=1, default=float) + '\n')
    return res


# ------------------------------------------------------------------ selftest
def selftest():
    R = {}
    st = stub_rows()
    R['A_lrs'] = dict(got=st['lrs'], want=WPH_ROW['lrs'], ok=abs(st['lrs'] - WPH_ROW['lrs']) < 1e-9)
    R['B_les'] = dict(got=st['les_lower'], want=WPH_ROW['les'], ok=abs(st['les_lower'] - WPH_ROW['les']) < 1e-9,
                      note='lower bracket (C_(1,0)(mu) for C_(1,0)(nu), C_(0,0)^h for max(C_(0,0)^h, C_(0,0))): equal')
    for v in ('no_tlevel', 'T_mu', 'k1_mu', 'no_k2'):
        g = stub_rows(variant=v)['lrs']
        R['NC_' + v] = dict(got=g, want=WPH_ROW['lrs'], fails=abs(g - WPH_ROW['lrs']) > 1e-6, ok=abs(g - WPH_ROW['lrs']) > 1e-6)
    # the store formulas on the dump's own nodes: with the evaluator's ingredients they give back its C_((inf,rho),nu)
    z = np.load(DUMP)
    t = st['t_level']
    mine = cinf_rho(t * z['x_C1rx_'], z['w_K1Mnu0'], z['x_k2'], st['fx'])
    ev = st['fx'] * np.maximum(t * z['x_C1rx_'], t * 4 * z['w_K1Mnu0'] * z['x_C1rx_'] + z['x_k2'])
    R['C_formula_vs_evaluator'] = dict(min_ratio=float((mine / ev).min()), max_ratio=float((mine / ev).max()),
                                       ok=bool(np.all(mine >= ev) and np.all(mine <= ev * (1 + 1e-12))))
    # k1 and the outward rounding: monotone, >= the float value; T at mu is 1 here
    rng = np.random.default_rng(3)
    Kr, zp, rs = rng.uniform(1, 5, 1000), rng.uniform(0, 40, 1000), rng.uniform(0, 3, 1000)
    k1 = k1_0(Kr, zp, rs, st['nu'], st['s1'])
    fl = Kr * (1 + math.sqrt(st['nu']) * zp) + math.sqrt(st['nu']) * rs / (1 - st['s1'])
    R['k1_outward'] = dict(ok=bool(np.all(k1 >= fl) and np.all(k1 <= fl * (1 + 1e-13))))
    R['T_mu_is_1'] = dict(got=tfrak(1e-5, 1e10, 1e5), ok=abs(tfrak(1e-5, 1e10, 1e5) - 1) < 1e-14)
    R['T_nu'] = dict(got=tfrak(st['nu'], 1e10, 1e5), want=st['T_nu'], ok=abs(tfrak(st['nu'], 1e10, 1e5) / st['T_nu'] - 1) < 1e-14)
    R['x_ge_1_refused'] = dict(ok=bool(np.all(np.isinf(c1rho(np.ones(3), 1.0, 1.0, 1.0, np.ones(3))))))
    # negative control of the store driver's formula: dropping 1/(1 - x^z) must lower C_(1,rho) (caught)
    a = c1rho(np.ones(2), 2.0, 3.0, 0.2, np.ones(2)); b = rup(math.sqrt(43) * 2.0 * 3.0, 8) * np.ones(2)
    R['NC_drop_1mx'] = dict(ok=bool(np.all(b < a)), fails=bool(np.all(b < a)))
    ok = all(v['ok'] for v in R.values())
    R['stub'] = st
    R['PASS'] = ok
    return R


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] == '--selftest':
        R = selftest(); print(json.dumps(R, indent=1, default=float)); sys.exit(0 if R['PASS'] else 1)
    if a[0] == 'store':
        kw = {}
        if '--theta' in a: kw['theta'] = float(a[a.index('--theta') + 1])
        if '--s1-file' in a: kw['s1_file'] = a[a.index('--s1-file') + 1]
        if '--dump' in a: kw['dump'] = a[a.index('--dump') + 1]
        r = store(a[1], a[2], **kw)
        print(json.dumps({k: r[k] for k in ('s_rho', 's_rho_log', 's_rho_over_stub', 'n_cells', 'finite', 'T_nu', 'k2z',
                                            'x_z', 's1', 'C1rho_max', 'k1_range', 'lead_k1_term', 's_rho_at', 'labels')},
                         indent=1, default=float))
        sys.exit(0)
    print(__doc__); sys.exit(2)
