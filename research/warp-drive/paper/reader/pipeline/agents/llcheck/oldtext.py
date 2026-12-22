import re,sys
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
P=open(R+'proofs/P-LL.md').read().split('\n')
def block(start_pat, end_pat):
    i=[k for k,l in enumerate(P) if start_pat in l][0]
    j=[k for k,l in enumerate(P) if k>=i and end_pat in l][0]
    return ' '.join(l.strip() for l in P[i:j+1])
def norm(s): return re.sub(r'\s+',' ',s).strip()
ch84=open(R+'chapters/84-equality-layer.md').read()
# item 1
old1=block('    (Interpolation on a half-line.)','    claim. ∎')
old1=norm(old1).replace('(its equation label)','{#eq:layer-interpolation}')
c=norm(ch84)
print('item1 occurrences:', c.count(old1))
if c.count(old1)!=1:
    # find first divergence
    st=c.find(old1[:60]); print('start',st)
    seg=c[st:st+len(old1)+50]
    for k,(x,y) in enumerate(zip(seg,old1)):
        if x!=y: print('diverge at',k, repr(seg[k-40:k+40]), '||', repr(old1[k-40:k+40])); break
# item 2
old2=norm(block('    (The size of λ_L.)','λ_L ≤ Λ_4 ≤ 10^(−430).'))
print('item2 occurrences:', c.count(old2))
if c.count(old2)!=1:
    st=c.find(old2[:60]); seg=c[st:st+len(old2)+50]
    for k,(x,y) in enumerate(zip(seg,old2)):
        if x!=y: print('diverge at',k, repr(seg[k-40:k+40]), '||', repr(old2[k-40:k+40])); break
# item 3
ch90=norm(open(R+'chapters/90-scope.md').read())
old3="threshold that the proof delivers, not the largest λ for which [[thm:layer]] holds, and for the envelope env_C it is at most 10^(−430) ([[rem:layer-threshold-size]])."
print('item3 occurrences:', ch90.count(old3))
# item 4
ch95raw=open(R+'chapters/95-standard-results.md').read()
ch95=norm(ch95raw)
print('item4 "[See64] and [MM87] are cited by their journal pages":', ch95.count("[See64] and [MM87] are cited by their journal pages"))
L=ch95raw.split('\n')
old4=norm(' '.join(L[7:12])); print('lines 8-12 start/end:', repr(L[7][:30]), repr(L[11][-30:]))
new4=norm(' '.join(l.strip() for l in P[[k for k,l in enumerate(P) if l.startswith('    the arXiv text of [BGP]')][0]:][:5]))
print('item4 new == old with DS41 insert:', new4 == old4.replace('[See64] and [MM87] are','[See64], [MM87] and [DS41] are'))
# item 5
print('item5 last line count:', ch95raw.count('…". Here log is the natural logarithm.'))
# item 6
ch98=open(R+'chapters/98-references.md').read()
print('item6 DS23 then Dya16 adjacency:', bool(re.search(r'- \[DS23\][^\n]*\n  [^\n]*\n- \[Dya16\]', ch98)))
