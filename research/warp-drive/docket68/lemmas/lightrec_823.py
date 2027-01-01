#!/usr/bin/env python3
"""lightrec_823.py: finds every quote of LIGHTREC-823.md and .tsv again in the record (item 823).  Own code, stdlib.

  exact     K1 M's words stand in their item, on the line given; K2 a page's words stand on the line given;
            K4 every quote on the page is in the table; K8 in a clash the later ruling is named the later;
            K9 form: lines, counts, no model's name, every `PAGE.md`:line on the page is a row of the table
  by rule   K3 the words given as M's aren't the board's (M quotes the board before " - " and answers after it);
            K5 every item whose own quoted words name light, a wave, a spectrum ... is in the table or in LEFT, with why
  computed  K6 the sums on the page (h, hbar, c, G, eV: CODATA); K7 what is alike at every speed: a level filling is,
            a band and a shortest wave aren't (one direction, Doppler's rule, filling carried along: recalled)
READ in the record: the window of ell, 1.9 TeV, 2e-33 eV, l8, the README's radius and colour.  By 441 no ruling is a
proof.
Usage: --selftest (one line a check), --mutants (one a check, every one must fail).  Writes nothing.
"""
import math
import os
import re
import sys
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REC = 'M-RULINGS-2026-10-03.md'


def record():
    d = HERE
    for q in (os.environ.get('DOCKET68', ''), HERE, os.path.dirname(HERE)):
        if q and os.path.exists(os.path.join(q, REC)):
            return q
    sys.exit('the record (docket68) is not found from ' + d)


D = record()
CACHE = {}
H, HB, C, G, EV = 6.62607015e-34, 1.054571817e-34, 299792458.0, 6.6743e-11, 1.602176634e-19


def lines(p):
    if p not in CACHE:
        CACHE[p] = unlit(open(os.path.join(D, p), encoding='utf8').read()).split('\n')
    return CACHE[p]


def norm(s):
    return re.sub(r'\s+', ' ', re.sub(r'[*`]', '', s)).strip()


def table():
    raw = unlit(open(os.path.join(HERE, 'LIGHTREC-823.tsv'), encoding='utf8').read()).split('\n')[1:]
    rows = [q.split('\t') for q in raw if q]
    return [dict(zip(('key', 'kind', 'file', 'line', 'words', 'label', 'what'), q)) for q in rows]


def page():
    return unlit(open(os.path.join(HERE, 'LIGHTREC-823.md'), encoding='utf8').read())


def items():
    """item -> (first line, last line), numbers rising by one at the line's start"""
    out, want = {}, 1
    L = lines(REC)
    for i, q in enumerate(L):
        if q.startswith('%d. ' % want):
            if want > 1:
                out[want - 1][1] = i
            out[want] = [i + 1, len(L)]
            want += 1
    return out


IT = items()


def stands(p, n, words, last=None):
    """the words begin on line n of p and run on from there"""
    L = lines(p)
    end = min(n + 14, last or len(L))
    here, after = norm(' '.join(L[n - 1:end])), norm(' '.join(L[n:end]))
    w = norm(words)
    return here.count(w) > after.count(w)


def k1(m=0):
    rows = [r for r in table() if r['kind'] == 'M']
    bad = []
    for i, r in enumerate(rows):
        a, b = IT[int(r['key'][1:])]
        w = r['words'].replace('light', 'sound', 1) if m and i == len(rows) - 1 else r['words']
        if not (a <= int(r['line']) <= b and stands(REC, int(r['line']), w, b)):
            bad.append(r['key'])
    return not bad and len(rows) == 76, '%d of 76 of M\'s words in place%s' % (
        len(rows) - len(bad), ', not: ' + ' '.join(bad) if bad else '')


def k2(m=0):
    rows = [r for r in table() if r['kind'] == 'record']
    bad = [r['key'] for r in rows if not stands(r['file'], int(r['line']) + (1 if m else 0), r['words'])]
    return not bad and len(rows) == 68, '%d of 68 of the pages\' words in place, %d pages' % (
        len(rows) - len(bad), len({r['file'] for r in rows}))


def owner(n, words):
    """'M', or 'board' if the words stand wholly before the first " - " of their paragraph inside M's quoted text"""
    a, b = IT[n]
    txt = []
    for q in lines(REC)[a - 1:b]:
        new = not q.strip() or re.match(r'\s+(["•]|Recorded as given)', q)
        short = len(q) < 100 and re.search(r'[.?!]$', q)                # a line that stops short ends a paragraph
        txt.append(('\n' if new else ' ') + q.strip() + ('\n' if short else ''))
    w = norm(words)
    pars = [t for t in map(norm, ''.join(txt).split('\n')) if w in t]
    pars.sort(key=lambda t: t[0] not in '"•')                    # what M sent, before what the board tells of it
    if not pars:
        return 'none'
    t = pars[0]
    d = re.search(r'\S - ', t[1:])
    return 'board' if d and t.find(w) + len(w) <= d.start() + 3 else 'M'


BOARD = ((723, 'Short, not quick'), (770, 'yet since 386 the README travels as light'),
         (776, 'a way closed to light is also closed to anything that moves as light does'),
         (754, 'They have the wrong kind of spin'),
         (814, 'The simplest candidate is Planck time, the same beat for all'))


def k3(m=0):
    rows = [(int(r['key'][1:]), r['words']) for r in table() if r['kind'] == 'M']
    if m:
        rows.append(BOARD[2])
    bad = [n for n, w in rows if owner(n, w) != 'M']
    ctl = all(owner(n, w) == 'board' for n, w in BOARD)
    return not bad and ctl, 'M\'s words are M\'s; 5 of the board\'s told apart%s' % (': not ' + str(bad) if bad else '')


def k4(m=0):
    t = page()
    if m:
        t = t.replace('"yes in 8D"', '"no in 8D"')
    have = [norm(r['words']) for r in table()]
    qs = re.findall(r'"([^"]+)"', re.sub(r'\s+', ' ', t))
    bad = [q for q in qs if norm(q) not in ('light',) and not any(norm(q) in w for w in have)]
    return not bad and len(qs) > 50, '%d quotes on the page, not in the table: %s' % (len(qs), bad or 'none')


LEFT = {
    'the board\'s light cone or null ray, no wave in the bulk': (28, 34, 183, 198, 317, 318, 326, 327, 331, 332,
                                                                 333, 513),
    'our own light, spectra or sky': (44, 92, 96, 142, 144, 646, 677, 687, 730),
    'a word in passing, or the opening\'s wave': (81, 135, 227, 430, 444, 497, 540, 549, 553),
    'primordial, as the name of the field of 587 or 649': (554, 585, 588, 589, 601, 605, 651, 655, 656, 657, 691),
    'the light (weak) field of 664': (665,),
    'the glow at a mouth': (733, 743),
    'light\'s speed, asked at 804 and answered at 807': (804,),
}
WORD = re.compile(r'\b(light|lights|photons?|waves?|wavelength|UV|ultraviolet|spectr\w+|radiation|glow|vibrat\w*|sound|'
                  r'frequency|primordial|leak\w*)\b', re.I)


def k5(m=0):
    left = {n for v in LEFT.values() for n in v}
    if m:
        left -= {142}
    have = {int(r['key'][1:]) for r in table() if r['kind'] == 'M'}
    hit = []
    for n, (a, b) in IT.items():
        t = '\n'.join(lines(REC)[a - 1:b]).replace('\\"', '\u201d')
        for q in re.findall(r'"([^"]{12,})"', t)[:4]:
            q = re.sub(r'\s+', ' ', q)
            if WORD.search(q.split(' - ', 1)[-1]):
                hit.append(n)
                break
    miss = [n for n in hit if n not in have | left]
    return not miss and len(IT) == 823, '%d items, %d name it, %d left out with why; missing: %s' % (
        len(IT), len(hit), len(left), miss or 'none')


def k6(m=0):
    h = HB if m else H
    lp = math.sqrt(HB * G / C ** 3)
    near = lambda x, y, t=.05: abs(x / y - 1) < t
    e = lambda lam: h * C / lam / EV
    # pairs of a + b ways across, no trace: both among a, one of each, both among b with the one trace that is left
    split = lambda a, b: ((a + 1) * a // 2 - 1, a * b, b * (b + 1) // 2)
    ok = [near(e(121e-9), 10.2), near(e(10e-9), 124), near(1.9e12 / e(10e-9), 1.5e10),
          near(h * C / (1.9e12 * EV), 6.5e-19), near(h * C / (2e-33 * EV), 6.2e26),
          near(2 * math.pi * 8.5e-18 / 1.03, 5.2e-17), near(2 * math.pi * 2.1e-16 / 1.03, 1.3e-15),
          near(4.9e-27 / lp, 3e8), near(2.5e-25 / lp, 1.5e10, .06), near(HB * C / .667e-9 / EV, 296),
          near(HB * C / 4.9e-27 / EV / 1e9, 4e10), near(HB * C / 2.5e-25 / EV / 1e9, 8e8),
          17 < math.log10(.667e-9 / 4.9e-27) < math.log10(10.607e-6 / 1.2e-25) < 20,
          .667e-9 < 10e-9 < 121e-9 < 10.607e-6,
          split(2, 4) == (2, 8, 10), split(3, 3) == (5, 9, 6)]
    return all(ok), '%d of %d sums; 20 = %s along us, %s at rest to us' % (sum(ok), len(ok), split(2, 4), split(3, 3))


def k7(m=0):
    """how full each wave is, seen by one who moves at beta: full'(w) = full(w x), x Doppler's factor"""
    level = lambda w: .5
    band = lambda w: .5 if 10 < w < 124 else 0
    cut = lambda w: .5 if w < 1e3 else 0
    ws = [10 ** (k / 20) for k in range(-40, 81)]

    def alike(f):
        return all(f(w * math.sqrt((1 + b) / (1 - b))) == f(w) for w in ws for b in (-.9, -.3, .3, .9))
    if m:
        level = band
    return alike(level) and not alike(band) and not alike(cut), \
        'level filling alike at every speed; a band and a shortest wave not'


def k8(m=0):
    date = lambda n: re.search(r'(2026-\d\d-\d\d)', ' '.join(lines(REC)[IT[n][0] - 1:IT[n][0] + 5])).group(1)
    rows = [r for r in table() if r['kind'] == 'clash']
    ok = []
    for r in rows:
        a, b = map(int, r['words'].split('|'))
        said = int(r['label'].split()[-1])
        if m:
            said = a
        ok.append(said == b > a and date(a) <= date(b))
    return all(ok) and len(ok) == 11, '%d of %d clashes name the later item' % (sum(ok), len(ok))


def k9(m=0):
    t = page()
    L = t.rstrip('\n').split('\n')
    if m:
        L[max(range(len(L)), key=lambda i: len(L[i]))] += '.'
    rows = table()
    refs = re.findall(r'`([\w-]+)\.md`:(\d+)', re.sub(r'\n\s*', ' ', t))
    have = {(r['file'].split('/')[-1][:-3], r['line']) for r in rows}
    miss = [q for q in refs if q not in have]
    body = t[t.index('## 3.'):t.index('## 4.')].split('\n')
    kinds = [q for q in body if q.startswith('| ')][1:]
    count = sum(q.split('|')[1].count(';') + 1 for q in kinds)
    names = re.compile('|'.join(('chat' + 'gpt', 'clau' + 'de', 'gem' + 'ini', 'op' + 'us', 'gp' + 't')), re.I)
    raw = t + unlit(open(os.path.join(HERE, 'LIGHTREC-823.tsv'), encoding='utf8').read())
    last = len(L) - max(i for i, q in enumerate(L) if q.startswith('**For M'))
    ok = len(L) <= 118 and max(map(len, L)) <= 120 and not miss and count == 16 and not names.search(raw) \
        and last <= 8 and len(rows) == 163 == int(re.search(r'(\d+) rows', t).group(1))
    return ok, '%d lines, longest %d, %d refs (missing %s), %d kinds, %d rows' % (
        len(L), max(map(len, L)), len(refs), miss or 'none', count, len(rows))


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9]


def main():
    if '--mutants' in sys.argv:
        got = [(f.__name__.upper(), f(1)) for f in CHECKS]
        for n, (ok, msg) in got:
            print('%s mutant %s: %s' % (n, 'NOT caught' if ok else 'caught', msg))
        bad = sum(ok for _, (ok, _) in got)
        print('%d of %d mutants caught' % (len(got) - bad, len(got)))
        return bad
    got = [(f.__name__.upper(), f()) for f in CHECKS]
    for n, (ok, msg) in got:
        print('%s %s: %s' % (n, 'ok' if ok else 'FAILS', msg))
    print('%d of %d' % (sum(ok for _, (ok, _) in got), len(got)))
    return sum(not ok for _, (ok, _) in got)


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
