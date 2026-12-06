# R-PREFLIGHT: assemble the review from its parts. usage: python3 assemble.py OUT
import sys, os, hashlib
D = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: open(os.path.join(D, n), encoding='utf-8').read()
h = rd('part_head.md').replace('@@VERDICT@@', rd('part_verdict.md').strip()).replace('@@FINDINGS@@', rd('part_findings.md').strip())
fx = hashlib.md5(open(os.path.join(D, 'PREFLIGHT.fixed.md'), 'rb').read()).hexdigest()
m8 = lambda p: hashlib.md5(open(os.path.join(D, p), 'rb').read()).hexdigest()[:8]
recs = ['run/levelV_s1_4_-2.0_vq_dDK_RC7p.json', 'run/levelV_s1_4_-2.0_vq_dDK_RR5.json', 'run/levelV_s1_4_-2.0_vq_dDK_RC7cr.json', 'run/levelV_s1_4_-1.1_vq_dDK_RC7s.json']
files = rd('part_files.md').replace('@@MD5S@@', 'md5s: PREFLIGHT.fixed.md %s; PREFLIGHT.orig.md 34f3da35; levelM_pf7c.py %s; %s.' % (fx[:8], m8('run/levelM_pf7c.py'), '; '.join('%s %s' % (r.split('/')[-1], m8(r)) for r in recs)))
body = '\n\n'.join(x.strip() for x in [h, '# The checks', rd('part_item1.md'), rd('part_item2.md'), rd('part_item3.md'), rd('part_item4.md'), rd('part_item5.md'), rd('part_item6.md'), files]) + '\n'
assert '@@' not in body and 'RESULT_' not in body, [l for l in body.splitlines() if '@@' in l or 'RESULT_' in l][:5]
open(sys.argv[1], 'w', encoding='utf-8').write(body)
print(sys.argv[1], hashlib.md5(body.encode()).hexdigest(), len(body.splitlines()), 'lines; fixed copy', fx)
