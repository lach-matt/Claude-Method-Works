"""R-WP-CPF2, check 7: in-process mutations of the code under test (no file is changed), each followed by the selftest
function that should catch it.  usage: mut_tests.py [sign|cover|all]"""
import sys, os, json, copy
CODE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'code')
for p in (os.path.join(CODE, 'eng'), CODE):
    sys.path.insert(0, p)
import numpy as np
import cpfself2 as T
import cpfq, cpfsplit, cpfp, che as CH

what = sys.argv[1] if len(sys.argv) > 1 else 'all'
out = {}
ORIG_BUILD = cpfq.Plan._build


def build_outermost(self, kmax):
    """mutation 1: the sign taken from the OUTERMOST non-T letter instead of the innermost (che.canon's order)"""
    ORIG_BUILD(self, kmax)
    for i, w in enumerate(self.WS.words):
        if not w:
            continue
        self.sg[i, 3:] = 1.0
        for L in list(w[:-1]) + [w[-1]]:
            if L:
                self.sg[i, 3], self.sg[i, 4] = CH.SGN[L - 1]
                break


def build_flip_one(length):
    def b(self, kmax):
        ORIG_BUILD(self, kmax)
        # the first non-canonical word of that length whose d has a -1 on index 3: flip index 3's sign
        cand = [i for i in self.WS.bylen.get(length, []) if self.rep[i] != i and self.sg[i, 3] < 0]
        if cand:
            self.sg[cand[0], 3] *= -1
            b.word = self.WS.words[cand[0]]
    return b


def run_sym(tag):
    T.RES.clear()
    cpfq.Plan._cache.clear()
    T.t_sym_lanes_route()
    out[tag] = {k: v for k, v in T.RES.items() if k.startswith(('sym', 'route'))}
    print(tag, json.dumps(out[tag]), flush=True)


if what in ('sign', 'all'):
    cpfq.Plan._build = build_outermost
    run_sym('outermost_letter')
    for ln in (2, 3, 4):
        f = build_flip_one(ln)
        cpfq.Plan._build = f
        run_sym('flip_one_word_len%d' % ln)
        out['flip_one_word_len%d' % ln]['word'] = list(getattr(f, 'word', ()))
    cpfq.Plan._build = ORIG_BUILD
    cpfq.Plan._cache.clear()

if what in ('cover', 'all'):
    od, ou = cpfsplit._down, cpfsplit._up
    # mutation 2: the breakpoints rounded to nearest (no outward rounding)
    cpfsplit._down = lambda q: float(q); cpfsplit._up = lambda q: float(q)
    T.RES.clear(); T.t_cover(); out['nearest_rounding'] = dict(T.RES)
    # mutation 3: rounded inward (lower end up, upper end down)
    dn, up = ou, od                                     # lower end rounded up, upper end down
    cpfsplit._down, cpfsplit._up = dn, up
    try:
        T.RES.clear(); T.t_cover(); out['inward_rounding'] = dict(T.RES)
    except AssertionError as e:
        out['inward_rounding'] = dict(assertion=str(e) or 'edges asserts its ends')
    cpfsplit._down, cpfsplit._up = od, ou
    print(json.dumps({k: out[k] for k in ('nearest_rounding', 'inward_rounding')}), flush=True)

json.dump(out, open(os.path.join(os.path.dirname(CODE), 'res', 'mut_tests_%s.json' % what), 'w'), indent=1)
