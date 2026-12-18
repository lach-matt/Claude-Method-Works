"""PHI-F task 3: the fast path (deep = 2, Ball words) against the full computation (deep off, every word in Taylor
models) on the same cell, irho r4, case mu, k <= 4: fast / full per k for Gmax and Gw (both upper bounds of the same
numbers; the lemma does not order them, so fast >= full is a measurement).  Floats from JSON; nothing recomputed."""
import json, os
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
O = S + '/phif/out/'


def t1(path, lab, mode='r4'):
    if not os.path.exists(path):
        return None
    r = json.load(open(path))['runs'][mode]['rows'].get(lab)
    return r if r and 'Gmax' in r else None


def val(path, tag, key):
    for e in json.load(open(path)):
        if e['tag'] == tag:
            return e['phic'][key]


PAIRS = [('u1 vc (S1(2,1), 1e-6)', t1(O + 't1_u1_case_r.json', 'vc'), val(S + '/phic/out/val_s1.json', 'v1_S121_0', '1e-06|nb4'),
          'full: PHI-C val_s1 (reproduced by R-PHI-C)'),
         ('u2 vc (S2(1,0), 3e-6)', t1(O + 't1_u2_case_r.json', 'vc'), t1(O + 'old_u2vc_case.json', 'vc'),
          'full: every switch at the adopted setting (= R-PHI-C val_r2 bitwise)'),
         ('b2 vc (S2(0,1) chart B, 3e-6)', t1(O + 'fast_b2vc_fast.json', 'vc'), t1(O + 'fast_b2vc_full.json', 'vc'), 'full: deep off'),
         ('u1 t4 (2^-4 cube)', t1(O + 't1_u1_case_r.json', 't4'), t1(O + 'full_t4_u1.json', 't4'), 'full: deep off'),
         ('u2 t4 (2^-4 cube)', t1(O + 't1_u2_case_r.json', 't4'), t1(O + 'full_t4_u2.json', 't4'), 'full: deep off'),
         ('b2 t4 (2^-4 cube)', t1(O + 't1_b2_case_r.json', 't4'), t1(O + 'full_t4_b2.json', 't4'), 'full: deep off')]
print('| cell | fast / full, 𝒢^Φ max, k0..k4 | fast / full, 𝒢^Φ_(k), k0..k4 | full |')
print('|---|---|---|---|')
worst = 1e9
for lab, fa, fu, note in PAIRS:
    if fa is None or fu is None:
        print('| %s | (not run) | | %s |' % (lab, note)); continue
    gm = [fa['Gmax'][k] / fu['Gmax'][k] for k in range(5)]; gw = [fa['Gw'][k] / fu['Gw'][k] for k in range(5)]
    worst = min(worst, min(gm), min(gw))
    print('| %s | %s | %s | %s |' % (lab, ' / '.join('%.6f' % x for x in gm), ' / '.join('%.6f' % x for x in gw), note))
print('smallest fast/full over every cell, k and both numbers: %.9f' % worst)
