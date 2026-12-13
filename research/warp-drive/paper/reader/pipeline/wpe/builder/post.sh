#!/bin/sh
# WPE: after the B0 dumps: step-3 margins, light coupling decomposition, R1 build, the u-control; sequential, one job.
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
A=$(free -m | awk 'NR==2{print $7}'); [ "$A" -gt 4000 ] || { echo "avail $A MB: not starting"; exit 3; }
cd $S/wpe/m || exit 1
python3 -c "
import resource, subprocess, sys, time, os
def run(tag, cmd, env=None):
    import os
    e = dict(os.environ); e.update(env or {})
    t = time.time(); r0 = resource.getrusage(resource.RUSAGE_CHILDREN)
    p = subprocess.Popen(cmd, env=e); hw = 0
    while p.poll() is None:
        try:
            hw = max(hw, int([l for l in open('/proc/%d/status' % p.pid) if l.startswith('VmHWM')][0].split()[1]) // 1024)
        except Exception: pass
        time.sleep(2)
    r = resource.getrusage(resource.RUSAGE_CHILDREN)
    open('$S/wpe/post_cpu.log', 'a').write('%s rc %d cpu_s %.1f wall %.0f VmHWM_MB %d\n' % (tag, p.returncode, r.ru_utime + r.ru_stime - r0.ru_utime - r0.ru_stime, time.time() - t, hw))
for c in ['1A'] + sys.argv[1:]:
    run('margins ' + c, ['python3', 'margins.py', c])
for c in sys.argv[1:]:
    run('build_r1 ' + c, ['python3', '$S/wpe/r1/build_r1.py', c])
run('ucheck', ['python3', '$S/wpe/r1/ucheck.py', '1A'] + sys.argv[1:])
if os.environ.get('WPE_CDECOMP') == '1':
    for c in sys.argv[1:]:
        run('cdecomp-light ' + c, ['python3', 'cdecomp.py', c], {'CD_LIGHT': '1'})
" "$@"
echo "$(date +%T) post done $*" >> $S/wpe/post_cpu.log
