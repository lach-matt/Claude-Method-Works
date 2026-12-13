#!/usr/bin/env python3
"""R-WPH: run a child, poll VmHWM every 0.5 s, kill it above CAP MB; print user+sys CPU-seconds and peak memory to stderr.
Usage: cpu.py CAP_MB cmd args..."""
import os, resource, subprocess, sys, time
cap = int(sys.argv[1]); cmd = sys.argv[2:]
t0 = time.time(); p = subprocess.Popen(cmd); hwm = 0; killed = False
while p.poll() is None:
    try:
        for ln in open('/proc/%d/status' % p.pid):
            if ln.startswith('VmHWM'):
                hwm = max(hwm, int(ln.split()[1]) // 1024)
    except OSError:
        pass
    if hwm > cap:
        p.kill(); killed = True
    time.sleep(0.5)
ru = resource.getrusage(resource.RUSAGE_CHILDREN)
sys.stderr.write('[cpu] rc %s user %.2f sys %.2f cpu %.2f s; maxrss %d MB; VmHWM polled %d MB; wall %.1f s%s\n'
                 % (p.returncode, ru.ru_utime, ru.ru_stime, ru.ru_utime + ru.ru_stime, ru.ru_maxrss // 1024, hwm,
                    time.time() - t0, ' KILLED' if killed else ''))
sys.exit(p.returncode)
