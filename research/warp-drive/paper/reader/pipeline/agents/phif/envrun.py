"""PHI-F: run a script with environment settings made before anything is imported.
usage: envrun.py KEY=VAL [KEY=VAL ...] -- script.py args..."""
import os, sys, runpy
a = sys.argv[1:]
k = a.index('--')
for kv in a[:k]:
    key, val = kv.split('=', 1)
    os.environ[key] = val
print('env:', ' '.join(a[:k]), flush=True)
sys.argv = a[k + 1:]
runpy.run_path(sys.argv[0], run_name='__main__')
