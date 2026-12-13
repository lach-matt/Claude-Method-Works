#!/usr/bin/env python3
"""Run one command; poll its VmHWM/VmRSS every 2 s (kill it, by its own PID, if VmRSS exceeds CAP_MB); append CPU-seconds
(user + sys of the child), peak VmHWM and ru_maxrss to LOG. Usage: cpu2.py LOG CAP_MB CMD..."""
import resource, subprocess, sys, time
log, cap = sys.argv[1], float(sys.argv[2]); cmd = sys.argv[3:]
t = time.time(); p = subprocess.Popen(cmd); hwm = 0.0; killed = False
def kb(field):
    try:
        for ln in open('/proc/%d/status' % p.pid):
            if ln.startswith(field): return float(ln.split()[1])
    except OSError: return None
    return None
while p.poll() is None:
    h, r = kb('VmHWM:'), kb('VmRSS:')
    if h: hwm = max(hwm, h / 1024)
    if r and r / 1024 > cap and not killed:
        p.kill(); killed = True
    time.sleep(2)
rc = p.returncode; u = resource.getrusage(resource.RUSAGE_CHILDREN)
open(log, 'a').write('%s rc %d cpu_s %.1f (user %.1f sys %.1f) VmHWM_MB %.0f maxrss_MB %.0f wall_s %.0f%s\n'
                     % (' '.join(cmd[-4:]), rc, u.ru_utime + u.ru_stime, u.ru_utime, u.ru_stime, hwm, u.ru_maxrss / 1024,
                        time.time() - t, ' KILLED(cap %.0f MB)' % cap if killed else ''))
sys.exit(rc)
