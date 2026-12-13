"""RIG-LIE2: the words of the ten letters on cells with ONE MORE jet order (N = 6), kept to order 1 through the k-norm,
so that each complex word's squared norm S = |A|_k^2 (and each H word's contracted function F) comes out as a jet of
order 1 in (u, v, x) whose coefficients are TMKs over the cell:  S.c[0] the order-0 enclosure (bit-for-bit the N = 5
computation's, since no jet coefficient of order k feeds one of order < k), S.c[e_a] = dS/da enclosed over the cell.
The mean-value form then bounds S over the cell by S(centre) + sum_a sup_cell |dS/da| r_a (the cell's image in (u, v, x)
is a box, convex; r_a its extent about the centre's image), with S(centre) from a thin ball (ptwords.py).
Recorded per cell and canonical word: the order-0 TMK's upper end, |c_0|, A_1..A_K and remainder; the gradient bounds.
usage: mvcell.py SEED K CELLS.json|tn OUT.npz [N]"""
import sys, os, time, json, itertools, resource, numpy as np
import cells as CL, cells3 as C3, che as CH, tmk as TK, letters as LT, bjet as BJ
from che import tr, add, Ten, SW, charge
from ball import U, ETA


class ChartMV(CH.Chart):
    NO = 1

    def kmetric(self):
        if self._kmet is not None:
            return self._kmet
        no = self.NO
        g, gi, E0 = self.g, self.gi, self.E0
        ku = {}
        for I, F in gi.c.items():
            ku[I] = tr(F, no)
        for (a,), Fa in E0.c.items():
            for (b,), Fb in E0.c.items():
                t = CH.smul(self.tmul(tr(Fa, no), E0.q((a,)), tr(Fb, no), E0.q((b,))), 2.0)
                ku[(a, b)] = add(ku.get((a, b)), t)
        E0f = {}
        for (a, b), Fg in g.c.items():
            Fv = E0.c.get((b,))
            if Fv is None: continue
            E0f[a] = add(E0f.get(a), self.tmul(tr(Fg, no), g.q((a, b)), tr(Fv, no), E0.q((b,))))
        kd = {}
        for I, F in g.c.items():
            kd[I] = tr(F, no)
        for a, Fa in E0f.items():
            for b, Fb in E0f.items():
                t = CH.smul(self.tmul(Fa, charge('d', 0, (a,)), Fb, charge('d', 0, (b,))), 2.0)
                kd[(a, b)] = add(kd.get((a, b)), t)
        self._kmet = (Ten('uu', (0, 0), ku, no), Ten('dd', (0, 0), kd, no))
        return self._kmet

    def norm2(self, A):
        no = self.NO
        ku, kd = self.kmetric()
        r = len(A.sl)
        cur = {}
        for I, F in A.c.items():
            J = tuple(SW[i] for i in I)
            sgn = -1.0 if (sum(1 for j in J if j == 4) % 2) else 1.0
            assert F.N >= no, ('order', F.N)
            cur[J] = (CH.smul(tr(F, no), sgn), -A.q(I))
        sl = list(A.sl)
        for s_ in range(r):
            P = ku if sl[s_] == 'd' else kd
            nxt = {}
            for J, (Fb, qb) in cur.items():
                nu = J[s_]
                for mu in range(5):
                    Fp = P.c.get((mu, nu))
                    if Fp is None: continue
                    qp = P.q((mu, nu))
                    K2 = J[:s_] + (mu,) + J[s_ + 1:]
                    t = self.tmul(Fp, qp, Fb, qb)
                    if K2 in nxt:
                        nxt[K2] = (add(nxt[K2][0], t), nxt[K2][1])
                    else:
                        nxt[K2] = (t, qp + qb)
            cur = nxt
        S = None
        for I, F in A.c.items():
            b = cur.get(I)
            if b is None: continue
            S = add(S, self.tmul(tr(F, no), A.q(I), b[0], b[1]))
        return S


def tmk_rec(t):
    """(upper, |c0|, A_1..A_K, rad) of a TMK of shape (nc,)"""
    Ad = t._ad()
    return dict(up=t.upper(), absup=t.absup(), c0=np.abs(t.c[0]), A=Ad[1:], rad=t.rad.copy())


def side_mv(C):
    pos = BJ.basis(1)[1]
    E = [pos[(1, 0, 0)], pos[(0, 1, 0)], pos[(0, 0, 1)]]          # u, v, x
    W = LT.Words(C)
    rec = {}
    def nval(kind, z, w):
        T_ = W.get(kind, z, w)
        if kind == 'H':
            Fv, q = C.contract_vec(T_, C.E1)
            if Fv is None:
                return None
            assert Fv.N >= 1, (kind, z, w, Fv.N)
            Fv = tr(Fv, 1)
            xu = np.maximum(C.Xval.upper(), 0.0) if hasattr(C.Xval, 'upper') else np.maximum(C.Xval, 0.0)
            return dict(o0=tmk_rec(Fv.c[0]), grad=np.array([Fv.c[e].absup() for e in E]), q=int(q), Xup=xu)
        S = C.norm2(T_)
        if S is None:
            return None
        assert S.N == 1 and len(S.c[0].shape) == 1, (kind, z, w, S.N)
        return dict(o0=tmk_rec(S.c[0]), grad=np.array([S.c[e].absup() for e in E]))
    reps = LT.needed(3, range(5))
    tm = {}; t0 = time.time()
    for m in range(4):
        for (z, w) in sorted(set(CH.canon(0, w) for w in itertools.product(range(5), repeat=m))):
            rec[('R', z, w)] = nval('R', z, w)
    W.drop(('R',)); tm['R'] = time.time() - t0; t0 = time.time()
    for m in range(3):
        for (z, w) in reps[m]:
            rec[('H', z, w)] = nval('H', z, w)
    W.drop(('H',)); tm['H'] = time.time() - t0; t0 = time.time()
    for m in range(3):
        for (z, w) in reps[m]:
            rec[('P', z, w)] = nval('P', z, w)
    tm['P'] = time.time() - t0; t0 = time.time()
    for m in range(3):
        for (z, w) in reps[m]:
            rec[('G1', z, w)] = nval('G1', z, w)
            if w:
                rec[('G3', z, w)] = nval('G3', z, w)
                W.t.pop(('G3', z, w), None)
    tm['G13'] = time.time() - t0; t0 = time.time()
    W.drop(('G1', 'G3', 'P', 'H'))
    for m in range(3):
        for (z, w) in reps[m]:
            rec[('G2', z, w)] = nval('G2', z, w)
            if not w:
                rec[('G3', z, w)] = rec[('G2', z, w)]
    tm['G2'] = time.time() - t0
    return rec, tm


def run(bg, cells, N=6):
    t0 = time.time()
    F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, N)
    tj = time.time() - t0
    sideA = cells[:, 2, 1] <= 0; sideB = cells[:, 2, 0] >= 0
    assert np.all(sideA | sideB)
    out = {}; timing = {'jets': tj}
    for side, msk in (('A', sideA), ('B', sideB & ~sideA)):
        sel = np.nonzero(msk)[0]
        if len(sel) == 0: continue
        Fs = {k: CH.BJet(v.c[:, sel], N) for k, v in F.items()}
        C = ChartMV(Fs, Ut[sel], Xt[sel], N, side=side)
        rec, tm = side_mv(C)
        timing['side' + side] = tm
        out[side] = (sel, rec)
    timing['total'] = time.time() - t0
    return out, timing


def flatten(out, nc):
    """arrays over cells per (side-free) canonical word label: the cell's own side's record"""
    flat = {}
    for side, (sel, rec) in out.items():
        for key, d in rec.items():
            k = repr((side,) + key)
            if d is None:
                continue
            flat[k + '|up'] = d['o0']['up']; flat[k + '|absup'] = d['o0']['absup']; flat[k + '|c0'] = d['o0']['c0']
            flat[k + '|A'] = d['o0']['A']; flat[k + '|rad'] = d['o0']['rad']; flat[k + '|grad'] = d['grad']
            flat[k + '|sel'] = sel
            if 'q' in d:
                flat[k + '|q'] = np.array(d['q']); flat[k + '|Xup'] = d['Xup']
    return flat


if __name__ == '__main__':
    seed, Kk, spec, outf = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
    N = int(sys.argv[5]) if len(sys.argv) > 5 else 6
    TK.set_order(Kk)
    if spec == 'tn':
        cells = np.array(json.load(open('../rig4l/timnode_s2_S_K3_e4.json'))['cells'])
    else:
        cells = np.array(json.load(open(spec)))
    bg = CL.Background(seed)
    T0 = time.time()
    out, timing = run(bg, cells, N)
    flat = flatten(out, len(cells))
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024
    np.savez(outf, cells=cells, K=Kk, N=N, timing=json.dumps(timing), **flat)
    print('cells %d K %d N %d: %.1f s (%.2f s/cell), maxrss %d MB, timing %s' % (len(cells), Kk, N, time.time() - T0,
          (time.time() - T0) / len(cells), rss, json.dumps({k: (round(v, 1) if not isinstance(v, dict) else {a: round(b, 1) for a, b in v.items()}) for k, v in timing.items()})), flush=True)
