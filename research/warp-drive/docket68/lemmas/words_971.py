# -*- coding: utf-8 -*-
"""The page's numbers held to the sums, and the Lean file with its false copies."""
import os, subprocess, tempfile, re
LEAN = '/root/sci/bin/lean/lean'
FALSE = [  # (what stands, what is put there): each copy must be refused
 ('(gives_back : ab < a) : False', '(gives_back : ab < a + b + 1) : False'),
 ('lam = 1 ∨ t = 0 := by', 'lam = 1 ∧ t = 0 := by'),
 ('(unlike : w ≠ far) : u = 0', '(unlike : w = far) : u = 0'),
 ('∀ m, go m = m := by', '∀ m, go m = m + 1 := by'),
 ('(∀ j, ∃ i, kept i = j) ∧ onward 0 = kept 0 ∧', '(∀ j, ∃ i, kept i = j) ∧ onward 1 = kept 1 ∧'),
 ('(closed : f n = f 0) : total f n = 0', '(closed : f n = f 0) : total f n = 1'),
 ('(b : w - p = 0) : w = 0 ∧ p = 0', '(b : w + 3 * p = 0) : w = 0 ∧ p = 0'),
 ('¬ joins (-1) 1 := by', '¬ joins (-1) (-1) := by'),
]
def run(txt):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'x.lean'); open(p, 'w', encoding='utf8').write(txt)
        r = subprocess.run([LEAN, p], capture_output=True, text=True,
            timeout=50); return r.returncode, r.stdout + r.stderr
def lean(here):
    s = open(os.path.join(here, 'Premises971.lean'), encoding='utf8').read(); rc, out = run(s)
    bad = rc != 0 or 'sorry' in out; print('file', 'passes' if not bad else 'FAILS', '; theorems',
        len(re.findall(r'^theorem', s, re.M)))
    for a, b in FALSE:
        assert s.count(a) == 1, a
        rc, _ = run(s.replace(a, b)); print('refused' if rc else 'ACCEPTED', b[:70]); bad |= rc == 0
    return bad
def words(CHECKS, W, T, OPEN, weight, here):
    for f in CHECKS.values(): assert f()
    p = open(os.path.join(P68, 'PREMISES-971.md'), encoding='utf8').read(); flat = re.sub(r'\s+', ' ', p.replace('*',
        '').replace('> ', ''))
    w = lambda k: len(weight(k))
    from data_971 import LIFTED
    from premises_971 import ground
    ten = {'SHAPE', 'EXTRA', 'NOLEFT', 'EDGE', 'INSIDE', 'KEPT', 'WATCH', 'QUANT', 'WHOLE', 'BLIND'}
    L = [('14 premises are measured', len(LIFTED) == 14), ('carry 19 of the 42',
        sum(1 for l in T if T[l][0] == 'open' and ground(l)[0] <= ten) == 19),
     ('%d stand on solid ground now' % W['solid'], W['bulk'] == 2), ('%d fall with the dropped' % W['fallen'], 1),
         ('%d stay on open premises' % W['open'], 1),
     ('ten more', W['newfall'] == 10), ('under %d of the %d' % (w('SHAPE'), W['open']), 1),
         ('silently under %d' % W['silent'], 1), ('takes %d with it' % W['lean'], 1),
     ('%d fallen and %d open' % (W['byletter'], W['openletter']), 1), ('some 35 of the 92',
         abs(W['sound_if'] - 35) <= 2),
     ('2.5e-5', 1), ('0.095', 1), ('2 to 83 in 100', W['gb'] == [2, 83]), ('2e-23', max(W['unseen']) < 2e-23),
         ('1 in 1.5e9', abs(W['pace'] / 1.5e9 - 1) < .05),
     ('6e-94', max(W['b0']) < 6e-94), ('3e-11', 3e-11 < max(W['b1']) < 4e-11), ('30 to 65 clocks', 1), ('4e8 lines',
         abs(W['nmax'][0] / 4e8 - 1) < .02),
     ('5.2e-13', W['room12'] == 5200), ('3e8 years', abs(W['one'] / 3e8 - 1) < .1), ('1.5 to 3.7 meV',
         (round(W['mbb'][0], 1), round(W['mbb'][1], 1)) == (1.5, 3.7)), ('28 to 122', 1),
     ('1.1 in 100', round(W['near'][1], 1) == 1.1), ('0.6', round(W['near'][0], 1) == .6), ('1 in 1e18',
         max(W['own']) < 1e-18), ('9e-57', abs(W['bend'] / 9e-57 - 1) < .05),
     ('1.57, 1.81 and 2.22', [round(x, 2) for x in W['rooms'][1:]] == [2.22, 1.81, 1.57]),
         ('%d open premises' % len(OPEN), 1)]
    LAB = {'the shape of space alone': 'SHAPE', "the law's further terms": 'EXTRA', 'nothing stays behind': 'NOLEFT',
        "a hole's edge looks": 'EDGE',
      'the inside is round': 'INSIDE', 'nothing is lost in a hole': 'KEPT', 'the watch of what': 'WATCH', 'gravity is '
          'a quantum': 'QUANT', 'nothing ever drops': 'WHOLE',
      'nothing lies outside': 'NOEDGE', 'light is a field': 'BLIGHT', 'our plane is a part': 'BULK',
          'one weight goes': 'BLIND', 'charge, side': 'BACK', 'the bulk bends': 'ONEBEND',
      'both sides of our plane are bulk': 'MIRROR', 'no plane adds': 'NOOWN', 'the hole has 58': 'LINES EVEN NMATTER',
          'there is a least length': 'LEASTL HOP FACE SIDEWAYS',
      'our bulk is near': 'FIELDS', 'small waves speak': 'SMALL CLOCK BEAT', 'small dents': 'DENTS JOINED FULL'}
    rows = [l.split(' | ') for l in p.split('\n') if l.startswith('| ')]; seen = []
    for lab, ks in LAB.items():                                          # each row: its laws, its word
        hit = [x for x in rows if lab in x[0]]; ks = ks.split(); seen += ks
        want = set().union(*[set(weight(k)) if k != 'BULK' else {'L171', 'L213'} for k in ks])
        good = len(hit) == 1 and (set(re.findall(r'L\d{3}',
            hit[0][1])) == want or (ks == ['EXTRA'] and 'the same' in hit[0][1] and want ==
                set(weight('SHAPE')))) and all(
            {'counter-case': 'counter-case', 'smaller one does': 'a smaller one does',
                'open': 'open'}[OPEN[k][2]] in hit[0][2] for k in ks)
        if good and len(ks) == 1: good = hit[0][1].startswith(str(len(want)))
        L.append(('ROW ' + lab, good))
    L.append(('ROW all open premises told once', sorted(seen) == sorted(OPEN)))
    n = [sum(1 for o in OPEN.values() if o[2] == v) for v in ('counter-case', 'smaller one does', 'open')]
    L.append(('19 have a counter-case', n == [19, 5, 7])); L.append(('For 5 a smaller', 1)); L.append(('7 are cases', 1))
    bad = 0
    for t, ok in L:
        good = bool(ok) and (t.startswith('ROW') or t.lower() in flat.lower()); bad += not good
        if not good: print('BAD', t)
    ls = p.split('\n'); long = [i + 1 for i, l in enumerate(ls) if len(l) > 121 and not l.startswith('|')]
    last = flat.split('For M, in plain words.')[-1].split(); print('%d of %d; lines %d; too long %s; last paragraph '
        '%d words' % (len(L) - bad, len(L), len(ls) - (ls[-1] == ''), long, len(last)))
    return bad or bool(long) or len(ls) > 111 or len(last) > 150
