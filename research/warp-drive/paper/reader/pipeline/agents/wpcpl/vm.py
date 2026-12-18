"""run a python script (argv[1:]) in this process and print VmHWM and CPU-s at exit, keeping its exit code"""
import sys, runpy, atexit, time, os
def rep():
    hw = [l.split()[1] for l in open('/proc/self/status') if l.startswith('VmHWM')][0]
    sys.stdout.write('[vm] VmHWM %s kB, CPU %.1f s\n' % (hw, time.process_time())); sys.stdout.flush()
atexit.register(rep)
sys.argv = sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
runpy.run_path(sys.argv[0], run_name='__main__')
