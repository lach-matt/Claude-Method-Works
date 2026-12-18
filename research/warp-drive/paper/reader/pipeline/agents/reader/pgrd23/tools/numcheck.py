import sys, os, json, subprocess
code = r'''
import sys, json
sys.path.insert(0, '.')
import assemble as a
n, l, p = a.number(a.load())
def conv(x):
    if isinstance(x, dict): return {str(k): str(v) for k, v in x.items()}
    return [str(v) for v in x]
print(json.dumps({'n_type': type(n).__name__, 'l_type': type(l).__name__, 'l': conv(l)}))
'''
def get(root):
    out = subprocess.run([sys.executable, '-c', code], cwd=root, capture_output=True, text=True, check=True).stdout
    return json.loads(out)
A = get(sys.argv[1]); B = get(sys.argv[2])
print(A['n_type'], A['l_type'])
la, lb = A['l'], B['l']
if isinstance(la, dict):
    changed = [k for k in la if k in lb and la[k] != lb[k]]
    missing = [k for k in la if k not in lb]
    new = [k for k in lb if k not in la]
    print('old', len(la), 'new', len(lb), 'changed', len(changed), 'missing', len(missing), 'added', len(new))
    print('added:', sorted(new))
    print('sample new numbers:', {k: lb[k] for k in sorted(new)[:20]})
    print('neighbours:', {k: lb.get(k) for k in ('rem:tl5-hfa-what', 'thm:tl5-hfa', 'sec:tl5-hfj', 'lem:tl5-hfj-face', 'lem:tl5-hfj-conv', 'eq:tl5-hfj-conv', 'def:tl5-hfj-constants', 'eq:tl5-hfj-constants', 'thm:tl5-hfj4', 'eq:tl5-hfj-closing4', 'thm:tl5-hfj', 'eq:tl5-hfj-closing', 'rem:tl5-hfj-what')})
else:
    print(len(la), len(lb))
