"""RIG-COND: expected cell counts for a covering of a case's chart rectangle (which contains D^kappa) in which every cell
meets the 5 % / 0.02 criterion, from t_cond.py's pass masks.  Per random location the largest passing half-width h*
(the coarsest e at which the location passes; a location that never passes up to the finest e measured is given the
next finer e, so the count is then a floor); adaptive count = V * mean (2 h*)^-3, V the rectangle's volume in the
normalised chart; uniform count = V / (2 h)^3 at the h where 95 % of locations pass.
usage: count.py cond_*.json"""
import sys, json, numpy as np
rows = []
for fn in sys.argv[1:]:
    r = json.load(open(fn))
    lev = sorted(r['levels'], key=lambda L: L['e'])
    es = [L['e'] for L in lev]
    P = np.array([L['pass_mask'] for L in lev])          # (ne, nloc)
    V = r['box_volume']
    hstar_e = np.full(P.shape[1], es[-1] + 1)
    floor = False
    for j in range(P.shape[1]):
        ok = [es[i] for i in range(len(es)) if P[i, j]]
        if ok: hstar_e[j] = min(ok)
        else: floor = True
    nad = V * np.mean((2.0 * 2.0 ** -hstar_e) ** -3)
    u95 = next((L for L in lev if L['crit_pass'] >= 0.95), None)
    nun = V / (2 * u95['h']) ** 3 if u95 else None
    ms = np.median([L['ms_per_cell'] for L in lev])
    rows.append((r['seed'], r['dom'], r['K'], V, nad, floor, u95['e'] if u95 else None, nun, ms,
                 ' '.join('%d:%.2f' % (L['e'], L['crit_pass']) for L in lev)))
print('seed dom K  V      adaptive-count  uniform(95%%)        ms/cell  pass by e')
for s, d, K, V, nad, fl, e95, nun, ms, pe in rows:
    print('%d    %s  %d  %.3f  %s%.2e  %s  %.0f  %s' % (s, d, K, V, '>=' if fl else '  ', nad,
          ('2^-%d: %.2e' % (e95, nun)) if nun else 'none <= 2^-9  ', ms, pe))
