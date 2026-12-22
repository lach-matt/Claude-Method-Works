import sys, re
BAD = re.compile(r'^(\+ |\* |> |#|=|\||- )')
def reflow(words, width=119):
    lines=[]; cur=''
    for w in words:
        if not cur: cur=w
        elif len(cur)+1+len(w)<=width: cur+=' '+w
        else:
            lines.append(cur); cur=w
    if cur: lines.append(cur)
    # fix bad starts by pulling previous word
    for k in range(1,len(lines)):
        while BAD.match(lines[k]):
            prev=lines[k-1].split(' ')
            lines[k]=prev[-1]+' '+lines[k]; lines[k-1]=' '.join(prev[:-1])
    return lines
def main(path, start, end):
    L=open(path,encoding='utf-8').read().split('\n')
    seg=L[start-1:end]
    words=' '.join(seg).split()
    new=reflow(words)
    L[start-1:end]=new
    open(path,'w',encoding='utf-8').write('\n'.join(L))
    print('\n'.join(new))
if __name__=='__main__':
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
