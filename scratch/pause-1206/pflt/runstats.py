# PREFLIGHT: run statistics from run/runs.done and k3scan/jobs.done (start/end pairs, rc, peak RSS, wall, avail at start)
import re, sys
def hms(t): h, m, s = map(int, t.split(':')); return 3600*h + 60*m + s
for fn in sys.argv[1:]:
    st = {}; out = []; av = []
    for ln in open(fn):
        m = re.match(r'(\d\d:\d\d:\d\d) started (\S+) (\S+) (\S+) (\S+)', ln)
        if m: st[(m.group(2), m.group(3), m.group(5))] = hms(m.group(1))
        a = re.search(r'avail (\d+) MB', ln)
        if a: av.append(int(a.group(1)))
        m = re.match(r'(\d\d:\d\d:\d\d) end (\S+) \S+ (\S+) q_dDK(\S*) rc (\S+) peakRSS_MB (\d+)', ln)
        if m:
            k = (m.group(2), m.group(3), m.group(4)); t0 = st.get(k)
            w = (hms(m.group(1)) - t0) % 86400 if t0 is not None else None
            out.append((k, m.group(5), int(m.group(6)), w))
    rcs = sorted(set(o[1] for o in out)); ws = [o[3] for o in out if o[3] is not None]
    print(fn.split('/')[-1], 'runs', len(out), 'rc', rcs, 'max RSS', max(o[2] for o in out),
          'max wall min %.1f' % (max(ws) / 60), 'total wall h %.2f' % (sum(ws) / 3600), 'min avail', min(av) if av else None)
