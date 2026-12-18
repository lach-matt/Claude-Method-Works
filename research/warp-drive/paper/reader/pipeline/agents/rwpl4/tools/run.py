import subprocess, sys, resource, time
t0 = time.time()
rc = subprocess.call(sys.argv[1:])
r = resource.getrusage(resource.RUSAGE_CHILDREN)
print('[run.py] rc %d cpu %.1f s (user %.1f sys %.1f) maxrss %d MB wall %.0f s' % (rc, r.ru_utime + r.ru_stime, r.ru_utime, r.ru_stime, r.ru_maxrss // 1024, time.time() - t0), flush=True)
sys.exit(rc)
