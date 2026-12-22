"""WPE-K: CPU-seconds by group, from jobs.log (jr.py lines) and ev/cpu.log, ev/cpu_failed_noceq.log.  usage: costs.py"""
import re, collections
W = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code'
G = collections.OrderedDict()
def grp(tag):
    for k, p in [('selftests', r'^t_'), ('pointwise programs (cand)', r'^cand_'), ('four-model scans (an7)', r'^an7_'),
                 ('adaptive covers (r2cover, vk)', r'^(cov_|vk_)'), ('R2 re-runs (r2check)', r'^r2_'), ('Kelley on uniform covers', r'^kel_'),
                 ('kappa sweep', r'^kap_'), ('WP-D budget (wpd)', r'^wpd_'), ('phi files and sign check', r'^(mkphi|chk_)')]:
        if re.match(p, tag):
            return k
    return 'other'
peak = collections.defaultdict(int)
for L in open(W + '/jobs.log'):
    m = re.match(r'^\S+ \S+ (\S+) rc (\S+) cpu_s ([\d.]+) wall (\d+) VmHWM_MB (\d+)', L)
    if m:
        g = grp(m.group(1)); G[g] = G.get(g, 0) + float(m.group(3)); peak[g] = max(peak[g], int(m.group(5)))
ev = 0; evf = 0; n = 0; pk = 0
for L in open(W + '/ev/cpu.log'):
    m = re.search(r'cpu_s ([\d.]+).*maxrss_MB (\d+)', L)
    if m:
        ev += float(m.group(1)); n += 1; pk = max(pk, int(m.group(2)))
for L in open(W + '/ev/cpu_failed_noceq.log'):
    m = re.search(r'cpu_s ([\d.]+)', L)
    if m:
        evf += float(m.group(1))
G['evaluator runs (%d)' % n] = ev; peak['evaluator runs (%d)' % n] = pk
G['evaluator, failed first attempt (no ceq.py)'] = evf
tot = 0
for k, v in G.items():
    print('%-45s %8.1f  peak %s MB' % (k, v, peak.get(k, '-'))); tot += v
print('%-45s %8.1f' % ('total (logged)', tot))
