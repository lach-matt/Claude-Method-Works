import resource, runpy, sys, time
sys.argv = sys.argv[1:]
import os
sys.path[0] = os.path.dirname(os.path.abspath(sys.argv[0]))
t0 = time.time()
try:
    runpy.run_path(sys.argv[0], run_name='__main__')
finally:
    r = resource.getrusage(resource.RUSAGE_SELF)
    print('RUSAGE cpu %.1f s wall %.1f s maxrss %.0f MB' % (r.ru_utime + r.ru_stime, time.time() - t0, r.ru_maxrss / 1024), file=sys.stderr, flush=True)
