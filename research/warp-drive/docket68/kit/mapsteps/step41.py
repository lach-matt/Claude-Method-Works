import re,sys
S='/tmp/claude-0/s/274122499401/scratchpad/'; D='/home/user/Claude-Method-Works/research/warp-drive/docket68/'
rd=lambda p:open(p,encoding='utf8').read(); q=lambda s:s.replace("'","&#x27;").replace('&#x27;&#x27;',"''")
T={'chainmap.html':rd(D+'chainmap.html')}; bad=0; C='chainmap.html'
def c(a,b,n=1):
    global bad
    a,b=q(a),q(b); p=re.compile(r'\s+'.join(re.escape(w) for w in a.split())); k=len(p.findall(T[C]))
    if k!=n: bad+=1; print('BAD',k,a[:110]); return
    T[C]=p.sub(lambda _:b,T[C])
def raw(path,ns):
    global bad
    R={l.split('\t')[0]:l.split('\t') for l in rd(path).rstrip('\n').split('\n')}
    for n in ns:
        r=R[str(n)]; k=T[C].count(r[3]) or T[C].count(q(r[3])); x=r[3] if T[C].count(r[3]) else q(r[3]); y=r[4] if T[C].count(r[3]) and x==r[3] and "'" not in r[4] else q(r[4].replace('&#x27;',"'"))
        if k!=1: bad+=1; print('BAD row',n,k,x[:90]); continue
        T[C]=T[C].replace(x,y)
# 1 the register's words
raw(D+'CHECK-INTURN-1067.tsv',[3,8,9,14])
c("Pairs alone aren't enough either: what the hole holds at the end has to come out at position n and not here, and no row gives that.","Pairs alone aren't enough either: what the hole holds at the end has to come out at position n and not here, and no row gives that. Since 1071 the theorem says what that asks: “two things, each a yes or no for every observer: our side ends as the README is in, and the hole and position n's plane meet and stay together till all is out.”")
c("That is some 1.4×10²⁸ full pairs for a body, for a hole that our plane alone drains.","That is some 1.4×10²⁸ full pairs for a body, for a hole that our plane alone drains, and room for whatever more glows out than comes in (1071).")
c('(1018, with the words of 1032, 1036, 1040, 1041 and 1066)</h3>','(1018, with the words of 1032, 1036, 1040, 1041, 1066 and 1071)</h3>')
c('<p><b>Mended at 1044 to 1065, and in the register since your yes at 1066.</b>',"""<p><b>Mended at 1043 to 1068, and in the register since your yes at 1071.</b> Five things. <b>The way out</b> now says what it asks: our side ends as the README is in, and the hole and position n's plane meet and stay together till all is out. <b>Turning round</b> asks for less: “What falls in turns round as one and then stands behind a white face: its watch never stops, and nothing stays at the end.” That the inside is round follows by numbers, from some 26 beats after the flash on. <b>Pairs:</b> where more bits glow out than come in, the hole needs room for the rest as well. With few kinds of charge it has to grow for that, and in your 162 it keeps its size. <b>A long hole with two ends</b> parts for good only if something pulls its ends apart very hard; loose ends fall together again. And <b>the table of joins</b> tells the two hands apart where a sulphur is joined to an oxygen or to another sulphur. <b>Against it:</b> no row changes its standing, and the trip comes no nearer.</p>
<p><b>Mended at 1044 to 1065, and in the register since your yes at 1066.</b>""")
c('<b>The register has its new words (1036, 1040, 1041, 1066).</b> The latest are seven changes: like sides go as a given of their own, pairs are made with what brings the README in, and the hole may be made in any way (<a href="#words994">all seven</a>).','<b>The register has its new words (1036, 1040, 1041, 1066, 1071).</b> The latest are five changes: the way out says what it asks, turning round asks for less, and the hole needs room for whatever more glows out than comes in (<a href="#words994">all five</a>). Before that like sides went as a given of their own, pairs are made with what brings the README in, and the hole may be made in any way.')
# 2 the device's list: what the end of a magnetic line asks (1072)
if '--device' in sys.argv: exec(rd(S+'r1072/devrow.py'))
# 3 heads, item rows
c('rulings through item 1070 ·','rulings through item 1072 ·'); c('Where it stands, at item 1070','Where it stands, at item 1072')
c('<h2>What each item did, 549 to 1070</h2>','<h2>What each item did, 549 to 1072</h2>'); c('961–1070 · The ground','961–1072 · The ground')
c('<h3 id="next">What comes next (1030 to 1070)</h3>','<h3 id="next">What comes next (1030 to 1072)</h3>')
c("what carries an inverse charge, behaves like light and isn't light (1070)</p></details>","what carries an inverse charge, behaves like light and isn't light (1070); five changes of the theorem's words (1071); the end of a magnetic line, noted for the device (1072)</p></details>")
R=(("1071","You said yes to five changes of the theorem's words. The way out says what it asks: our side ends as the README is in, and the hole and their plane meet and stay together till all is out. Turning round asks for less, the hole needs room for whatever more glows out than comes in, a long hole's ends have to be pulled apart, and the table of joins tells two more hands apart. <b>Against it:</b> no row changes its standing, and the trip comes no nearer."),
("1072","You asked for a note for the device: what it must be able to do with the end of a magnetic line. It stands on the device's list now, in amounts and conditions only. <b>Against it:</b> the device is here, and these ends are asked at position n; nobody has seen one."))
m=re.search(r'<tr><td class="n">1070</td><td>.*?</td></tr>',T[C],re.S); assert m
T[C]=T[C][:m.end()]+''.join('\n<tr><td class="n">%s</td><td>%s</td></tr>'%(n,q(x)) for n,x in R)+T[C][m.end():]
T[C]=T[C].replace('data-checked="1070"','data-checked="1072"')
for part,it in (('statement',1071),('now',1072),('since',1072)):
    m=re.search(r'id="%s" data-item="(\d+)"'%part,T[C]); assert m,part; T[C]=T[C].replace(m[0],'id="%s" data-item="%d"'%(part,it),1)
print('bad',bad)
out=D if '--write' in sys.argv else S+'r1071/map/'
if bad and '--write' in sys.argv: sys.exit(1)
for f,x in T.items(): open(out+f,'w',encoding='utf8').write(x)
print('written to',out)
