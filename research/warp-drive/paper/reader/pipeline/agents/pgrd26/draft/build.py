"""Build P-GRD26.md: python3 build.py OUT CHL SECN CHLN MD5 -- the wrapped section, a blank line, the placement and comparison
(placeholders filled), items 1-4, and the crosswalk rows with the lines of OUT itself."""
import sys, subprocess, os
D = os.path.dirname(os.path.abspath(__file__))
out, chl, secn, chln, md5 = sys.argv[1:6]
def wrap(src, fills=None):
    t = open(os.path.join(D, src), encoding='utf-8').read()
    for k, v in (fills or {}).items():
        assert ('@@%s@@' % k) in t, k
        t = t.replace('@@%s@@' % k, v)
    assert '@@' not in t.replace('\n@@', '\n') if src == 'sec.src' else '@@' not in t, src
    tmp = os.path.join(D, '_w.src'); open(tmp, 'w', encoding='utf-8').write(t)
    r = subprocess.run([sys.executable, os.path.join(D, 'wrap.py'), tmp], capture_output=True, text=True, check=True).stdout
    os.remove(tmp); return r.rstrip('\n')
parts = [wrap('sec.src'), '',
         wrap('place.src', dict(CHL=chl, SECN=secn, CHLN=chln, MD5=md5)), '',
         wrap('items12.src'), wrap('item3.src'), wrap('item4.src'), '',
         '### Crosswalk rows', '']
body = '\n'.join(parts) + '\n'
open(out, 'w', encoding='utf-8').write(body)
rows = subprocess.run([sys.executable, os.path.join(D, 'xwalk.py'), out], capture_output=True, text=True, check=True).stdout
open(out, 'w', encoding='utf-8').write(body + rows)
L = open(out, encoding='utf-8').read().split('\n')
print(len(L) - 1, max(len(x) for x in L if not x.startswith('    ') or '\t' not in x))
