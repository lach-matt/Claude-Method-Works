import sys, subprocess, resource, time
t = time.time()
rc = subprocess.call(sys.argv[1:])
r = resource.getrusage(resource.RUSAGE_CHILDREN)
print('TIME cpu_user %.1f cpu_sys %.1f wall %.0f maxrss_MB %.0f rc %d' % (r.ru_utime, r.ru_stime, time.time() - t, r.ru_maxrss / 1024, rc), flush=True)
sys.exit(rc)
