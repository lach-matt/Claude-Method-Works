#!/usr/bin/env python3
"""mapaudit_845.py -- the check beside MAPAUDIT-845.md and MAPAUDIT-845.tsv (item 845, with 846 to 848).

checked:  a1 every claim's words stand on the page or in the html, at the line named; a2 every line of the page and
          every paragraph, list point and caption of the html has a claim; a3 every page named exists; a4 the verdicts
          agree with their conditions and with where they hold; a5 items 816 to 848 are all there; a6 the audit page's
          own numbers are the table's, and its lines are short enough
exact:    s1 one constant, all sheets outward, any number of planes; s2 two like planes with a flat strip and one
          constant; s3 the counts with two planes; s5 the shares at a summit with unlike sides; s6 the scale between
          summit and slope, against the formulas of SLOPE-839.md
computed: s4 lengths in powers of ten and the walls' hair; s7 two lives, by the laws of FLUX-839.md
read:     l, a (BULKMAP-815.md, SIGMA-638.md)
Run: python3 -I mapaudit_845.py [--selftest | --mutants]
"""
import html
import itertools as it
import math
import os
import re
import sys
from collections import Counter
from fractions import Fraction as F
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D68 = '/home/user/Claude-Method-Works/research/warp-drive/docket68'
PAGE, HTML = 'BULKMAP-815.md', 'bulkmap.html'
FROZEN = {HTML: 'lemmas/data/bulkmap_v5_815.html'}                   # the page as it stood when it was read
MUT = set()
ELL, WALL = (0.667e-9, 10.607e-6), ((9e-27, 3e-26), (2e-25, 8e-25))


def read(name):
    p = name if os.path.isabs(name) else os.path.join(D68, FROZEN.get(name, name))
    return unlit(open(p, encoding='utf8').read())


def clean(s, web=False):
    if web:
        s = html.unescape(re.sub(r'<(?=[a-zA-Z/!])[^>]*>', ' ', s))
    return s.replace("\\'", "'").replace('*', '').replace('`', '')


def flat(s): return re.sub(r'\s+', ' ', s).strip()


def lines(name):
    """one long text and the line on which each piece begins"""
    web, text, at = name.endswith('.html'), '', []
    for i, l in enumerate(read(name).split('\n'), 1):
        n = flat(clean(l, web))
        n = n if web else re.sub(r'^(- |\d\. )', '', n)
        if n:
            at.append((len(text), i))
            text += n + ' '
    return text, at


def span(text, at, words):
    m = re.search(re.escape(flat(words)).replace(r'\ ', r'\s+'), text)
    if not m:
        return None
    on = lambda k: max(i for p, i in at if p <= k)
    return on(m.start()), on(m.end() - 1)


def table():
    rows = [l.split('\t') for l in unlit(open(os.path.join(HERE, 'MAPAUDIT-845.tsv'), encoding='utf8').read()).split('\n') if l]
    head, rows = rows[0], rows[1:]
    out = [dict(zip(head, r)) for r in rows]
    if 'a1' in MUT:
        out[0]['words'] += ' and spins'
    if 'a2' in MUT:
        out = [r for r in out if r['id'] not in ('B076', 'B077', 'B078', 'B079', 'B080')]
    if 'a3' in MUT:
        out[2]['from_or_sure'] = 'NOWHERE-815.md'
    if 'a4' in MUT:
        next(r for r in out if r['verdict_or_name'] == 'stands if')['leans_on_or_tie'] = ''
    if 'a5' in MUT:
        out = [r for r in out if r['id'] != 'U843']
    return out


def attrs(name):
    """what stands inside the html's marks and is read aloud or bounds a slider: descriptions, labels, a maximum"""
    return flat(html.unescape(' '.join(re.findall(r'(?:content|aria-label|max)="[^"]*"', read(name)))))


def a1():
    bad, cache = [], {}
    for r in table():
        n = r['page']
        if n not in cache:
            cache[n] = lines(n)
        s = span(*cache[n], r['words'])
        if s is None and n == HTML and flat(r['words']) in attrs(n):
            continue
        if s is None or str(s[0]) != r['line']:
            bad.append((r['id'], s))
    return not bad, 'words found at their line: %d rows%s' % (len(table()), ' -- not: %s' % bad[:4] if bad else '')


def a2():
    t = [r for r in table() if r['part'] == 'claim']
    text, at = lines(PAGE)
    got = set()
    for r in t:
        if r['page'] == PAGE:
            s = span(text, at, r['words'])
            if s:
                got |= set(range(s[0], s[1] + 1))
    raw = read(PAGE).split('\n')
    rule = lambda l: bool(l.strip()) and set(l) <= set('|- ')
    skip = lambda i: not raw[i - 1].strip() or raw[i - 1].startswith('#') or rule(raw[i - 1]) or rule((raw + [''])[i])
    body = [i for i in range(5, len(raw) + 1) if not skip(i)]
    gap = [i for i in body if not ({i - 1, i, i + 1} & got)]
    web = read(HTML)
    q = [flat(r['words']) for r in t if r['page'] == HTML]
    tag = r'<(?:p|li|figcaption)\b[^>]*>(.*?)</(?:p|li|figcaption)>'
    blocks = [flat(clean(b, True)) for b in re.findall(tag, web, re.S)]
    blocks = [b for b in blocks if len(b) > 30 and '${' not in b]
    miss = [b[:60] for b in blocks if not any(x in b or b in x for x in q)]
    return not gap and not miss, '%d lines of the page and %d blocks of the html covered%s' % (
        len(body), len(blocks), '; not: %s %s' % (gap[:9], miss[:5]) if gap or miss else '')


def pages(s): return set(re.findall(r'(?:lemmas/|places800/[a-z]+/)?[A-Z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)+\.(?:md|tsv)', s))


def there(p):
    b = os.path.basename(p)
    spots = [os.path.join(D68, p), os.path.join(D68, 'lemmas', b), os.path.join(HERE, b)]
    return any(os.path.exists(x) for x in spots)


def audit(): return unlit(open(os.path.join(HERE, 'MAPAUDIT-845.md'), encoding='utf8').read())


WAIT = {'EDGES-845.md', 'CHECK-SLOPE-839.md'}                                    # being written, and said so on the page


def a3():
    names = set()
    for r in table():
        names |= pages(' '.join(r.values()))
    names |= pages(audit())
    bad = sorted(p for p in names if not there(p) and p not in WAIT)
    return not bad and len(names) > 40, '%d pages named, all there%s' % (len(names), ' but %s' % bad if bad else '')


def a4():
    bad = []
    for r in table():
        if r['part'] != 'claim':
            continue
        v, lean, seat, new = r['verdict_or_name'], r['leans_on_or_tie'], r['seat_or_range'], r['new_words_or_life']
        ok = v in ('stands', 'stands if', 'has to change', 'falls')
        ok &= seat in ('alike sides only', 'any summit of our own', 'slope too', 'slope, number or words change',
                       'not touched')
        ok &= v != 'stands if' or bool(lean)
        ok &= v not in ('has to change', 'falls') or bool(new)
        ok &= v != 'stands' or seat not in ('alike sides only', 'any summit of our own')
        if not ok:
            bad.append(r['id'])
    return not bad, 'verdicts, conditions and places agree%s' % (': not %s' % bad[:6] if bad else '')


def a5():
    t = table()
    have = sorted(int(r['id'][1:]) for r in t if r['part'] == 'since 815')
    return have == list(range(816, 849)), 'items 816 to 848, each once: %d' % len(have)


def a6():
    txt, t = audit(), [r for r in table() if r['part'] == 'claim']
    n = Counter(r['verdict_or_name'] for r in t)
    seat = Counter(r['seat_or_range'] for r in t)
    want = '| all | %d | %d | %d | %d | %d |' % (len(t), n['stands'], n['stands if'], n['has to change'], n['falls'])
    want2 = '%d of %d claims' % (seat['alike sides only'] + seat['any summit of our own'] + ('a6' in MUT), len(t))
    ls = txt.rstrip('\n').split('\n')
    long = [i for i, l in enumerate(ls, 1) if len(l) > 121 and not l.startswith('|')]
    ok = want in txt and want2 in txt and len(ls) <= 160 and not long
    return ok, '%s; %s; %d lines%s' % (want, want2, len(ls), ', long: %s' % long[:5] if long else '')


# ------------------------------------------------------------------ sums, only where two pages clash
def slope(u):
    """bend k in the depth and p along each wall, with k^2 + 3 p^2 = 1 to the letter"""
    d = 1 + 3 * u * u
    return (1 - 3 * u * u) / d, 2 * u / d


def bulk(kp, z, both=False):
    """the depth factor as the greatest of straight pieces: planes at z[0] < z[1] < ... on the far side of the first"""
    c = [F(1)]
    for i in range(1, len(kp)):
        c.append(c[-1] - (kp[i][0] - kp[i - 1][0]) * z[i - 1])
    def om(x):
        S = sum(abs(w) for w in x[1:])
        v = {}
        for i, (k, p) in enumerate(kp):
            for s in ((1, -1) if i == 0 or both else (1,)):
                for sg in it.product((1, -1), repeat=3):
                    v[(i, s if k else 0, sg)] = c[i] + k * s * x[0] + p * sum(a * b for a, b in zip(sg, x[1:]))
        m = max(v.values())
        return m, frozenset(q for q in v if v[q] == m)
    def plane(i, S): return (c[i - 1] - c[i] + (kp[i - 1][1] - kp[i][1]) * S) / (kp[i][0] - kp[i - 1][0])
    return om, plane


def regions(kp, z, both=False):
    """every place of the pattern: which pieces meet there.  Tried with two sets of distances along the walls"""
    om, plane = bulk(kp, z, both)
    seen = []
    for w in ((F(1, 3), F(1, 5), F(2, 7)), (F(4), F(1, 9), F(3, 2))):
        got = {}
        for sg in it.product((-1, 0, 1), repeat=3):
            x = [s * v for s, v in zip(sg, w)]
            S = sum(abs(v) for v in x)
            at = [plane(i, S) for i in range(1, len(kp))]
            marks = ([-v for v in reversed(at)] if both else []) + ([] if both else [F(0)]) + at
            if marks != sorted(marks) or len(set(marks)) != len(marks):
                return 0, 0
            depth = [marks[0] - 1]
            for a, b in zip(marks, marks[1:]):
                depth += [a, (a + b) / 2]
            depth += [marks[-1], marks[-1] + 1]
            for n, d in enumerate(depth):
                got[(n,) + sg] = om([d] + x)[1]
        seen.append(got)
    same = seen[0] == seen[1]
    return (len(set(seen[0].values())) if same else 0), len(seen[0])


def s1():
    ok, say = True, []
    for n in (2, 3, 5):
        us = [F(1, 2) / (1 + i) for i in range(n)]
        kp = [slope(u) for u in us]
        if 's1' in MUT:
            kp = [(k, kp[0][1]) for k, p in kp]                                    # the walls push alike all along
        one = all(k * k + 3 * p * p == 1 for k, p in kp)
        out = all(kp[i + 1][0] > kp[i][0] for i in range(n - 1)) and all(p > 0 for k, p in kp)
        got, want = regions(kp, [F(i) for i in range(1, n)])
        ok &= one and out and got == want == 27 * (2 * n + 1)
        say.append(got)
    return ok, 'one constant, every sheet outward: %s regions for 2, 3, 5 planes; and so on without end' % say


def s2():
    kp = [(F(0), F(2)), (F(3), F(1))]                                              # 3 x 2^2 = 3^2 + 3 x 1^2 = 12
    if 's2' in MUT:
        kp = [(F(0), F(1)), (F(3), F(1))]
    one = len({k * k + 3 * p * p for k, p in kp}) == 1
    got, want = regions(kp, [F(1)], both=True)
    return one and got == want == 135, 'two like planes, the strip between not bent, one constant: %d regions' % got


def s3():
    vals = 5 if 's3' not in MUT else 4
    cells = list(it.product(range(vals), *[(-1, 0, 1)] * 3))                       # 1 and 3 are the planes
    kinds = {(c[0], sum(x != 0 for x in c[1:])) for c in cells}
    near = [c for c in cells if abs(c[0] - 3) <= 1]
    far = (vals - 1) + 3 * 2
    one = {(c[0], sum(x != 0 for x in c[1:])) for c in it.product((-1, 0, 1), repeat=4)}
    ok = (len(cells), len(kinds), len(near) - 1, far, len(cells) // 27, len(one)) == (135, 20, 80, 10, 5, 12)
    return ok, '135 regions, 20 kinds, 80 of the other 134 touch us, 10 steps at the most, 5 cubes; one plane: 12 kinds'


def s4():
    lo, hi = math.log10(ELL[0] / WALL[0][1]), math.log10(ELL[1] / WALL[1][0])
    l5 = [(1.054571817e-34 * 6.6743e-11 / 299792458.0 ** 3 * l) ** (1 / 3) for l in ELL]
    hair = [((f * b / l) ** 2 / (6 if 's4' not in MUT else 2)) for b, l in zip(l5, ELL) for f in (1.53, 6)]
    want = (3e-35, 4e-34, 7e-41, 1e-39)
    ok = 16.2 < lo < 16.4 and 19.6 < hi < 19.8 and all(0.85 < a / b < 1.15 for a, b in zip(hair, want))
    return ok, 'a wall is 10^%.1f to 10^%.1f times shorter; the strip: walls push %s more' % (
        lo, hi, ', '.join('%.0e' % h for h in hair))


def s5():
    """share of the wave where the factor is under c, for a depth of reach 1 up and r down (one wall kept, by sums)"""
    def shares(r, c, n=600):
        tot = low = up = 0.0
        for side, reach in ((1, 1.0), (-1, r)):
            for i in range(n):
                z = (i + 0.5) / n
                Z = z / (1 - z)                                                    # in reaches of that side
                for j in range(60):
                    y = (j + 0.5) / 60
                    Y = y / (1 - y)
                    o = 1 + Z + Y
                    d = reach * o ** -6 / ((1 - z) ** 2 * (1 - y) ** 2)
                    tot += d
                    low += d if o < c else 0
                    up += d if side == 1 else 0
        return low / tot, up / tot
    a, b = shares(1.0, 2.0), shares(0.4 if 's5' not in MUT else 1.0, 2.0)
    ok = abs(a[0] - b[0]) < 1e-9 and abs(a[1] - 0.5) < 1e-9 and abs(b[1] - 1 / 1.4) < 1e-9
    return ok, 'where the factor is under 2: %.3f and %.3f alike; one side has %.2f of it, not a half' % (
        a[0], b[0], b[1])


def s6():
    k2, ok = 1.0, True
    for t in (1.0, 0.5, 0.1, -0.2, -0.4142):
        k1 = -t * k2
        pull = math.pi / 8 * (k2 + k1) / (k2 - k1)                                 # SLOPE-839.md, 3
        ok &= abs(pull - math.pi / 8 * (1 - t) / (1 + t)) < 1e-12
        if t > 0:
            g = 1 / (1 / (2 * t * k2) + 1 / (2 * k2)) / k2                         # over two sides like the steeper
            ok &= abs(g - 2 * t / (1 + t * (1 if 's6' not in MUT else 2))) < 1e-12
    return ok, 'one scale: gravity 2t/(1+t), pull (pi/8)(1-t)/(1+t); at t = -0.41 it is %.2f' % pull


def s7():
    c = 299792458.0
    fall = [math.pi * l / c / math.sqrt(2 ** 2 - (1 if 's7' not in MUT else 3.9)) for l in ELL]
    ok = 3.8e-18 < fall[0] < 4.2e-18 and 6e-14 < fall[1] < 6.7e-14 and (0.5 ** -3, 0.5 ** -4) == (8, 16)
    return ok, 'twice our gravity, our push: falls in within %.0e; %.0e s; half: exponent 8 to 16 times' % (
        fall[0], fall[1])


CHECKS = [a1, a2, a3, a4, a5, a6, s1, s2, s3, s4, s5, s6, s7]


def run():
    out = []
    for f in CHECKS:
        try:
            ok, say = f()
        except Exception as e:
            ok, say = False, '%s: %s' % (type(e).__name__, e)
        out.append((f.__name__, ok, say))
    return out


def main(arg):
    if arg == '--mutants':
        caught = 0
        for f in CHECKS:
            MUT.clear()
            MUT.add(f.__name__)
            ok = f()[0]
            caught += not ok
            print('%-3s %s' % (f.__name__, 'caught' if not ok else 'MISSED'))
        MUT.clear()
        print('%d of %d broken copies caught' % (caught, len(CHECKS)))
        return caught != len(CHECKS)
    res = run()
    for n, ok, say in res:
        print('%-3s %s %s' % (n, 'ok  ' if ok else 'FAIL', say))
    print('%d of %d' % (sum(r[1] for r in res), len(res)))
    return any(not r[1] for r in res)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else '--selftest'))
