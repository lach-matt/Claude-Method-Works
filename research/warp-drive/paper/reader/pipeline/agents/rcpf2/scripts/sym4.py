"""R-WP-CPF2, check 7: the selftest's sym comparison (cmpT of cpfp.word_inputs against cpfq.fill) extended to words of
length <= 4 (m <= 3) on the selftest's own chart A point, with three controls: one non-canonical word of length 3 with
a wrong sign, one of length 4, and the outermost-letter sign rule.  usage: sym4.py OUT"""
import sys, os, json, time
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mut_tests.py')).read().split("if what in ('sign', 'all'):")[0]
     .replace("what = sys.argv[1] if len(sys.argv) > 1 else 'all'", "what = 'none'"))
import numpy as np, cpfp
T.TK.set_order(3)
res = {}
for side, c in (('A', (-0.0625, -0.3125, -0.5)),):
    t0 = time.process_time()
    bg, bx, C, V0, Fm, B0 = T._chart(side, c, 10, 6)
    cpfq.Plan._build = ORIG_BUILD; cpfq.Plan._cache.clear(); P0 = cpfq.Plan(4)
    WS = cpfp.WordSet(4)
    hF = cpfp.word_inputs(C, V0, Fm, B0, WS); t1 = time.process_time()
    hQ = cpfq.word_inputs_q(C, V0, Fm, B0, P0); t2 = time.process_time()
    def cmp(PL):
        w, ov = 0.0, True
        for A, Bc, r in zip(hF, hQ, (2, 3, 4)):
            d, o = T.cmpT(A, cpfq.fill(Bc, PL, r)); w = max(w, d); ov &= o
        return w, ov
    r = dict(words=WS.n, cpu_frozen=t1 - t0, cpu_q=t2 - t1)
    r['true'] = cmp(P0)
    sg = P0.sg.copy()
    for ln in (3, 4):
        cand = [i for i in WS.bylen[ln] if P0.rep[i] != i and P0.sg[i, 3] < 0]
        P0.sg[cand[0], 3] *= -1
        r['flip_len%d' % ln] = dict(word=list(WS.words[cand[0]]), cmp=cmp(P0))
        P0.sg[...] = sg
    for i, w in enumerate(WS.words):                        # the outermost-letter rule
        P0.sg[i, 3:] = 1.0
        for L in list(w):
            if L:
                P0.sg[i, 3], P0.sg[i, 4] = CH.SGN[L - 1]; break
    r['outermost'] = dict(rows_changed=int(np.any(P0.sg != sg, axis=1).sum()), cmp=cmp(P0))
    P0.sg[...] = sg
    res[side] = r
    print(side, json.dumps(r), flush=True)
json.dump(res, open(sys.argv[1], 'w'), indent=1)
