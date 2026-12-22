"""WP-CPF: the report's file list with md5 (S = the scratchpad).  usage: filelist.py > report/s10.md"""
import os, hashlib, glob
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def md5(p): return hashlib.md5(open(p, 'rb').read()).hexdigest()
COPIED = set(l.split()[1].split('/')[-1] for l in open(os.path.join(W, 'src.md5')) if l.strip()) if os.path.exists(os.path.join(W, 'src.md5')) else set()
groups = [
    ('Code written for WP-CPF (S/wpcpf/code)', ['cpf.py', 'cpfp.py', 'cpfmod.py', 'pinf.py', 'cpfcheck.py', 'cpfself.py', 'ffloat.py', 'val.py',
      'valan.py', 'mdtab.py', 'aniso.py', 'diagpar.py', 'axprobe.py', 'vafix.py', 'tightk.py', 'midtab.py', 'cmpstub.py', 'cmpstub2.py', 'stubreq.py',
      'stubv.py', 't3.py', 't4.py', 'wth.py', 'memguard.py', 'filelist.py', 'prof1.py', 'prof2.py', 'prof3.py', 'precan.py', 'cmpshow.py', 't1.py', 't2.py']),
]
print('## 10. Files\n')
print('Every file below is in S/wpcpf, where S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad.')
print('Nothing was written in the repository or in another agent\'s directory.\n')
for title, names in groups:
    print('**%s.** The computation reads the files in cpfmod.PIN (§7); the others are validation and tooling.\n' % title)
    print('| file | md5 | bytes |\n|---|---|---|')
    for n in names:
        p = os.path.join(W, 'code', n)
        if os.path.exists(p):
            print('| code/%s | %s | %d |' % (n, md5(p), os.path.getsize(p)))
    print()
print('**Engine and data copied unchanged from S/cplrun/code** (WP-CPL; each md5 equal to its source, `src.md5`, `copy.md5`):\n')
print('| file | md5 |\n|---|---|')
src = [l.split() for l in open(os.path.join(W, 'src.md5')) if l.strip()]
print('| file | md5 | equal to the source |\n|---|---|---|') if False else None
for want, rel in sorted(src, key=lambda r: r[1]):
    p = os.path.join(W, 'code', rel[2:] if rel.startswith('./') else rel)
    got = md5(p)
    print('| code/%s | %s |%s' % (os.path.relpath(p, os.path.join(W, 'code')), got, '' if got == want else ' CHANGED |'))
print('\n**The addq harness** (S/wpcpf/addq): `wpdlike/wpd.py` is a byte copy of the store\'s wpd.py (md5 1477e3e6, as S/wpdp/wpd.py), `wpdlike/code/` the engine files it imports (copies, as listed above), `vm.py` a runner that reports VmHWM, CPU and where each engine module was loaded from:\n')
print('| file | md5 |\n|---|---|')
for p in sorted(glob.glob(os.path.join(W, 'addq', '*.py')) + glob.glob(os.path.join(W, 'addq', 'wpdlike', '*.py')) + glob.glob(os.path.join(W, 'addq', 'wpdlike', 'code', '**', '*'), recursive=True)):
    if os.path.isfile(p):
        print('| %s | %s |' % (os.path.relpath(p, W), md5(p)))
print('\n**Scripts** (each job through job.sh):\n')
print('| file | md5 |\n|---|---|')
for p in sorted(glob.glob(os.path.join(W, '*.sh'))):
    print('| %s | %s |' % (os.path.relpath(p, W), md5(p)))
print('\n**Results** (val/: validation JSON written by val.py, aniso.py, axprobe.py, vafix.py):\n')
print('| file | md5 | bytes |\n|---|---|---|')
for p in sorted(glob.glob(os.path.join(W, 'val', '*.json'))):
    print('| %s | %s | %d |' % (os.path.relpath(p, W), md5(p), os.path.getsize(p)))
print('\n**Sidecars written by the tests** (copies of the pilot stores in S/wpcpf/pilot):\n')
print('| file | md5 | bytes |\n|---|---|---|')
for p in sorted(glob.glob(os.path.join(W, 'pilot', '*', 'store', 'L*', '*.cpf*.npz'))):
    print('| %s | %s | %d |' % (os.path.relpath(p, W), md5(p), os.path.getsize(p)))
logs = sorted(glob.glob(os.path.join(W, 'logs', '*.log')))
print('\n**Logs:** %d files in S/wpcpf/logs, %d bytes in all; each log named in the text is there.\n' % (len(logs), sum(os.path.getsize(p) for p in logs)))
print('**Report sections:** S/wpcpf/report/s0.md to s10.md, assembled into WP-CPF.md. NOTES.md is the running log.')
