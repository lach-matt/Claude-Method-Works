#!/usr/bin/env python3
"""run a command; print its CPU-s (user+sys of the children) and max RSS to stderr at the end"""
import sys, subprocess, resource, time
t0 = time.time()
r = subprocess.run(sys.argv[1:])
u = resource.getrusage(resource.RUSAGE_CHILDREN)
print('[cpujob] exit %d, wall %.1f s, cpu %.1f s (user %.1f, sys %.1f), maxrss %.0f MB' % (
    r.returncode, time.time() - t0, u.ru_utime + u.ru_stime, u.ru_utime, u.ru_stime, u.ru_maxrss / 1024), file=sys.stderr)
sys.exit(r.returncode)
