"""mktail.py (R-WP-F1): the costs and files sections of the review, md5s measured now.  usage: python3 mktail.py COSTS.json OUT.md"""
import sys, os, json, hashlib, glob, re
R = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(sys.argv[1]))
md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
o = ['## Costs', '', 'CPU-s are user + sys of the job\'s children at nice 19 (cpurun), VmHWM their peak RSS. All jobs ran one at '
     'a time with `free -m` above 4,000 MB.', '', '| job | CPU-s | VmHWM | wall |', '|---|---|---|---|']
for r in C['rows']:
    o.append('| %s | %s | %s | %s |' % tuple(r))
tot, n = 0.0, 0
for f in glob.glob(os.path.join(R, 'out', 'logs', '*.log')) + glob.glob(os.path.join(R, 'prov_p1A2', 'logs', '*.log')):
    for l in open(f, errors='replace'):
        m = re.match(r'CPURUN rc \d+ cpu_user ([\d.]+) cpu_sys ([\d.]+)', l)
        if m: tot += float(m.group(1)) + float(m.group(2)); n += 1
o += ['', 'In all %d logged jobs, %.0f CPU-s (%.2f CPU-hours), plus the sub-second break checks run without the wrapper. '
      'My files take %s.' % (n, tot, tot / 3600, C['du']), '']
o += ['## Files', '', 'Under S/rwpf1/ unless a path says otherwise.', '', '| file | md5 | what |', '|---|---|---|']
for p, w in C['files']:
    fp = os.path.join(R, p)
    h = 'not pinned (I keep writing it)' if p == 'NOTES.md' else (md5(fp) if os.path.isfile(fp) else '(directory)')
    o.append('| %s | %s | %s |' % (p, h, w))
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('\n'.join(o))
