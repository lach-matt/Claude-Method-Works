"""R-WP-L4: drive one run sequentially (one worker, wid given) with a given wpd.py until DONE; print the job sequence."""
import subprocess, sys, os, shutil
wpd, run, wid = sys.argv[1], sys.argv[2], sys.argv[3]
extra = sys.argv[4:]
seq = []
for it in range(400):
    nx = subprocess.run(['python3', wpd, 'next', run, wid], capture_output=True, text=True).stdout.split()
    seq.append(' '.join(nx))
    if not nx or nx[0] in ('DONE', 'WAIT'):
        break
    k = nx[0]
    if k == 'WORK':
        cl = os.path.join(run, 'claims', 'L%02d/c%05d' % (int(nx[1]), int(nx[2])))
        r = subprocess.run(['python3', wpd, 'work', run, nx[1], nx[2]], capture_output=True, text=True)
    elif k == 'REFINE':
        cl = os.path.join(run, 'claims', 'refine_L%02d' % int(nx[1]))
        r = subprocess.run(['python3', wpd, 'refine', run, nx[1]], capture_output=True, text=True)
    elif k == 'L4':
        cl = os.path.join(run, 'claims', 'l4_L%02d/c%05d' % (int(nx[1]), int(nx[2])))
        r = subprocess.run(['python3', wpd, 'l4', run, nx[1], nx[2]], capture_output=True, text=True)
    else:
        print('unexpected', nx); break
    if r.returncode:
        print('FAILED', nx, r.stdout[-500:], r.stderr[-1500:]); break
    shutil.rmtree(cl)
print('jobs %d: %s' % (len(seq), ' | '.join(seq)))
