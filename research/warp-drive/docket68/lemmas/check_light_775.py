#!/usr/bin/env python3
"""check_light_775.py -- second reader's sums on LIGHT-775.md ("light never crossed").  Own code from the laws.

Units: r_h = 1 (a hole of the README's energy E in five dimensions), 8 pi G5 E = 3 pi^2, so a mouth of weight M (in E)
has its face at r^2 = M.  c = 1.  A side's gate at a still throat of radius a is q = sqrt(1 - M/a^2).

  exact, evaluated to rounding:  C1 C2 C3 C4 C5 C6 C7 C9      computed: C8
  assumed: round shapes, thin throats, free linear light; C7 takes the tie and its length from MOVED-776.md
  READ and not computed: what the papers say (page and number on the page itself)

  C1  the bridge that never opens: empty at the very middle too; but each of its two mouths weighs E
  C2  the coin's books: quantum by quantum theirs does not lose what ours gains; over the whole README it does
  C3  ways that light can't cross: both gates shut asks nothing, the coin of the README's own size asks 2 E
  C4  the join of no length: the smooth law puts one and the same wave on both sheets, coming in and going out
  C5  the bill along a ray: never under 4 E for a full turn, 2 E for half a turn; light running along adds nought
  C6  "the same state" has to be said of both sides together: two wholes alike on each side, overlap 1/4
  C7  the street of 776: light has no way at all, yet all of it is handed over; its books are the neck's
  C8  a message in the wake (four dimensions of space): the sender's light goes by first, with nearly all the energy

  C9  one shared surface, once weight has gone over: its two sides ask for two sizes

  python3 check_light_775.py --selftest | --mutants      (a few seconds)
"""
import math
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import hankel1, hankel2

MUT = set()


def c1():
    """r as a function of p = U V by Newton's rule; p = -exp(2r)(r-1)/(r+1), F = (r+1)^2 exp(-2r)/r^2, n = 3"""
    n, worst, weigh = 3, 0.0, []
    for r in (1.0, 0.4, 0.8, 1.3, 3.0):                                       # 1.0 is the middle itself, U = V = 0
        g = math.exp(2 * r) / (r + 1) ** 2                                    # p' = -2 r^2 exp(2r)/(r+1)^2
        p1 = -2 * r * r * g
        p2 = p1 * (2 / r + 2 - 2 / (r + 1))
        p = -math.exp(2 * r) * (r - 1) / (r + 1)
        r1, r2 = 1 / p1, -p2 / p1 ** 3                                        # dr/dp, d2r/dp2
        F = (r + 1) ** 2 * math.exp(-2 * r) / r ** 2
        l1 = 2 / (r + 1) - 2 - 2 / r                                          # (ln F)'
        l2 = -2 / (r + 1) ** 2 + 2 / r ** 2
        if "C1" in MUT:
            l1 += 0.1
        # with U = 1, V = p (or both nought): f_U = f' V, f_V = f' U, f_UV = f' + p f''
        uu = r2 - l1 * r1 * r1                                                # (r_UU - (ln F)_U r_U) / V^2
        lap = l1 * r1 + p * (l2 * r1 * r1 + l1 * r2)                          # (ln F)_UV
        uv = -lap - n / r * (r1 + p * r2)
        ball = 2 + 4 / F * (2 * p * r1 * r1 + r * (r1 + p * r2))
        worst = max(worst, abs(uu), abs(uv), abs(ball))
        weigh.append(r * r * (1 + 4 * p * r1 * r1 / F))                       # weight inside, r^2 (1 - |dr|^2)
    return worst, max(abs(w - 1) for w in weigh)


def coin(a2):
    """a stream of light through a thin still throat, our mouth 0 -> E: dM2 = -(q2/q1) dM1"""
    def rhs(m1, y):
        q1, q2 = math.sqrt(1 - m1 / a2), math.sqrt(max(1 - y[0] / a2, 0))
        return [-(q2 / q1 if "C2" not in MUT else 1.0)]
    m = np.linspace(0, 1, 401)
    m2 = solve_ivp(rhs, (0, 1), [1.0], t_eval=m, rtol=1e-11, atol=1e-13).y[0]
    q1, q2 = np.sqrt(1 - m / a2), np.sqrt(np.maximum(1 - m2 / a2, 0))
    holder = 2 * a2 * (q1 + q2)
    return m2[-1], (q2 / q1)[0], (q2 / q1)[-1], (m + m2 - 1).max(), np.ptp(holder), holder[0]


def c3():
    """a still throat of radius 1: the holder's own energy -2 a^2 (q1 + q2) E, and the colour that is left over there"""
    bill = lambda m1, m2: -2 * (math.sqrt(1 - m1) + math.sqrt(1 - m2))
    left = lambda m1, m2: math.sqrt(1 - m2) / math.sqrt(1 - m1)
    return bill(1, 1), bill(0, 1 if "C3" not in MUT else 0), left(0, 1)


def c4(k=1.3, back=0.3 + 0.4j):
    """r^2 = l^2 + 1, length B dl with B = l/r (smooth) or |l|/r: f' = B P/r^3, P' = -B r^3 k^2 f, four dims of space"""
    out = []
    H = [lambda r: hankel2(1, k * r) / r, lambda r: hankel1(1, k * r) / r]    # in, out
    d = lambda h, r: (h(r + 1e-5) - h(r - 1e-5)) / 2e-5
    for smooth in (True, False):
        s = 1 if smooth and "C4" not in MUT else -1
        B = lambda l: (l if s > 0 else abs(l)) / math.hypot(l, 1)
        L, r = 6.0, math.hypot(6.0, 1)
        f = H[0](r) + back * H[1](r)                                          # ours, l < 0: 1 in, `back` out
        fr = d(H[0], r) + back * d(H[1], r)
        y = solve_ivp(lambda l, y: [B(l) * y[1] / math.hypot(l, 1) ** 3, -B(l) * math.hypot(l, 1) ** 3 * k * k * y[0]],
                      (-L, L), np.array([f, s * r ** 3 * fr], complex), rtol=1e-10, atol=1e-12, max_step=0.05).y[:, -1]
        M = np.array([[H[0](r), H[1](r)], [d(H[0], r), d(H[1], r)]])
        out.append(np.linalg.solve(M, [y[0], y[1] / r ** 3]))                 # theirs: how much in, how much out
    return abs(out[0][0] - 1), abs(out[0][1] - back), abs(out[1][0] - 1)


def c5(seed=2):
    """-2 * integral of r^2 r'' for random turns r'' >= 0 with r >= 1; and k.k = 0 for light along the ray"""
    rng = np.random.default_rng(seed)
    full, half = [], []
    x = np.linspace(-1, 1, 8001)
    dx = x[1] - x[0]
    for _ in range(200):
        w = sum(rng.uniform(0, 1) * np.exp(-((x - rng.uniform(-.6, .6)) / rng.uniform(.02, .3)) ** 2) for _ in range(4))
        if "C5" in MUT:
            w = w - 1.5 * w.max() * np.exp(-((x - 0.9) / .05) ** 2)
        for stop, box in ((1.0, full), (0.0, half)):                          # from closing at light's pace to `stop`
            rpp = w * (1 + stop) / (w.sum() * dx)
            rp = -1 + np.cumsum(rpp) * dx
            r = np.cumsum(rp) * dx
            r = r - r.min() + 1
            box.append(-2 * float((r * r * rpp).sum() * dx))
    k, back = np.array([1, 1.0]), np.array([1, -1.0])
    g = np.diag([-1, 1.0])
    return max(full), max(half), (k @ g @ k) ** 2, (back @ g @ k) ** 2


def c6():
    """a quantum tied to one kept here, against one made afresh over there with the very same look"""
    tied = np.zeros((2, 2))
    tied[0, 0] = tied[1, 1] = 1 / math.sqrt(2)
    whole = np.einsum("ij,kl->ijkl", tied, tied)                              # rho[here, there; here', there']
    here, there = np.einsum("ijkj->ik", whole), np.einsum("ijil->jl", whole)
    fresh = np.einsum("ik,jl->ijkl", here, there) if "C6" not in MUT else whole
    look = np.abs(np.einsum("ijil->jl", fresh) - there).max()
    return look, float(np.einsum("ijkl,klij->", whole, fresh))


def c7(b=0.26, colour=1.03, gap=3.8, ell=0.667e-9):
    """two lights of one pace tied by J: length for a whole passage, and who has the energy on the way"""
    u = 1 + b * b
    length = math.pi * ell * u * math.exp(b * colour * gap) / (b * (1 + u + u * u))
    J = math.pi / (2 * length) * (1 if "C7" not in MUT else 0.8)
    s = solve_ivp(lambda z, y: [-1j * J * length * y[1], -1j * J * length * y[0]], (0, 1), np.array([1, 0], complex),
                  t_eval=[0.5, 1], rtol=1e-10, atol=1e-12).y
    e = np.abs(s) ** 2
    return length, e[0, 0], e[0, 1], e[1, 1], math.exp(-b * colour * gap)


def c8(L=6.0):
    """u_tt = u_rr + (3/r) u_r + source near r = 0 for one unit of time; what passes r = L with the front, and after"""
    dr, dt, R = 0.02, 0.01, 40.0
    r = (np.arange(int(R / dr)) + 0.5) * dr
    face = np.arange(len(r) + 1) * dr
    src = np.exp(-(r / 0.3) ** 2)
    u, v = np.zeros_like(r), np.zeros_like(r)
    i, first, later, seen, top = int(L / dr), 0.0, 0.0, 0.0, 0.0
    d = 3 if "C8" not in MUT else 2                                           # three dims of space: no wake at all
    for n in range(int(30 / dt)):
        t = (n + 0.5) * dt
        du = np.zeros(len(r) + 1)
        du[1:-1] = np.diff(u) / dr
        lap = np.diff(face ** d * du) / dr / r ** d
        v += dt * (lap + (src * math.sin(math.pi * t) ** 2 if t < 1 else 0))
        u += dt * v
        flow = -L ** d * 0.5 * (v[i - 1] + v[i]) * (u[i] - u[i - 1]) / dr * dt
        if t < L + 2.5:                                                       # the light sent, 1 long, and its rounding
            first += flow
            top = max(top, abs(u[i]))
        else:
            later += flow
            seen = max(seen, abs(u[i]))
    return first, later, seen / top


def c9(w=0.1):
    """one still surface for both sides, after light of weight w has gone over? Same sign of f needed at r = 1"""
    ours, theirs = 1 + w, 1 - (w if "C9" not in MUT else -w)
    f = [1 - m for m in (ours, theirs)]                                       # at r = 1; nought only for a face
    return f[0] * f[1], math.sqrt(ours), math.sqrt(abs(theirs))


def checks():
    out = []
    w, m = c1()
    out.append(("C1", "never opened: matter at the middle %.0e; each mouth weighs E to %.0e" % (w, m),
                w < 1e-9 and m < 1e-12))
    e, lo, hi, over, moved, h = coin(2.0)
    out.append(("C2", "coin 1.41 wide: theirs ends at %.0e E; a quantum costs them %.2f to %.2f of its weight "
                "here; both together up to %.3f E too heavy; holder %.2f E, moved by %.0e"
                % (abs(e), lo, hi, over, h, moved),
                abs(e) < 1e-6 and abs(lo - .5 ** .5) < 1e-6 and abs(hi - 2 ** .5) < 1e-3 and .085 < over < .0865
                and moved < 1e-6))
    a, b, c = c3()
    out.append(("C3", "can't be crossed: both gates shut %.0f E; the README's own size, ours 0 and theirs E, "
                "%.0f E with %.0f of the colour left" % (abs(a), b, c), a == 0 and b == -2 and c == 0))
    i, o, rough = c4()
    out.append(("C4", "no length: theirs has coming in what ours has, to %.0e, and going out, to %.0e; with |l| "
                "not (%.1f)" % (i, o, rough), i < 1e-6 and o < 1e-6 and rough > 0.1))
    f, h, along, against = c5()
    out.append(("C5", "200 turns: a full one %.2f E at the least, half a one %.2f E; light along the ray counts %.0f, "
                "against it %.0f" % (f, h, along, against), f <= -4 and -4 < h <= -2 and along == 0 and against > 0))
    look, ov = c6()
    out.append(("C6", "same look over there to %.0e, yet the two wholes overlap by %.2f" % (look, ov),
                look < 1e-12 and abs(ov - .25) < 1e-12))
    ln, half, ours, theirs, tie = c7()
    out.append(("C7", "street %.1e m; half way %.2f here, at the end %.0e here and %.4f there; tie across the gap %.2f"
                % (ln, half, ours, theirs, tie), abs(ln - 7.4e-9) < 1e-10 and ours < 1e-8 and abs(theirs - 1) < 1e-8))
    first, later, seen = c8()
    share = first / (first + later)
    out.append(("C8", "wake: all but %.0e of the sender's energy goes by with the front; what stands after it: %.0e "
                "of the front's height" % (1 - share, seen), 0.9 < share < 1 and seen > 1e-3))
    prod, big, small = c9()
    out.append(("C9", "one surface after a tenth of E: ours asks %.3f, theirs %.3f, and no still size serves both"
                % (big, small), prod < 0))
    return out


def main(argv):
    if argv[:1] == ["--mutants"]:
        names, caught = [n for n, _t, _ok in checks()], 0
        for m in names:
            MUT.clear()
            MUT.add(m)
            hit = m in [n for n, _t, ok in checks() if not ok]
            caught += hit
            print("%-3s %s" % (m, "caught" if hit else "NOT CAUGHT"))
        MUT.clear()
        print("mutants caught %d of %d" % (caught, len(names)))
        return 0 if caught == len(names) else 1
    res = checks()
    for n, t, ok in res:
        print("%-4s %-3s %s" % ("ok" if ok else "FAIL", n, t))
    print("%d of %d" % (sum(ok for _n, _t, ok in res), len(res)))
    return 0 if all(ok for _n, _t, ok in res) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
