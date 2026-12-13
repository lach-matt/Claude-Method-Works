import importlib.util, sys
def labels(d):
    spec = importlib.util.spec_from_file_location('asm_' + str(abs(hash(d))), d + '/assemble.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    out, lab, prob = m.number(m.load())
    return lab
a = labels(sys.argv[1]); b = labels(sys.argv[2])
ch = [k for k in a if a[k] != b.get(k)]
print('changed', len(ch))
import collections
g = collections.OrderedDict()
for k in ch: print(k, a[k], '->', b[k])
