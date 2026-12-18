import sys, subprocess, resource, time
t0 = time.time()
rc = subprocess.call(sys.argv[1:])
r = resource.getrusage(resource.RUSAGE_CHILDREN)
print('RUSAGE rc=%d cpu_user=%.1f cpu_sys=%.1f maxrss_mb=%.0f wall=%.0f' % (rc, r.ru_utime, r.ru_stime, r.ru_maxrss / 1024, time.time() - t0), flush=True)
sys.exit(rc)
