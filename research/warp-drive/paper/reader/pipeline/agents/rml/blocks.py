import sys
P=open('notes/reports/M-LL.P-LL.md',encoding='utf-8').read().split('\n')
def ded(lines,k):
    return [l[k:] if l.strip() else l for l in lines]
items={
 1:('chapters/84-equality-layer.md', P[6:42], 'lem'),
 2:('chapters/84-equality-layer.md', P[43:108], 'rem'),
 3:('chapters/90-scope.md', ded(P[181:183],4), ''),
 4:('chapters/95-standard-results.md', ded(P[188:193],4), ''),
 5:('chapters/95-standard-results.md', P[114:125], ''),
 6:('chapters/98-references.md', ded(P[201:203],4), ''),
}
for k,(f,blk,_) in items.items():
    C=open(f,encoding='utf-8').read()
    b='\n'.join(blk)
    n=C.count(b)
    Cl=C.split('\n')
    # locate as whole lines
    loc=[i for i in range(len(Cl)-len(blk)+1) if Cl[i:i+len(blk)]==blk]
    print(k,f,len(blk),'lines',len(b.encode()),'bytes','occ',n,'at lines',[i+1 for i in loc], [i+len(blk) for i in loc])
    for i in loc:
        lo=max(0,i-3); hi=min(len(Cl),i+len(blk)+3)
        print('  --- before'); 
        for j in range(lo,i): print('  %5d| %s'%(j+1,Cl[j]))
        print('  --- after')
        for j in range(i+len(blk),hi): print('  %5d| %s'%(j+1,Cl[j]))
    # whole file ends?
    print('  file lines', len(Cl), 'ends with newline', C.endswith('\n'), 'double newline end', C.endswith('\n\n'))
