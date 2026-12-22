"""WPE-K job runner (a copy of S/wpe/jr.py writing wpek/jobs.log; also checks free -m > 4000 MB before starting): run one command, poll its VmHWM/VmRSS every second, kill it (by its own PID) if the resident size passes
LIMIT_MB (default 2400), and append 'tag rc cpu_s wall VmHWM_MB' to wpe/jobs.log.  usage: jr.py TAG [--log FILE] -- CMD ARGS...
The command inherits the environment (single-threaded BLAS is set here as well)."""
import sys; sys.dont_write_bytecode = True
import os, time, resource, subprocess
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
LIMIT = int(os.environ.get('LIMIT_MB', '2400'))
a = sys.argv[1:]; tag = a[0]; logf = None
if a[1] == '--log':
    logf = a[2]; a = a[3:]
else:
    a = a[1:]
assert a[0] == '--'; cmd = a[1:]
av = int(open('/proc/meminfo').read().split('MemAvailable:')[1].split()[0]) // 1024
if av <= 4000:
    print('available %d MB <= 4000: not starting %s' % (av, tag), flush=True); sys.exit(3)
env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
out = open(logf, 'a') if logf else None
t = time.time(); r0 = resource.getrusage(resource.RUSAGE_CHILDREN)
p = subprocess.Popen(['nice', '-n', '19'] + cmd, env=env, stdout=out or None, stderr=subprocess.STDOUT if out else None)
hw = 0; killed = False
while p.poll() is None:
    try:
        st = open('/proc/%d/status' % p.pid).read().split('\n')
        h = int([l for l in st if l.startswith('VmHWM')][0].split()[1]) // 1024
        rss = int([l for l in st if l.startswith('VmRSS')][0].split()[1]) // 1024
        hw = max(hw, h)
        if rss > LIMIT and not killed:
            p.kill(); killed = True
    except Exception:
        pass
    time.sleep(1)
r = resource.getrusage(resource.RUSAGE_CHILDREN)
cpu = r.ru_utime + r.ru_stime - r0.ru_utime - r0.ru_stime
line = '%s %s rc %d cpu_s %.1f wall %.0f VmHWM_MB %d maxrss_children_MB %d%s\n' % (time.strftime('%m-%d %H:%M:%S'), tag, p.returncode, cpu, time.time() - t, hw, r.ru_maxrss // 1024,
                                                         ' KILLED(rss>%d)' % LIMIT if killed else '')
open(S + '/rwpek/code/jobs.log', 'a').write(line)
print(line, end='', flush=True)
sys.exit(p.returncode)
