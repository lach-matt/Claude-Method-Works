import json, os, sys
P = sys.argv[1]
def ld(d, s, N, u, tag):
    fn = os.path.join(d, 'levelV_s%d_%d_%s_vq_dDK%s.json' % (s, N, u, tag))
    if not os.path.exists(fn): return None
    J = json.load(open(fn)); return J[list(J)[0]]
CASES = [(1, '-2.0'), (2, '-2.0'), (1, '-1.1'), (2, '-1.1')]
for N, tags in ((6, [('base', '_w5s'), ('scope', '_C'), ('scope', '_Z'), ('.', '_ZC')]),
                (4, [('base', '_w5s'), ('scope', '_C'), ('scope', '_Z'), ('scope', '_ZS'), ('scope', '_ZSC'), ('.', '_ZSY'), ('.', '_ZSC')])):
    for d, t in tags:
        row = []
        for s, u in CASES:
            J = ld(os.path.join(P, d), s, N, u, t)
            if J is None: row.append('      -       '); continue
            v = J['rule']['1|-']
            row.append('%.5f f%.3f r%.3f' % (v[0], v[1], v[2]))
        print('N%d %-6s %-5s' % (N, d, t), ' | '.join(row))
