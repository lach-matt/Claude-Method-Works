#!/usr/bin/env python3
"""Item 853, brief B: what a neighbour's ordinary matter weighs on us, against published data (standard library only).

R: their gravity over ours, each by its own metre and clock. a = sqrt(R): how much more of their metre lies on one mark
of the bulk, and how much faster their clock runs. W: what their matter weighs on us, in units of our ordinary matter.
phi: how full their room is by their own metre, ours 1.  xi: their warmth over ours read from here; x: by their own metre.

  weight_853.py            print the sums   --tsv FILE   write one row per kind of data
  weight_853.py --selftest checks (W1 to W10)      --mutants    break each law once and see that a check catches it
"""
import argparse, math, sys

# published numbers, with where they were read
P = dict(
    wc=0.120, wb=0.0224,                 # 1807.06209 abstract
    dneff=0.107,                         # 2603.13226 abstract, 95%
    disc50=4.56, disc100=5.59,           # 2105.14030, sec. 6, Msun/pc^2, 95%
    ourdisc=47.1,                        # 1509.05334 abstract, all ordinary matter at the Sun
    seen=13, lens_best=12.7, lens_heavy=20.4,   # 2403.02386: events seen; expected from known stars, two disc models
    sidm=0.63,                           # 2605.00093 abstract, cm^2/g, 95%, clusters
    group=0.16,                          # 2307.05880 abstract, 95%, MKW 4, 350 km/s
    qm=1.2e-14,                          # 2411.11958 eq. 6, charge over mass per GeV, pair plasma
    bns_lo=8.8, bns_hi=250.0,            # 2610.20276 sec. 4: our neutron-star mergers, per Gpc^3 per yr
    vt06=2.02e-3,                        # 2610.20276 fig. 6, PyCBC, 0.6 + 0.6 Msun, Gpc^3 yr at one false alarm a year
    rdao1=2.3, rdao005=9.1,              # 2602.10197 table 2, Mpc, 95%
    kuv=50.0,                            # 2512.01998 abstract, h/Mpc, unless the share is under 0.07
    ogle_lo=1.4e-8, ogle_hi=6.3,         # 2410.06251 and 2403.02386: at most 1 in 100 of the dark matter
    lvk_lo=0.65, lvk_hi=0.85, lvk_f=1.1e-5, lvk_all=0.044,   # 2610.20276 sec. 5.2, 90%
    gdot=-5.0e-15, egdot=9.6e-15,        # 2012.12032 abstract
)
H = 0.674; WG = 2.473e-5; NEFF = 3.044
WR = WG * (1 + 0.22711 * NEFF)
DM = P['wc'] / P['wb']                   # dark over ordinary
FULLRAD = (1 + 0.22711 * NEFF) / 0.22711 # a sky of light and neutrinos as warm as ours, in kinds of neutrino
MSUN = 1.989e33; PC = 3.0857e18; MPC = 3.0857e24; C = 2.998e10; YR = 3.156e7
LAW = {}                                 # mutants change these exponents

def ex(name, default): return LAW.get(name, default)

# --- the law ---------------------------------------------------------------------------------------------------
def piece(R): return R ** ex('piece', 0.5)                 # one kilogram of theirs, on our scale
def room(R, phi=1.0): return phi * R ** ex('room', 2.0)    # their whole sky
def friedmann_room(R, phi=1.0):
    """Second road: their own sky law H'^2 = (8 pi G'/3) rho'. By the shared beat H' = H/a, and G' = R G.
    A sky filled only by them, density phi rho0 by their metre, then drives H as this much of ours does."""
    a = math.sqrt(R); H2own = R * phi; return H2own * a * a
def pair_energy(R, m1=1.0, m2=1.0, r=1.0):
    """Third road: the pull between m1 here and m2 there, by our count and by theirs, must be one energy."""
    a = math.sqrt(R); ours = m1 * (piece(R) * m2) / r
    theirs = R * (m1 / a) * m2 / (a * r)                   # G' m1(as it counts there) m2 / their distance
    return ours, theirs * a                                # an energy there counts a times as much here

# --- heat ------------------------------------------------------------------------------------------------------
def dneff(xi): return FULLRAD * xi ** 4
XIMAX = (P['dneff'] / FULLRAD) ** 0.25
def own_warmth(R, xi): return xi / R ** ex('warm', 0.5)
def atoms_per_light(R, phi, xi): return phi / own_warmth(R, xi) ** 3
def same_recipe(R, xi=None):                               # as many atoms to their light as we have
    xi = XIMAX if xi is None else xi
    return room(R, own_warmth(R, xi) ** 3)

# --- cooling (the published quarter, hep-ph/9911386 eq. 4) -------------------------------------------------------
def cool_rate(R, W):                                       # times our own gas's rate, by our clock
    phi = W / R ** 2; return phi * R ** ex('clock', 0.5)
def most_uncooled(R): return 0.25 / cool_rate(R, 1.0)
def copies(R): return DM / most_uncooled(R)
R_ONE_DENSITY = (4 * DM) ** 0.5
def r_one(): return solve(lambda r: most_uncooled(r) - DM, 1, 1e3)

# --- discs and stars ----------------------------------------------------------------------------------------------
def disc_weight(limit): return limit / P['ourdisc']
def pois_cdf(k, m):
    t = s = math.exp(-m)
    for i in range(1, k + 1): t *= m / i; s += t
    return s
def solve(f, lo, hi, n=200):
    flo = f(lo)
    for _ in range(n):
        mid = math.sqrt(lo * hi)
        if (f(mid) > 0) == (flo > 0): lo = mid
        else: hi = mid
    return math.sqrt(lo * hi)
def poisson_upper(k, cl=0.95): return solve(lambda m: pois_cdf(k, m) - (1 - cl), k + 0.1, 10 * k + 20)
def lens_events(R, Wstar, base=None):
    """Stars of theirs, laid out as ours are: weight Wstar times ours, each 1/R as heavy here (dead-star scale):
    the rate goes as weight over root of mass."""
    base = P['lens_best'] if base is None else base
    return base * Wstar * R ** ex('lens', 0.5)
def star_mass(R, own_units_mass): return own_units_mass * R ** ex('star', -1.0)
def own_star_scale(R): return R ** -1.5                    # by their own metre, dead-star mass ~ G^(-3/2)

# --- bumping ------------------------------------------------------------------------------------------------------
MP = 1.6726e-24
def coulomb(v_kms, lnL=40.0):
    """momentum-transfer cross section over mass for our own protons, cm^2/g"""
    b = 2 * 1.5347e-16 * (2.998e5 / v_kms) ** 2
    return 4 * math.pi * b * b * lnL / MP
def bump(R, own): return own * R ** ex('bump', -1.5)       # cm^2/g on our scale
def r_for(own, limit): return (own / limit) ** (2 / 3)
def ion_left(R, xi, wd=None):
    """what stays charged after their atoms form: 1209.5752 eq. 22, good to a factor of 10 by its authors"""
    wd = P['wc'] if wd is None else wd
    m = 0.9383 * math.sqrt(R); b = 0.0136057 * R ** ex('ion', 0.5)
    return min(1.0, 2e-16 * xi / (1 / 137.036) ** 6 / (wd / 0.11) * m * b)
def r_plasma(): return (math.sqrt(4 * math.pi / 137.036) / 0.93827 / P['qm']) ** 2

# --- the ripple their light leaves ---------------------------------------------------------------------------------
def r_dao(R, xi, f=1.0):
    """sound's way in their gas till their atoms form at 1+z = 1100 sqrt(R)/xi, Mpc of today (estimate)"""
    z1 = 1100 * R ** ex('dao', 0.5) / xi; wm = P['wc'] + P['wb']; aend = 1 / z1
    n = 4000; s = 0.0; lo = math.log(aend * 1e-9); hi = math.log(aend); d = (hi - lo) / n
    for i in range(n):
        a = math.exp(lo + (i + 0.5) * d)
        load = 0.75 * f * P['wc'] / (xi ** 4 * WG) * a
        cs = 1 / math.sqrt(3 * (1 + load))
        s += cs * a / math.sqrt(wm * a + WR) * d
    return s * 2997.9
def xi_for(R, rmax, f=1.0): return solve(lambda x: r_dao(R, x, f) - rmax, 1e-4, 1.0)
RUV = math.pi / (P['kuv'] * H)                             # first peak at k r = pi (estimate)

# --- mergers ------------------------------------------------------------------------------------------------------
def ns_rate(R, W): return tuple(b * W * R ** ex('ns', 1.5) for b in (P['bns_lo'], P['bns_hi']))
def r90(vt): return -math.log(0.1) / vt
def chirp(m1, m2): return (m1 * m2) ** 0.6 / (m1 + m2) ** 0.2

RF = math.sqrt(DM)

def light_needed(R, v=3000):
    """how much weaker their light has to be (ours 1) for all of it to pass clusters, two by two"""
    return math.sqrt(P['sidm'] / bump(R, coulomb(v)))
def oldest_star(R, age=13.8):
    """heaviest of their stars still alight, named by the star of ours at the same place on the scale (life ~ M^-2.5)"""
    return (age * R ** 1.5 / 10.0) ** (-1 / 2.5)
THICK = 2 * 300 * (0.0085 + 2 * 0.0039)    # 300 pc thick, all the dark weight here in it, 2 sd (2105.14030)

def rows():
    o = []
    A = lambda *a: o.append(tuple(str(x) for x in a))
    A('W1', 'dark over ordinary matter', f'{DM:.2f}', 'READ 1807.06209')
    A('W1', 'one neighbour as full as we are is all of it at R', f'{RF:.2f}', 'exact law; the fullness assumed')
    A('W1', 'the same, atom for atom instead of room for room', f'{DM**2:.0f}', 'exact law; assumed')
    A('W2', 'a sky as full and as warm as ours at that R: extra kinds of neutrino', f'{dneff(math.sqrt(RF)):.0f} (limit {P["dneff"]})', 'exact law, READ limit')
    A('W2', 'most warmth, read from here; by their own metre at R 2, 2.31, 10', f'{XIMAX:.3f}; ' + ', '.join(f'{own_warmth(r, XIMAX):.2f}' for r in (2, RF, 10)), 'computed')
    A('W2', 'atoms to light, over ours, that a full cold sky needs at R 2, 2.31', ', '.join(f'{atoms_per_light(r, 1, XIMAX):.0f}' for r in (2, RF)), 'computed')
    for r in (0.5, 1, 2, RF, 10, 100):
        A('W3', f'our recipe (as many atoms to light), R {r:.2f}: weight; in 100 of the dark matter', f'{same_recipe(r):.3f}; {100*same_recipe(r)/DM:.1f}', 'computed, most warmth allowed')
    A('W3', 'our recipe is all the dark matter from R', f'{solve(lambda r: same_recipe(r)-DM, 1, 1e9):.2g}', 'computed')
    A('W3', 'the same, if the first galaxies may not miss it: R', f'{solve(lambda r: same_recipe(r, min(XIMAX, xi_for(r, RUV)))-DM, 10, 1e12, 40):.1g}', 'estimate')
    for r in (0.5, 1, 2, RF, 4, 10):
        A('W4', f'the quarter rule, R {r:.2f}: weight; in 100 of dark matter; how full; copies for all', f'{most_uncooled(r):.2f}; {100*most_uncooled(r)/DM:.0f}; {most_uncooled(r)/r**2:.2f}; {math.ceil(copies(r)-1e-9)}', 'published estimate, clock counted')
    A('W4', 'one neighbour passes the quarter rule as all dark matter from R (density alone; clock counted)', f'{R_ONE_DENSITY:.1f}; {r_one():.1f}', 'computed')
    A('W4', 'a full room at 2.31 cools this many times as fast as our gas', f'{cool_rate(RF, DM):.2f}', 'computed')
    A('W5', 'most weight in a thin disc like ours, over our disc (50 pc; 100 pc)', f'{disc_weight(P["disc50"]):.3f}; {disc_weight(P["disc100"]):.3f}', 'READ limit, 95%')
    A('W5', 'their disc at the Sun if all dark matter fell in as ours did', f'{DM*P["ourdisc"]:.0f} Msun/pc^2', 'computed')
    A('W5', 'so a neighbour as full as we are that falls into such a disc has R under', f'{math.sqrt(disc_weight(P["disc50"])):.2f} to {math.sqrt(disc_weight(P["disc100"])):.2f}', 'computed')
    A('W5', 'the loosest: 300 pc thick and all the dark weight here in it: weight; R', f'{disc_weight(THICK):.2f}; {math.sqrt(disc_weight(THICK)):.2f}', 'computed, 2 sd')
    up = poisson_upper(P['seen']); sig = up - P['lens_best']
    A('W6', 'lens events: seen; known stars give; most in all at 95%', f'{P["seen"]}; {P["lens_best"]} or {P["lens_heavy"]}; {up:.1f}', 'READ; computed')
    A('W6', 'their stars, laid out as ours: weight times root R under', f'{sig/P["lens_best"]:.2f} (all seen ones theirs: {up/P["lens_best"]:.2f})', 'computed, 95%')
    A('W6', 'a neighbour as full and as starry as we are has R under', f'{(sig/P["lens_best"])**0.4:.2f} ({(up/P["lens_best"])**0.4:.2f})', 'computed, 95%')
    A('W6', 'events more if all dark matter were such a sky, R 2.31', f'{lens_events(RF, DM):.0f}', 'computed')
    A('W7', 'bumping of our own protons at 3000 km/s, cm^2/g; R that brings it under 0.63', f'{coulomb(3000):.0f}; {r_for(coulomb(3000), P["sidm"]):.0f}', 'estimate, two by two')
    A('W7', 'copies of our own strength that would do it', f'{coulomb(3000)/P["sidm"]:.0f}', 'estimate')
    A('W7', 'whole shocks in charged gas stop only from R', f'{r_plasma():.1g}', 'READ limit, equal-mass charges')
    A('W7', 'light there over ours that would let all of it pass clusters two by two, R 1, 2.31, 10', ', '.join(f'{light_needed(r):.3f}' for r in (1, RF, 10)), 'estimate')
    for own, lim, what in ((6e7, P['group'], 'atoms at 350 km/s, 1e-16 cm^2'), (8e4, P['sidm'], 'atoms at 3000 km/s, by drag')):
        A('W7', f'{what}: R over', f'{r_for(own, lim):.1g}', 'estimate, cross section recalled')
    for xi in (0.3, 0.1, 0.03, 0.01):
        A('W7', f'under a tenth stays charged at warmth {xi} up to R', f'{solve(lambda r: ion_left(r, xi)-0.1, 1, 1e12):.1g}', 'published estimate, to a factor of 10')
    for r in (1, 2, RF, 10, 1e4):
        A('W8', f'most warmth so that their sound leaves no mark: all; 5 in 100; galaxies at the start, R {r:.4g}', f'{min(1,xi_for(r, P["rdao1"])):.2f}; {xi_for(r, P["rdao005"], .05):.2f}; {xi_for(r, RUV):.2f}', 'estimate')
    A('W9', 'their dead stars and least holes at R 2, 2.31, 10, Msun', '; '.join(f'{star_mass(r,1.4):.2f}, {star_mass(r,2.2):.2f}' for r in (2, RF, 10)), 'exact scaling')
    A('W9', 'heaviest of their stars still alight, as a star of ours, R 1, 2, 2.31, 10', ', '.join(f'{oldest_star(r):.2f}' for r in (1, 2, RF, 10)), 'estimate')
    A('W9', 'typical stars (0.3) are lenses that OGLE limits to 1 in 100 for R', f'{0.3/P["ogle_hi"]:.2f} to {0.3/P["ogle_lo"]:.0e}', 'READ limits')
    A('W9', 'dead stars fall in the open window 1e17 to 1e22 g for R', f'{1.4*MSUN/1e22:.0e} to {1.4*MSUN/1e17:.0e}', 'READ window')
    A('W10', 'LIGO: holes from 0.65 to 0.85 Msun up are under 1.1e-5 of dark matter: R by 1.4; by 2.2', f'{1.4/P["lvk_hi"]:.1f} to {1.4/P["lvk_lo"]:.1f}; {2.2/P["lvk_hi"]:.1f} to {2.2/P["lvk_lo"]:.1f}', 'READ, 90%, pairing as in the first stars')
    A('W10', 'not all dark matter in such holes for R', f'{1.4/1:.1f} to {1.4/P["lvk_all"]:.0f}', 'READ, 90%')
    lo, hi = ns_rate(RF, DM)
    A('W10', 'their neutron-star mergers at 2.31, all dark matter, per Gpc^3 yr; limit at 0.6 + 0.6', f'{lo:.0f} to {hi:.0f}; {r90(P["vt06"]):.0f}', 'estimate; computed from READ')
    A('W10', 'S251112cm, chirp 0.1 to 0.87, as a pair of their 1.4s: R', f'{chirp(1.4,1.4)/0.87:.1f} to {chirp(1.4,1.4)/0.1:.0f}', 'READ range; computed')
    A('W11', 'G has moved by at most (2 sd) in 13.8e9 yr, if even', f'{(abs(P["gdot"])+2*P["egdot"])*13.8e9:.1e}', 'READ, computed')
    return o

HEAD = ('kind', 'what_was_measured', 'number_and_confidence', 'source', 'how_read', 'what_it_says_of_a_neighbours_matter',
        'depends_on_R', 'mark')
def data():
    """one row per kind of data; numbers of ours come from the sums above"""
    up = poisson_upper(P['seen']); star = (up - P['lens_best']) / P['lens_best']
    a, b = disc_weight(P['disc50']), disc_weight(THICK)
    lo, hi = ns_rate(RF, DM)
    return [
     ('how much', 'dark and ordinary matter in the oldest light', f'0.120(1) over 0.0224(1) = {DM:.2f}, 68%', '1807.06209, 2020', 'READ, abstract',
      f'all neighbours together weigh at most {DM:.2f} of our matter; one as full as we are is all of it at R = {RF:.2f}', 'R^2 times how full', 'measured; exact law'),
     ('extra heat', 'kinds of neutrino, from oldest light, helium, deuterium, sound scale', '2.990(70), 68%; extra under 0.107, 95%', '2603.13226, 2026', 'READ, abstract',
      f'a sky as full and as warm as ours at 2.31 gives {dneff(math.sqrt(RF)):.0f} kinds; warmth read from here under {XIMAX:.2f} of ours; with our atoms to light a neighbour at R = 2 weighs under {same_recipe(2):.2f} of our matter', 'root R at one recipe', 'limit; computed'),
     ('sound in their gas', 'oldest light, galaxies, exploding stars, fitted with dark atoms', 'way under 2.3 Mpc for all, 9.1 for 5 in 100; 95%; best fits not better', '2602.10197, 2026', 'READ, pages',
      'warmth under some 0.16 of ours once the share passes a few in 100; no sign of such a gas', 'weakly: atoms form root R sooner', 'limit; warmth an estimate'),
     ('first galaxies', 'light of young galaxies (Hubble, Webb, Subaru)', 'first ripple at 50 h/Mpc or finer, unless the share is under 0.07', '2512.01998, 2026', 'READ, abstract',
      'over 7 in 100 only if their warmth is under some 0.05 of ours (R 1 to 10)', 'weakly', 'limit; warmth an estimate'),
     ('shape of halos', 'bending of light round 1e5s of galaxies', 'flattened, 9.9 sd (early types), 2 sd (late types)', '2612.06413, 2026', 'READ, abstract',
      'halos are not discs and not quite round; gas held up by its own heat would sit rounder', 'no', 'measured; mild against'),
     ('galaxy clusters that met', 'weight against hot gas in the Bullet cluster', '8 sd: the weight lies with the galaxies, not the gas', 'astro-ph/0608407, 2006', 'READ, abstract',
      'most of the dark matter went through; thin hot gas like ours would have stopped', 'no, for charged gas', 'measured'),
     ('clusters, eleven with two shocks', 'how far the dark halves are apart', 'bumping under 0.63 cm^2/g, 95%', '2605.00093, 2026', 'READ, abstract',
      f'our own protons bump {coulomb(3000)/P["sidm"]:.0f} times too often; passes two by two from R {r_for(coulomb(3000), P["sidm"]):.0f}', 'R^(-3/2)', 'limit; estimate'),
     ('charged gas as a whole', 'the Bullet cluster, with worked shocks', 'charge over mass under 1.2e-14 per GeV', '2411.11958, 2024', 'READ, passages',
      f'charged gas like ours stops at every R under {r_plasma():.0e}; worked for charges of equal mass, all dark matter', 'only root R', 'limit; carried over by me'),
     ('a share of gas in clusters', 'Bullet and Abell 520 copied with a dark gas', '10 to 40 in 100 can be made to fit', '1603.07324, 2017', 'READ, abstract',
      'a share of such gas is allowed, and may even be of use', 'no', 'model, not a limit'),
     ('dark disc', 'spiral of star speeds near the Sun (Gaia)', 'under 4.56 Msun/pc^2 (50 pc thick), 5.59 (100 pc), 95%; ours 47.1', '2105.14030, 2021; 1509.05334, 2015', 'READ, pages; abstract',
      f'their disc weighs under {a:.2f} to {b:.2f} of ours; all dark matter fallen in as ours did would give {DM*P["ourdisc"]:.0f}', 'R^2 times how full', 'limit; computed'),
     ('small lenses, stars', '20 years of 79 million stars in the Large Cloud', '13 seen, 12.7 or 20.4 from known stars; lumps of 1.8e-4 to 6.3 Msun under 1 in 100, 95%', '2403.02386, 2024', 'READ, pages',
      f'their stars weigh under {star:.2f}/root R of ours; a neighbour as full and starry as we are has R under {star**.4:.2f}; all dark matter as such a sky would give {lens_events(RF, DM):.0f} more', 'yes: lumps weigh 1/R', 'limit; computed'),
     ('small lenses, light ones', 'quick lens search in both Clouds', '1.4e-8 to 0.013 Msun under 1 in 100, 95%', '2410.06251, 2024', 'READ, abstract',
      f'stars of theirs are a hundredth of it at most for R up to {0.3/P["ogle_lo"]:.0e}', 'yes', 'limit; computed'),
     ('small lenses, candidates', '12 in Andromeda; 1 and 7 in the Large Cloud', 'the 12 are changing stars; the 7 fit lenses badly', '2602.05840, 2604.00111, 2605.19375, 2612.34368; 2026', 'READ, abstracts',
      'nothing firm; so light a star needs R of 1e6 and more, where their gas would not cool', 'yes', 'disputed'),
     ('holes and dead stars that merge', 'gravity waves, pairs with a part under the Sun', 'none sure; 50 to 5000 per Gpc^3 yr; under 1.1e-5 of dark matter if the least hole is 0.65 to 0.85 Msun, 90%', '2610.20276, 2026', 'READ, pages',
      f'their dead stars weigh 1.4/R, least holes 2.2/R: the search sees best at R 1.6 to 3.4; mergers of theirs at 2.31 as all dark matter {lo:.0f} to {hi:.0f}, limit {r90(P["vt06"]):.0f}', 'yes, and by R alone', 'limit; estimate'),
     ('one candidate under the Sun', 'S251112cm, 12 Nov 2025', 'chirp 0.1 to 0.87 Msun, a false alarm in 4 to 6 years, no light found', '2602.21295, 2603.17009, 2611.26222; 2026', 'READ, abstracts',
      'as a pair of their dead stars: R 1.4 to 12', 'yes', 'not confirmed'),
     ('light against motion', 'weight of galaxies by bent light over by star speeds', '0.964 +0.033 -0.029, +-0.022', '2612.38368, 2026', 'READ, abstract',
      'a plane that nothing holds from ours would show its weight at 3/4 in bent light (hep-th/9911055, READ, abstract); with a third to a half dark inside, 0.92 to 0.88: 1 to 2.4 sd off', 'no', 'mild against, unheld only'),
     ('drift of G', 'the Moon by laser', '(-5.0 +- 9.6)e-15 a year', '2012.12032, 2021', 'READ, abstract',
      'a neighbour that weighs on us stays put, to 3e-4 in our age if it moves evenly', 'no', 'limit'),
     ('a dense dark lump', 'a radio arc bent by 1e6 Msun', 'point under 10 pc in a disc of 139 pc', '2601.02466, 2026', 'READ, abstract',
      'fits matter that bumps and falls together; also a hole in ordinary dark matter', 'not known', 'unexplained'),
    ]

def selftest(quiet=False):
    bad = []
    def ok(n, c):
        if not c: bad.append(n)
        if not quiet: print(('ok   ' if c else 'FAIL ') + n)
    near = lambda a, b, t=1e-6: abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
    for R in (0.5, 2, 7.3, 1e4):
        ok(f'W1 room by the action and by their own sky law, R {R}', near(room(R, .3), friedmann_room(R, .3)))
        o, t = pair_energy(R); ok(f'W1 one energy between the two, R {R}', near(o, t))
        ok(f'W1 room = piece x crowding, R {R}', near(room(R), math.sqrt(R) * math.sqrt(R) ** 3))
        ok(f'W9 dead star: own scale times a piece, R {R}', near(star_mass(R, 1.4), 1.4 * own_star_scale(R) * math.sqrt(R)))
        ok(f'W3 recipe = xi^3 root R, R {R}', near(same_recipe(R), XIMAX ** 3 * math.sqrt(R)))
        ok(f'W2 their light weighs R^2 x^4, R {R}', near(R ** 2 * own_warmth(R, .3) ** 4, .3 ** 4))
        # lens rate from its parts: lenses per weight 1/M, width root M, so weight/root M
        ok(f'W6 lens rate from its parts, R {R}', near(lens_events(R, .2), P['lens_best'] * .2 / math.sqrt(star_mass(R, 1.0)), 1e-6))
        # bumping from its parts: area by our metre is 1/a^2 of theirs, mass a times
        ok(f'W7 area over mass from its parts, R {R}', near(bump(R, 3.0), 3.0 / R / math.sqrt(R)))
        # cooling time: density by own metre W/a^4, a cooling time there passes a times faster here
        ok(f'W4 cooling from its parts, R {R}', near(cool_rate(R, 2.0), 2.0 / math.sqrt(R) ** 4 * math.sqrt(R)))
        n = 1 / math.sqrt(R) * (R ** 1.5) * math.sqrt(R)   # atoms a weight, stars an atom, clock
        ok(f'W10 merger rate from its parts, R {R}', near(ns_rate(R, 1.0)[0], P['bns_lo'] * n))
        ok(f'W7 charge left goes as R, R {R}', near(ion_left(R, .01), R * ion_left(1, .01)))
    ok('W2 one kind of neutrino is one kind', near(FULLRAD * 0.22711 * WG / WR, 1.0))
    ok('W4 our own strength gives the published 22', math.ceil(copies(1)) == 22)
    ok('W4 one is enough from 7.7', abs(r_one() - 7.71) < .02 and abs(most_uncooled(r_one()) - DM) < 1e-6)
    ok('W6 the 95% most for 13 seen is 20.67', abs(poisson_upper(13) - 20.669) < .01)
    ok('W6 poisson sums to one', abs(pois_cdf(80, 13) - 1) < 1e-12)
    ok('W7 our own residue 1e-5 to 1e-3', 1e-5 < ion_left(1, 1, P['wb']) < 1e-3)
    ok("W8 our own sound's way, 135 to 165 Mpc", 135 < r_dao(1, 1, P['wb'] / P['wc']) < 165)
    ok('W8 stronger or colder leaves a smaller mark', r_dao(4, .3) < .9 * r_dao(1, .3) and r_dao(2, .2) < r_dao(2, .3))
    ok('W10 chirp of two 1.4s is 1.219', abs(chirp(1.4, 1.4) - 1.2188) < 1e-3)
    ok('W10 r90 in the published range', 50 < r90(P['vt06']) < 5000)
    return bad

MUTANTS = {'room': 1.5, 'piece': 1.0, 'warm': 0.0, 'clock': 0.0, 'lens': -0.5, 'star': -1.5, 'bump': -0.5, 'dao': 0.0, 'ns': 0.5, 'ion': 0.0}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--mutants', action='store_true'); ap.add_argument('--tsv')
    z = ap.parse_args()
    if z.selftest:
        b = selftest(); print('failed:', len(b)); return 1 if b else 0
    if z.mutants:
        left = 0
        for k, v in MUTANTS.items():
            LAW.clear(); LAW[k] = v; b = selftest(True); LAW.clear()
            print(f'{k} -> {v}: ' + (f'caught by {len(b)}, first: {b[0]}' if b else 'NOT CAUGHT')); left += not b
        print('not caught:', left); return 1 if left else 0
    if z.tsv:
        d = data(); assert all(len(r) == len(HEAD) and not any('\t' in c for c in r) for r in d)
        open(z.tsv, 'w').write('\n'.join('\t'.join(r) for r in [HEAD] + d) + '\n'); print(len(d), 'rows'); return 0
    for r in rows(): print(f'{r[0]:4} {r[1]}: {r[2]}   [{r[3]}]')
    return 0
if __name__ == '__main__': sys.exit(main())
