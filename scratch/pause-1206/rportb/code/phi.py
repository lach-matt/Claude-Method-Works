"""RIG-S3: the weight phi exactly, from piecewise-linear rates (prop:tl5-hf-linear 87:3917; def:tl5-hf-rates 87:3875).

    Phi_o(t) := int_(-10)^t a_o,   Phi_i(t) := int_(1/2)^t a_i,   phi := Phi_o(tau1) + Phi_i(tau2),
    tau1 = u + kap'(v - 1/2),  tau2 = v + kap(u + 10)   (def:tl5-hf-domains 87:3738; kap = kap' = 0.01).

A rate is a continuous piecewise-linear function through (nodes, values), constant before the first node and after the
last (so continuous on [-10, u*] or [1/2, v*], nonnegative when the values are).  Every binary64 number is a dyadic
rational, so Phi at a binary64 argument is a rational number computed EXACTLY here (fractions.Fraction), and rounded
outward to binary64 only at the end.  Since a >= 0, Phi is nondecreasing, so on a set where tau1 <= T1 and tau2 <= T2,
phi <= Phi_o(T1) + Phi_i(T2): an upper bound of phi over a cell needs only upper bounds of tau1, tau2 there, and on
D^kappa these may be clipped to u*, v* (tau1 <= u*, tau2 <= v* there).  Likewise lower bounds from lower bounds of tau.

rate_min(lo, hi): the exact minimum of a rate over [lo, hi] (endpoint values and interior nodes), the alpha_l / beta_l of
lem:tl5-hfxi-rates (87:10193) for a cell whose tau-range is [lo, hi].

Nothing here is floating point except the final outward rounding (proved: Phi(T) lies in [down, up] exactly)."""
import math
from fractions import Fraction as Fr
import numpy as np


def _fr(x):
    return Fr(float(x))                       # exact: every binary64 number is a dyadic rational


def up(q):
    """least binary64 >= q (q a Fraction)"""
    f = float(q)
    while Fr(f) < q:
        f = math.nextafter(f, math.inf)
    return f


def down(q):
    f = float(q)
    while Fr(f) > q:
        f = math.nextafter(f, -math.inf)
    return f


class PLRate:
    """a continuous piecewise-linear rate through (nodes, vals), constant outside [nodes[0], nodes[-1]], with its exact
    integral from `start`"""
    def __init__(self, nodes, vals, start):
        nodes = [float(t) for t in nodes]; vals = [float(a) for a in vals]
        assert len(nodes) == len(vals) >= 2 and all(b > a for a, b in zip(nodes, nodes[1:])), 'nodes must increase'
        self.nodes_f = np.array(nodes); self.vals_f = np.array(vals)
        self.t = [_fr(t) for t in nodes]; self.a = [_fr(a) for a in vals]
        self.start = _fr(start)
        self.nonneg = min(self.a) >= 0
        # cumulative integral from nodes[0] at each node (exact, trapezoid = exact for linear pieces)
        self.cum = [Fr(0)]
        for k in range(len(self.t) - 1):
            self.cum.append(self.cum[-1] + (self.a[k] + self.a[k + 1]) * (self.t[k + 1] - self.t[k]) / 2)
        self.off = self._I0(self.start)      # integral from nodes[0] to start (signed)

    def value(self, tau):
        """the rate at tau (exact Fraction)"""
        tau = tau if isinstance(tau, Fr) else _fr(tau)
        t, a = self.t, self.a
        if tau <= t[0]: return a[0]
        if tau >= t[-1]: return a[-1]
        k = self._seg(tau)
        return a[k] + (a[k + 1] - a[k]) * (tau - t[k]) / (t[k + 1] - t[k])

    def _seg(self, tau):
        lo, hi = 0, len(self.t) - 2
        while lo < hi:                              # largest k with t[k] <= tau
            mid = (lo + hi + 1) // 2
            if self.t[mid] <= tau: lo = mid
            else: hi = mid - 1
        return lo

    def _I0(self, tau):
        """int_(nodes[0])^tau a (signed; exact)"""
        t, a = self.t, self.a
        if tau <= t[0]:
            return a[0] * (tau - t[0])
        if tau >= t[-1]:
            return self.cum[-1] + a[-1] * (tau - t[-1])
        k = self._seg(tau)
        d = tau - t[k]; h = t[k + 1] - t[k]
        return self.cum[k] + a[k] * d + (a[k + 1] - a[k]) * d * d / (2 * h)

    def Phi(self, tau):
        """int_start^tau a, exact"""
        tau = tau if isinstance(tau, Fr) else _fr(tau)
        return self._I0(tau) - self.off

    def Phi_up(self, tau): return up(self.Phi(tau))
    def Phi_down(self, tau): return down(self.Phi(tau))

    def rate_min(self, lo, hi):
        """exact min of the rate over [lo, hi]"""
        lo = _fr(lo); hi = _fr(hi); assert lo <= hi
        cand = [self.value(lo), self.value(hi)] + [ak for tk, ak in zip(self.t, self.a) if lo < tk < hi]
        return min(cand)

    def rate_max(self, lo, hi):
        lo = _fr(lo); hi = _fr(hi); assert lo <= hi
        cand = [self.value(lo), self.value(hi)] + [ak for tk, ak in zip(self.t, self.a) if lo < tk < hi]
        return max(cand)


class Weight:
    """phi = Phi_o(tau1) + Phi_i(tau2) on D^kappa = {tau1 <= u*, tau2 <= v*}"""
    def __init__(self, ao, ai, ustar, vstar=3.5):
        assert ao.nonneg and ai.nonneg, 'rates must be nonnegative (prop:tl5-hf-linear)'
        assert ao.start == Fr(-10) and ai.start == Fr(1, 2)
        self.ao, self.ai = ao, ai
        self.us, self.vs = _fr(ustar), _fr(vstar)

    def sup(self, t1_hi, t2_hi):
        """upper bound (binary64, rounded up) of phi over {tau1 <= t1_hi, tau2 <= t2_hi} cap D^kappa"""
        a = min(_fr(t1_hi), self.us); b = min(_fr(t2_hi), self.vs)
        return up(self.ao.Phi(a) + self.ai.Phi(b))

    def inf(self, t1_lo, t2_lo):
        """lower bound of phi over {tau1 >= t1_lo, tau2 >= t2_lo} (phi >= 0 as well)"""
        q = self.ao.Phi(max(_fr(t1_lo), Fr(-10))) + self.ai.Phi(max(_fr(t2_lo), Fr(1, 2)))
        return max(down(q), 0.0)

    def sup_arr(self, t1_hi, t2_hi):
        return np.array([self.sup(a, b) for a, b in zip(np.ravel(t1_hi), np.ravel(t2_hi))])

    def inf_arr(self, t1_lo, t2_lo):
        return np.array([self.inf(a, b) for a, b in zip(np.ravel(t1_lo), np.ravel(t2_lo))])

    def phimax(self):
        return self.sup(self.us, self.vs)


def exp_half_up(phi_up):
    """upper bound of e^(phi/2) for phi <= phi_up (binary64; math.exp is faithfully rounded to within 1 ulp on the
    platforms used; the factor 1 + 4u covers it)"""
    return math.exp(0.5 * phi_up) * (1 + 4 * 2.0 ** -53)


def exp_half_down(phi_lo):
    return math.exp(0.5 * phi_lo) * (1 - 4 * 2.0 ** -53)


def selftest(seed=7, n=2000):
    rng = np.random.default_rng(seed)
    out = {}
    # 1. constant rate: Phi exact
    r = PLRate([-10.0, -2.0], [0.375, 0.375], -10.0)
    assert r.Phi(-3.0) == Fr(3, 8) * 7
    # 2. against S1's float integral (rigio.Phi_fun) on random rates with nodes starting at the integral's start
    import rigio_s1 as RI
    worst = 0.0
    for trial in range(20):
        nodes = np.sort(np.concatenate([[-10.0], rng.uniform(-10, -2, 30)]))
        vals = rng.uniform(0, 5, len(nodes))
        P = PLRate(nodes, vals, -10.0); Ff = RI.Phi_fun(nodes, vals)
        tt = rng.uniform(-10, -1.0, 200)
        for tau in tt:
            ex = P.Phi(float(tau)); fl = float(Ff(np.array([tau]))[0])
            worst = max(worst, abs(fl - float(ex)) / max(1.0, abs(float(ex))))
            assert P.Phi_down(float(tau)) <= float(ex) <= P.Phi_up(float(tau))
            assert Fr(P.Phi_down(float(tau))) <= ex <= Fr(P.Phi_up(float(tau)))
    out['max_rel_dev_vs_rigio'] = worst
    assert worst < 1e-12
    # 3. monotone, and rate_min equals a dense minimum
    nodes = np.sort(rng.uniform(0.5, 3.5, 25)); nodes[0] = 0.5
    vals = rng.uniform(0, 3, 25)
    P = PLRate(nodes, vals, 0.5)
    xs = np.sort(rng.uniform(0.5, 3.6, 500))
    ph = [P.Phi(float(x)) for x in xs]
    assert all(b >= a for a, b in zip(ph, ph[1:]))
    for _ in range(200):
        lo, hi = np.sort(rng.uniform(0.4, 3.6, 2))
        dense = min(P.value(float(x)) for x in np.linspace(lo, hi, 400))
        m = P.rate_min(lo, hi)
        assert m <= dense and float(dense - m) < 1e-2 * 3, (lo, hi)
    # 4. start before the first node: constant extension
    P = PLRate([-9.0, -5.0], [2.0, 2.0], -10.0)
    assert P.Phi(-9.0) == 2 and P.Phi(-10.0) == 0
    out['ok'] = True
    return out


if __name__ == '__main__':
    print(selftest())
