#!/usr/bin/env python3
"""NOBODY-907: every "nobody has ..." of the two maps and four main texts, and three small tests of our own.

usage: python3 nobody_907.py [--list | --selftest | --mutants]
--list prints the sentences as they stand; --selftest runs the checks; --mutants runs one broken copy of each.
exact:    b2 (count of shared bits), c1 (any law of short waves, on a straight edge), d1's power of l
computed: b1, b3 (small cases, 1 to 5 pairs), c2 (three laws of short waves, a packet followed back over a bent edge)
estimate: d1's numbers (its e-folds are CHECK-EDGE-850's, good to a factor of 2)
READ:     1 to 1.9e9; 3.8 to 7.6e7 lines, ten; six kinds, 9.7 e-folds borne, lean 0.647; 0.933 (CHECK-EDGE-850)
assumed:  b: the corridor is there when all N bits are shared (689, 873), all or none (162)
          c: short waves start in their rest state for whoever falls, and don't act on one another
Pairs: 0.667 nm (an example); 10.607 um.  Closed here: how a side finds, tells apart or reads a partner."""
import csv
import subprocess
import hashlib
import html
import json
import math
import os
import re
import sys
import time
import numpy as np
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

HERE = os.path.dirname(os.path.abspath(__file__))
REV = '9704530b5b90'      # the commit that holds the six files as they were read

def then(f):
    """the file as it stood on 28 December, before the new words went in, out of the history (bytes)"""
    top = os.path.join(HERE, '..')
    r = subprocess.run(['git', '-C', top, 'show', '%s:./%s' % (REV, f)], capture_output=True)
    return r.stdout if r.returncode == 0 else open(os.path.join(top, f), 'rb').read()

FILES = {'chainmap.html': '88dc8cf48315532e1aa023175ee8def4', 'bulkmap.html': '09a0f380340016878745f3d8badfbf01',
         'WARPTHEOREM.md': '249236ff928ec5897426164afff74d79', 'STATEMENT-829.md': '17c32e0bb9f50d1ce18ddb2ff89b1860',
         'NARRATIVE-AND-OPEN.md': '1595ab37de0694633039abd5954022fc',
         'QUESTIONS-828.md': '5f6527c39f24fe4f3d8884ffaa53a136'}
PAT = re.compile(
    r"\bnobody\b|\bno[ -]one\b|\bnever\s+(yet\s+)?(been|tested|worked|measured|seen|checked)\b|\buntested\b|"
    r"\bnot\s+(yet\s+)?(been\s+)?(worked|tested|checked|measured|seen)\b|\bunchecked\b|"
    r"\b(has|have|is|are|was|were)n['’]t\s+(yet\s+)?(been\s+)?(worked|tested|checked|measured|seen|been)\b", re.I)
BLOCK = set('p li td th h1 h2 h3 h4 h5 h6 div text tspan dd dt summary details section article figcaption ul ol table '
            'tr thead tbody svg g title desc br style nav aside main header footer button caption blockquote pre option '
            'select label'.split())
TAG = re.compile(r'</?([a-zA-Z0-9]+)((?:"[^"]*"|\'[^\']*\'|[^>"\'])*)>')
STOP = re.compile(r"\n|[.!?][\"”’'*_)\]»`]*(?=\s+[\"“‘'*_(\[«`>]*[A-Z0-9])|[.!?][\"”’'*_)\]»`]*(?=\n)")
SHORT = re.compile(r'(\be\.g|\bi\.e|\bvs|\bcf|\bet al)\.$')


# ---- the sentences ----
def seen_html(src):
    """what a reader sees, letter by letter, with its place in the source; a block's end is a break"""
    out, i = [], 0
    while i < len(src):
        c = src[i]
        if src.startswith('<!--', i):
            i = src.find('-->', i) + 3
            continue
        m = TAG.match(src, i) if c == '<' else None
        if m:
            t = m.group(1).lower()
            if t in ('script', 'style') and src[i + 1] != '/':
                i = src.find('>', src.find('</' + t, i)) + 1
                out.append(('\n', i, i))
                continue
            if t in BLOCK:
                out.append(('\n', i, i))
            i = m.end()
            continue
        m = re.compile(r'&#?\w+;').match(src, i) if c == '&' else None
        if m:
            out += [(h, i, m.end()) for h in html.unescape(m.group(0))]
            i = m.end()
            continue
        out.append((' ' if c in '\n\t\u00a0' else c, i, i + 1))
        i += 1
    return out


def seen_md(src):
    out, pos = [], 0
    for p in re.split(r'(\n\s*\n|\n(?=\s*(?:[-*] |\d+\. |#|\|)))', src):
        if re.fullmatch(r'\n\s*\n|\n', p):
            out.append(('\n', pos, pos + len(p)))
        else:
            out += [(' ' if c in '\n\t' else c, pos + k, pos + k + 1) for k, c in enumerate(p)]
        pos += len(p)
    return out


def sentences(vis):
    s, res, a0 = ''.join(v[0] for v in vis), [], 0
    for m in list(STOP.finditer(s)) + [None]:
        if m and m.group(0) != '\n' and SHORT.search(s[max(0, m.start() - 6):m.start() + 1]):
            continue
        e = len(s) if m is None else m.start() if m.group(0) == '\n' else m.end()
        seg = s[a0:e]
        a, b = a0 + len(seg) - len(seg.lstrip()), a0 + len(seg.rstrip())
        if b > a:
            res.append((a, b))
        a0 = e if m is None else m.end()
    return s, res


def walk(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from walk(v, path + '/' + str(o.get('id', k)) + ('' if 'id' not in o else '.' + k))
    elif isinstance(o, list):
        for k, v in enumerate(o):
            yield from walk(v, path + '/' + str(k))
    elif isinstance(o, str):
        yield path, o


def rows():
    out = []
    for f in FILES:
        src = then(f).decode('utf8')
        vis = seen_html(src) if f.endswith('html') else seen_md(src)
        s, sen = sentences(vis)
        for a, b in sen:
            if PAT.search(s[a:b]):
                i, j = vis[a][1], vis[b - 1][2]
                out.append(dict(file=f, place='line %d' % (src.count('\n', 0, i) + 1), src=src[i:j], n=1,
                                text=re.sub(r'\s+', ' ', s[a:b]).strip()))
        for m in re.finditer(r'<script([^>]*)>(.*?)</script>', src, re.S) if f.endswith('html') else ():
            line = src.count('\n', 0, m.start(2)) + 1
            if 'json' in m.group(1):                        # the drawn tables: one row for each cell that says it
                data, got = json.loads(m.group(2)), {}
                for path, t in walk(data):
                    if PAT.search(t):
                        name = path
                        if '/parts/' in path:               # the 36 parts: cells alike in name go together
                            name = data['parts'][int(path.split('/')[2])][2]
                        elif path.startswith('/rows/'):
                            q = data['rows'][int(path.split('/')[2])]
                            name = '%s: %s' % (q['name'], data['ways'][int(path.split('/')[4])][0])
                        elif path.startswith('/rulers/'):
                            name = ' '.join(data['rulers'][int(path.split('/')[2])]['name'])
                        got.setdefault((name, t), []).append(path)
                for (name, t), p in got.items():
                    out.append(dict(file=f, place='line %d, data: %s' % (line, name), src=t, n=len(p), text=t))
            else:
                for k in re.finditer(r"'((?:[^'\\\n]|\\.)*)'", m.group(2)):
                    if PAT.search(k.group(1)):
                        for t in re.split(r'(?<=[.!?])\s+', k.group(1)):
                            if PAT.search(t):
                                out.append(dict(file=f, place='line %d, script' % (src.count(
                                    '\n', 0, m.start(2) + k.start()) + 1), src=t, n=1, text=t))
    return out


# ---- a: the table and the page ----
def table():
    with open(os.path.join(HERE, '..', 'NOBODY-907.tsv'), encoding='utf8') as h:
        return list(csv.DictReader(h, delimiter='\t', quoting=csv.QUOTE_NONE))


def flat(t):
    return re.sub(r'[\t\n]+', ' ', t)


def a1(mut=False):
    """every sentence has just one row, in the order of the texts"""
    R, T = rows(), table()
    if mut:
        R = R[1:]
    ok = [(r['file'], r['place'], flat(r['text'])) for r in R] == [(t['file'], t['place'], t['sentence']) for t in T]
    n = {f: sum(t['file'] == f for t in T) for f in FILES}
    return ok, '%d rows: %s' % (len(T), ', '.join('%s %d' % (f, v) for f, v in n.items()))


def a2(mut=False):
    """each old wording stands once in its file, letter for letter, and the new one differs and is plain"""
    src, bad, k = {f: then(f).decode('utf8') for f in FILES}, [], 0
    for t in table():
        if t['old']:
            k += 1
            old, new = (t[c].replace('⏎', '\n') for c in ('old', 'new'))
            if mut and k == 1:
                old = old[:-1] + '#'
            if src[t['file']].count(old) != 1 or not new or new == old or t['kind'] != 'W':
                bad.append(t['no'])
    return not bad and k > 0, '%d wordings, wrong: %s' % (k, bad)


def a3(mut=False):
    """the page: form, and its counts are the table's"""
    p, T = unlit(open(os.path.join(HERE, '..', 'NOBODY-907.md'), encoding='utf8').read()), table()
    L = p.split('\n')
    say = p[p.index('**For M, in plain words'):].split()
    W = [t for t in T if t['kind'] == 'W']
    now = [t for t in W if t['text'] == 'now']
    want = ['**%d sentences**' % len(T), '%d plain' % sum(t['kind'] == 'P' for t in T), '**%d say' % len(W),
            '%d of them in dated old notes' % (len(W) - len(now)), '**%d stale**' % sum(t['stale'] != 'no' for t in now),
            '%d with new words' % sum(bool(t['old']) for t in T)]
    for r, w in (('sum', 'a sum of ours for %d'), ('data', 'data already taken for %d'),
                 ('none', 'no means of ours for %d')):
        want.append(w % sum(t['test'].startswith(r) for t in now))
    if mut:
        want[0] = '**%d sentences**' % (len(T) + 1)
    miss = [w for w in want if w not in re.sub(r'\s+', ' ', p)]
    ok = not miss and max(len(l) for l in L if l[:1] != '|') <= 121 and len(L) <= 130 and len(say) <= 155 and \
        'Second reader:' in ' '.join(L[1:4])
    return ok, '%d lines, longest %d, %d words for M; not found: %s' % (len(L), max(map(len, L)), len(say), miss)


# ---- b: is the corridor there at once, or by a chance that grows? ----
N = 2.5e28


def pairs(angles):
    """N two-state pairs, each cos|00> + sin|11>, as a matrix (our half, their half)"""
    M = np.ones((1, 1))
    for a in angles:
        M = np.kron(M, np.diag([math.cos(a), math.sin(a)]))
    return M


def whole(M):
    """the chance that the state is found to be all pairs shared to the full"""
    return abs(np.trace(M))**2 / len(M) / np.sum(abs(M)**2)


def bits(M):
    p = np.linalg.svd(M, compute_uv=False)**2
    p = p[p > 1e-15] / p.sum()
    return float(-(p * np.log2(p)).sum())


def b1(mut=False):
    """pair by pair: the chance is one in 2 for each pair still to do, and no better state exists"""
    rng, worst = np.random.default_rng(5), 0.
    full = math.pi / 4
    ok = all(abs(whole(pairs([full] * k + [0] * (n - k))) - 2.**(k - n)) < 1e-12
             for n in range(1, 6) for k in range(n + 1))
    for _ in range(400):                                    # any state with no more than k bits of room: 2^(k-n) at most
        n, k = 3, int(rng.integers(0, 3))
        r = 2**k if not mut else 2**n
        A = rng.normal(size=(8, r, 2)) @ (1, 1j) @ (rng.normal(size=(r, 8, 2)) @ (1, 1j))
        if rng.random() < .5:                               # half of them close to the best
            A = np.diag([1.] * r + [0.] * (8 - r)) + .1 * A / np.linalg.norm(A)
            u, s, v = np.linalg.svd(A)
            A = (u[:, :r] * s[:r]) @ v[:r]
        worst = max(worst, whole(A) / 2.**(k - n))
    return ok and worst <= 1 + 1e-9, '1 to 5 pairs exact; of 400 other states the best has %.3f of 2^(k-n)' % worst


def b2(mut=False):
    """all pairs evenly: at even odds all but two bits are shared, for any large N"""
    n = 1e8 if not mut else 3.
    x = 2 * (1 - 2**(-1 / n))                               # 1 - sin 2a, from ((1 + sin 2a)/2)^n = 1/2
    c = math.sqrt(1 - (1 - x)**2)                           # cos 2a: the pair's odds are (1 +- c)/2
    gap = -n * math.log2(math.e) * (-(1 + c) / 2 * math.log1p(c) - (1 - c) / 2 * math.log1p(-c))
    left = 4 / math.pi * math.sqrt(math.log(2) / N)         # of the time, if each pair turns at one pace to the full
    return abs(gap - 2) < .01, 'bits still missing at even odds: %.3f of N; at one pace that is the last %.0e of the ' \
        'time' % (gap, left)


def b3(mut=False):
    """as one act on all pairs: the chance grows evenly, whatever N is"""
    ok, got = True, []
    for n in (2, 4, 5):
        for t in (.25, .5, .75):
            M = math.sin(t * math.pi / 2) * pairs([math.pi / 4] * n)
            lone = np.zeros_like(M)
            lone[0, 1] = math.cos(t * math.pi / 2)          # a start that shares nothing and isn't in the whole
            p, want = whole(M + lone), math.sin(t * math.pi / 2)**2
            if mut:
                want = 2.**-n
            ok &= abs(p - want) < 1e-12
            got.append(bits(M + lone))
    return ok, 'chance sin^2, the same for 2, 4 and 5 pairs; at half the way %.2f, %.2f, %.2f bits are shared' % (
        got[1], got[4], got[7])


# ---- c: the glow of an edge, if the shortest waves run otherwise ----
def laws(k0):
    return {'they level off': lambda k: k0 * np.tanh(k / k0), 'they die away': lambda k: k / (1 + (k / k0)**2),
            'they run faster': lambda k: k * np.sqrt(1 + (k / k0)**2)}


def c1(mut=False):
    """a straight edge: one side's share against the other's, carried round k = 0 in the plane of complex k"""
    out, th = [], np.linspace(0, math.pi, 4001)
    for F in laws(12.).values():
        for w in (.1, .3, 1.):
            k = 3. * np.exp(1j * th)
            if mut:
                k = k + 0j
                f = (w + .1j * np.exp(1j * th) + k - F(k)) - 1j         # a law that takes energy off the long waves
            else:
                f = w + k - F(k) - 1j
            y = np.exp(np.sum((f[1:] + f[:-1]) / 2) * (th[1] - th[0]))  # (falling fluid at 1 - x: pull 1)
            out.append(abs(y)**2 / math.exp(2 * math.pi * w))
    dev = max(abs(o - 1) for o in out)
    return dev < 1e-6, 'nine cases: exp(2 pi w / pull) to %.0e, whatever the law' % dev


def packet(F, T=142., n=4096, box=280., left=-105., A=.4, x0=30., wide=7., k1=.5, dt=.02):
    """a packet of glow far out, followed back in time to where it came from: share of turned waves, and the warm one"""
    dx = box / n
    x, k = left + dx * np.arange(n), 2 * math.pi * np.fft.fftfreq(n, dx)
    end = left + box - 25                                   # the box closes with a second, white edge far off
    v = np.where(x < end / 2, -1 + A * np.tanh(x / A), -1 - A * np.tanh(.5 * (x - end) / A))
    keep = np.abs(k) < np.abs(k).max() * .8
    a = np.fft.fft(np.exp(-(x - x0)**2 / (2 * wide**2) + 1j * k1 * x)) * keep * (k > 0)
    norm = k * np.abs(a)**2
    w = np.where(k > 0, F(k) - (1 - A) * k, 1.)
    warm = float((norm * np.where(k > 0, 1 / np.expm1(2 * math.pi * np.clip(w, 1e-6, 50)), 0)).sum() / norm.sum())
    E, G = np.exp(1j * F(k) * dt / 2), lambda b: np.fft.fft(v * np.fft.ifft(1j * k * b)) * keep
    for _ in range(int(round(T / dt))):
        p = G(a)
        q = G(E * (a + dt / 2 * p))
        r = G(E * a + dt / 2 * q)
        s = G(E * E * a + dt * E * r)
        a = E * E * a + dt / 6 * (E * E * p + 2 * E * (q + r) + s)
    got = k * np.abs(a)**2
    return float(-got[k < 0].sum() / norm.sum()), warm, float(got.sum() / norm.sum())


def c2(mut=False):
    """a bent edge, own run: three laws give the same warm glow, long after the plain waves would have run out of room"""
    ok, say = True, []
    for name, F in laws(8.).items():
        g, w, kept = packet(F)
        if mut:
            w = w / 2                                       # half as warm
        ok &= abs(g / w - 1) < .02 and abs(kept - 1) < .01
        say.append('%s %.3f (warm %.3f)' % (name, g, w))
    return ok, '; '.join(say) + '; room is gone after %.0f clocks here, %.0f; %.0f at the README\'s hole' % (
        math.log(8 / .5), math.log(8.5e-18 / 5.2e-27), math.log(2.1e-16 / 2.5e-25))


# ---- d: the one law found for 850, between the two ends ----
def d1(mut=False):
    """how far down the range of l does the README's own skin hold the edge?"""
    S = N * math.log(2)
    q2 = (math.pi**2 / (2 * S))**(2 / 3)                    # (least length of the bulk / radius)^2, the same at any l
    fold = lambda lines, kinds, lean: 18 * S / (lines * kinds) * lean * q2
    ends = (.667e-9, 1.0607e-5)
    power = -1 / 3 if not mut else -1                       # lines: radius^2 (l^2/3) x root of our push (1/l)
    slip = 1.9e9 * (ends[1] / ends[0])**power / 7.6e7
    lo, hi = fold(1.9e9, 10, .647), fold(9.6e8, 10, .933)
    top = [ends[0] * (9.7 / f)**3 for f in (hi, lo)]
    heat = 3.7 * (ends[0] / top[1])**(1 / 3)
    at10 = lo * (1e-8 / ends[0])**(1 / 3)
    ok = abs(slip - 1) < .02 and abs(lo / 4.6 - 1) < .03 and abs(hi / 13.2 - 1) < .03 and at10 > 9.7
    return ok, 'lines to %.3f of what was READ; %.1f to %.1f e-folds at 0.667 nm, up as l^(1/3); 9.7 are borne up to ' \
        '%.2f to %.1f nm (fewer kinds there, heat %.1f GeV, bring it lower); at 10 nm %.1f at the least' % (
            slip, lo, hi, *(1e9 * t for t in top), heat, at10)


CHECKS = [a1, a2, a3, b1, b2, b3, c1, c2, d1]


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else '--selftest'
    t0, bad = time.time(), 0
    if arg == '--list':
        for i, r in enumerate(rows(), 1):
            print(i, r['file'], r['place'], 'x%d' % r['n'], r['text'], sep='\t')
        return 0
    moved = [f for f, m in FILES.items() if hashlib.md5(then(f)).hexdigest() != m]
    for c in CHECKS:
        if c in (a1, a2) and moved:
            print('SKIP %s: %s changed since the table was made' % (c.__name__, ', '.join(moved)))
            continue
        try:
            ok, say = c(arg == '--mutants')
        except (OSError, ValueError, AssertionError) as e:
            ok, say = False, repr(e)
        good = ok != (arg == '--mutants')
        bad += not good
        word = ('ok  ' if good else 'FAIL') if arg != '--mutants' else ('caught' if good else 'MISSED')
        print(word, c.__name__, '-', c.__doc__.split('\n')[0], '|', say if arg != '--mutants' else '', flush=True)
    print('%d of %d, %.0f s' % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return bool(bad)


if __name__ == '__main__':
    sys.exit(main())
