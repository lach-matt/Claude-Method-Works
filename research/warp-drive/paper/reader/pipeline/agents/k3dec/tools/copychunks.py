# K3-DEC: copy complete p1A chunks (sha256 of the .npz equals its .sha256) into S/k3dec/p1Acopy/store/Lxx,
# plus the level plans (levels/Lxx.npz with its .sha256), config.json and chunks.log.  Read only on the source:
# files are opened for reading and nothing is written under S/wpdp.  Each copy is re-hashed after writing.
import hashlib, os, sys, glob, shutil
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
SRC = S + '/wpdp/runs/p1A'; DST = S + '/k3dec/p1Acopy'
def sha(b): return hashlib.sha256(b).hexdigest()
def cp_checked(f, dstdir):
    if not os.path.exists(f + '.sha256'): return 'nosha'
    data = open(f, 'rb').read(); exp = open(f + '.sha256').read().split()[0]
    if sha(data) != exp: return 'incomplete'
    os.makedirs(dstdir, exist_ok=True); b = os.path.basename(f)
    if os.path.exists(os.path.join(dstdir, b)) and sha(open(os.path.join(dstdir, b), 'rb').read()) == exp:
        return 'have'
    open(os.path.join(dstdir, b), 'wb').write(data); open(os.path.join(dstdir, b + '.sha256'), 'w').write(open(f + '.sha256').read())
    return 'ok' if sha(open(os.path.join(dstdir, b), 'rb').read()) == exp else 'mismatch'
cnt = {}
for f in sorted(glob.glob(SRC + '/levels/L??.npz')):
    r = cp_checked(f, DST + '/levels'); cnt['level ' + r] = cnt.get('level ' + r, 0) + 1
for d in sorted(glob.glob(SRC + '/store/L??')):
    for f in sorted(glob.glob(d + '/c?????.npz')):
        r = cp_checked(f, DST + '/store/' + os.path.basename(d)); cnt[os.path.basename(d) + ' ' + r] = cnt.get(os.path.basename(d) + ' ' + r, 0) + 1
for n in ('config.json', 'chunks.log', 'refine.log', 'DONE.json'):
    if os.path.exists(SRC + '/' + n): shutil.copyfile(SRC + '/' + n, DST + '/' + n)
print(cnt)
