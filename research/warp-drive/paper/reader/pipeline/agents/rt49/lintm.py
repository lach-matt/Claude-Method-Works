import importlib.util
spec=importlib.util.spec_from_file_location('lint','/home/user/Claude-Method-Works/research/warp-drive/paper/reader/lint.py')
l=importlib.util.module_from_spec(spec); spec.loader.exec_module(l)
t=open('merged/PAPER.md').read()
hits=l.scan_text('PAPER.md',t,assembled=True)
import collections
c=collections.Counter(w for _,w,_ in hits); print(c)
for i,w,ln in hits:
    if 'wrapped' in w or 'longer' in w or 'Exceptional' in ln or 't49' in ln: print(i,w,ln)
