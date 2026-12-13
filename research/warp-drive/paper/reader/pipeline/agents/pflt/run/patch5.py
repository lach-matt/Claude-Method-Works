import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:100])
    s = s.replace(old, new)
# ---- module-level helpers (after cummax_v) ----
rep('''def cummax_v(a3):
''', '''PF_TAU = set(a_ for a_ in os.environ.get('PF_TAU', '').split(',') if a_)     # PREFLIGHT (item 5): step, tau, opt, strip
assert PF_TAU <= {'step', 'tau', 'opt', 'strip'}, PF_TAU
PF_SLABM = int(os.environ.get('PF_SLABM', '4'))
PF_TSTAT = {}

def pf_edges(x, m):
    """each cell of the nodes x split into m slabs: the slab edges"""
    e_ = [x[0]]
    for i_ in range(len(x) - 1):
        for k_ in range(1, m + 1):
            e_.append(x[i_] + (x[i_ + 1] - x[i_]) * k_ / m)
    return np.array(e_)

def pf_interp(xs, G, T):
    """G (..., n) at increasing nodes xs, piecewise linear, at points T inside [xs[0], xs[-1]]"""
    i_ = np.clip(np.searchsorted(xs, T, side='right'), 1, len(xs) - 1)
    w_ = np.clip((T - xs[i_ - 1]) / (xs[i_] - xs[i_ - 1]), 0.0, 1.0)
    return G[..., i_ - 1] * (1 - w_) + G[..., i_] * w_

def pf_ext(xs, G, x_end):
    """G (..., n) extended linearly past xs[-1] to x_end (an estimate, not a value at a node)"""
    if x_end <= xs[-1] + 1e-12:
        return xs, G
    sl_ = (G[..., -1] - G[..., -2]) / (xs[-1] - xs[-2])
    return np.append(xs, x_end), np.concatenate([G, (G[..., -1] + sl_ * (x_end - xs[-1]))[..., None]], axis=-1)

def pf_logsum(M, w):
    """log sum_k w_k exp(M_k)"""
    m_ = float(np.max(M)); return m_ + math.log(float(np.sum(w * np.exp(M - m_))))

def pf_windowmax(xs, G, edges, d):
    """per slab [e_k, e_(k+1)]: max of G (..., n), piecewise linear on xs, over [e_k - d, e_(k+1)] within the nodes"""
    lo_ = np.maximum(edges[:-1] - d, xs[0]); hi_ = np.minimum(edges[1:], xs[-1])
    T_ = np.unique(np.concatenate([xs, lo_, hi_]))
    E_ = pf_interp(xs, np.maximum(G, -700.0), T_)
    il_ = np.searchsorted(T_, lo_ - 1e-13); ih_ = np.searchsorted(T_, hi_ + 1e-13, side='right')
    return np.stack([E_[..., il_[k_]:ih_[k_]].max(axis=-1) for k_ in range(len(lo_))], axis=-1)

def pf_taumax(xs, A, shifts, xmax, edges):
    """A (ncol, n): log values along x per column c, whose points lie at tau = x + shifts[c], x in [xs[0], xmax[c]];
    per slab [e_k, e_(k+1)] of tau: max over the columns of A_c (piecewise linear) on the part of the slab they reach"""
    T_ = [edges]
    for c_ in range(A.shape[0]):
        if xmax[c_] >= xs[0]:
            T_.append(xs[xs <= xmax[c_]] + shifts[c_]); T_.append(np.array([xmax[c_] + shifts[c_]]))
    T_ = np.unique(np.concatenate(T_))
    E_ = np.full(len(T_), -np.inf)
    for c_ in range(A.shape[0]):
        if xmax[c_] < xs[0]:
            continue
        x_ = T_ - shifts[c_]; ok_ = (x_ >= xs[0] - 1e-12) & (x_ <= xmax[c_] + 1e-12)
        if ok_.any():
            E_[ok_] = np.maximum(E_[ok_], pf_interp(xs, np.maximum(A[c_], -700.0), np.clip(x_[ok_], xs[0], xs[-1])))
    il_ = np.searchsorted(T_, edges[:-1] - 1e-13); ih_ = np.searchsorted(T_, edges[1:] + 1e-13, side='right')
    return np.array([E_[il_[k_]:ih_[k_]].max() for k_ in range(len(edges) - 1)])

def cummax_v(a3):
''')
# ---- per-u* helpers (after uu, vv) ----
rep('''    uu, vv = u[iu], v
    row = {}
''', '''    uu, vv = u[iu], v
    row = {}
    def pf_sf(L3o, L3i):                                                   # PREFLIGHT (item 5): S_F's two face integrals, log
        A_ = L3o.max(axis=2); B_ = L3i.max(axis=2)                          # (nu, nv), log, phi/2 included
        tau_ = 'tau' in PF_TAU; u_end = ust if 'strip' in PF_TAU else uu[-1]; vst_ = vv[-1]
        xs_, Ae_ = pf_ext(uu, A_.T, u_end)                                  # columns v_j along u
        if tau_:
            sho_ = KAP * (vv - 0.5); xmo_ = np.minimum(u_end, (vst_ - vv) / KAP - 10)
        else:
            sho_ = np.zeros(len(vv)); xmo_ = np.full(len(vv), u_end)
        edo_ = pf_edges(xs_, PF_SLABM); Mo_ = pf_taumax(xs_, Ae_, sho_, xmo_, edo_)
        us_, Bu_ = pf_ext(uu, B_.T, u_end); Bc_ = Bu_.T                       # columns u_i (and u* when 'strip') along v
        if tau_:
            shi_ = KAP * (us_ + 10); xmi_ = np.minimum(vst_, 0.5 + (ust - us_) / KAP)
        else:
            shi_ = np.zeros(len(us_)); xmi_ = np.full(len(us_), vst_)
        edi_ = pf_edges(vv, PF_SLABM); Mi_ = pf_taumax(vv, Bc_, shi_, xmi_, edi_)
        return logadd(pf_logsum(Mo_, np.diff(edo_)), pf_logsum(Mi_, np.diff(edi_)))
    def pf_uon(eU, dd_, q3u, q4u, rmn, Tq, ephi_t, mu):                    # PREFLIGHT (item 5): S_M^u, r_M^u, eps_M^u on slabs
        d_ = KAP * (vv[-1] - 0.5) if 'tau' in PF_TAU else 0.0
        t_end = ust if 'strip' in PF_TAU else uu[-1]
        nf = len(uu); B = lambda a_: np.broadcast_to(np.asarray(a_, float), (nf,)); lg = lambda a_: np.log(np.maximum(a_, 1e-300))
        SM1 = B(q4u * eU['SMu'][1]); RR1 = B(q4u * Tq * rmn ** 2 * eU['RMRu'][1])
        if 'opt' in PF_TAU:
            Y_ = dd_['PF_OPT']['Y']; Yp_ = dd_['PF_OPT']['Yp']
            Af_ = B(eU['SMu'][0]) / B(dd_['Y1u']); Bf_ = B(eU['RMRu'][0]) / B(dd_['Y1pu'])
            GSM = ephi_t + lg(q3u * Af_ * Y_ + SM1); GRR = ephi_t + lg(q3u * rmn ** 1.5 * Bf_ * Yp_ + RR1)
        else:
            GSM = (ephi_t + lg(q3u * B(eU['SMu'][0]) + SM1))[None]; GRR = (ephi_t + lg(q3u * rmn ** 1.5 * B(eU['RMRu'][0]) + RR1))[None]
        G0 = (ephi_t + lg(q3u * B(eU['RM0u'][0]) + q4u * B(eU['RM0u'][1])))[None]; GE = (ephi_t + lg(B(eU['EMu'])))[None]
        xs_, GSM = pf_ext(uu, GSM, t_end); GRR = pf_ext(uu, GRR, t_end)[1]; G0 = pf_ext(uu, G0, t_end)[1]; GE = pf_ext(uu, GE, t_end)[1]
        ed_ = pf_edges(xs_, PF_SLABM); w_ = np.diff(ed_); sel_ = np.arange(len(w_))
        MSM = pf_windowmax(xs_, GSM, ed_, d_); ko_ = np.argmin(MSM, axis=0)     # the old option (row 0) wins ties, then the least weight
        MR = pf_windowmax(xs_, GRR, ed_, d_); MR = MR[ko_, sel_] if MR.shape[0] > 1 else MR[0]
        M0 = pf_windowmax(xs_, G0, ed_, d_)[0]; ME = pf_windowmax(xs_, GE, ed_, d_)[0]
        ost_ = dict(n_slab=len(w_), old_share=float(np.mean(ko_ == 0)), n_opts=int(MSM.shape[0])) if MSM.shape[0] > 1 else dict(n_slab=len(w_))
        return (-1.5 * math.log(mu) + pf_logsum(MSM[ko_, sel_], w_), mu ** -1.5 * math.exp(pf_logsum(MR, w_)),
                math.exp(pf_logsum(M0, w_)), q4u * Tq * rmn ** 2 * math.exp(pf_logsum(ME, w_)), ost_)
''')
# ---- C_(P,rho)^p's face integral on slabs too ----
rep('''            integ = lambda Fo, Fi: np.trapezoid(face(Fo), uu) + np.trapezoid(Fi.reshape(sh).max(axis=(0, 2)), vv)
''', '''            integ = lambda Fo, Fi: np.trapezoid(face(Fo), uu) + np.trapezoid(Fi.reshape(sh).max(axis=(0, 2)), vv)
            if PF_TAU:                                                          # PREFLIGHT (item 5)
                integ = lambda Fo, Fi: math.exp(pf_sf(np.log(np.maximum(np.broadcast_to(Fo, (int(np.prod(sh)),)), 1e-300)).reshape(sh), np.log(np.maximum(np.broadcast_to(Fi, (int(np.prod(sh)),)), 1e-300)).reshape(sh)))
''')
# ---- option storage ----
rep('''                                g1v_ = (vr_ * rsh_(SD_G1 ** 2)).max(axis=1)
                            for u_ in SH_UGS:
                                ypn_ = 7 * np.sqrt((vr_ * 2 * G2_).max(axis=1) / u_) * sig_x      # the part with rho at this weight, as below
''', '''                                g1v_ = (vr_ * rsh_(SD_G1 ** 2)).max(axis=1)
                            _pfo = []                                                    # PREFLIGHT (item 5): every option's Y per face
                            for u_ in SH_UGS:
                                ypn_ = 7 * np.sqrt((vr_ * 2 * G2_).max(axis=1) / u_) * sig_x      # the part with rho at this weight, as below
''')
rep('''                                            o_ = np.where((ypn_ * d['X1u'] <= Y1po_ * X1o_) if os.environ.get('SK_YP', '0') == '1' else (ypn_ <= Y1po_), o_, np.inf)
                                    if bY_ is None:
''', '''                                            o_ = np.where((ypn_ * d['X1u'] <= Y1po_ * X1o_) if os.environ.get('SK_YP', '0') == '1' else (ypn_ <= Y1po_), o_, np.inf)
                                    if 'opt' in PF_TAU:
                                        _pfo.append((u_, fm_, np.broadcast_to(o_, (nf_,)).copy()))
                                    if bY_ is None:
''')
rep('''                            Y1n_ = np.sqrt(bY_); tk_ = Y1n_ < d['Y1u']
''', '''                            Y1n_ = np.sqrt(bY_); tk_ = Y1n_ < d['Y1u']
                            if 'opt' in PF_TAU:                                          # PREFLIGHT (item 5): row 0 = the old option
                                _bc = lambda a_: np.broadcast_to(np.asarray(a_, float), (nf_,))
                                _Yo = np.array([np.sqrt(o__) for (_u, _f, o__) in _pfo])
                                if SK_YT:
                                    _Ypo = np.array([_bc(7 * np.sqrt(g1v_ * (2.0 if _f == 1 else 1.0) / _u) * sig_x) for (_u, _f, _o) in _pfo])
                                else:
                                    _Ypo = np.array([_bc(7 * np.sqrt((vr_ * 2 * G2_).max(axis=1) / _u) * sig_x) for (_u, _f, _o) in _pfo])
                                d['PF_OPT'] = dict(Y=np.vstack([_bc(d['Y1u'])[None], _Yo]), Yp=np.vstack([_bc(Y1po_)[None], _Ypo]))
''')
# ---- the rule: caches ----
rep('''                cache = {}; cacheU = {}; cacheQ = {}; cacheO = {}
''', '''                cache = {}; cacheU = {}; cacheQ = {}; cacheO = {}; cacheT = {}; PFU = {}
''')
rep('''                        lSF = -1.5 * math.log(mu) + logadd(logtrap((np.log(e['ao']).reshape(sh) + lef).max(axis=(1, 2)), uu), logtrap((np.log(e['ai']).reshape(sh) + lef).max(axis=(0, 2)), vv))
                        if N == 4:
''', '''                        lSF = -1.5 * math.log(mu) + logadd(logtrap((np.log(e['ao']).reshape(sh) + lef).max(axis=(1, 2)), uu), logtrap((np.log(e['ai']).reshape(sh) + lef).max(axis=(0, 2)), vv))
                        if PF_TAU:                                                       # PREFLIGHT (item 5)
                            _lSFo = lSF
                            lSF = -1.5 * math.log(mu) + pf_sf(np.log(np.maximum(e['ao'], 1e-300)).reshape(sh) + lef, np.log(np.maximum(e['ai'], 1e-300)).reshape(sh) + lef)
                            cacheT[keyS] = (lSF - _lSFo) / math.log(10)
                        if N == 4:
''')
rep('''                    SHAB = None                                                          # SCOPE-H: the two parts of S_M
                    for s_ in YS:
''', '''                    SHAB = None                                                          # SCOPE-H: the two parts of S_M
                    PFD = {}
                    for s_ in YS:
''')
rep('''                            eMc = q4u * Tq * rmn ** 2 * math.exp(logtrap(ephi_t + np.log(eU['EMu']), uu))
                        lStot = logadd(lSF, lSM) if lSM is not None else lSF
''', '''                            eMc = q4u * Tq * rmn ** 2 * math.exp(logtrap(ephi_t + np.log(eU['EMu']), uu))
                            if PF_TAU:                                                   # PREFLIGHT (item 5)
                                _pk = (keyS, s_, P['th'])
                                if _pk not in PFU:
                                    PFU[_pk] = pf_uon(eU, XC[xl], q3u, q4u, rmn, Tq, ephi_t, mu)
                                _n = PFU[_pk]
                                PFD = dict(dSF=cacheT.get(keyS), dSM=(_n[0] - lSM) / math.log(10), drMr=math.log10(_n[1] / rMr), drM0=math.log10(_n[2] / rM0),
                                           deMc=math.log10(_n[3] / eMc), **_n[4])
                                lSM, rMr, rM0, eMc = _n[:4]
                        lStot = logadd(lSF, lSM) if lSM is not None else lSF
''')
rep('''                                  rfd = dict(route='s', SFoi=cacheO.get(keyS), **capd)
''', '''                                  rfd = dict(route='s', SFoi=cacheO.get(keyS), **capd)
                                  if PF_TAU: rfd['pft'] = PFD
''')
open(dst, 'w').write(s)
print('ok')
