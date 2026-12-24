#!/usr/bin/env python3
"""hold_still.py -- item 721: lay the copy down at rest, hold it, start it.

COMPUTED here (a small model, numpy, about half a minute):
  a liquid of 108 Lennard-Jones atoms (force smoothly cut at 2.5, density 0.85, warmth 1.0 in its own units).  Its
  "pattern" is the list of pairs nearer than 1.5, the first dip between neighbours: a stand-in for which lies against
  which.  The
  "resting arrangement" (inherent structure) is found by sliding every atom downhill until the forces vanish.
  (The slide is 300 capped steps down the slope and then FIRE: near to, and not exactly, steepest descent.  Few
  samples: figures move by 0.05 to 0.15 with the seed's draws.)
  P1 the share of an instant's pattern that is the same in its resting arrangement; P2 how sharp the pattern is at
  rest and at the instant (pairs within 5 % of the cut); P3 whether a small error in the read lands on the same resting
  arrangement; P4 how fast the resting pattern itself moves on; P5 a copy started from rest with motion drawn at the
  body's warmth, and with all the heat given as motion; P6 its later course against the original's.
COMPUTED (plain sums): H1 the cold that stops hops over a barrier; H2 tunnelling; H3 the heat to start, and its share
  of E; H4 how much of E may stay in a held copy; H5 laying down: supply, heat of bonding, cooling by conduction;
  H6 the same in layers or as cold grains.
READ from the record: 2.45e27 bonds and 6.7117e27 atoms (706, build_front.py); E = 1.5e19 and 6.1e17 J and the times
  26 s to 10 h (BUILD-720); 16 MeV staying per atom as light at the largest l (BUILD-720).
ASSUMED / REMEMBERED, not looked up (each is an estimate): water's glass softens at 136 K in about 100 s; an attempt
  rate of 1e13 a second; heats of ice 0 to 273 K 5.4, melting 6.0, glass above ice 1.3, subliming 47 kJ/mol; the body's
  dry part 28 kg at 0.9 kJ/kg/K on average; a glass conducts 1 W/m/K; libration 1.5e13 a second.
python3 hold_still.py [--selftest | --mutants]
"""
import math
import sys

import numpy as np

sys.dont_write_bytecode = True
MUT = set()
KB, HBAR, AMU, EV, NA, RGAS = 1.380649e-23, 1.054571817e-34, 1.66053907e-27, 1.602176634e-19, 6.02214076e23, 8.314462618
BONDS, ATOMS = 2.45e27, 6.7117e27
E_ENDS = (1.5e19, 6.1e17)
TIMES = (26.0, 36000.0)
MOL_W = BONDS / 1.75 / NA                 # mol of water, at 3.5 bonds a molecule
R_BODY = (3 * 0.070 / (4 * math.pi)) ** (1 / 3)

# ---------------------------------------------------------------- the small liquid
N, RHO, TEMP, RC, CUT, DT = 108, 0.85, 1.0, 2.5, 1.5, 0.004
BOX = (N / RHO) ** (1 / 3)
FC = 48 / RC ** 13 - 24 / RC ** 7
UC = 4 / RC ** 12 - 4 / RC ** 6


II, JJ = np.triu_indices(N, 1)


def pairs(x):
    d = x[II] - x[JJ]
    d -= BOX * np.round(d / BOX)
    return d, np.sqrt((d * d).sum(-1))


def force(x):
    d, r = pairs(x)
    m = r < RC
    d, r = d[m], r[m]
    i6 = 1 / r ** 6
    w = d * ((48 * i6 * i6 - 24 * i6) / r - FC)[:, None] / r[:, None]
    f = np.empty((N, 3))
    for k in range(3):
        f[:, k] = np.bincount(II[m], w[:, k], N) - np.bincount(JJ[m], w[:, k], N)
    return f, float((4 * i6 * i6 - 4 * i6 - UC + (r - RC) * FC).sum())


def pattern(x, cut=CUT):
    return pairs(x)[1] < cut


def margin(x):
    r = pairs(x)[1]
    return ((r > 0.95 * CUT) & (r < 1.05 * CUT)).sum() / max(1, (r < CUT).sum())


def rest(x, plain=False):
    """Slide downhill until the largest force is under 1e-6: 300 small steps straight down the slope (no step over
    0.01), then FIRE, which is faster and keeps some momentum.  plain=True is FIRE from the start."""
    if "noslide" in MUT:
        return x.copy(), force(x)[1]
    x = x.copy()
    f, u = force(x)
    step = 1e-3
    for _ in range(0 if plain else 300):
        xn = x + min(step, 0.01 / np.abs(f).max()) * f
        fn, un = force(xn)
        if un <= u:
            x, f, u, step = xn, fn, un, step * 1.2
        else:
            step *= 0.5
    v, dt, a, up = np.zeros_like(x), 0.005, 0.1, 0
    for _ in range(20000):
        if np.abs(f).max() < 1e-6:
            break
        p = (f * v).sum()
        if p > 0:
            v = (1 - a) * v + a * f * np.linalg.norm(v) / np.linalg.norm(f)
            up += 1
            if up > 5:
                dt, a = min(dt * 1.1, 0.02), a * 0.99
        else:
            v, dt, a, up = np.zeros_like(x), dt * 0.5, 0.1, 0
        v += dt * f
        x += dt * v
        f, u = force(x)
    return x, u


def run(x, v, steps, rng=None):
    """Velocity Verlet; with rng, a bath at TEMP.  Returns x, v, mean kinetic warmth over the last half."""
    f, _ = force(x)
    warm = []
    for s in range(steps):
        v += 0.5 * DT * f
        x = x + DT * v
        f, _ = force(x)
        v += 0.5 * DT * f
        if rng is not None:
            c = math.exp(-DT)
            v = c * v + math.sqrt((1 - c * c) * TEMP) * rng.normal(size=v.shape)
        if s >= steps // 2:
            warm.append((v * v).sum() / (3 * N))
    return x, v, float(np.mean(warm)) if warm else 0.0


def draw(rng, temp):
    v = rng.normal(size=(N, 3)) * math.sqrt(temp)
    v -= v.mean(0)
    return v * math.sqrt(temp * 3 * N / (v * v).sum())


def same(a, b):
    """Share of pattern a kept in b, share of b that is new, and the share of both that is common."""
    both = (a & b).sum()
    return both / a.sum(), 1 - both / b.sum(), both / (a | b).sum()


def liquid():
    rng = np.random.default_rng(721)
    g = int(round((N / 4) ** (1 / 3)))
    cell = np.array([[0, 0, 0], [0.5, 0.5, 0], [0.5, 0, 0.5], [0, 0.5, 0.5]])
    x = np.array([(c + [i, j, k]) * BOX / g for i in range(g) for j in range(g) for k in range(g) for c in cell])
    x, v, _ = run(x, draw(rng, 2.0), 1000, rng)
    x, v, _ = run(x, v, 1200, rng)
    out = {}
    snaps, us = [], []
    for _ in range(5):
        x, v, _ = run(x, v, 400, rng)
        snaps.append((x.copy(), v.copy()))
        us.append(force(x)[1])
    rests = [rest(s[0]) for s in snaps]
    p1 = np.array([same(pattern(s[0]), pattern(r[0])) for s, r in zip(snaps, rests)])
    out["kept"], out["new"], out["common"] = p1.mean(0)
    out["kept_min"], out["kept_max"] = p1[:, 0].min(), p1[:, 0].max()
    out["z_now"] = np.mean([2 * pattern(s[0]).sum() / N for s in snaps])
    out["z_rest"] = np.mean([2 * pattern(r[0]).sum() / N for r in rests])
    out["margin_now"] = np.mean([margin(s[0]) for s in snaps])
    out["margin_rest"] = np.mean([margin(r[0]) for r in rests])
    out["u_now"], out["u_rest"] = np.mean(us) / N, np.mean([r[1] for r in rests]) / N
    out["distinct"] = (len({pattern(r[0]).tobytes() for r in rests}), len({round(r[1], 4) for r in rests}))
    # P3: a read that is a little off, and another rule for the slide
    out["noise"] = {}
    for amp in (0.001, 0.01):
        out["noise"][amp] = float(np.mean([same(pattern(rests[i][0]), pattern(
            rest(snaps[i][0] + amp * rng.normal(size=(N, 3)))[0]))[2] for i in range(2)]))
    out["rule"] = float(np.mean([same(pattern(rests[i][0]), pattern(rest(snaps[i][0], plain=True)[0]))[2]
                                 for i in range(2)]))
    # P4: how fast the resting pattern moves on
    out["drift"] = {}
    for gap in (5, 500):
        c = []
        for i in range(2):
            x2, _, _ = run(snaps[i][0].copy(), snaps[i][1].copy(), gap)
            c.append(same(pattern(rests[i][0]), pattern(rest(x2)[0]))[2])
        out["drift"][gap * DT] = float(np.mean(c))
    out["heat"] = out["u_now"] - out["u_rest"]              # the heat that sits in where the atoms are, each
    out["snaps"], out["rests"] = snaps, rests
    out.update(start(out))
    # P6: the later course, original against copy
    course = {0.2: [[], []], 2.0: [[], []]}
    for i in range(2):
        x0, xr = snaps[i][0], rests[i][0]
        ref = pattern(xr)
        for span in course:
            steps = int(span / DT)
            a = run(x0.copy(), draw(rng, TEMP), steps)[0]            # the original's lie, motion drawn (147)
            b = run(xr.copy(), draw(rng, out["full"]), steps)[0]     # the copy from rest, all its heat as motion
            course[span][0].append(same(ref, pattern(rest(a)[0]))[2])
            course[span][1].append(same(ref, pattern(rest(b)[0]))[2])
    out["course"] = {k: (float(np.mean(v[0])), float(np.mean(v[1]))) for k, v in course.items()}
    return out


def start(q):
    """P5: the copy from rest, with motion at the body's warmth, and with all its heat as motion."""
    rng = np.random.default_rng(7210)
    full = TEMP if "coldstart" in MUT else TEMP + 2 * q["heat"] / 3
    t_plain = [run(r[0].copy(), draw(rng, TEMP), 500)[2] for r in q["rests"][:3]]
    t_full = [run(r[0].copy(), draw(rng, full), 500)[2] for r in q["rests"][:3]]
    return {"t_plain": float(np.mean(t_plain)), "t_full": float(np.mean(t_full)), "full": full}


# ---------------------------------------------------------------- the body
def barrier():
    """J for one bond's change, from the glass softening at 136 K in 100 s at 1e13 tries a second."""
    e = KB * 136 * math.log(1e13 * 100)
    return 2 * e if "stiff" in MUT else e


def cold(seconds, ea=None, count=BONDS):
    """Warmth below which fewer than one of `count` hops over ea in `seconds`."""
    return (ea or barrier()) / (KB * math.log(count * 1e13 * seconds))


def tunnel(seconds, mass=2 * AMU, way=1.5e-10, ea=None):
    """Changes by tunnelling in the body, whatever the cold: a square barrier, the lowest estimate of two."""
    if "notunnel" in MUT:
        mass *= 100
    ea = ea or barrier()
    s = 2 * way * math.sqrt(2 * mass * ea) / HBAR
    low = BONDS * 1e13 * math.exp(-s) * seconds
    t_c = HBAR * 2 * math.pi * 1.5e13 / (2 * math.pi * KB)          # below this, tunnelling beats hopping
    high = BONDS * 1e13 * math.exp(-ea / (KB * t_c)) * seconds
    return s, low, high, t_c


def heat():
    """J to bring the body from rest near 0 K to 310 K as a liquid; and the part that is motion at 310 K."""
    water = MOL_W * 1e3 * (5.4 - 1.3 + 6.0 + 0.0753 * 37)
    if "nomelt" in MUT:
        water = MOL_W * 1e3 * 0.0753 * 37
    dry = 28 * 900 * 310
    motion = MOL_W * 3 * RGAS * 310 + 28 * 900 * 310 / 2
    return water + dry, motion, water


def may_stay(t_hold):
    """J the copy can take and stay under t_hold: a Debye-like rise, c = c(45 K) (T/45)^3, 8 J/mol/K for ice at 45 K."""
    per_mol = 8.0 * t_hold / 4 * (t_hold / 45) ** 3
    return per_mol * MOL_W * 70 / 42


def laying(seconds):
    rate = ATOMS / seconds
    bond_h = BONDS * 23e3 / NA                                   # the hydrogen bonds alone, 23 kJ/mol each
    sublime = MOL_W * 47e3                                        # whole molecules of water laid on
    atoms = MOL_W * 918e3 + 28 * 35e6                             # from single atoms
    conduct = 8 * math.pi * 1.0 * 45 * R_BODY                     # W out of a ball kept under 45 K at the middle
    front = 0.2 / seconds                                         # m/s, a body lying, 0.2 m thick
    return {"atoms_s": rate, "kg_s": 70 / seconds, "bond_h": bond_h, "sublime": sublime, "atoms": atoms,
            "conduct": conduct, "front": front, "layers_s": front / 0.3e-9, "flux": front * 1000 * 47e3 / 0.018}


def checks(liq=None):
    c = []

    def add(tag, text, ok):
        c.append((tag, text, bool(ok)))
    q = dict(liq) if liq else liquid()
    if liq and "coldstart" in MUT:
        q.update(start(q))
    add("P1", "the slide keeps %.1f %% of an instant's pattern (%.1f to %.1f); %.1f %% of the resting one is new; "
        "common %.1f %%: not the same list" % (100 * q["kept"], 100 * q["kept_min"], 100 * q["kept_max"],
                                               100 * q["new"], 100 * q["common"]),
        0.5 < q["kept"] < 0.999 and q["new"] > 0.001)
    add("P2", "pairs within 5 %% of the cut: %.1f %% at the instant, %.1f %% at rest; neighbours %.2f and %.2f"
        % (100 * q["margin_now"], 100 * q["margin_rest"], q["z_now"], q["z_rest"]), q["margin_rest"] < q["margin_now"])
    add("P3", "a read off by 0.001 and 0.01 of an atom's width: common share of the resting patterns %.3f and %.3f; "
        "another rule for the slide, %.3f; %d patterns for %d resting arrangements"
        % (q["noise"][0.001], q["noise"][0.01], q["rule"], *q["distinct"]),
        min(q["noise"][0.001], q["noise"][0.01], q["rule"]) < 1 and q["distinct"][0] == q["distinct"][1])
    d = q["drift"]
    add("P4", "the resting pattern moves on: common share %s after %s time units" %
        (", ".join("%.2f" % d[k] for k in sorted(d)), ", ".join("%g" % k for k in sorted(d))),
        d[min(d)] > d[max(d)] and d[max(d)] < 0.9)
    add("P5", "started from rest with motion at %.2f it settles at %.2f; with all the heat as motion (%.2f) at %.2f"
        % (TEMP, q["t_plain"], q["full"], q["t_full"]),
        q["t_plain"] < 0.7 * TEMP and abs(q["t_full"] - TEMP) < 0.1 * TEMP)
    co = q["course"]
    add("P6", "share of the resting pattern still common later, original and copy: %.2f and %.2f at 0.2; %.2f and "
        "%.2f at 2.0" % (*co[0.2], *co[2.0]), abs(co[2.0][0] - co[2.0][1]) < 0.1)
    ea = barrier()
    t = [cold(s) for s in TIMES]
    add("H1", "a barrier of %.2f eV; no hop among 2.45e27 in 26 s under %.0f K, in 10 h under %.0f K; one in a million "
        "odds of any, %.0f K" % (ea / EV, t[0], t[1], cold(TIMES[1], count=BONDS * 1e6)), 40 < t[1] < t[0] < 55)
    s, low, high, t_c = tunnel(TIMES[0])
    add("H2", "tunnelling: exponent %.0f against %.0f needed; %.0e to %.0e changes in 26 s at any cold; tunnelling "
        "beats hopping under %.0f K" % (s, math.log(BONDS * 1e13 * TIMES[0]), low, high, t_c), low > 1)
    tot, motion, water = heat()
    add("H3", "heat to start: %.0f MJ (water %.0f); as motion at 310 K %.0f MJ, %.0f %%; share of E %.1e and %.1e"
        % (tot / 1e6, water / 1e6, motion / 1e6, 100 * motion / tot, tot / E_ENDS[0], tot / E_ENDS[1]),
        3e7 < tot < 5e7 and 0.35 < motion / tot < 0.65)
    st = may_stay(t[1])
    dep = 16e6 * EV * ATOMS
    away = [R_BODY * math.sqrt(0.5 / (4 * st / e)) for e in E_ENDS]
    add("H4", "a held copy may keep %.0e J: %.0e and %.0e of E; as light %.0e J would stay (720), %.0e too much; or "
        "stand %.0f and %.0f km off" % (st, st / E_ENDS[0], st / E_ENDS[1], dep, dep / st, away[0] / 1e3, away[1] / 1e3),
        st / E_ENDS[1] < 1e-11 and dep / st > 1e6)
    a, b = laying(TIMES[0]), laying(TIMES[1])
    add("H5", "supply %.1e to %.1e atoms/s (%.1f kg/s to %.1f g/s); bonding heat %.0f MJ (hydrogen bonds), %.0f MJ "
        "(molecules), %.1f GJ (atoms); conduction takes %.0f W: %.1f days to %.0f days"
        % (a["atoms_s"], b["atoms_s"], a["kg_s"], 1e3 * b["kg_s"], a["bond_h"] / 1e6, a["sublime"] / 1e6,
           a["atoms"] / 1e9, a["conduct"], a["sublime"] / a["conduct"] / 86400, a["atoms"] / a["conduct"] / 86400),
        a["sublime"] / a["conduct"] > TIMES[1])
    flux = [a["sublime"] / t / 0.5 for t in TIMES]
    ice, grain = 40 / 1e-4, a["sublime"] * 3 * 0.31e-9 / 1e-6
    add("H6", "a skeptic's way round it, laid in layers: %.0e W/m2 in 26 s, %.0e in 10 h, where 0.1 mm of ice with 40 K "
        "across carries %.0e; as cold grains of 1 um, bonded beforehand, %.0e J are left (estimate)"
        % (flux[0], flux[1], ice, grain), flux[1] < ice < flux[0] and grain < st)
    return c


def main():
    arg = sys.argv[1:]
    if "--mutants" in arg or "--selftest" in arg:
        base = liquid()
        res = checks(base)
        for tag, text, ok in res:
            print("%-3s %s  %s" % (tag, "ok  " if ok else "FAIL", text))
        bad = [t for t, _, ok in res if not ok]
        caught = 0
        for m, need_liq in (("noslide", "all"), ("coldstart", "start"), ("stiff", ""), ("notunnel", ""),
                            ("nomelt", "")):
            MUT.add(m)
            fails = [t for t, _, ok in checks(base if need_liq != "all" else None) if not ok]
            MUT.discard(m)
            caught += bool(fails)
            print("mutant %-9s %s %s" % (m, "caught at" if fails else "NOT CAUGHT", ",".join(fails)))
        print("%d checks, %d failed; %d of 5 mutants caught" % (len(res), len(bad), caught))
        sys.exit(1 if bad or caught < 5 else 0)
    for tag, text, ok in checks():
        print("%-3s %s  %s" % (tag, "ok  " if ok else "FAIL", text))


if __name__ == "__main__":
    main()
