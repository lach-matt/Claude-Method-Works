"""why the selftest's sym check passes the outermost-letter sign rule: per word, |X[w]| and the change the wrong sign makes"""
import sys, os
exec(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rcpf2/scripts/mut_tests.py').read().split("if what in ('sign', 'all'):")[0].replace("what = sys.argv[1] if len(sys.argv) > 1 else 'all'", "what = 'none'"))
import numpy as np, cpfp
T.TK.set_order(3)
for side, c in (('A', (-0.0625, -0.3125, -0.5)), ('B', (-0.0625, -0.3125, 0.5))):
    bg, bx, C, V0, Fm, B0 = T._chart(side, c, 10, 5)
    cpfq.Plan._build = ORIG_BUILD; cpfq.Plan._cache.clear(); P0 = cpfq.Plan(2)
    WS = cpfp.WordSet(2)
    hF = cpfp.word_inputs(C, V0, Fm, B0, WS)
    hQ = cpfq.word_inputs_q(C, V0, Fm, B0, P0)
    s0 = P0.sg.copy()
    cpfq.Plan._build = build_outermost; cpfq.Plan._cache.clear(); P1 = cpfq.Plan(2)
    rows = np.nonzero(np.any(s0 != P1.sg, axis=1))[0]
    for A, Bc, r in zip(hF, hQ, (2, 3, 4)):
        X1 = cpfq.fill(Bc, P1, r)
        sc = np.abs(A.c[0]).max()
        per = [(WS.words[i], float(np.abs(A.c[0][i]).max() / sc), float(np.abs(A.c[0][i] - X1.c[0][i]).max() / sc),
                float(np.abs(A.c).max(axis=0)[i].max() / np.abs(A.c).max())) for i in rows]
        print(side, 'rank', r, 'global max |c0|', '%.3e' % sc, 'affected words: (word, max|c0| rel, change rel, max|c any| rel)')
        print('   ', [(w, '%.1e' % a, '%.1e' % b, '%.1e' % cc) for w, a, b, cc in per])
