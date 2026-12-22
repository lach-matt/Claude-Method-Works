"""python3 chkV.py TAG [REFTAG REFDIR]: every rule key of TAG against the reference (default G0u's main _u): the largest absolute
difference over the numeric entries of each key's record, and the target of '1|-' (computed)."""
import json, os, sys, math
G0U = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0u'
tag = sys.argv[1]; rt = sys.argv[2] if len(sys.argv) > 2 else '_u'; rd = sys.argv[3] if len(sys.argv) > 3 else G0U
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
def flat(x):
    if isinstance(x, (int, float)) and not isinstance(x, bool): yield float(x)
    elif isinstance(x, (list, tuple)):
        for y in x: yield from flat(y)
    elif isinstance(x, dict):
        for k in sorted(x):
            if k != 'SFoi': yield from flat(x[k])
for N in (4, 6):
    for s, u, nm in CASES:
        fn = 'levelV_s%d_%d_%s%s.json' % (s, N, u, tag); fr = os.path.join(rd, 'levelV_s%d_%d_%s%s.json' % (s, N, u, rt))
        if not (os.path.exists(fn) and os.path.exists(fr)): print('L%d %s missing' % (N, nm)); continue
        A = json.load(open(fn))['%.2f' % float(u)]['rule']; B = json.load(open(fr))['%.2f' % float(u)]['rule']
        out = []
        for k in sorted(set(A) & set(B)):
            a, b = list(flat(A[k])), list(flat(B[k]))
            d = max(abs(x - y) for x, y in zip(a, b)) if len(a) == len(b) else float('nan')
            out.append((k, d))
        dmax = max(d for k, d in out)
        print('L%d %-7s target %.3f (ref %.3f): rule key 1|- largest difference %.3g; over all %d common keys %.3g (%s)' % (
            N, nm, A['1|-'][0], B['1|-'][0], dict(out)['1|-'], len(out), dmax, ', '.join('%s %.2g' % kd for kd in out if kd[1] > 0)))
