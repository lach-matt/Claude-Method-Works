"""WP-F2: run a command, then print its CPU seconds (user + sys) and peak RSS (getrusage of the child)."""
import sys, subprocess, resource, time
t = time.time()
rc = subprocess.call(sys.argv[1:])
r = resource.getrusage(resource.RUSAGE_CHILDREN)
print('JOBRUN rc=%d cpu_s=%.1f user_s=%.1f sys_s=%.1f maxrss_MB=%.0f wall_s=%.0f' % (rc, r.ru_utime + r.ru_stime, r.ru_utime, r.ru_stime, r.ru_maxrss / 1024.0, time.time() - t), flush=True)
sys.exit(rc)
