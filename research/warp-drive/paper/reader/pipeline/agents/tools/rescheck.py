import sys, re, difflib
sys.path.insert(0, sys.argv[1])
import os
os.chdir(sys.argv[1])
import assemble
chs = assemble.load()
numbered, labels, p1 = assemble.number(chs)
REF = assemble.REF_RX
base=sys.argv[2]
BAD=re.compile(r"(\+ |- |\* |> |#|=|\|)")
tot=0
for (fname, src), (_, num) in zip(chs, numbered):
    bp=os.path.join(base,'chapters',fname)
    b=open(bp,encoding='utf-8').read().split('\n') if os.path.exists(bp) else []
    sm=difflib.SequenceMatcher(None,b,src,autojunk=False)
    changed=set()
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op!='equal': changed.update(range(j1,j2))
    for i in sorted(changed):
        s=src[i]; n=num[i]
        r = REF.sub(lambda mm: labels.get(mm.group(1)+":"+mm.group(2), "??"), n)
        fl=[]
        if len(s)>121: fl.append('src %d'%len(s))
        if len(r)>121: fl.append('res %d'%len(r))
        if '??' in r: fl.append('unresolved')
        if '\\' in s: fl.append('backslash')
        if i>0 and src[i-1].strip() and not s.startswith('    ') and not src[i-1].startswith('    ') and BAD.match(s): fl.append('badstart')
        tot+=1
        if fl: print(fname,i+1,fl,s[:80])
print('changed lines checked',tot)
