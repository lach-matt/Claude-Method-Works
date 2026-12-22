import sys, os
sys.argv = ['mut_tests.py', 'none']
exec(open(sys.argv_path if False else '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rcpf2/scripts/mut_tests.py').read().split("if what in ('sign', 'all'):")[0])
import numpy as np
cpfq.Plan._cache.clear(); P0 = cpfq.Plan(2); s0 = P0.sg.copy()
cpfq.Plan._build = build_outermost; cpfq.Plan._cache.clear(); P1 = cpfq.Plan(2); s1 = P1.sg.copy()
print('rows differing', int(np.any(s0 != s1, axis=1).sum()))
w = P1.WS.words
print([(w[i], s0[i].tolist(), s1[i].tolist()) for i in np.nonzero(np.any(s0 != s1, axis=1))[0][:3]])
