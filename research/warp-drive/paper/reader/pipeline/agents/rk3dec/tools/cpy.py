# R-K3-DEC: copy complete p1A files (sha256 of the file equals the first field of its .sha256) into S/rk3dec/copy.
# Read only on the source.  Each copy is re-hashed after writing; incomplete files are skipped and counted.
import hashlib, os, glob, sys, shutil
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
SRC = S + '/wpdp/runs/p1A'; DST = S + '/rk3dec/copy'
def h(b): return hashlib.sha256(b).hexdigest()
res = {}
def cp(f, rel):
    if not os.path.exists(f + '.sha256'): k = 'nosha'
    else:
        b = open(f, 'rb').read(); e = open(f + '.sha256').read().split()[0]
        if h(b) != e: k = 'incomplete'
        else:
            d = os.path.join(DST, rel); os.makedirs(os.path.dirname(d), exist_ok=True)
            open(d, 'wb').write(b); open(d + '.sha256', 'w').write(open(f + '.sha256').read())
            k = 'ok' if h(open(d, 'rb').read()) == e else 'MISMATCH'
    res[k] = res.get(k, 0) + 1
    return k
for f in sorted(glob.glob(SRC + '/levels/L??.npz')): cp(f, 'levels/' + os.path.basename(f))
for f in sorted(glob.glob(SRC + '/store/L??/c?????.npz')): cp(f, 'store/' + f.split('/')[-2] + '/' + os.path.basename(f))
for f in sorted(glob.glob(SRC + '/store/gphi/*.npz')): cp(f, 'store/gphi/' + os.path.basename(f))
for n in ('config.json', 'chunks.log', 'refine.log', 'DONE.json'):
    if os.path.exists(SRC + '/' + n): shutil.copyfile(SRC + '/' + n, DST + '/' + n)
print(res)
