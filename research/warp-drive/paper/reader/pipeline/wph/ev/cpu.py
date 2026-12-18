#!/usr/bin/env python3
"""Run one command; append its CPU-seconds (user + sys of the child) and peak RSS to cpu.log. Usage: cpu.py LOG CMD..."""
import resource, subprocess, sys, time
log = sys.argv[1]; cmd = sys.argv[2:]
t = time.time(); rc = subprocess.call(cmd); r = resource.getrusage(resource.RUSAGE_CHILDREN)
open(log, 'a').write('%s rc %d cpu_s %.1f (user %.1f sys %.1f) maxrss_MB %.0f wall_s %.0f\n'
                     % (' '.join(cmd[-4:]), rc, r.ru_utime + r.ru_stime, r.ru_utime, r.ru_stime, r.ru_maxrss / 1024, time.time() - t))
sys.exit(rc)
