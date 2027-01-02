# python3.11 try.py FILE(chainmap.html|bulkmap.html) ROWS.tsv OUT.html : puts your rows into a copy, one after another, and says which don't fit
import sys,re
src,rows,out=sys.argv[1:4]; t=open('/tmp/claude-0/s/274122499401/scratchpad/r1074/'+src,encoding='utf8').read(); bad=0; n=0
for l in open(rows,encoding='utf8').read().rstrip('\n').split('\n')[1:]:
    r=l.split('\t')
    if len(r)<7: bad+=1; print('COLUMNS',r[0],len(r)); continue
    if r[2]=='no change': continue
    a,b=r[4].replace('⏎','\n'),r[5].replace('⏎','\n'); k=t.count(a)
    if k!=1: bad+=1; print('BAD',r[0],k,a[:100].replace('\n','⏎')); continue
    t=t.replace(a,b); n+=1
open(out,'w',encoding='utf8').write(t)
w=lambda s:len(re.sub(r'<[^>]+>',' ',re.sub(r'<details class="(?:was-note|more)".*?</details>','',re.sub(r'<script.*?</script>','',s,flags=re.S),flags=re.S)).split())
print(n,'rows put in;',bad,'bad; words in the open now',w(t))
