import sys, os
R = sys.argv[1]  # reader dir (source of proof/review files)
OUT = sys.argv[2]  # dir where merged chapter copies are written
P = open(os.path.join(R,'proofs/P-CLD.md'),encoding='utf-8').read().split('\n')
V = open(os.path.join(R,'notes/reviews/R-P-CLD.md'),encoding='utf-8').read().split('\n')
def pl(a,b): return P[a-1:b]
def vl(a,b): return V[a-1:b]
c81 = open(os.path.join(R,'chapters/81-class-system.md'),encoding='utf-8').read().split('\n')
c83 = open(os.path.join(R,'chapters/83-localised-data.md'),encoding='utf-8').read().split('\n')
# (item, chapter, old range, new range) in proof-file lines
reps = [
 ('1', 81, (443,476), (7,430)),
 ('2', 81, (483,488), (492,495)),
 ('3', 81, (499,502), (506,510)),
 ('4', 81, (514,545), (549,554)),
 ('5a',81, (558,559), (563,564)),
 ('5b',81, (568,569), (573,574)),
 ('6', 81, (578,590), (594,607)),
 ('7', 83, (611,612), (616,617)),
 ('8a',81, (624,624), (628,628)),
 ('8b',81, (632,633), (637,643)),
 ('9', 81, (647,648), (652,654)),
 ('10',81, (659,660), (664,666)),
 ('11',81, (670,672), (676,679)),
 ('12',81, (683,683), (687,688)),
 ('13a',83,(695,698), (702,708)),
 ('13b',83,(712,713), (717,718)),
 ('14',83, (722,723), (727,728)),
]
def find(lines, old):
    n=len(old); return [i for i in range(len(lines)-n+1) if lines[i:i+n]==old]
def apply(lines, items, tag):
    hits=[]
    for it,old,new in items:
        f=find(lines,old)
        if len(f)!=1:
            print('STOP: item',it,'old occurs',len(f),'times in',tag); sys.exit(1)
        hits.append((f[0],len(old),new,it))
        print('item %-4s %s line %d (%d lines -> %d lines)'%(it,tag,f[0]+1,len(old),len(new)))
    hits.sort()
    for a,b in zip(hits,hits[1:]):
        if a[0]+a[1]>b[0]: print('STOP: overlap',a[3],b[3]); sys.exit(1)
    for s,n,new,it in sorted(hits,reverse=True):
        lines[s:s+n]=new
    return lines
for ch,lines,name in ((81,c81,'81-class-system.md'),(83,c83,'83-localised-data.md')):
    items=[(it,pl(*o),pl(*n)) for it,c,o,n in reps if c==ch]
    lines=apply(lines,items,'ch%d'%ch)
    if ch==81:
        # nits A and B from the review's Confirmation section (code fences)
        nits=[('A',vl(667,668),vl(674,677)),('B',vl(704,705),vl(711,713))]
        assert vl(667,668)==pl(262,263), 'A old != P-CLD 262-263'
        assert vl(704,705)==pl(227,228), 'B old != P-CLD 227-228'
        lines=apply(lines,nits,'ch81(merged)')
    open(os.path.join(OUT,name),'w',encoding='utf-8').write('\n'.join(lines))
