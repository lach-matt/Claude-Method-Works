"""run a script (argv[1:]) as __main__; at exit print where each engine module was loaded from, VmHWM and CPU-s"""
import sys, runpy, atexit, time, os
NAMES = ('ball', 'tmk', 'bjet', 'cells', 'cells3', 'che', 'letters', 'prodbg', 'elements', 'cpl', 'cpf', 'cpfp')
def rep():
    for n in NAMES:
        m = sys.modules.get(n)
        if m is not None:
            print('[vm] %-9s %s' % (n, getattr(m, '__file__', '?')))
    hw = [l.split()[1] for l in open('/proc/self/status') if l.startswith('VmHWM')][0]
    print('[vm] VmHWM %s kB, CPU %.1f s' % (hw, time.process_time())); sys.stdout.flush()
atexit.register(rep)
sys.argv = sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
runpy.run_path(sys.argv[0], run_name='__main__')
