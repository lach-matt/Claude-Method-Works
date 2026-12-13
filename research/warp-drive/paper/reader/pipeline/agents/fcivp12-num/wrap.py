def _bad(word):
    return word in ('+','-','*','>') or word.startswith(('#','=','|'))
def wrap(par,width=120,indent=''):
    words=par.split()
    lines=[];cur=[]
    def length(ws): return len(indent)+len(' '.join(ws))
    i=0
    while i<len(words):
        w=words[i]
        if cur and length(cur+[w])>width:
            # break before w; ensure w is not a bad start
            carry=[]
            while _bad(w if not carry else carry[0]) and len(cur)>1:
                carry.insert(0,cur.pop())
            lines.append(indent+' '.join(cur))
            cur=carry+[w]
        else:
            cur.append(w)
        i+=1
    if cur: lines.append(indent+' '.join(cur))
    for l in lines[1:]:
        if _bad(l[len(indent):].split(' ')[0]): raise SystemExit('bad start: '+l)
        if len(l)>121: raise SystemExit('long: '+l)
    return '\n'.join(lines)
