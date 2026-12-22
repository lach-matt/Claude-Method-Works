"""run a command, then print its child CPU (user + sys) and peak RSS (ru_maxrss of the children, MB)"""
import sys, subprocess, resource, time
t = time.time(); rc = subprocess.call(sys.argv[1:])
r = resource.getrusage(resource.RUSAGE_CHILDREN)
print('CPURUN rc %d cpu_user %.1f cpu_sys %.1f wall %.1f maxrss_MB %.0f' % (rc, r.ru_utime, r.ru_stime, time.time() - t, r.ru_maxrss / 1024), flush=True)
sys.exit(rc)
