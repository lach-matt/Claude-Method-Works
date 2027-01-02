#!/usr/bin/env python3
"""Item 1038, B: does the list of open questions about magnetism stand on what the record says?
Checks that every file, row, premise, item and quotation named in MAGOPEN-1038.tsv is there, that page and table agree,
and the page's own sums (s1 to s6).   --selftest   --mutants   (stdlib only; seconds)
"""
import copy, glob, html, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOP = os.path.dirname(HERE)
CANDS = [os.environ.get('DOCKET68', ''), TOP] + glob.glob('/home/user/*/research/warp-drive/docket68')
REC = next(c for c in CANDS if c and os.path.exists(os.path.join(c, 'PREMISES-998.tsv')))
RULINGS = 'M-RULINGS-2026-10-03.md'
_cache = {}


def norm(s):
    return re.sub(r'\s+', ' ', s)


def text(name):
    """the record's file, blanks evened; tags taken out of a page for the browser"""
    if name not in _cache:
        path = os.path.join(REC, name)
        if not os.path.isfile(path):
            return None
        t = open(path, encoding='utf8').read()
        if name.endswith('.html'):
            t = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', t, flags=re.S)
            t = html.unescape(re.sub(r'<[^>]+>', '', t))
        _cache[name] = norm(t)
    return _cache[name]


def raw(name):
    k = 'raw:' + name
    if k not in _cache:
        _cache[k] = norm(open(os.path.join(REC, name), encoding='utf8').read())
    return _cache[k]


def table(path):
    with open(path, encoding='utf8') as f:
        L = [x.rstrip('\n').split('\t') for x in f]
    return [dict(zip(L[0], x)) for x in L[1:]], L[0], [len(x) for x in L]


def load():
    rows, head, widths = table(os.path.join(TOP, 'MAGOPEN-1038.tsv'))
    page = open(os.path.join(TOP, 'MAGOPEN-1038.md'), encoding='utf8').read()
    r998, _, _ = table(os.path.join(REC, 'ROWS-998.tsv'))
    p998, _, _ = table(os.path.join(REC, 'PREMISES-998.tsv'))
    return dict(rows=rows, head=head, widths=widths, page=page, r998=r998, p998=p998, c=dict(CONST))


# numbers of the record (0.667 nm; 10.607 um), for a body of 2.5e28 bits unless said
CONST = dict(
    line=6.62607015e-34 / 1.602176634e-19,      # one line, h/e, in Wb (exact)
    mu0=4e-7 * math.pi, c=299792458., g=9.81,
    known=4.5e16,                                # T, strongest known field (1020)
    core=2.3e17 * 299792458. ** 2,               # J/m3, what an atom's core weighs for its room (recalled)
    r=(8.5e-18, 2.13e-16), M=(171., 6.8),        # m, kg (1020, 1017)
    kept=((1.4e23, 2.0e23), (4e19, 6e19)),       # T, field kept up (1020)
    part=((4e23, 1.3e24), (1.4e20, 4e20)),       # T, field for a parting (1020)
    spot=(1e-16, 3e-15),                         # m (1020)
    few=((43000, 76000), (8600, 15100)), most=(3.5e9, 1.3e8),
    P=1.764,                                     # a field that runs through holds as net lines of 1.764 b0 (1020)
    write=((10e-3, 14e-3), (2.0, 2.8)),          # s, README as charge, fewest net lines (1024)
    fade=3.15)                                   # beats, e-fold of a field let go (1005, 1020)


def near(x, y, tol=0.06):
    return abs(x / y - 1) <= tol


def said(page, *bits):
    return all(norm(b) in norm(page) for b in bits)


# ---- the checks
def k01(d):
    "every row has all its fields; codes are new each time"
    n = len(d['head'])
    return n == 20 and all(w == n for w in d['widths']) and len({r['code'] for r in d['rows']}) == len(d['rows'])


def k02(d):
    "no open question lacks what is missing, how much, what was tried, what would answer it"
    return all(all(r[k] for k in ('question', 'lack', 'missing', 'amount', 'tried', 'answer_by', 'gives'))
               for r in d['rows'] if r['code'][0] == 'G') and all(r['answer_by'] for r in d['rows'])


def k03(d):
    "every file named is in the record"
    return all(text(r[k]) is not None for r in d['rows'] for k in ('file1', 'file2'))


def k04(d):
    "every quotation stands in its file, word for word"
    import laterwords                    # a quotation from a map may lie in a passage that the audit of 1074 mended
    return all(r['quote' + i] and (norm(r['quote' + i]) in (text(r['file' + i]) or '') or (os.path.isfile(os.path.join(REC, r['file' + i])) and (
        laterwords.stands_plain(r['file' + i], r['quote' + i]) or laterwords.stands(r['file' + i], r['quote' + i])))) for r in d['rows'] for i in '12')


def k05(d):
    "every row named is a row of the register"
    have = {r['row'] for r in d['r998']}
    return all(x in have for r in d['rows'] for x in r['rows'].split())


def k06(d):
    "every premise named is one of the register's list, and the rows told for it lean on it"
    have = {p['name'] for p in d['p998']}
    lean = {r['row']: set(r['premises'].split()) for r in d['r998']}
    if not all(x in have for r in d['rows'] for x in r['premises'].split()):
        return False
    want = {'G01': 'LOADED', 'G02': 'LOADED', 'G03': 'LOADED', 'G12': 'HEAVY', 'G14': 'WORLD'}
    for r in d['rows']:
        if r['code'] in want:
            q = want[r['code']]
            if set(r['rows'].split()) != {x for x, s in lean.items() if q in s}:
                return False
    return True


def k07(d):
    "every item named is in the rulings"
    t = open(os.path.join(REC, RULINGS), encoding='utf8').read() if 'R' not in _cache else _cache['R']
    _cache['R'] = t
    have = set(re.findall(r'(?m)^(\d+)\. ', t))
    return all(x in have for r in d['rows'] for x in r['said'].split())


def k08(d):
    "M's words stand in the rulings, word for word; where there are none no item is claimed for them"
    t = text(RULINGS)
    return all(norm(r['m_words']) in t for r in d['rows']) and all(r['said'] for r in d['rows'] if r['m_words'])


def count(d, **kw):
    return sum(all(r[k] == v for k, v in kw.items()) for r in d['rows'])


def k09(d):
    "the counts told on the page are the table's"
    a, b, c, e = (count(d, part=x) for x in ('trip', 'beside', 'older shape', 'told as open'))
    yes, no = count(d, faraday='part'), count(d, faraday='no')
    mute = [r['code'] for r in d['rows'] if r['code'][0] == 'G' and not r['m_words']]
    if len(mute) < 2 or not said(d['page'], f'M has spoken to {a+b+c-len(mute)} of the {a+b+c}; to ' +
                                 ', '.join(mute[:-1]) + f' and {mute[-1]} not yet'):
        return False
    w = {7: 'Seven', 8: 'Eight', 28: 'Twenty-eight', 18: 'eighteen', 10: 'ten'}
    return (yes + no == a + b + c and a + b + c in w and a in w and yes in w and e in w and
            said(d['page'], f'{a+b+c} questions are open: {a} bear on the trip, {b} lie beside it, {c} belong',
                 f'touches {yes} of the {a+b+c} and settles none', f'It can do nothing for {no}.',
                 f'The cut into {a+b+c} is mine', f'{w[e]} more are told as open',
                 f'{w[a+b+c]} of our questions about magnetism are really open, {w[a]} of them',
                 f'help with {w[yes]} and settle none'))


def k10(d):
    "page and table have the same codes, each told in a table row of the page; the verdict agrees"
    codes = {r['code'] for r in d['rows']}
    if set(re.findall(r'\bG\d\d\b', d['page'])) | {f'A{i}' for i in range(1, 9)} != codes:
        return False
    for r in d['rows']:
        if r['code'][0] != 'G':
            if not re.search(r'(?m)^\| [A0-9, ]*' + r['code'], d['page']):
                return False
            continue
        m = re.search(r'(?m)^\| \*+' + r['code'] + r'\*+ \|(.*)$', d['page'])
        if not m or ('in part' in m.group(1).split('|')[-2]) != (r['faraday'] == 'part'):
            return False
    return True


def k11(d):
    "a question that such a law touches names the law; an answered one names none"
    return all(bool(r['law']) == (r['faraday'] == 'part') and r['faraday'] in ('part', 'no', '') and
               (r['faraday'] == '') == (r['code'][0] == 'A') for r in d['rows'])


def k12(d):
    "form: lines, width, second reader, the last paragraph"
    L = d['page'].rstrip('\n').split('\n')
    prose = [x for x in L if not x.startswith('|')]
    last = d['page'].split('**For M, in plain words.**')
    return (len(prose) <= 110 and all(len(x) <= 121 for x in prose) and 'Second reader: `CHECK-FARADAY-1038.md`' in L[1] and
            len(last) == 2 and len(last[1].split()) <= 130 and '?' not in last[1])


def k13(d):
    "no name of a model; the README is never told as the geometry"
    bad = ['cl' + 'aude', 'op' + 'us', 'son' + 'net', 'gp' + 't', 'README is the ' + 'geometry', 'README is a ' + 'geometry']
    t = (d['page'] + ' '.join(' '.join(r.values()) for r in d['rows'])).lower()
    return not any(b.lower() in t for b in bad)


def k14(d):
    "every new text under 'words to change' stands once in its file"
    part = d['page'].split('## Words to change (proposals)')[1]
    rows = re.findall(r'(?m)^\| `([^`]+)` \| (.+?) (?<!\\)\| (.+) \|$', part)
    rows = [(f, a.replace('\\|', '|'), b.replace('\\|', '|')) for f, a, b in rows]
    import laterwords
    return len(rows) == 5 and all(raw(f).count(norm(b)) == 1 or laterwords.stands(f, b) for f, a, b in rows)   # the new texts, for they are carried; or carried on


def s1(d):
    "how hard the kept field's lines push, over what an atom's core weighs"
    c = d['c']; v = [[b * b / (2 * c['mu0']) / c['core'] for b in B] for B in c['kept']]
    return near(v[0][0], 3.8e17) and near(v[1][0], 3.1e10) and near(v[0][1], 7.7e17) and near(v[1][1], 6.9e10) and \
        said(d['page'], '4e17; 3e10 times as hard')


def s2(d):
    "over the strongest known"
    c = d['c']; v = [b / c['known'] for B in c['kept'] + c['part'] for b in B]
    return near(v[2], 889) and near(v[7], 8889) and 3e6 < v[0] < 3.2e6 and 2.8e7 < v[5] < 3e7


def s3(d):
    "how wide a spot a 10 tesla magnet needs for the same lines; how much it is squeezed"
    c = d['c']; w = [[x * math.sqrt(b / 10) * 1e6 for b in B] for x, B in zip(c['spot'], c['part'])]
    return near(w[0][0], 20) and near(w[0][1], 36) and near(w[1][0], 11.2) and near(w[1][1], 19) and \
        said(d['page'], '20 to 36; 11 to 19 µm')


def s4(d):
    "a field that runs through crosses the edge 1/1.76 as often as net lines that hold as well; so the time"
    c = d['c']
    # uniform field b0 through a hole on a plane: 2 pi b0 r^2 in, as many out. Net: 4 pi r^2 b.  b = P b0
    ratio = (2 * 2 * math.pi) / (4 * math.pi * c['P'])
    t = [[x / ratio for x in W] for W in c['write']]
    field = [[c['P'] * 2 * 2 * math.pi * b * r * r / c['line'] / 2 for b in B] for r, B in zip(c['r'], c['kept'])]
    return near(ratio, 1 / 1.764, 1e-9) and near(t[0][0], 0.0176) and near(t[0][1], 0.0247) and near(t[1][0], 3.5) and \
        near(t[1][1], 4.94) and 2.0e4 < field[0][0] < 4.0e4 and \
        said(d['page'], '18 to 25 ms; 3.5 to 4.9 s, not 198; 4,990 s')


def s5(d):
    "let go: beats until fewer than one line is left"
    c = d['c']; v = [[c['fade'] * math.log(n / c['P'] / 2) for n in N] for N in c['few']]
    sec = [max(x) * r / c['c'] for x, r in zip(v, c['r'])]
    return near(min(v[1]), 24.6) and near(max(v[0]), 31.4) and near(sec[0], 8.9e-25) and near(sec[1], 1.87e-23) and \
        said(d['page'], 'after 25 to 32 beats, 9e-25; 2e-23 s')


def s6(d):
    "the magnet that bears the hole; how far it falls in the slowest write"
    c = d['c']; k = c['line'] / c['mu0']
    few = [M * c['g'] / (N * k) for M, N in zip(c['M'], (52000, 10500))]
    most = [M * c['g'] / (N * k) for M, N in zip(c['M'], c['most'])]
    fall = [c['g'] * W[1] ** 2 / 2 for W in c['write']]
    return near(k, 3.29e-9) and near(few[0], 9.8e6) and near(few[1], 1.93e6) and all(140 < x < 160 for x in most) and \
        near(fall[0], 9.6e-4) and near(fall[1], 38.5) and said(d['page'], 'some 150 T', '1 mm; 38 m')


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, s1, s2, s3, s4, s5, s6]


def run(d):
    out = []
    for f in CHECKS:
        try:
            ok = bool(f(d))
        except Exception as e:                    # a broken copy may break a check's own reading
            ok = False
        out.append((f.__name__, ok, f.__doc__))
    return out


# ---- broken copies: each is the true list with one thing spoilt, and has to be caught
def row(d, code):
    return next(r for r in d['rows'] if r['code'] == code)


def m(name):
    def dec(f):
        MUT.append((name, f)); return f
    return dec


MUT = []
m('a file that isn\'t there')(lambda d: row(d, 'G01').update(file1='EMLINES-9999.md'))
m('a quotation with one word changed')(lambda d: row(d, 'G05').update(quote1='how thick our plane is, on which "no lines at most" hangs'))
m('a row that the register hasn\'t')(lambda d: row(d, 'G04').update(rows='CLOSEs E9us'))
m('a premise that the register hasn\'t')(lambda d: row(d, 'G15').update(premises='FILL'))
m('a row that doesn\'t lean on LOADED told for it')(lambda d: row(d, 'G01').update(rows='OURS O3s E1us E1u G2'))
m('a row that leans on WORLD left out')(lambda d: row(d, 'G14').update(rows='OURS G1 G3 H2txs O3s B1 B3s B7 E1us E1u ARRIVALs'))
m('an item that isn\'t')(lambda d: row(d, 'G08').update(said='739 754 9755'))
m('M\'s words changed')(lambda d: row(d, 'G01').update(m_words='EM is my theory'))
m('M\'s words with no item')(lambda d: row(d, 'G12').update(said=''))
m('a question dropped from the table')(lambda d: d['rows'].remove(row(d, 'G21')))
m('a question dropped from the page')(lambda d: d.update(page=re.sub(r'(?m)^\| \*\*G15\*\*.*\n', '', d['page'])))
m('a verdict turned in the table')(lambda d: row(d, 'G11').update(faraday='part', law='closed lines'))
m('a verdict turned on the page')(lambda d: d.update(page=d['page'].replace('question three of the eleven | **in part** |', 'question three of the eleven | no |')))
m('a law named where none helps')(lambda d: row(d, 'G03').update(law='induction'))
m('a wrong count on the page')(lambda d: d.update(page=d['page'].replace('28 questions are open', '27 questions are open')))
m('nothing said of what is missing')(lambda d: row(d, 'G07').update(missing=''))
m('a line too wide')(lambda d: d.update(page=d['page'].replace('are worked in.\n', 'are worked in.\n' + 'x' * 122 + '\n')))
m('a last paragraph too long')(lambda d: d.update(page=d['page'] + 'and more words to read here\n'))
m('a question put to M at the end')(lambda d: d.update(page=d['page'].replace('are answered.\n', 'are answered?\n')))
m('an old text that stands nowhere')(lambda d: d.update(page=d['page'].replace('*[1038: as charge 18 to 25 ms', '*[1038: as charge 19 to 25 ms')))
m('the same code twice')(lambda d: row(d, 'G19').update(code='G18'))
m('light\'s push without the half')(lambda d: d['c'].update(mu0=2e-7 * math.pi))
m('the rule for a through-field off')(lambda d: d['c'].update(P=1.0))
m('one line taken as half')(lambda d: d['c'].update(line=d['c']['line'] / 2))
m('a fading twice as quick')(lambda d: d['c'].update(fade=1.57))
m('the spot ten times as wide')(lambda d: d['c'].update(spot=(1e-15, 3e-14)))
m('the strongest known field ten times as strong')(lambda d: d['c'].update(known=4.5e17))


def main(a):
    base = load()
    if '--mutants' in a:
        caught = 0
        for name, f in MUT:
            d = {k: (copy.deepcopy(v) if k in ('rows', 'c') else v) for k, v in base.items()}
            f(d)
            bad = [n for n, ok, _ in run(d) if not ok]
            caught += bool(bad)
            print(('caught ' if bad else 'MISSED '), name, '->', ' '.join(bad))
        print(f'{caught} of {len(MUT)} broken copies caught')
        return 0 if caught == len(MUT) else 1
    res = run(base)
    for n, ok, doc in res:
        print('ok  ' if ok else 'FAIL', n, doc)
    good = sum(ok for _, ok, _ in res)
    print(f'{good} of {len(res)} checks hold')
    return 0 if good == len(res) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
