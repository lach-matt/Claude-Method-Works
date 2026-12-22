import difflib
R='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/work/r2/'
C='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/'
old40=open(R+'40-old.md').read().split('\n'); new40=open(C+'40-s21-parameters.md').read().split('\n')
old41=open(R+'41-old.md').read().split('\n'); new41=open(C+'41-s22-kerr-face.md').read().split('\n')
def wd(name,old,oa,ob,new,na,nb):
    # include 3 lines context either side
    o=' '.join(old[oa-4:ob+3]).split(); n=' '.join(new[na-4:nb+3]).split()
    sm=difflib.SequenceMatcher(a=o,b=n,autojunk=False)
    print('=====',name)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal':
            print('  = ...'+' '.join(o[i1:i2])[-60:] if i2-i1>12 else '  = '+' '.join(o[i1:i2]))
        else:
            print('  -',' '.join(o[i1:i2])); print('  +',' '.join(n[j1:j2]))
wd('m3',old40,493,495,new40,493,498)
wd('n1',old40,586,588,new40,589,592)
wd('m2sec',old40,748,752,new40,752,758)
wd('m2stmt',old40,1137,1140,new40,1143,1147)
wd('m1a',old41,1428,1433,new41,1428,1434)
wd('m1b',old41,1459,1461,new41,1460,1462)
