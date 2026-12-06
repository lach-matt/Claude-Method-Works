"""SLAB-G providers: every letter, coupling and rate enters the slab machinery through one of these.

Interface (what slabg / integrals call; a Ball provider for the proved letters implements the same four methods):

    prov.label                       'PROVED' | 'MIXED' | 'FLOAT'  (the weakest label of what it supplies)
    prov.cell(name, C, ids)          -> slabg.IV: an enclosure of the point function `name` over each cell's box, of
                                        shape (n,) over the box times the whole leaf, or (n, m) over the box times
                                        each of m leaf pieces covering the leaf; the machinery forms a bracket per
                                        leaf piece and takes the maximum over the pieces (one provider, one shape)
    prov.corners(name, C, ids)       -> array (n, 4, m): values the function takes in each box (four corners, m leaf
                                        points); used only to decide refinement, never in a bound
    prov.scalar(name)                -> (slabg.IV, label): a number (coupling, weight, count)
    prov.rates()                     -> (phi.PLRate a_o, phi.PLRate a_i, label): the rates as functions of tau
    prov.names()                     -> the point functions it can supply
    prov.labels[name]                -> the label of one point function or scalar

GridFloatProvider is the FLOAT stub of this package: each point function is the MULTILINEAR INTERPOLANT of the evaluator's
node values on its (u, v, x) grid, piecewise linear in x between the leaf nodes (the leaf supremum is the maximum over
the x nodes).  On a box inside one grid rectangle the interpolant is multilinear, so its supremum over the box times the
leaf is the maximum over the box's four corners and the x nodes: the stub's cell enclosure is EXACT for the stub (up to
the outward step), and not a bound of anything the text defines.  Outside the grid (between its last u node and u*) the
interpolant is continued constantly (clamped), and the report counts the cells this touches.  Everything it supplies is
labelled FLOAT.

Leaf reading (`leaf`): 'nodes' (default) gives the enclosure per x node, shape (n, m), so a bracket formed of several
point functions is maximised over the leaf AFTER it is formed, which is the stub's own reading of the leaf supremum
(the maximum over the x nodes, the evaluator's); 'intervals' gives it per x interval [x_j, x_(j+1)] (min and max of
the two nodes), an upper bound of the piecewise-linear interpolant's supremum on each piece; 'whole' takes each point
function's range over the whole leaf, which multiplies maxima attained at different x and was the first version's
reading (3 % of excess on the S_M option brackets at the top slabs of (1, D_A))."""
import numpy as np
from slabg import IV, rup, rdn, weakest
from phi import PLRate


class Provider:
    label = 'FLOAT'

    def names(self):
        raise NotImplementedError

    def cell(self, name, C, ids):
        raise NotImplementedError

    def corners(self, name, C, ids):
        raise NotImplementedError

    def scalar(self, name):
        raise NotImplementedError

    def rates(self):
        raise NotImplementedError


class GridFloatProvider(Provider):
    def __init__(self, uu, vv, arrays, scalars, rates, label='FLOAT', leaf='nodes'):
        assert leaf in ('nodes', 'intervals', 'whole'); self.leaf = leaf
        self.uu = np.asarray(uu, float); self.vv = np.asarray(vv, float)
        nu, nv = len(self.uu), len(self.vv)
        self.A = {}
        for k, a in arrays.items():
            a = np.asarray(a, float)
            if a.ndim == 0:
                a = np.full((nu, nv, 1), float(a))
            elif a.size == nu * nv:
                a = a.reshape(nu, nv, 1)
            elif a.size % (nu * nv) == 0:
                a = a.reshape(nu, nv, -1)
            elif a.shape == (nu,):
                a = np.repeat(a[:, None, None], nv, axis=1)
            else:
                raise ValueError('array %s of shape %s does not fit the grid %d x %d' % (k, a.shape, nu, nv))
            assert np.all(np.isfinite(a)), k
            self.A[k] = a
        self.S = dict(scalars); self.R = rates; self.label = label
        self.labels = {k: label for k in list(self.A) + list(self.S)}
        self.clamped = 0

    def names(self):
        return sorted(self.A)

    def _idx(self, x, grid):
        i = np.clip(np.searchsorted(grid, x, side='right') - 1, 0, len(grid) - 2)
        w = np.clip((x - grid[i]) / (grid[i + 1] - grid[i]), 0.0, 1.0)
        return i, w

    def corners(self, name, C, ids):
        """values of the interpolant at the four corners of each box and at every leaf node: (n, 4, m)"""
        a = self.A[name]
        u0, u1, v0, v1 = C.boxes(ids)
        # each box lies inside one grid rectangle (base cells are grid rectangles, children inside them); the grid
        # rectangle is the one containing the box's centre
        uc = 0.5 * (u0 + u1); vc = 0.5 * (v0 + v1)
        i, _ = self._idx(uc, self.uu); j, _ = self._idx(vc, self.vv)
        out = []
        for uq in (u0, u1):
            wu = np.clip((uq - self.uu[i]) / (self.uu[i + 1] - self.uu[i]), 0.0, 1.0)
            for vq in (v0, v1):
                wv = np.clip((vq - self.vv[j]) / (self.vv[j + 1] - self.vv[j]), 0.0, 1.0)
                f = ((1 - wu) * (1 - wv))[:, None] * a[i, j] + (wu * (1 - wv))[:, None] * a[i + 1, j] \
                    + ((1 - wu) * wv)[:, None] * a[i, j + 1] + (wu * wv)[:, None] * a[i + 1, j + 1]
                out.append(f)
        return np.stack(out, axis=1)

    def cell(self, name, C, ids):
        f = self.corners(name, C, ids)
        if self.leaf == 'whole':
            lo = f.min(axis=(1, 2)); hi = f.max(axis=(1, 2))
        else:
            lo = f.min(axis=1); hi = f.max(axis=1)                    # (n, m): per x node
            if self.leaf == 'intervals' and lo.shape[1] > 1:
                lo = np.minimum(lo[:, :-1], lo[:, 1:]); hi = np.maximum(hi[:, :-1], hi[:, 1:])
        # the interpolation arithmetic is within a few ulps; two outward steps (FLOAT anyway)
        return IV(rdn(rdn(lo)), rup(rup(hi)))

    def scalar(self, name):
        v = self.S[name]
        return (v if isinstance(v, IV) else IV.of(float(v))), self.labels[name]

    def rates(self):
        return self.R[0], self.R[1], self.label


class FuncProvider(Provider):
    """closed-form point functions f(u, v) (vectorised), for the selftests: the cell enclosure is computed from a
    stated Lipschitz-free rule: f is required MONOTONE in u and in v with given directions, so the enclosure over a box
    is exact at two corners.  Labelled PROVED (the enclosure is exact for these functions)."""
    def __init__(self, funcs, mono, scalars, rates, label='PROVED'):
        self.F = funcs; self.mono = mono; self.S = scalars; self.R = rates; self.label = label
        self.labels = {k: label for k in list(funcs) + list(scalars)}

    def names(self):
        return sorted(self.F)

    def corners(self, name, C, ids):
        u0, u1, v0, v1 = C.boxes(ids)
        f = self.F[name]
        return np.stack([f(a, b) for a in (u0, u1) for b in (v0, v1)], axis=1)[:, :, None]

    def cell(self, name, C, ids):
        u0, u1, v0, v1 = C.boxes(ids)
        du, dv = self.mono[name]
        f = self.F[name]
        hi = f(u1 if du > 0 else u0, v1 if dv > 0 else v0)
        lo = f(u0 if du > 0 else u1, v0 if dv > 0 else v1)
        return IV(rdn(rdn(lo)), rup(rup(hi)))

    def scalar(self, name):
        v = self.S[name]
        return (v if isinstance(v, IV) else IV.of(float(v))), self.labels[name]

    def rates(self):
        return self.R[0], self.R[1], self.label


class BallProvider(Provider):
    """point functions given in Ball arithmetic (ball.py, the RIG-FAST layer of rig5w, md5 379625b6): f(U, V) -> Ball,
    with U, V the cell's box as Balls (mid, radius rounded up), so the result encloses f over the box.  cell() returns
    its outward [lower, upper]; corners() the mids at the four corners (refinement only).  This is the shape the
    proved letters take; the machinery calls it exactly as it calls the stubs (selftest t_ball)."""
    def __init__(self, funcs, scalars, rates, label='PROVED'):
        self.F = funcs; self.S = scalars; self.R = rates; self.label = label
        self.labels = {k: label for k in list(funcs) + list(scalars)}

    def names(self):
        return sorted(self.F)

    @staticmethod
    def _ball(a, b):
        from ball import Ball
        m = 0.5 * (a + b)
        return Ball(m, rup(np.maximum(rup(b - m), rup(m - a))))

    def cell(self, name, C, ids):
        u0, u1, v0, v1 = C.boxes(ids)
        r = self.F[name](self._ball(u0, u1), self._ball(v0, v1))
        return IV(rdn(r.lower()), rup(r.upper()))

    def corners(self, name, C, ids):
        from ball import Ball
        u0, u1, v0, v1 = C.boxes(ids)
        return np.stack([self.F[name](Ball(a), Ball(b)).mid for a in (u0, u1) for b in (v0, v1)], axis=1)[:, :, None]

    def scalar(self, name):
        v = self.S[name]
        return (v if isinstance(v, IV) else IV.of(float(v))), self.labels[name]

    def rates(self):
        return self.R[0], self.R[1], self.label
