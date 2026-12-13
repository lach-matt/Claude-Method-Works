import sys, json, importlib.util
def labels(d):
    sys.path.insert(0, d)
    spec = importlib.util.spec_from_file_location('asm_'+str(abs(hash(d))), d + '/assemble.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    n, l, p = m.number(m.load())
    sys.path.pop(0)
    return l, p
a, pa = labels(sys.argv[1]); b, pb = labels(sys.argv[2])
print('problems', pa, pb, 'labels', len(a), len(b))
ch = sorted((k for k in a if k in b and a[k] != b[k]), key=lambda k: str(b[k]))
import collections
kinds = collections.Counter(k.split(':')[0] for k in ch)
print('changed', len(ch), dict(kinds))
for k in ch: print(k, a[k], '->', b[k])
print('new:', sorted(((k, b[k]) for k in b if k not in a), key=lambda x: str(x[1])))
print('gone:', [k for k in a if k not in b])
