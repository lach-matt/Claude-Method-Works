"""cinf.py (WP-F1, fixed by R-WP-F1 2026-12-13): F's C_inf family at (m, N) = (0, 4) with the index aleph, the row constants s_rho and s_eta0, and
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
  k1 (R-WP-F1 fix)   def:tl5-hfp-constants (6865): k1^(j,nu',p) := k_sharp K_rec (1 + nu'^1/2 z') + (1 - s1^v)^-1 (nu'^1/2
                     r_sharp + alpha^(j,nu')); index aleph: alpha^(0,nu',aleph) = 0 (eq:tl5-hfaleph-alpha 11898-11902).  NOT
                     K_rec^r: at the index r, K_rec^r replaces k_sharp K_rec only in k1^D, k1^p and the second derivatives
                     of the first-order step (8790; lem:tl5-hfr-face 8544-8566), and "the constants k1^(j,.,p) wherever they
                     enter other than through the first-order constants, among them the products and the parts with rho
                     and eta0 of the bounds at a point" are unchanged (8802-8803; lem:tl5-hfr-face (c) 8558-8559).  The
                     evaluator agrees (levelM_dz.py 855, 896: KSK = k_sharp Krec in K1M).  k_sharp K_rec per cell comes
                     from ksharp.py (--ksharp, PROVED, lf3 at u = 1); without it, k_sharp K_rec <= c(h) K_rec^r with
                     c(h) = (k_sharp^2/(k_sharp^2 - 3 k_tr^2))^1/2 ~ (5/2)^1/2 (sharp_factor), sound but up to 1.58x loose.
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
    k1(p) = k_sharp K_rec (1 + nu^1/2 z') + (1 - s1)^-1 nu^1/2 r_sharp.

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
       cinf.py store CELLS.npz OUT_PREFIX [--theta 0.6875] [--s1-file F.json] [--dump DUMP.npz] [--ksharp KS.npz]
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


def sharp_factor(h='2e-4'):
    """c(h), upper end, with k_sharp(h) K_rec <= c(h) K_rec^r: lf3.item4's closed form K_rec^r^2 = lambda_max of
    [[(ks2 - 3 kt2) A, w], [w, (ks2 - kt2) L]] >= (ks2 - 3 kt2) max(A, L) (a largest eigenvalue is at least each diagonal
    entry; at h = 0 this is 87:8785-8788: K_rec^r^2 >= 2|T|^-2 and >= 4 lam_M^-1), and K_rec^2 = max(A, L) (4219), so
    ks2 K_rec^2 <= ks2/(ks2 - 3 kt2) K_rec^r^2.  ks2/(ks2 - 3kt2) decreases in ks2 and increases in kt2: the upper end
    takes ks2 low, kt2 high (exact rationals, sqrt2 bracketed as lf3.sharp_consts)."""
    from fractions import Fraction as Fr
    hq = Fr(h); s2lo, s2hi = Fr(14142135623730950, 10 ** 16), Fr(14142135623730951, 10 ** 16)
    ks2_lo = 1 + (2 + s2lo * hq) ** 2 / (1 - hq) ** 2
    kt2_hi = (1 + hq / s2lo) / (1 - hq) ** 2
    q = ks2_lo / (ks2_lo - 3 * kt2_hi)
    qf = float(q); qf = qf if Fr(qf) >= q else math.nextafter(qf, math.inf)
    return float(rup(math.sqrt(qf), 2))


def k1_0(Kr, zp, rs, nu, s1):
    """k1^(0,nu,p,aleph) = K (1 + nu^1/2 z') + (1 - s1)^-1 nu^1/2 r_sharp (6865, alpha = 0 at aleph), K an upper end of
    k_sharp K_rec (NOT K_rec^r: 8802-8803).  The argument is named Kr for the original's callers; pass k_sharp K_rec."""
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
def store(cells, out, theta=0.6875, s1_file=None, dump=DUMP, ksharp=None):
    for f_ in (out + '.npz', out + '.json'):                # R-WP-F1: no pass overwrites another
        if os.path.lexists(f_):
            raise ValueError('REFUSED: %s exists' % f_)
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
        if hashlib.sha256(open(s1_file, 'rb').read()).hexdigest() != sh:
            raise ValueError('REFUSED: s1 file off its .sha256')
        from fractions import Fraction
        v = float(Fraction(d['s1']))
        if v != s1:
            raise ValueError('REFUSED: s1 of the s1 file %r != s1 of the cells %r' % (v, s1))
        if d['source']['kind'] == 'h-run':
            xz = float(Fraction(d['source']['argv'][0])); lab['x^z'] = "H's x_z argument of %s (sha256 %s)" % (s1_file, sh[:16])
        # R-WP-F1: s1file.make_h writes store = {'digest': D} (s1file.py 119-120); the original compared that dict with
        # the string, so it refused every s1 file made with --store-digest.  A missing digest on either side is refused.
        cd = (meta.get('store_digest') or {}).get('digest')
        fd = d.get('store'); fd = fd.get('digest') if isinstance(fd, dict) else fd
        if cd is None or fd is None or cd != fd:
            raise ValueError('REFUSED: store digest of the s1 file (%s) != the cells (%s)' % (fd, cd))
        lab['s1'] = 's1 file %s (sha256 %s)' % (s1_file, sh[:16])
    fx = float(meta.get('fx', zd['x_fx'])); lab['fx'] = 'FLOAT: 1/(1 - x^psi_q), x_fx of %s (as F)' % ("F's dump (cells meta %s)" % meta.get('dump') if 'fx' in meta else dump)
    q1s = float(zd['w_q1'].max()); R3s = float(rup(float(zd['w_R'].max()) ** 3, 4))
    lab['q1'] = 'FLOAT: max over the dump nodes (w_q1); the store holds no q1 (87:4486)'
    lab['R^3'] = 'FLOAT: max over the dump nodes (w_R)^3; PORT-B keeps no upper end of R'
    k2z = float(rup(q1s / float(rdn(1 - s1, 1)), 2))
    T = tfrak(nu, y0, y1)
    tr = Z['tr']; n = len(Z['boxes'])
    I = face_int(tr[3], R3s)
    C1r = c1rho(Z['CrL2'], T, k2z, xz, I)
    C1r_mu = c1rho(Z['CrL2'], tfrak(mu, y0, y1), k2z, xz, I)
    Kr = rup(np.asarray(Z['C1G_Pi1L2'], float) / rdn(np.asarray(Z['C1GL2'], float), 1), 2)        # K_rec^r (kept)
    if ksharp:
        KZ = np.load(ksharp, allow_pickle=False); km = json.loads(str(KZ['meta']))
        if km.get('cells_md5') != md5(cells) or not np.array_equal(KZ['boxes'], Z['boxes']):
            raise ValueError('REFUSED: the k_sharp K_rec file %s is not of these cells' % ksharp)
        Ksk = np.maximum(np.asarray(KZ['Ksharp_up'], float), Kr)
        lab['k_sharp K_rec'] = 'PROVED: ksharp.py (lf3.item4, u = 1, h = %s) per cell, %s; max with K_rec^r on %d cells' % (
            km.get('h'), ksharp, int(np.sum(Kr > KZ['Ksharp_up'])))
    elif 'Ksharp_tab' in Z.files:
        Ksk = np.maximum(np.asarray(Z['Ksharp_tab'], float), Kr)
        lab['k_sharp K_rec'] = 'PROVED: the cells file (fixed wscan.ksharp_cells: lf3.item4, u = 1, h = 2e-4)'
    else:
        cK = sharp_factor('2e-4'); Ksk = rup(cK * Kr, 2)
        lab['k_sharp K_rec'] = 'PROVED bound: c(h) K_rec^r, c(2e-4) = %r (sharp_factor); up to 1.58x above k_sharp K_rec' % cK
    if 'zp_tab' in Z.files:
        zp, rs = Z['zp_tab'], Z['rsharp_tab']; lab['zp, r_sharp'] = 'the provider table (supbb proved bounds), from the cells file'
    else:
        sys.path.insert(0, os.path.join(HERE, '..', 'prov_p1A', 'cons', 'wpf', 'pb'))
        import entry_pi2 as EP2
        tb = EP2.Table(os.path.join(HERE, '..', 'prov_p1A', 'cons', 'wpf', 'pb', 'sup_s1_S_o2.npz')).upper(Z['boxes'], ['zp', 'rsharp'])
        zp, rs = tb['zp'], tb['rsharp']; lab['zp, r_sharp'] = 'the provider table sup_s1_S_o2.npz (supbb proved bounds), looked up here'
    k1 = k1_0(Ksk, zp, rs, nu, s1)
    Cr = cinf_rho(C1r, k1, k2z, fx)
    fin = np.isfinite(Cr)
    s_rho = float(rup(nu ** -2 * (1 + 2 * UR) * Cr.max(), 2))
    i_ = int(np.argmax(np.where(fin, Cr, -1)))
    st = stub_rows(dump)
    su_spec = json.loads(str(Z['su_spec'])) if 'su_spec' in Z.files else None   # R-WP-F1: the choice file and its sha256
    res = dict(cells=cells, cells_md5=md5(cells), meta=meta, su_spec=su_spec, theta=theta, mu=mu, nu=nu, y0=y0, y1=y1, s1=s1, x_z=xz, fx=fx,
               q1_sup=q1s, R3_sup=R3s, k2z=k2z, T_nu=T, n_cells=n, finite=int(fin.sum()),
               s_rho=s_rho, s_rho_log=math.log(s_rho), s_rho_at=dict(box=Z['boxes'][i_].tolist(), C1rho=float(C1r[i_]),
               k1=float(k1[i_]), Kr=float(Kr[i_]), Ksharp_Krec=float(Ksk[i_]), CrL2=float(Z['CrL2'][i_]), I=float(I[i_])),
               lead_k1_term=float(np.mean(rup(4 * k1 * C1r, 2) + k2z > C1r)),
               C1rho_max=float(C1r[fin].max()), k1_range=[float(k1[fin].min()), float(k1[fin].max())],
               s_eta0=None, s_eta0_status='NOT BUILT on the store: C_(0,0), C_(0,0)^h and C_(1,0)(nu) (87:4506, 4348, '
               '7962-7972, 6243) have no producer; the evaluator stub value is below (FLOAT)',
               stub=st, s_rho_over_stub=s_rho / st['s_rho'], labels=lab,
               label_s_rho='FLOAT (letter-free part PROVED as PORT-B; k_sharp K_rec as labelled; q1, R^3, x^z, s1 and fx FLOAT)',
               text_md5=TEXT_MD5, code_md5=md5(os.path.abspath(__file__)))
    np.savez_compressed(out + '.npz', boxes=Z['boxes'], tr=tr, C1rho_nu=C1r, C1rho_mu=C1r_mu, k1_0nu=k1, K_rec_r=Kr, Ksharp_Krec=Ksk,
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
    R.update(selftest_fix(st))
    ok = all(v['ok'] for v in R.values())
    R['stub'] = st
    R['PASS'] = ok
    return R


def selftest_fix(st):
    """R-WP-F1's additions: each one fails on a break of the code it names (breaks tried: sup R^3 dropped from face_int;
    K halved in store(); K_rec^r used in place of k_sharp K_rec; the s1 file's store digest compared as a dict)"""
    from fractions import Fraction as Fr
    import tempfile
    R = {}
    # face_int against exact rationals, pi bracketed by its two neighbouring doubles
    pl, ph = Fr(math.pi), Fr(math.nextafter(math.pi, math.inf))
    if pl > Fr(314159265358979323846, 10 ** 20): pl, ph = Fr(math.nextafter(math.pi, -math.inf)), Fr(math.pi)
    rng = np.random.default_rng(11); b = rng.uniform(0.4, 1.6, 200); R3 = float(rng.uniform(1, 3000))
    fi = face_int(b, R3)
    ex = [2 * ph * ph * max(Fr(float(x)) - Fr(1, 2), Fr(0)) * Fr(R3) for x in b]
    R['FIX_face_int_exact'] = dict(ok=bool(all(Fr(float(f)) >= e for f, e in zip(fi, ex)) and
                                           all(float(f) <= float(e) * (1 + 1e-13) + 1e-300 for f, e in zip(fi, ex))))
    # sharp_factor: (5/2)^1/2 at h = 0, a little below at 2e-4 (ks2/(ks2 - 3kt2) decreases in h; valid since K_rec^r is
    # formed at the same h); the evaluator's own nodes keep KSK/KRR under it (FLOAT)
    c0, c2 = sharp_factor('0'), sharp_factor('2e-4')
    z = np.load(DUMP); rr = np.asarray(z['w_KSK'], float) / np.asarray(z['w_KRR'], float)
    R['FIX_sharp_factor'] = dict(c0=c0, c2e4=c2, ksk_over_krr=[float(rr.min()), float(rr.max())],
                                 ok=bool(abs(c0 / math.sqrt(2.5) - 1) < 1e-14 and c2 <= c0 and c2 > c0 * 0.998
                                         and rr.max() <= c2 and rr.min() >= 1 - 1e-12))
    # store() on synthetic cells against an independent float computation (3 cells), with and without k_sharp K_rec
    with tempfile.TemporaryDirectory(dir=os.environ.get('CINF_TMP', HERE)) as td:
        n = 3
        bxs = np.array([[[-0.1, -0.05], [0.1, 0.2], [-0.06, -0.03]]] * n, float)
        bxs[:, 0, 0] += np.arange(n) * 0.01
        tr = np.array([[0.5] * n, [0.6] * n, [0.5] * n, [0.8, 1.0, 1.3]], float)
        CrL2 = np.array([1e-3, 2e-3, 1.5e-3]); C1GL2 = np.array([0.7, 0.9, 1.1]); Krr = np.array([1.5, 2.0, 1.2])
        C1G = Krr * C1GL2 * (1 + 1e-15)
        zp = np.array([150.0, 80.0, 10.0]); rs = np.array([0.5, 1.0, 2.0])
        meta = dict(mu=1e-5, s1=1.1636501258745998e-04, fx=1.0116994, store_digest=dict(digest='d' * 64))
        cf = os.path.join(td, 'cells.npz')
        np.savez_compressed(cf, boxes=bxs, tr=tr, CrL2=CrL2, C1G_Pi1L2=C1G, C1GL2=C1GL2, zp_tab=zp, rsharp_tab=rs,
                            meta=json.dumps(meta))
        KS = Krr * np.array([1.58, 1.2, 1.0])
        kf = os.path.join(td, 'ks.npz')
        np.savez_compressed(kf, boxes=bxs, Ksharp_up=KS, Krecr_up=Krr, meta=json.dumps(dict(cells_md5=md5(cf), h='2e-4')))
        nu = meta['mu'] ** 0.6875; s_ = float(z['k_s_']); y0, y1 = meta['mu'] ** (-2 * s_), meta['mu'] ** (-s_)
        T = math.sqrt((nu * nu * y0 + 6 * nu * y1 + 36) / 43); xz = float(z['k_xl']); s1 = meta['s1']
        k2 = float(z['w_q1'].max()) / (1 - s1); R3s = float(z['w_R'].max()) ** 3
        def want(K):
            I = 2 * math.pi ** 2 * (tr[3] - 0.5) * R3s
            C1 = math.sqrt(43) * T * CrL2 * k2 / (1 - xz) * np.sqrt(I)
            k1 = K * (1 + math.sqrt(nu) * zp) + math.sqrt(nu) * rs / (1 - s1)
            return nu ** -2 * float((meta['fx'] * np.maximum(C1, 4 * k1 * C1 + k2)).max())
        r1 = store(cf, os.path.join(td, 'o1'), ksharp=kf); w1 = want(np.maximum(KS, Krr))
        r0 = store(cf, os.path.join(td, 'o0')); w0 = want(sharp_factor('2e-4') * Krr); wr = want(Krr)
        R['FIX_store_ksharp'] = dict(got=r1['s_rho'], want=w1, ok=bool(w1 <= r1['s_rho'] <= w1 * (1 + 1e-12)))
        R['FIX_store_fallback'] = dict(got=r0['s_rho'], want=w0, ok=bool(w0 <= r0['s_rho'] <= w0 * (1 + 1e-12)))
        R['FIX_not_Krecr'] = dict(krecr_value=wr, ok=bool(r1['s_rho'] > wr * (1 + 1e-6) and r0['s_rho'] > wr * (1 + 1e-6)))
        # a k_sharp file of other cells is refused
        np.savez_compressed(kf, boxes=bxs, Ksharp_up=KS, Krecr_up=Krr, meta=json.dumps(dict(cells_md5='0' * 32, h='2e-4')))
        try:
            store(cf, os.path.join(td, 'o2'), ksharp=kf); R['FIX_ksharp_other_refused'] = dict(ok=False)
        except ValueError:
            R['FIX_ksharp_other_refused'] = dict(ok=True)
        # the s1 file as s1file.make_h writes it (store = {'digest': D}): accepted when D agrees, refused otherwise
        def s1f(dig):
            d = dict(s1='%d/%d' % Fr(s1).as_integer_ratio(), source=dict(kind='h-run', argv=['0.2']))
            if dig is not None: d['store'] = dict(digest=dig)
            fn = os.path.join(td, 's1_%s.json' % (dig or 'none')[:4]); b_ = json.dumps(d).encode()
            open(fn, 'wb').write(b_); open(fn + '.sha256', 'w').write(hashlib.sha256(b_).hexdigest() + '  x\n')
            return fn
        r = store(cf, os.path.join(td, 'o3'), s1_file=s1f('d' * 64))
        bad = []
        for dg in ('e' * 64, None):
            try:
                store(cf, os.path.join(td, 'o4_%s' % (dg or 'none')[:4]), s1_file=s1f(dg)); bad.append(False)
            except ValueError:
                bad.append(True)
        R['FIX_s1file_digest'] = dict(ok=bool(r['x_z'] == 0.2 and all(bad)))
        # an existing output is refused
        try:
            store(cf, os.path.join(td, 'o3'), s1_file=s1f('d' * 64)); R['FIX_existing_out_refused'] = dict(ok=False)
        except ValueError:
            R['FIX_existing_out_refused'] = dict(ok=True)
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
        if '--ksharp' in a: kw['ksharp'] = a[a.index('--ksharp') + 1]
        r = store(a[1], a[2], **kw)
        print(json.dumps({k: r[k] for k in ('s_rho', 's_rho_log', 's_rho_over_stub', 'n_cells', 'finite', 'T_nu', 'k2z',
                                            'x_z', 's1', 'C1rho_max', 'k1_range', 'lead_k1_term', 's_rho_at', 'labels')},
                         indent=1, default=float))
        sys.exit(0)
    print(__doc__); sys.exit(2)
