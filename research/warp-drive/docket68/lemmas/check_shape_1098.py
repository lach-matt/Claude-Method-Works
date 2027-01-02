#!/usr/bin/env python3.11
"""Checks that every quote in SHAPE-CONTRADICTIONS.tsv stands at the line it cites (item 1098, second reader).

  python3.11 -B check_shape_1098.py [table.tsv] [--dir D]   check; exit 1 if a quote is gone or stands elsewhere
  ... --fix        print the table's places put right where a quote has moved (writes nothing)
  ... --selftest   small made-up files with known answers
  ... --mutants    spoil the real table in known ways; each spoiling has to be caught

What counts as «stands there»: the words, letter for letter, once html tags, * and ` are taken off and every stretch of
white space is one space. «[...]» or « ... » in a quote parts it: each piece has to stand in order. A quote may run on
over the cited lines' end by at most two lines (md, tsv) or six (html, where a box's text is broken up).
Verdicts: HERE; RUNS ON (begins at the place, ends a little after it); MOVED n (stands at line n, and there only);
MANY (gone from its place, stands at several); GONE; NO FILE.
"""
import html, os, re, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(HERE)
TABLE = os.path.join(D, 'SHAPE-CONTRADICTIONS.tsv')
GOOD = ('HERE', 'RUNS ON')
RECORD = 'M-RULINGS-2026-10-03.md'   # grows by dated notes, so a quote there may move, if it stands once


def norm(s):
    s = re.sub(r'<br\s*/?>', ' ', s)
    s = re.sub(r'<[^>]*>', '', s)
    s = html.unescape(s)
    s = s.replace('*', '').replace('`', '')
    s = re.sub(r'[\u00a0\u202f\u2009\u2002\u2003]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()


def pieces(q):
    return [p for p in (norm(x) for x in re.split(r'\[\.\.\.\]|\[…\]| \.\.\. ', q)) if p]


def stands(ps, text):
    at = 0
    for p in ps:
        k = text.find(p, at)
        if k < 0:
            return False
        at = k + len(p)
    return True


class Files:
    def __init__(self, d):
        self.d, self.c, self.w = d, {}, {}

    def lines(self, f):
        if f not in self.c:
            p = f if os.path.isabs(f) else os.path.join(self.d, f)
            self.c[f] = open(p, encoding='utf-8').read().split('\n') if os.path.isfile(p) else None
        return self.c[f]

    def windows(self, f, w):
        """for each line its own clean text and the clean text of it and the w - 1 lines after it; kept, for speed"""
        if (f, w) not in self.w:
            L = self.lines(f)
            self.w[f, w] = [(norm(L[n]), norm(' '.join(L[n:n + w]))) for n in range(len(L))]
        return self.w[f, w]


def span(l):
    m = re.fullmatch(r'(\d+)(?:-(\d+))?', l)
    if not m:
        raise ValueError('no line number: ' + l)
    a = int(m[1])
    return a, int(m[2] or a)


def look(fs, f, l, q):
    """-> (verdict, list of lines)"""
    L = fs.lines(f)
    if L is None:
        return 'NO FILE', []
    ps = pieces(q)
    if not ps:
        return 'GONE', []
    a, b = span(l)
    if b >= a >= 1 and a <= len(L):
        if stands(ps, norm(' '.join(L[a - 1:b]))):
            return 'HERE', [a]
        run = 6 if f.endswith('.html') else 2
        whole = norm(' '.join(L[a - 1:b + run]))
        # it has to begin on the cited lines, not merely stand close by
        if stands(ps, whole) and not stands(ps, norm(' '.join(L[b:b + run]))):
            return 'RUNS ON', [a]
    w = b - a + 1 + (6 if f.endswith('.html') else 2)
    hits = []
    for n, (first, t) in enumerate(fs.windows(f, w)):
        if not first:
            continue
        k = t.find(ps[0])
        # it counts for the line on which it begins
        if 0 <= k < len(first) and stands(ps, t):
            hits.append(n + 1)
    if not hits:
        return 'GONE', []
    return ('MOVED' if len(hits) == 1 else 'MANY'), hits


def table(path):
    rows = [r.split('\t') for r in open(path, encoding='utf-8').read().rstrip('\n').split('\n')]
    head = rows[0]
    ia = next(i for i, h in enumerate(head) if h.startswith('place A'))
    ib = next(i for i, h in enumerate(head) if h.startswith('place B'))
    bad = [i for i, r in enumerate(rows) if len(r) != len(head)]
    if bad:
        raise ValueError('rows with another number of columns: %s' % bad)
    return head, rows[1:], (ia, ib)


def check(path, d, say=print):
    fs = Files(d)
    head, rows, cols = table(path)
    tally, out = {}, []
    for r in rows:
        for c in cols:
            f, l = r[c].rsplit(':', 1)
            v, hits = look(fs, f, l, r[c + 1])
            tally[v] = tally.get(v, 0) + 1
            out.append((r[0], f, l, v, hits))
            if v not in GOOD:
                say('row %s  %s:%s  %s %s | %s' % (r[0], f, l, v, hits[:6], r[c + 1][:70]))
    say('quotes %d: %s' % (len(out), ', '.join('%s %d' % kv for kv in sorted(tally.items()))))
    return out


def fix(path, d):
    fs = Files(d)
    head, rows, cols = table(path)
    for r in rows:
        for c in cols:
            f, l = r[c].rsplit(':', 1)
            v, hits = look(fs, f, l, r[c + 1])
            if v == 'MOVED':
                a, b = span(l)
                r[c] = '%s:%d' % (f, hits[0]) + ('' if a == b else '-%d' % (hits[0] + b - a))
    print('\n'.join('\t'.join(x) for x in [head] + rows))


def selftest():
    with tempfile.TemporaryDirectory() as t:
        open(t + '/a.md', 'w', encoding='utf-8').write(
            'one *two* three\nfour `five` six\nseven eight\n\nnine ten\nend of it\ntwice here\nx\ntwice here\n')
        open(t + '/b.html', 'w', encoding='utf-8').write(
            '<p>\n<b>In the</b> middle is the&nbsp;top.\n</p>\n<text>it</text>\n<text>goes on</text>\n')
        fs = Files(t)
        cases = [
            ('a.md', '1', 'two three', 'HERE', [1]), ('a.md', '1', 'three four five', 'RUNS ON', [1]),
            ('a.md', '1', 'four five six', 'MOVED', [2]), ('a.md', '1-2', 'three four', 'HERE', [1]),
            ('a.md', '1', 'nine ten', 'MOVED', [5]), ('a.md', '1', 'twice here', 'MANY', [7, 9]),
            ('a.md', '1', 'two  ten', 'GONE', []), ('a.md', '1', 'one [...] six', 'RUNS ON', [1]),
            ('a.md', '2', 'six [...] four', 'GONE', []), ('a.md', '99', 'nine ten', 'MOVED', [5]),
            ('a.md', '3', 'seven Eight', 'GONE', []), ('c.md', '1', 'x', 'NO FILE', []),
            ('b.html', '2', 'In the middle is the top.', 'HERE', [2]),
            ('b.html', '1', 'In the middle is the top.', 'MOVED', [2]), ('a.md', '1', '', 'GONE', []),
        ]
        bad = 0
        for f, l, q, v, h in cases:
            got = look(fs, f, l, q)
            if got != (v, h):
                bad += 1
                print('selftest: %s:%s %r wanted %s, got %s' % (f, l, q, (v, h), got))
        print('selftest: %d cases, %d wrong' % (len(cases), bad))
        return bad


def mutants(path, d):
    """Each spoiling of the real table has to turn a good place into a bad one, or be told as moved."""
    fs = Files(d)
    head, rows, cols = table(path)
    n = {'word changed': [0, 0], 'line shifted': [0, 0], 'word dropped': [0, 0], 'places swapped': [0, 0],
         'ends joined': [0, 0]}
    left = []
    for r in rows:
        for c in cols:
            f, l = r[c].rsplit(':', 1)
            q = r[c + 1]
            if look(fs, f, l, q)[0] not in GOOD:
                continue
            w = q.split(' ')
            k = len(w) // 2
            a, b = span(l)
            other = r[cols[1] if c == cols[0] else cols[0]].rsplit(':', 1)
            tries = [('word changed', f, l, ' '.join(w[:k] + ['zzq'] + w[k + 1:])),
                     ('line shifted', f, '%d-%d' % (a + 40, b + 40), q)]
            if len(w) > 4:
                tries.append(('word dropped', f, l, ' '.join(w[:k] + w[k + 1:])))
                tries.append(('ends joined', f, l, ' '.join(w[k:] + w[:k])))
            if other != [f, l]:
                tries.append(('places swapped', other[0], other[1], q))
            for name, ff, ll, qq in tries:
                v, hits = look(fs, ff, ll, qq)
                n[name][0] += 1
                if v in GOOD:
                    left.append((r[0], name, ff, ll))
                else:
                    n[name][1] += 1
                    if name == 'line shifted' and v == 'MOVED' and hits != [a]:
                        # the quote must be found again at the place it stands
                        if not (a - 6 <= hits[0] <= b):
                            left.append((r[0], 'found at a wrong line', ff, hits))
    for k, (m, c) in n.items():
        print('mutants: %-15s %3d made, %3d caught' % (k, m, c))
    for x in left:
        print('  left alive:', x)
    return len(left)


def main(av):
    d, path, mode = D, TABLE, 'check'
    i = 0
    while i < len(av):
        if av[i] == '--dir':
            d = av[i + 1]; i += 1
        elif av[i] in ('--selftest', '--mutants', '--fix'):
            mode = av[i][2:]
        else:
            path = av[i]
        i += 1
    if mode == 'selftest':
        return 1 if selftest() else 0
    if mode == 'mutants':
        return 1 if mutants(path, d) else 0
    if mode == 'fix':
        fix(path, d); return 0
    return 1 if any(x[3] not in GOOD and not (x[1] == RECORD and x[3] == 'MOVED') for x in check(path, d)) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
