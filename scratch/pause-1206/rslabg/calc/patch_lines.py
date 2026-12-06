import sys
p = sys.argv[1]; s = open(p).read()
old1 = '''        key = (lambda i: C.v0[i]) if which == 1 else (lambda i: C.u0[i])
        ks = sorted(set(key(i) for i in base))
        pos = {x: n for n, x in enumerate(ks)}
        self.line = {i: pos[key(i)] for i in base}
        self.h = []
        for x in ks:
            i = next(i for i in base if key(i) == x)
            if which == 1:
                lo, hi = max(fr(C.v0[i]), HALF), min(fr(C.v1[i]), dom.vs)
            else:
                lo, hi = max(fr(C.u0[i]), UMIN), min(fr(C.u1[i]), dom.us)
            self.h.append(max(hi - lo, Fr(0)))
        self.inc = incidence(C, S, which, ids=base)
        self.base = base; self.which = which; self.S = S; self.nl = len(ks)
        self.lo = [(max(fr(C.v0[i]), HALF) if which == 1 else max(fr(C.u0[i]), UMIN)) for i in [next(i for i in base if key(i) == x) for x in ks]]
        self.hi = [l + h for l, h in zip(self.lo, self.h)]
'''
new1 = '''        # R-SLAB-G fix: the rows are the intervals of the partition refined by every base cell's clipped range, and a cell
        # belongs to every row its range covers.  (Keyed by the first cell's v0, an unsplittable cell kept at depth d
        # beside split ones -- the one-ulp column [-10, uu[0]] -- gave rows that overlap, and the sum over rows counted
        # their common part twice: a valid but looser bound at depth >= 1.)  At depth 0 the rows are the grid's, as before.
        if which == 1:
            rng = lambda i: (max(fr(C.v0[i]), HALF), min(fr(C.v1[i]), dom.vs))
        else:
            rng = lambda i: (max(fr(C.u0[i]), UMIN), min(fr(C.u1[i]), dom.us))
        R = {i: rng(i) for i in base}
        pts = sorted(set(x for a, b in R.values() if b > a for x in (a, b)))
        pos = {x: n for n, x in enumerate(pts)}
        self.rows = {i: (list(range(pos[a], pos[b])) if b > a else []) for i, (a, b) in R.items()}
        self.line = {i: (r[0] if r else -1) for i, r in self.rows.items()}
        self.lo = pts[:-1]; self.hi = pts[1:]
        self.h = [b - a for a, b in zip(self.lo, self.hi)]
        self.inc = incidence(C, S, which, ids=base)
        self.base = base; self.which = which; self.S = S; self.nl = len(self.lo)
'''
assert s.count(old1) == 1; s = s.replace(old1, new1)
old2 = '''            for i in ids:
                j = self.line[i]
                m[j] = max(m.get(j, 0.0), float(cellhi[i]))
'''
new2 = '''            for i in ids:
                for j in self.rows[i]:
                    m[j] = max(m.get(j, 0.0), float(cellhi[i]))
'''
assert s.count(old2) == 1; s = s.replace(old2, new2)
old3 = '''            j = L.line[i]; m[j] = max(m.get(j, 0.0), rup(float(hi[i]) * ee))
'''
new3 = '''            g = rup(float(hi[i]) * ee)
            for j in L.rows[i]:
                m[j] = max(m.get(j, 0.0), g)
'''
assert s.count(old3) == 1; s = s.replace(old3, new3)
old4 = '''    """the base cells (depth 0) grouped by grid row (which 1: faces Sigma_1(t, v*) are parametrised by v, dtau2/(1 - kap
    kap') = dv) or column (which 2: Sigma_2(u*, t) by u, dtau1/(1 - kap kap') = du).  A face of slab k meets row j only in
    base cells of row j that meet slab k (its points have tau_which = t in I_k), and its part in row j has v-measure at
    most the row's height inside [1/2, v*]: so int_face g dv <= sum_j h_j max_(i in row j, i meets I_k) [g]_i."""'''
new4 = '''    """the base cells (depth 0, or split depth times) grouped by row (which 1: faces Sigma_1(t, v*) are parametrised by v,
    dtau2/(1 - kap kap') = dv) or column (which 2: Sigma_2(u*, t) by u, dtau1/(1 - kap kap') = du); the rows partition
    the parameter range and refine every cell's range.  A face of slab k meets row j only in base cells whose range
    covers row j and that meet slab k (its points have tau_which = t in I_k), and its part in row j has v-measure at
    most the row's height inside [1/2, v*]: so int_face g dv <= sum_j h_j max_(i covers row j, i meets I_k) [g]_i."""'''
assert s.count(old4) == 1; s = s.replace(old4, new4)
open(p, 'w').write(s); print('patched')
