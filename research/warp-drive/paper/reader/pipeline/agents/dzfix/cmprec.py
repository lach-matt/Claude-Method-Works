"""DZ-FIX: compare two levelV records leaf by leaf, and print the level-four targets (program's convention: one tenth is
the figure minus 1).  usage: cmprec.py A.json B.json [tol]"""
import json, sys, math
A, B = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
tol = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0


def flat(d, p=''):
    out = {}
    if isinstance(d, dict):
        for k, v in d.items():
            out.update(flat(v, p + '/' + str(k)))
    elif isinstance(d, list):
        for i, v in enumerate(d):
            out.update(flat(v, p + '[%d]' % i))
    else:
        out[p] = d
    return out


fa, fb = flat(A), flat(B)
common = sorted(set(fa) & set(fb)); onlyA = sorted(set(fa) - set(fb)); onlyB = sorted(set(fb) - set(fa))
diff = []
for k in common:
    a, b = fa[k], fb[k]
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        if a != b and not (math.isnan(a) and math.isnan(b) if isinstance(a, float) and isinstance(b, float) else False):
            if abs(a - b) > tol * max(abs(a), abs(b), 1e-300):
                diff.append((k, a, b))
    elif a != b:
        diff.append((k, a, b))
print('common leaves %d, differing %d (tol %g), only in A %d, only in B %d' % (len(common), len(diff), tol, len(onlyA), len(onlyB)))
for k, a, b in diff[:12]:
    print('  diff %s: %r | %r' % (k, a, b))
for k in onlyA[:5]: print('  only A', k)
for k in onlyB[:5]: print('  only B', k)
for nm, R in (('A', A), ('B', B)):
    r = R[list(R)[0]]['rule']['1|-']
    print('%s: mm %.5f f/10 %.5f rho/10 %.5f | th %g t1 %.4g t2 %g r %g sb %g mu %g split %g gap %.4f s1 %.4g x %g' %
          (nm, r[0], r[1] - 1, r[2] - 1, r[5], r[6], r[7], r[8], r[9], r[10], r[11], r[12], r[13], r[22]))
