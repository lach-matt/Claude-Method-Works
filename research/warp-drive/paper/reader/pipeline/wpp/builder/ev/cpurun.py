"""run a command, then write its children's CPU seconds (user, sys), wall seconds and peak RSS to the file argv[1]"""
import resource, subprocess, sys, time
t0 = time.time(); rc = subprocess.call(sys.argv[2:]); w = time.time() - t0
r = resource.getrusage(resource.RUSAGE_CHILDREN)
open(sys.argv[1], 'w').write('rc %d cpu_user %.2f cpu_sys %.2f wall %.1f maxrss_MB %.0f\n' % (rc, r.ru_utime, r.ru_stime, w, r.ru_maxrss / 1024))
sys.exit(rc)
