#!/usr/bin/env python3
"""Run a command, then print CPU seconds and peak RSS (VmHWM of the child, via getrusage)."""
import subprocess, sys, resource, time
t = time.time()
r = subprocess.call(sys.argv[1:])
ru = resource.getrusage(resource.RUSAGE_CHILDREN)
print('rusage: exit %d cpu_user %.1f s cpu_sys %.1f s maxrss %.0f MB wall %.1f s' % (r, ru.ru_utime, ru.ru_stime, ru.ru_maxrss/1024, time.time()-t), flush=True)
sys.exit(r)
