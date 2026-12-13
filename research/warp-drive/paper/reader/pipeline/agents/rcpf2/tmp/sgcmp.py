import sys, os
CODE = sys.argv[1]
for p in (os.path.join(CODE, 'eng'), CODE):
    sys.path.insert(0, p)
import numpy as np, cpfq, che as CH
for k in (2, 3, 4):
    P = cpfq.Plan(k); WS = P.WS
    alt = np.ones((WS.n, 2)); prod = np.ones((WS.n, 2))
    for i, w in enumerate(WS.words):
        for L in list(w):               # outermost first
            if L:
                alt[i] = CH.SGN[L - 1]; break
    d = np.nonzero(np.any(alt != P.sg[:, 3:], axis=1))[0]
    print('kmax', k, 'words', WS.n, 'noncanonical', int((P.rep != np.arange(WS.n)).sum()), 'outermost-first differs on', len(d),
          'of which non-canonical', int((P.rep[d] != d).sum()), 'examples', [WS.words[i] for i in d[:4]])
    print('   SGN', CH.SGN, 'letters seen', sorted(set(L for w in WS.words for L in w)))
