import re, importlib.util
P='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
spec=importlib.util.spec_from_file_location('asm',P+'assemble.py'); asm=importlib.util.module_from_spec(spec); spec.loader.exec_module(asm)
numbered,labels,p1=asm.number(asm.load())
cand='''many and are made first; d is then taken so large that the bounds and the continuity used below hold in them,
uniformly for h small: those of [[lem:iii-i8-2-6]] (b)–(c) and [[lem:s21-motions-at-b]], and the count of Step 0 of
the proof of [[lem:iii-i8-3-2]]. F_j → F in 𝒴(α) is meant as F_j → F in 𝒴 is in [[sec:iii-i7-4]], at the regularities
that d allows: the step of [[prop:iii-i8-4-1]] (ii) applies (ii) at the level below to forcings that converge only as
[[lem:iii-i8-2-6]] (c) allows for h_j → 0 in 𝒳^d.'''
open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/work/r2/n1cand.txt','w').write(cand)
bad=re.compile(r'(?i)\b(file|program|script|code|python|AI|model|agent|tool)\b')
for ln in cand.split('\n'):
    r=asm.REF_RX.sub(lambda m: labels[m.group(1)+':'+m.group(2)], ln)
    print(len(ln),len(r),bool(re.match(r'^(\+ |- |\* |> |#|=|\|)',ln)),'\\' in ln,bool(bad.search(ln)),'|',r)
# simulate: apply to chapter 40 lines 756-758 and check the old text there
C=open(P+'chapters/40-s21-parameters.md').read().split('\n')
for i in range(755,759): print(i, C[i-1])
