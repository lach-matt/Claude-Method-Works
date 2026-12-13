"""WP-PROV2 item 2: G through the provider (out/pass_0/G.json) against WP-PROV's adopted G store run, whose output is
the JSON block printed in S/wpprov/logs/g_store_p1A.log (output_sha256 88e84cfd of that log, WP-PROV's G.digests.json).
Every numeric leaf both carry is compared exactly (timings, memory and cache counters left out).  Read only.
usage: cmpg.py [G.json]"""
import json, sys, hashlib
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/tools')
from cmp2c import leaves, SKIP
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
LOG = S + '/wpprov/logs/g_store_p1A.log'
new_fn = sys.argv[1] if len(sys.argv) > 1 else S + '/wpprov2/prov_p1A2/out/pass_0/G.json'
raw = open(LOG, 'rb').read()
print('adopted log sha256', hashlib.sha256(raw).hexdigest()[:16], '(WP-PROV G.digests.json: 88e84cfdd59e8846)')
lines = raw.decode().split('\n')
i0 = next(i for i, l in enumerate(lines) if l == '{'); i1 = next(i for i in range(i0, len(lines)) if lines[i] == '}')
ref = json.loads('\n'.join(lines[i0:i1 + 1]))
new = json.load(open(new_fn))
A = dict(leaves(new)); B = dict(leaves(ref))
keys = sorted(k for k in set(A) & set(B) if not any(x in k for x in SKIP))
diff = [k for k in keys if not (A[k] == B[k] or (A[k] != A[k] and B[k] != B[k]))]
for k in ('steps.-1.wpp.SF_o', 'steps.-1.wpp.SF_i', 'steps.-1.ref.SF_o', 'steps.-1.ref.SF_i'):
    kk = k.replace('-1', str(len(new['steps']) - 1))
    kr = k.replace('-1', str(len(ref['steps']) - 1))
    a, b = A.get(kk), B.get(kr)
    print('%-22s new %r (%s)  adopted %r  %s' % (k, a, float.hex(a) if a is not None else '-', b,
          'BIT FOR BIT' if a == b else 'DIFFER'))
only_new = sorted(set(A) - set(B)); only_ref = sorted(set(B) - set(A))
print('numeric leaves compared %d, differ %d; only in new %d (e.g. %s); only in adopted %d (e.g. %s)' % (
    len(keys), len(diff), len(only_new), only_new[:3], len(only_ref), only_ref[:3]))
for k in diff[:10]:
    print('  DIFF', k, A[k], B[k])
print('s1_used:', json.dumps(new.get('s1_used'))[:400])
sys.exit(1 if diff else 0)
