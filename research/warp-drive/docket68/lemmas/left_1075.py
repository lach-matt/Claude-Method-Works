"""Second reader: CHECK-LEFT-1075.md; its corrections are worked in. Item 1075: checks that LEFT-1075.tsv holds every item of its sources once, that LEFT-1075.md counts it rightly, and that
the letters stand where the register's rows ask for them. Reads only. --selftest (default), --mutants. Stdlib only."""
import collections, csv, html, io, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from sources_1075 import frozen, rd, cl
TSV, MD = (os.path.join(H, '..', f) for f in ('LEFT-1075.tsv', 'LEFT-1075.md'))
W, L2, EAS, ST, SRC = 'who settles it', 'second', 'would also settle or ease', 'stations', 'sources'
GIVENS = 'WORLD LAW ROOM GATHER LOADED THIN HEAVY GLOW TURN EDGE NOLOSS END PAIRS TAKER'.split()
NUM = {3: 'Three', 6: 'Six', 13: 'Thirteen', 7: 'seven', 4: 'four'}
TOK, SR, TOK_OLD = frozen()
ROWS = {r['row']: r for r in csv.DictReader(io.StringIO(rd('ROWS-998.tsv')), delimiter='\t')}
PREM = {r['name']: r for r in csv.DictReader(io.StringIO(rd('PREMISES-998.tsv')), delimiter='\t')}
RUL = rd('M-RULINGS-2026-10-03.md')
CHOICE = {'CUT', 'BLANK', 'BELL', 'CLASS', 'WEIGHT'}
def load(tsv, md): return list(csv.DictReader(io.StringIO(tsv), delimiter='\t')), md
def checks(tsv, md):
    R, md = load(tsv, md); E = {r['id']: r for r in R}; o = [r for r in R if r['standing'] == 'open']
    trip = [r for r in o if r['scope'] == 'trip']; flat = re.sub(r'\s+', ' ', md)
    c = collections.Counter(r[W] for r in o); ct = collections.Counter(r[W] for r in trip)
    got = collections.Counter(t for r in R for t in r[SRC].split()); own = {t: r['id'] for r in R for t in r[SRC].split()}
    n = lambda s: {int(x) for x in re.findall(r'\d', s)}
    def c01(): return set(got) == set(TOK) and max(got.values()) == 1 and len(E) == len(R)
    def c02(): return all(r[W] in list('PDSENTM') and r[L2] in [''] + list('PDSENTM') and r[W] != r[L2] and len(r['why']) > 8 and len(r['what would settle it']) > 3 for r in o)
    def c03():
        need = collections.defaultdict(set)
        for k, rs in SR.items():
            for x in rs:
                for p in ROWS[x]['premises'].split():
                    if p != '–': need[p].add(k)
        return len(need) > 15 and all(own['P:' + p] in ('CHOICES',) or need[p] <= n(E[own['P:' + p]][ST]) for p in need)
    def c04():
        N = {k for r in o if r[W] == 'N' for k in n(r[ST])}
        return N == {2, 4, 6, 7, 9} and 'Five hang on an N: 2 Supply, 4 Formation and 6 Holding on BEAR (by LOADED), 7 Crossing on HOLD and REACH, 9 Arrival on TAKER and HOLD' in flat \
            and all([r['id'] for r in o if r[W] == 'N' and k in n(r[ST])] == ['BEAR'] for k in (2, 4, 6))
    def c05():
        m = re.findall(r"(?m)^\| (the trip's own|beside it|\*\*all\*\*) \| (.*) \|$", md); k = 'DEPSTNM'; f = lambda C: [C[x] for x in k] + [sum(C.values())]
        cb = c - ct; want = [f(ct), f(cb), f(c)]
        return [[int(x.strip(' *')) for x in row.split('|')] for _, row in m] == want
    def c06():
        a = re.search(r'Of (\d+) open things (\d+) are the trip\'s own\. Of those (\d+) can be put to a desk or an ordinary laboratory and (\d+) are the device\'s engineering\. Beside them stand (\d+) sums on paper, (\d+) measurements .*? (\d+) things that .*?\*\*and (\d+) that no', flat)
        return bool(a) and [int(x) for x in a.groups()] == [len(o), len(trip), ct['D'], ct['E'], ct['P'], ct['S'], ct['T'], ct['N']]
    def c07():
        t = lambda s: sum(len(r[SRC].split()) for r in R if r['standing'] == s)
        return ('| **gathered** | **%d** |' % len(TOK)) in md and ('*Of the %d:* %d are merged into %d open things. %d are answered, %d belong' % (len(TOK), t('open'), len(o), t('answered'), t('older shape'))) in flat \
            and ('%d are doubts about one number on a page, %d are choices or follow, %d are closed.' % (t('a doubt on its page'), t('a choice'), t('closed'))) in flat
    def c08():
        g = re.search(r'\| source \| items.*?\| \*\*gathered', md, re.S).group(0)
        return sum(int(x) for l in g.splitlines()[2:-1] for x in re.findall(r'\d+', l.split('|')[2])) == len(TOK)
    def c09():
        lt = re.search(r"## 2\. The trip's own 38.*?\*\*Beside the trip", md, re.S).group(0); cur, seen = None, collections.defaultdict(set)
        for l in lt.splitlines():
            m = re.match(r'\| (?:\*\*([A-Z])\*\*, (\d+) )?\| (.*?) \|', l)
            if not m: continue
            if m.group(1): cur = m.group(1)
            if m.group(1) and int(m.group(2)) != ct[cur]: return False
            if cur: seen[cur] |= {x for x in re.findall(r'\b[A-Z][A-Z0-9]{2,}\b', m.group(3).split(':')[0] if ':' in m.group(3) else m.group(3)) if x in E}
        return all(seen[k] == {r['id'] for r in trip if r[W] == k} for k in 'NEDSTP')
    def c10():
        w = {g: E[own['P:' + g]][W] for g in GIVENS}
        return sum(PREM[g]['in the statement'] == 'yes' for g in PREM) == 14 and all(PREM[g]['in the statement'] == 'yes' for g in GIVENS) \
            and w == dict(WORLD='D', NOLOSS='D', GATHER='E', THIN='S', HEAVY='S', GLOW='S', END='S', LAW='T', ROOM='T', TURN='T', EDGE='T', TAKER='N', LOADED='N', PAIRS='P') \
            and E['FIELD'][W] == 'E' and E['HOLD'][W] == 'N' and 'D for WORLD and NOLOSS; E for GATHER; S for THIN, HEAVY, GLOW, END; T for LAW, ROOM, TURN, EDGE; N for TAKER' in flat
    def c11():
        e = sorted(((len(r[EAS].split()), r['id']) for r in o), reverse=True)
        return all(x in E and x != r['id'] for r in o for x in r[EAS].split()) and e[0] == (11, 'GATHER') and 'EDGE' not in E['GATHER'][EAS] and {x[1] for x in e[1:3]} == {'WORLD', 'HEAVY'} and e[1][0] == e[2][0] == 6 and e[3] == (4, 'HOLD') and not {'HOLD', 'REACH', 'TAKER'} & set(E['GATHER'][EAS].split())
    def c12():
        ms = [r for r in o if r[W] == 'M']; txt = ' '.join(r['what'] + r['what would settle it'] for r in o).lower()
        return [r['id'] for r in ms] == ['CHAIN877'] and bool(re.search(r'The chain of\s+877 is left', RUL)) and 'ties' not in txt.replace('tied', '') \
            and 'entanglement' in E['PAIRCOUNT']['why'] and 'M-ENTANGLEMENT-TIES-THE-PAIRS' in RUL and '1076 is set aside in this session' in E['TAKER']['why'] and PREM['TAKER']['general statement'].rstrip('.') in E['TAKER']['what'] \
            and E['TAKER']['amounts'] == '–'
    def c13():
        import math
        p = lambda a, b: round(math.log10(a / b) - .0001)
        ok = [p(1.06e19, 2.2e6), p(4.2e17, 2.2e6), p(3e-6, 4.2e-18), p(3e-6, 1.1e-16), p(2.2e44, 2.4e15), p(3.5e41, 2.4e15)] == [13, 11, 12, 10, 29, 26]
        ok &= [p(8.5e18, 3.62e8), p(2.7e17, 3.62e8), p(1.4e28, 103), p(5.2e-5, 7e-18), p(5.2e-5, 1.76e-16)] == [10, 9, 26, 13, 11] and p(4e19, 4.5e16) == p(6e19, 4.5e16) == 3
        t = flat; return ok and 'short by 13; 11 powers of ten in energy, 12; 10 in width, 29; 26 in power' in t and 'short by 10; 9 powers' in t and 'short by 26 powers' in t and 'to 52 µm, 13; 11 powers wider' in t and 'short by 6 to 7; 3 powers' in t
    def c14():
        ls = md.rstrip('\n').split('\n'); m = re.search(r'\*\*For M, in plain words\.\*\*(.*)$', md, re.S).group(1)
        q = [l for l in ls if not l.startswith('|')]
        return max(map(len, q)) <= 121 and len(q) <= 150 and len(m.split()) <= 150 and m.strip().startswith('No') and ls[1].startswith('Second reader: `CHECK-LEFT-1075.md`') and '**The answer. No.**' in md
    def c15():
        m = re.search(r'\*\*For M, in plain words\.\*\*(.*)$', flat).group(1)
        return all(x in m for x in (NUM[ct['D']] + ' desk experiments', 'five pieces of engineering', NUM[ct['N']] + ' things that nothing we know does', NUM[ct['P']] + ' sums', NUM[ct['S']] + ' things only the sky', NUM[ct['T']] + ' only the device')) and ct['E'] == 5
    def c16():
        bad = r'(?i)\b(dna|genome|ribosom\w*|protein\w*|cells?|flesh|living|tissue|tiles?|organism\w*)\b'
        return not re.search(bad, md) and not re.search(bad, tsv) and len(re.findall(r'(?m)^\| \d+ \| ', re.search(r'## 4\..*?## 5\.', md, re.S).group(0))) == 10
    def c17():
        ok = True
        for l in re.search(r'## A forecast.*', md, re.S).group(0).splitlines():
            m = re.match(r'\| `([\w.-]+)` \| (.*?) \| ', l)
            if m: ok &= TOK_OLD.get((m.group(1), m.group(2))) == '1'
        return ok
    return [(f.__name__, f) for f in (c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17)]
def run(tsv, md):
    bad = []
    for name, f in checks(tsv, md):
        try: ok = bool(f())
        except Exception: ok = False
        if not ok: bad.append(name)
    return bad
def row(tsv, i, a, b):
    L = tsv.split('\n'); k = [j for j, l in enumerate(L) if l.startswith(i + '\t')][0]; assert a in L[k], (i, a); L[k] = L[k].replace(a, b, 1); return '\n'.join(L)
if __name__ == '__main__':
    tsv, md = open(TSV, encoding='utf-8').read(), open(MD, encoding='utf-8').read()
    b = run(tsv, md); print('%d checks, failed: %s' % (len(checks(tsv, md)), b or 'none'))
    if '--mutants' in sys.argv:
        T = lambda i, x, y: (row(tsv, i, x, y), md)
        def P(x, y): assert x in md, x; return tsv, md.replace(x, y, 1)
        M = dict(
            a_premise_lost=T('THERE', 'P:THERE', ''), an_item_twice=T('LAW', 'CO2', 'CO2 CO3'), a_page_lost=T('DOUBTS', 'LS:PARTS-1058', ''),
            hold_as_engineering=T('HOLD', '\tN\tP\t', '\tE\tP\t'), taker_as_engineering=T('TAKER', '\tN\tT\t', '\tE\tT\t'), bear_as_engineering=T('BEAR', '\tN\tP\t', '\tE\tP\t'),
            turn_on_a_desk=T('TURN', '\tT\tN\t', '\tD\tN\t'), a_station_lost=T('GLOW', '2 4 6 7', '2 4 6'), letgo_as_engineering=T('LETGO', '\tP\tE\t', '\tE\tP\t'), gather_moved=T('GATHER', '\t3\t', '\t5\t'),
            an_easing_that_isnt=T('HOLD', 'REACH NEAR', 'REECH NEAR'), ties_open_again=T('PAIRCOUNT', 'How many pairs', 'What ties the pairs, and how many pairs'),
            asks_m_twice=T('STOCK', '\tT\tS\t', '\tM\tS\t'), taker_reworded=T('TAKER', 'as warm as its list tells', 'warm'), taker_with_amounts=T('TAKER', '\t–\t', '\t1,300 bits\t'),
            no_reason=T('SKYGRAV', 'a hint only (927)', '–'), wrong_total=P('| **all** | 7 |', '| **all** | 8 |'), wrong_gathered=P('**405**', '**406**'),
            a_yes=P('**The answer. No.**', '**The answer. Yes.**'), wrong_stations=P('Five hang on an N', 'Four hang on an N'), a_thing_left_out_of_2=P('PASS, THERE, REST', 'PASS, THERE'),
            powers_wrong=P('short by 26 powers', 'short by 16 powers'), too_long=P('**For M, in plain words.** No', '**For M, in plain words.** No ' + 'and ' * 40), a_word_left_out=P('| 10 | loose ends', '| loose ends'),
            source_miscounted=P('| 36 + 19 |', '| 36 + 18 |'), old_text_gone=P('| what ties so many | how', '| what ties too many | how'), m_told_wrong=P('Six things only', 'Five things only'))
        out = {k: run(*v) for k, v in M.items()}
        for k, v in out.items(): print('  %-24s %s' % (k, 'caught by ' + ' '.join(v) if v else 'NOT CAUGHT'))
        print('%d of %d broken copies caught' % (sum(bool(v) for v in out.values()), len(out))); b = b or [k for k, v in out.items() if not v]
    sys.exit(1 if b else 0)
