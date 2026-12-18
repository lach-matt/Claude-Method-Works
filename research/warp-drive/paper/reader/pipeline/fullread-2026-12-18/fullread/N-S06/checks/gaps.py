"""Exact-rational check of the time gaps of the repaired prop:ii-d-3-6 and of its use in Step 6, with negative controls.

Symbols: t = t_(*,-), w = omega_0, lam = lambda, eta = eta_0 (the collar of lem:ii-e-1-2 (iii), with eta <= 1/2).
All claims are linear in (t, w, lam, eta); they are checked on a grid of exact rationals that includes the boundary
values (the closed box is sampled; a strict claim is required to hold strictly at every sampled point where its strict
hypotheses hold). The negative controls run the same claims at the text's present choices (t = 1/2, w = 1) and at
the unscaled choice t = 1, w = 1, and must fail. Exit 0 iff every positive claim holds and every control fails.
"""
from fractions import Fraction as F
import itertools, sys

GRID = [F(k, 64) for k in range(1, 65)]          # (0, 1]


def general_claims(t, w, lam, eta):
    """Claims of the proof, for any t, w in (0,1], lam in (0, w/8], under t - w/2 > 1 - eta, eta in (0, 1/2]."""
    c = {}
    supp_psi = t - F(3, 8) * w - lam / 2          # lowest t^flat on supp Psi
    phiE_low = t - F(3, 8) * w - F(3, 4) * lam    # lowest t^flat of the time set of phi_E
    e_top_on_R = t - F(3, 8) * w - lam / 8        # where the set of (6) can meet R
    c['supp Psi in {t^flat >= t - 7w/16}'] = supp_psi >= t - F(7, 16) * w
    c['supp Psi in the collar margin (t_* > 1 - eta)'] = supp_psi > 1 - eta
    c['supp Psi in P^ext domain (t_* > 1/2)'] = supp_psi > F(1, 2)
    c['phi_E time set inside (1): > t - w/2'] = phiE_low > t - w / 2
    c['set of (6) misses Gamma = R cap {t^flat >= t - 3w/8}'] = e_top_on_R < t - F(3, 8) * w
    c['(4): set of (6) on R below t - w/4'] = e_top_on_R < t - w / 4
    c['psi_- = 1 on Gamma'] = t - F(3, 8) * w - lam / 4 <= t - F(3, 8) * w
    c['(3): {t^flat >= t} inside Gamma'] = t >= t - F(3, 8) * w
    c['K can avoid t_* <= 1 - eta: t - w/2 > 1 - eta'] = t - w / 2 > 1 - eta
    return c


def use_claims(eta, lam, kd):
    """Step 6: t = 1, w = eta/2; kd = k delta' of the b-regular induction, required < 3 eta / 4."""
    t, w = F(1), eta / 2
    c = {}
    c['hypothesis t - w/2 > 1 - eta'] = t - w / 2 > 1 - eta
    c['commutant >= 1 - 7 eta/32'] = t - F(3, 8) * w - lam / 2 >= 1 - F(7, 32) * eta
    c['commutant in [1 - eta, oo)'] = t - F(3, 8) * w - lam / 2 > 1 - eta
    c['e_- set top 1 - 3eta/16 < 1'] = t - F(3, 8) * w - lam / 8 <= 1 - F(3, 16) * eta < 1
    # kernel within eta/32 of the diagonal in t_*, |t^flat - t_*| < eta/32 on K: t_* < top + eta/32 + eta/32
    c['e_- kernel in {t_* < 1 - eta/8}'] = (1 - F(3, 16) * eta) + eta / 32 + eta / 32 <= 1 - eta / 8
    c['(4) at the use: WF(E) cap R below 1 - eta/8 < 1'] = t - w / 4 == 1 - eta / 8 and 1 - eta / 8 < 1
    c['(3) at the use covers R over Omega_* (t^flat >= 1)'] = t <= 1
    c['b-regular start t - kd keeps the hypothesis'] = (t - kd) - w / 2 > 1 - eta
    c['b-regular (4) after k steps: (t - kd) - w/4 + kd = 1 - eta/8'] = (t - kd) - w / 4 + kd == 1 - eta / 8
    return c


def run():
    bad = []
    n = 0
    for t in [F(k, 8) for k in range(0, 25)]:
        for w in GRID[::4] + [F(1)]:
            for eta in [e for e in GRID if e <= F(1, 2)][::2]:
                if not (t - w / 2 > 1 - eta):
                    continue
                for lam in [w / 8, w / 16, w / 64]:
                    n += 1
                    for k, v in general_claims(t, w, lam, eta).items():
                        if not v:
                            bad.append(('general', k, t, w, lam, eta))
    m = 0
    for eta in [e for e in GRID if e <= F(1, 2)]:
        w = eta / 2
        for lam in [w / 8, w / 16]:
            for kd in [F(0), eta / 4, F(3, 4) * eta * F(63, 64)]:
                m += 1
                for k, v in use_claims(eta, lam, kd).items():
                    if not v:
                        bad.append(('use', k, eta, lam, kd))
    print('general: %d sampled points; use: %d sampled points; failures: %d' % (n, m, len(bad)))
    for b in bad[:10]:
        print('FAIL', b)
    return not bad


def controls():
    """Each control must FAIL (some claim false at every eta in (0, 1/2])."""
    ok = True
    for name, t, w in [('text as printed: t = 1/2, w = 1', F(1, 2), F(1)), ('unscaled: t = 1, w = 1', F(1), F(1))]:
        fails_everywhere = True
        for eta in [e for e in GRID if e <= F(1, 2)]:
            c = general_claims(t, w, w / 8, eta)
            if all(c.values()):
                fails_everywhere = False
        below = t - F(3, 8) * w - (w / 8) / 2
        print('control %-34s commutant reaches t^flat = %s; fails for every eta <= 1/2: %s'
              % (name, below, fails_everywhere))
        ok &= fails_everywhere
    # staying inside Omega (t = 2, w = 1): Psi avoids t_* < 1, but B covers only t^flat >= 2 and the e_- set lies at
    # t^flat in [2 - 3/8 - 3/32, 2 - 3/8 - 1/64], where u need not vanish: the a priori term is not zero.
    t, w = F(2), F(1)
    e_low, e_top = t - F(3, 8) * w - F(3, 4) * (w / 8), t - F(3, 8) * w - (w / 8) / 8
    covers = t <= 1
    e_in_zero = e_top < 1
    print('control %-34s B covers R over Omega_*: %s; e_- set in {t^flat < 1}: %s (e_- at [%s, %s])'
          % ('inside Omega: t = 2, w = 1', covers, e_in_zero, e_low, e_top))
    ok &= (not covers) and (not e_in_zero)
    return ok


if __name__ == '__main__':
    a = run()
    b = controls()
    print('positive claims hold: %s; negative controls fail as they must: %s' % (a, b))
    sys.exit(0 if (a and b) else 1)
