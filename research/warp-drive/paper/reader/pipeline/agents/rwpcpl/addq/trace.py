"""run a script (argv[1:]) as __main__ and, at exit, print which file every engine module was loaded from, VmHWM and CPU"""
import sys, runpy, atexit, time, os
NAMES = ('ball', 'tmk', 'bjet', 'cells', 'cells3', 'che', 'k3b', 'letters', 'tm', 'prodbg', 'elements', 'elemfile', 'phic', 'sources', 'jets', 'cpl', 'cplmod')
def rep():
    for n in NAMES:
        m = sys.modules.get(n)
        if m is not None:
            print('[trace] %-9s %s' % (n, getattr(m, '__file__', '?')))
    hw = [l.split()[1] for l in open('/proc/self/status') if l.startswith('VmHWM')][0]
    print('[trace] VmHWM %s kB, CPU %.1f s' % (hw, time.process_time())); sys.stdout.flush()
atexit.register(rep)
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name='__main__')
