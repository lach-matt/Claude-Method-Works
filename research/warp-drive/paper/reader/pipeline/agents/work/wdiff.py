import difflib
P=open('46-parent.md',encoding='utf-8').read().split('\n')
N=open('46-new.md',encoding='utf-8').read().split('\n')
# paragraphs: parent 1384-1394, 1415-1434->..., compare whole region 1380-1460 parent vs 1380-1465 new
pw=' '.join(P[1379:1460]).split(); nw=' '.join(N[1379:1465]).split()
sm=difflib.SequenceMatcher(None,pw,nw,autojunk=False)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal':
        print(op, '| CONTEXT-BEFORE:', ' '.join(pw[max(0,i1-6):i1]))
        print('   OLD:', ' '.join(pw[i1:i2]))
        print('   NEW:', ' '.join(nw[j1:j2]))
        print('   CONTEXT-AFTER:', ' '.join(pw[i2:i2+6]))
        print()
