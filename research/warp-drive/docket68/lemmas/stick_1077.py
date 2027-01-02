"""Item 1077, K: would a README with more of one sign stick to a positive or neutral position n? Own code, numbered checks.
   python3.11 -B stick_1077.py --selftest | --mutants | --numbers
Words: x, pace of n's clocks beside ours; E, r, the hole's weight and radius; s, how many charges of one sign more; f, pull of
lines or threads in weights on the slope (E/l); q, n's push over ours; k = 1 + 2q, how much steeper the slope is past n's plane.
First number 0.667 nm, second 10.607 um. SI units."""
import math, random, sys
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

C, G, HB, QE, EPS = 2.99792458e8, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 8.8541878128e-12
MU, GEV, LP2 = 1 / (EPS * C * C), QE * 1e9, HB * G / C ** 3
AL = QE ** 2 / (4 * math.pi * EPS * HB * C); ALB = 1 / 126.              # record (GRIP-1068): light's strength in such fields
ELL = (0.667e-9, 10.607e-6); N0 = 1.4e28; X = math.sqrt(.5); ROOM = 1.6e-19   # ROOM: light's room across a plane, record 1016
HEAT = (4.5, 0.18); CHARGES = 7.3e27 * 1.4 / 2.5                          # record: heats in GeV; 7.3e27 charges for 2.5e28 bits
MUT = None; NOTE = {}; OUT = []
def mut(k): return MUT == k
def near(a, b, t=1e-9): return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
def two(v, f="%.2g"): return "; ".join(f % u for u in v)
def put(k, what, v, unit, how): OUT.append((k, what, two(v) if isinstance(v, (tuple, list)) else "%.3g" % v, unit, how))

def hole(l, N=N0):
    "five directions: r from the bits that fit, weight E (joule) from r"
    r = (4 * math.log(2) * N * LP2 * l / (2 * math.pi ** 2)) ** (1 / 3); return r, 3 * math.pi * r * r * C ** 4 / (8 * G * l)
def push(l): return 3 * C ** 4 / (4 * math.pi * G * l * l)
H = [hole(l) for l in ELL]; W = [E / l for (r, E), l in zip(H, ELL)]
def pull_line(l, q=1., al=ALB): return 2 * math.pi * HB / QE * math.sqrt(AL / al) * math.sqrt(2 * q * push(l) / MU)
def pull_charge(l, q=1., al=ALB): return QE * math.sqrt(al / AL) * math.sqrt(2 * q * push(l) / EPS)
def slope_price(q): return (1 + 2 * q) / math.sqrt(q)

def s01():
    "the hole and one line's or charge's pull, by the least of push x skin + field's energy over every width; line over charge: 1/(2 x strength)"
    ok = True; al = ALB if not mut("strength") else AL
    for l in ELL:
        T = push(l); flux = 2 * math.pi * HB / QE * math.sqrt(AL / ALB); m = minimize_scalar(lambda a: T * math.exp(a) + flux ** 2 / (2 * MU * math.exp(a)), bracket=(-80, -60)); ok &= near(m.fun, pull_line(l, al=al), 1e-7)
    ratio = [pull_line(l) / pull_charge(l) for l in ELL]; ok &= all(near(a, 1 / (2 * ALB), 1e-9) for a in ratio) and near(H[0][0], 7.0e-18, .01) and near(H[1][0], 1.76e-16, .01)
    put("s01", "hole: radius; weight", [h[0] for h in H] + [h[1] for h in H], "m; J", "computed; record the same"); put("s01", "weight on a slope of l", W, "N", "computed")
    put("s01", "pull of one line; of one electron's charge", [pull_line(l) for l in ELL] + [pull_charge(l) for l in ELL], "N", "exact for plain light, push like ours"); NOTE["s01"] = "r %s, weight %s N, a line %s N, a charge %s N" % (two([h[0] for h in H]), two(W), two([pull_line(l) for l in ELL]), two([pull_charge(l) for l in ELL])); return ok

def need_lines(j, g=math.sqrt(2), q=1.): return g * (1 + 2 * q) * W[j] / pull_line(ELL[j], q)
def s02():
    "what the hold at n asks, 1.41 weights on our slope: in lines 1.7e9; 6.6e7 (record), in charges 63 times as many; as a share of the README's own charges; in coulombs"
    ln = [need_lines(j) for j in (0, 1)]; ch = [a / (2 * ALB) for a in ln]; top = [a / 3 for a in ch]
    if mut("slope"): ln = [a / 3 for a in ln]
    sh = [a / CHARGES for a in ch]; put("s02", "one sign more, to bear 1.41 weights on our slope", ch, "charges", "exact in form, plain light"); put("s02", "the same, n a top", top, "charges", "the same")
    put("s02", "the same as a share of the README's charges", sh, "of %.2g" % CHARGES, "computed"); put("s02", "one in so many", [1 / a for a in sh], "-", "computed"); put("s02", "the same in coulombs", [a * QE for a in ch], "C", "computed"); put("s02", "lines or ends for it", ln, "-", "record the same"); put("s02", "pull asked", [3 * math.sqrt(2) * w for w in W], "N", "exact; record the same")
    NOTE["s02"] = "lines %s, charges %s, one in %s, %s C" % (two(ln), two(ch), two([1 / a for a in sh]), two([a * QE for a in ch])); return near(ln[0], 1.66e9, .03) and near(ln[1], 6.6e7, .03)

def s03():
    "what stays on so small a hole: the next charge has to climb s x 1.44 eV nm / r; at some 23 more of one sign that is as high as the hole's heat. The same for both l. Ten heats at ten times that"
    step = [AL * HB * C / h[0] / GEV for h in H]; s = [T / a for T, a in zip(HEAT, step)]
    if mut("heat"): s = [10 * a for a in s]
    put("s03", "first charge on the hole, its field's energy", [a / 2 for a in step], "GeV", "exact; record the same"); put("s03", "surplus at which the next one climbs as high as the hole's heat", s, "charges", "computed")
    need = [need_lines(j) / (2 * ALB) for j in (0, 1)]; put("s03", "the pull's need over that", [a / b for a, b in zip(need, s)], "times", "estimate"); climb = [a * b for a, b in zip(need, step)]; put("s03", "climb of the next charge at the surplus needed, over a README charge's own energy", [c / t for c, t in zip(climb, (4.4, .175))], "times", "computed")
    NOTE["s03"] = "stays %s, short by %s" % (two(s), two([a / b for a, b in zip(need, s)])); return all(18 < a < 27 for a in s) and near(step[0] / 2, .103, .02)

def s04():
    "chance alone: an even-on-average README of n charges is off by root n. That is 600; 15,000 times what the pull asks"
    c = math.sqrt(CHARGES) if not mut("chance") else CHARGES ** .4; need = [need_lines(j) / (2 * ALB) for j in (0, 1)]; put("s04", "a surplus by chance, if nothing keeps the README even", c, "charges", "exact as a mean"); put("s04", "that over what the pull asks", [c / a for a in need], "times", "computed")
    rnd = np.random.default_rng(5); z = np.abs(2 * rnd.binomial(10 ** 6, .5, 4000) - 10 ** 6); NOTE["s04"] = "chance %.2g, %s times the need; drawn: %.3f of root n" % (c, two([c / a for a in need]), math.sqrt((z.astype(float) ** 2).mean()) / 1e3); return near(math.sqrt((z.astype(float) ** 2).mean()), 1e3, .05) and c / need[0] > 400

def s05():
    "the whole energy in passing, 0.41 E, as field of a surplus: s = root(2 (1/x - 1) (3 ln2/4pi) N / strength): only the bits count, not l. 4.3 root N"
    e = (1 / X - 1); s = [math.sqrt(2 * e * E * r / (AL * HB * C)) for r, E in H]; law = math.sqrt(2 * e * (3 * math.log(2) / (4 * math.pi)) * N0 / AL)
    if mut("bits"): law *= 1.1
    put("s05", "surplus whose field holds 0.41 E", s, "charges", "computed"); put("s05", "the same over the root of the number of bits", s[0] / math.sqrt(N0), "-", "exact"); put("s05", "the same over what the pull asks", [a / (need_lines(j) / (2 * ALB)) for j, a in enumerate(s)], "times", "computed"); put("s05", "the same as a share of the README's charges", [a / CHARGES for a in s], "-", "computed"); put("s05", "magnetic ends for the same", [a * 2 * AL for a in s], "ends", "exact")
    NOTE["s05"] = "%s = %.2f root N; ends %s" % (two(s), s[0] / math.sqrt(N0), two([a * 2 * AL for a in s])); return near(s[0], s[1], 1e-9) and near(s[0], law, 1e-9)

def sheet_run(v, w, kind):
    "one wave of a thin sheet (number k = 1) that a charge crosses at pace v; the sheet's stuff evens itself out at pace w. Returns gain on the way in and loss on the way out, in units of charge x field; by numbers"
    T = 40.
    if kind == "e": a = solve_ivp(lambda t, y: [-w * (y[0] + math.exp(-v * abs(t))), v * y[0] * math.exp(-v * abs(t)) * (1 if t < 0 else -1)], (-T / v, 0), [-w / (w + v) * math.exp(-T), 0.], rtol=1e-10, atol=1e-14, max_step=.5 / v); b = solve_ivp(lambda t, y: [-w * (y[0] + math.exp(-v * t)), -v * y[0] * math.exp(-v * t)], (0, T / v), [a.y[0][-1], 0.], rtol=1e-10, atol=1e-14, max_step=.5 / v); return -a.y[1][-1], b.y[1][-1]
    a = solve_ivp(lambda t, y: [-w * y[0] + .5 * v * math.exp(v * t), -v * y[0] * math.exp(v * t)], (-T / v, 0), [.5 * v / (v + w) * math.exp(-T), 0.], rtol=1e-10, atol=1e-14, max_step=.5 / v)
    b = solve_ivp(lambda t, y: [-w * y[0] + .5 * v * math.exp(-v * t), v * y[0] * math.exp(-v * t)], (0, T / v), [a.y[0][-1], 0.], rtol=1e-10, atol=1e-14, max_step=.5 / v); return a.y[1][-1], b.y[1][-1]
def loss_e(u): return u / (1 + u) ** 2                       # u = v/w, over (charge^2/2eps)/k; the charge's own field holds 1/2 of that
def loss_m(u): return u * (1 + 2 * u) / (2 * (1 + u) ** 2)     # the end's own field holds 1/4 of that
def s06():
    "an electric charge through a neutral thin sheet that conducts: drawn in, drawn back, and what is kept is u/(1 + u)^2: nought for a perfect conductor and for none, a quarter at the most: half of what the charge's own field holds, in any number of directions"
    ok = True; row = []
    for u in (.05, .3, 1, 3, 20):
        a, b = sheet_run(u, 1., "e"); c = loss_e(u) if not mut("image") else u / (1 + u); ok &= near(a, .5 / (1 + u), 1e-5) and near(b - a, c, 1e-4); row.append((u, a, b - a))
    top = max(loss_e(10 ** (j / 200)) for j in range(-800, 801)); ok &= near(top, .25, 1e-6); put("s06", "drawn in by a perfect conductor, and given back, over the charge's own field energy", 1., "-", "exact, the same"); put("s06", "most that one crossing keeps, electric, over the charge's own field energy", 2 * top, "-", "exact, thin sheet, slow against light"); put("s06", "film that brakes a charge of 1e7 m/s best", 1 / (2 * EPS * 1e7), "ohm a square", "exact, the same"); put("s06", "kept in a film 100 times better or worse, over that", loss_e(100.) / .25, "-", "exact, the same"); NOTE["s06"] = " ".join("u %.2g: in %.3f kept %.3f |" % q for q in row); return ok
def s07():
    "a magnetic end through the same sheet: pushed while it comes and pulled back while it goes (Lenz): kept u(1 + 2u)/(2(1 + u)^2), the more the better it conducts, up to 4 times what the end's own field holds"
    ok = True; row = []
    for u in (.05, .3, 1.5, 3, 20):
        a, b = sheet_run(u, 1., "m"); a = -a; c = loss_m(u) if not mut("lenz") else u / (2 * (1 + u)); ok &= near(a + b, c, 1e-4) and a > 0 and b > 0 and near(a, .25 * u / (1 + u), 1e-5); row.append((u, a, b))
    ok &= near(4 * loss_m(1e9), 4, 1e-6); put("s07", "most that one crossing keeps, a magnetic end, over the end's own field energy", 4., "-", "exact, thin sheet, slow against light"); NOTE["s07"] = " ".join("u %.2g: lost coming %.3f, going %.3f |" % q for q in row); return ok

def image(D, z):
    "pull of a flat plane that conducts on a unit charge z off it, D ways of space: sum over waves; (1/2) int d^(D-1)k/(2pi)^(D-1) e^(-2kz)"
    d = D - 1; om = 2 * math.pi ** (d / 2) / math.gamma(d / 2); return .5 * om / (2 * math.pi) ** d * quad(lambda k: k ** (d - 1) * math.exp(-2 * k * z), 0, np.inf)[0]
def s08():
    "how the pull of a neutral plane goes with distance, light free in the bulk: a charge's mirror image, 1/(2z)^(D-1): square in three ways, third power in four, sixth in seven. An opposite plane: even in a flat bulk, and growing as 1/x^3 (by rulers there) where the bulk bends evenly"
    ok = True; row = []
    for D in (3, 4, 5, 7):
        om = 2 * math.pi ** (D / 2) / math.gamma(D / 2); a = image(D, .7); ok &= near(a, 1 / (om * 1.4 ** (D - 1)) if not mut("ways") else 1 / (om * 1.4 ** 2), 1e-7); p = math.log(image(D, 1.) / image(D, 2.)) / math.log(2); ok &= near(p, D - 1, 1e-6); row.append("%d ways: power %.3f" % (D, p))
    flux = lambda y: math.exp(3 * y); num = solve_ivp(lambda y, d: [3 * d[0]], (0, .5 * math.log(2)), [1.], rtol=1e-11, atol=1e-13).y[0][-1]; ok &= near(num, flux(.5 * math.log(2)), 1e-8); put("s08", "pull of a plane of the other sign at half our gravity over that beside it, evenly bent bulk, rulers there", num, "times", "exact"); NOTE["s08"] = "; ".join(row); return ok
def s09():
    "light held beside planes, as measured: lines off a plane die by e within half of light's room or less, so a neutral plane first draws when the hole touches it: at one radius off e^-88; e^-2200"
    a = [2 * h[0] / (ROOM if not mut("room") else ROOM * 1e3) for h in H]; put("s09", "the hole's radius over light's room across a plane", [h[0] / ROOM for h in H], "-", "record: 44; 1,100"); put("s09", "power of e by which the pull is less one radius off a plane", a, "-", "deduced, lines held beside planes"); NOTE["s09"] = two(a); return a[0] > 50

def g_after(f, x): return (1 - f * (1 - x)) / x
def s10():
    "one surplus, two like planes: what lets go here (under one weight) never holds there. The least gap: 2.83 on our slope whatever n's push, 4.0 with the passing at half our gravity. 20,000 drawings and the least by search"
    rnd = random.Random(7); ok = True; m = minimize_scalar(slope_price, bounds=(.01, 20), method="bounded"); ok &= near(m.fun, 2 * math.sqrt(2), 1e-7) and near(m.x, .5, 1e-3)
    for _ in range(20000):
        f = rnd.random(); q = 10 ** rnd.uniform(-3, 2); x = rnd.uniform(.05, 1); k = 1 + 2 * q if not mut("like") else 1e-9; ok &= not (f * math.sqrt(q) > k / x)
    put("s10", "pull that has to be there over the most that lets go here: still; in passing at half our gravity", [m.fun, m.fun / X], "times", "exact"); put("s10", "n's push over ours from which a top would hold what lets go here, half our gravity", X ** 2, "times ours", "exact: under this, for a top's slope goes with its push; by 959 not our case"); NOTE["s10"] = "least gap %.4f at q %.3f; %.3f in passing" % (m.fun, m.x, m.fun / X); return ok
def s11():
    "what a surplus of ours does do: its lines run back to us and brake the fall. With f weights the hole comes by with (1 - f(1 - x))/x of its weight, not 1/x: at f = 1 it arrives at no speed. Run by numbers"
    ok = True
    for f in (0., .5, .9):
        a = solve_ivp(lambda t, y: [y[1], math.exp(-2 * y[0]) * ((1 - f * math.sqrt(max(0., 1 - y[1] ** 2 * math.exp(2 * y[0])))) * (1 - y[1] ** 2 * math.exp(2 * y[0]))) - y[1] ** 2], (0, 60), [0., 0.], rtol=1e-11, atol=1e-13, events=[lambda t, y: y[0] - .5 * math.log(2)]); yv = a.y_events[0][0]; v2 = yv[1] ** 2 * 2; g = 1 / math.sqrt(1 - v2); ok &= near(g, g_after(f, X) if not mut("brake") else 1 / X, 1e-5)
    l1 = [W[j] / pull_line(ELL[j]) for j in (0, 1)]; put("s11", "lines; charges that bear the hole once, so that it comes to n at no speed", l1 + [a / (2 * ALB) for a in l1], "-", "exact in form"); put("s11", "what n has then to hold, in weights there, for 0; 0.5; 0.9; 1 weight of ours", [g_after(f, X) for f in (0, .5, .9, 1)], "weights", "exact"); NOTE["s11"] = two([g_after(f, X) for f in (0, .5, .9, 1)], "%.3f"); return ok

def s12():
    "braking in one pass, by whatever charge and whatever stuff: what can take the push is n's plane as far as light has run while the hole is in it (2.8 beats, 3.8 r): a part in 2e6; 1e9 of the hole. So it goes on at 0.71 of light's pace less a few hundred; less than one metre a second"
    D = (1 - math.sqrt(1 - X * X)) / X; v = lambda m: (1 - (D + m) ** 2) / (1 + (D + m) ** 2); beats = 2 / math.sqrt(1 - X * X); R = 1 + beats; m = [push(l) * 4 / 3 * math.pi * (R * r) ** 3 / E for l, (r, E) in zip(ELL, H)]
    if mut("reach"): m = [a * 1e6 for a in m]
    dv = [4 * D / (1 + D * D) ** 2 * a * C for a in m]; ok = near(v(0), X, 1e-12) and near(dv[0], (v(0) - v(m[0])) * C, .01) and near(1 - D, .586, .01); put("s12", "bare plane of n within reach while the hole is in it, over the hole's weight", m, "-", "computed"); put("s12", "most that is taken off its speed in one pass", dv, "m/s", "cap, law of the catch (record)"); put("s12", "short of what stops it", [(1 - D) / a for a in m], "times", "computed"); put("s12", "what n's plane weighs for its room over an atom's core", [push(l) / C ** 2 / 2.3e17 for l in ELL], "times", "estimate"); put("s12", "time in n's plane", [beats * r / C for r, E in H], "s", "computed"); NOTE["s12"] = "weight %s, speed %s m/s, short %s" % (two(m), two(dv), two([(1 - D) / a for a in m])); return ok and dv[1] < 1 and m[0] < 1e-6
def s13():
    "which stuff answers in time? Loose charge needs about 1/(its own swing) : copper, the Sun's middle, a neutron star's electrons. The hole is through long before. And at what conductance a plane as thick as light's room would brake best"
    wp = lambda n: math.sqrt(n * QE ** 2 / (EPS * 9.1093837e-31)); stuff = {"copper": wp(8.5e28), "Sun's middle": wp(6e31), "neutron star": math.sqrt(4 * ALB / (3 * math.pi)) * 100e6 * QE / HB}; t = [2 * math.sqrt(2) * r / C for r, E in H]; ok = True
    for k, w in stuff.items():
        late = [1 / (w * a) for a in t]; ok &= late[1] > (1 if not mut("slow") else 1e9); put("s13", "%s: its answer over the time of passing" % k, late, "times too slow", "estimate"); NOTE["s13"] = NOTE.get("s13", "") + " %s %s;" % (k, two(late))
    far = [h[0] / (C / stuff["copper"]) for h in H]; put("s13", "share of a charge's field that copper feels, farther off than its own depth", far, "-", "estimate"); best = 2 * X / (ROOM / (EPS * C)); u = X / (5.96e7 * ROOM / (2 * EPS * C)); put("s13", "copper as thick as light's room: kept of an electric charge's own field", 2 * loss_e(u), "-", "computed, s06's law"); put("s13", "conductance that would brake best, over copper's", best / 5.96e7, "times", "computed"); return ok

def throw(f, x): return (f - 1) * (1 - x)
def s14():
    "a hold that rides along from our side: f > 1 weights never leaves by itself; thrown with (f - 1)(1 - x) E it just gets to n, and past n it is held if f is over 1 + 2q. Energies by our clocks; run by numbers on the slope, pull and all"
    ok = True; f, q = 3., 1.; K = throw(f, X) if not mut("throw") else .5 * throw(f, X)
    for extra, gets in ((1.001, True), (.999, False)):
        g0 = 1 + K * extra; v0 = math.sqrt(1 - 1 / g0 ** 2); fun = lambda t, y: [y[1], math.exp(-2 * y[0]) * (1 - y[1] ** 2 * math.exp(2 * y[0])) * (1 - f * math.sqrt(max(0., 1 - y[1] ** 2 * math.exp(2 * y[0])))) - y[1] ** 2]; e1 = lambda t, y: y[0] - .5 * math.log(2); e2 = lambda t, y: y[1]; e1.terminal = e2.terminal = True; a = solve_ivp(fun, (0, 50), [0., v0], rtol=1e-11, atol=1e-13, events=[e1, e2]); ok &= (len(a.t_events[0]) > 0) == gets
    ln = [f * W[j] / pull_line(ELL[j]) for j in (0, 1)]; put("s14", "least throw, n's push like ours, gravity 0.9; 0.5; 0.1; 0.01 of ours", [throw(3, math.sqrt(g)) for g in (.9, .5, .1, .01)], "E", "exact"); put("s14", "the same at half our gravity", [throw(3, X) * E for r, E in H], "J", "computed"); put("s14", "ends or lines on the hole from our side for it", ln, "-", "exact in form, plain light"); put("s14", "the pull", [f * w for w in W], "N", "exact"); put("s14", "over GRIP's lines", ln[0] / need_lines(0), "-", "exact"); put("s14", "least throw for a push at n of 0.01; 0.1; 0.5 of ours, half our gravity", [throw(1 + 2 * u, X) for u in (.01, .1, .5)], "E", "exact"); put("s14", "pace at the start", math.sqrt(1 - 1 / (1 + throw(3, X)) ** 2), "of light's", "exact"); NOTE["s14"] = "throw %.3f E, %s J, lines %s" % (throw(3, X), two([throw(3, X) * E for r, E in H]), two(ln)); return ok

def betti(n, p): return 1 if p in (0, n) else 0
def s15():
    "which count can ride on a ball-shaped hole through the bulk, if light is the bulk's? Electric lines are counted on the whole skin (D - 2 ways): one count, always. Magnetic ones on two ways: nought unless the skin itself has two, so only in four directions. Small loops on a cube's skin say the same by rank"
    ok = all(betti(D - 2, D - 2) == 1 for D in (4, 5, 8)) and [betti(D - 2, 2) for D in (4, 5, 6, 8)] == ([1, 0, 0, 0] if not mut("skin") else [1, 1, 1, 1])
    def b2(n):
        "second count of the skin of a simplex with n + 2 corners (a ball's skin of n ways), by ranks"
        from itertools import combinations as co
        def d(p):
            lo, hi = list(co(range(n + 2), p)), list(co(range(n + 2), p + 1)); ix = {a: i for i, a in enumerate(lo)}; M = np.zeros((len(lo), len(hi)))
            for j, h in enumerate(hi):
                for i in range(p + 1): M[ix[h[:i] + h[i + 1:]], j] = (-1) ** i
            return np.linalg.matrix_rank(M), len(hi)
        r2, n2 = d(2); r3 = d(3)[0] if n >= 3 else 0; return n2 - r2 - r3
    row = [int(b2(n)) for n in (2, 3, 4, 6)]; ok &= row == [1, 0, 0, 0]; put("s15", "kinds of magnetic count on a round hole in 4; 5; 6; 8 directions", row, "-", "exact"); NOTE["s15"] = str(row); return ok
def s16():
    "letting go and a surplus shut each other out, if light keeps to its plane: on any net of places with the hole in it, what runs into the hole along our lines is its surplus; cut them and only surplus nought has an answer. A closed sky: all charges add up to nought. 200 nets, drawn"
    rnd = np.random.default_rng(11); ok = True
    for _ in range(200):
        n = 9; A = np.triu(rnd.random((n, n)) < .5, 1); A = A | A.T
        for i in range(n - 1): A[i, i + 1] = A[i + 1, i] = True
        L = np.diag(A.sum(1)) - A.astype(float); c = rnd.integers(-4, 5, n).astype(float); c[3] -= c.sum(); u = np.linalg.lstsq(L, c, rcond=None)[0]; ok &= np.allclose(L @ u, c); s = c[0]; into = (A[0] * (u[0] - u)).sum(); ok &= near(into + 10, s + 10, 1e-9)
        bad = c.copy(); bad[1] += 1; ok &= not np.allclose(L @ np.linalg.lstsq(L, bad, rcond=None)[0], bad)
        B = A.copy(); B[0, :] = B[:, 0] = False; M = np.diag(B.sum(1)) - B.astype(float); has = np.allclose(M @ np.linalg.lstsq(M, c, rcond=None)[0], c); free = (s == 0) if not mut("gauss") else True
        if all(B[1:].sum(1) > 0): ok &= has == free or (s == 0)
    NOTE["s16"] = "200 nets"; return bool(ok)

ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16]
MUTS = dict(strength=s01, slope=s02, heat=s03, chance=s04, bits=s05, image=s06, lenz=s07, ways=s08, room=s09, like=s10, brake=s11, reach=s12, slow=s13, throw=s14, skin=s15, gauss=s16)
def main():
    global MUT
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if a == "--mutants":
        got = 0
        for k, fn in MUTS.items():
            MUT = k
            try: bad = not fn()
            except Exception as e: bad = True
            got += bad; print("%-9s %s %s" % (k, fn.__name__, "caught" if bad else "NOT CAUGHT"))
        MUT = None; print("%d of %d broken copies caught" % (got, len(MUTS))); return 0 if got == len(MUTS) else 1
    good = 0
    for fn in ALL:
        NOTE.pop(fn.__name__, None); v = bool(fn()); good += v
        if a == "--selftest": print(fn.__name__, "ok  " if v else "FAIL", NOTE.get(fn.__name__, ""))
    if a == "--numbers":
        for o in OUT: print("number\t" + "\t".join(o[1:]) + "\tstick_1077.py " + o[0])
    else: print("%d of %d" % (good, len(ALL)))
    return 0 if good == len(ALL) else 1
if __name__ == "__main__": sys.exit(main())
