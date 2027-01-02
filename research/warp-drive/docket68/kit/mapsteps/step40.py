import re,sys,os
S='/tmp/claude-0/s/274122499401/scratchpad/'; D='/home/user/Claude-Method-Works/research/warp-drive/docket68/'
rd=lambda p:open(p,encoding='utf8').read(); q=lambda s:s.replace("'","&#x27;")
T={'chainmap.html':rd(D+'chainmap.html'),'bulkmap.html':rd(D+'bulkmap.html')}; bad=0; C='chainmap.html'; B='bulkmap.html'
def c(a,b,f=C,n=1):
    global bad
    if f[0]=='c': a,b=q(a),q(b)
    p=re.compile(r'\s+'.join(re.escape(w) for w in a.split())); k=len(p.findall(T[f]))
    if k!=n: bad+=1; print('BAD',k,f,a[:110]); return
    T[f]=p.sub(lambda _:b,T[f])
def rows(path,ns,f=1,a=3,b=4):
    global bad
    R={l.split('\t')[0]:l.split('\t') for l in rd(S+path).rstrip('\n').split('\n')}
    for n in ns:
        r=R[str(n)]; x,y=(r[i].replace('⏎','\n').replace('\\n','\n') for i in (a,b)); F=r[f]
        if F==C and len(re.findall(r'\s+'.join(re.escape(w) for w in x.split()),T[F]))!=1: x,y=q(x),q(y.replace('&#x27;',"'"))
        elif F==C: y=q(y.replace('&#x27;',"'"))
        p=re.compile(r'\s+'.join(re.escape(w) for w in x.split())); k=len(p.findall(T[F]))
        if k!=1: bad+=1; print('BAD row',path.split('/')[-1],n,k,x[:110]); continue
        T[F]=p.sub(lambda _:y,T[F])
# 1 words that the second readers set right
rows('r1067/XH/CHECK-HOMEMAP-1067.tsv',[34,35])
rows('r1067/XT/CHECK-INTURN-1067.tsv',[17,18,19,20,21,22,27,28,31])
rows('r1043/X4/CHECK-CHAINRUN-1043.tsv',[27],a=2,b=3)
rows('r1067/XC/CHECK-CATCH-1067.tsv',[15,16]); rows('r1067/XC/CHECK-LONGHOLE-1067.tsv',[15,16,17]); rows('r1067/XC/CHECK-GRIP-1068.tsv',[24,27])
rows('r1069/X1/CHECK-STANDSHELL-1069.tsv',['w%02d'%i for i in list(range(1,29))+[30,31]])
if os.path.exists(S+'r1069/X2/maprows.txt'): exec(rd(S+'r1069/X2/maprows.txt'))
# 2 the experiment
c('<li><b>Your experiment (1043).</b> Small things that we know well, such as water, get their READMEs, and the amounts of eight other places decide what those become. The forecasts were written down before the first run. All three parts are run, and their second reading comes next.</li>',
  '<li><b>What can carry an inverse charge, behaves like light and isn\'t light (1070)?</b> “Inverse” can mean the opposite sign, or one over the charge. For the opposite sign it\'s an electron or a positron that rides a strong magnetic line: there it runs as light does, and the README goes in as that already. For one over the charge it\'s the end of a magnetic line, if there is such a thing: very heavy, but to land in the hole at position n it has to come so fast that it runs as light does. A helper also finds that what weighs nothing never brings one sign alone, so it couldn\'t hold the hole there. Second reading comes next.</li>')
a=q('<li><b>The README as the second body (1013).</b>'); i=T[C].index(a,T[C].index('id="next"'))
T[C]=T[C][:i]+q("""<li><b>Your experiment (1043).</b> Small READMEs come to rest as themselves. Each of 35 short lists, from water to alanine in both hands, names a place of rest in the three other universes we ran. Five were let go there from bad drawings, and came back 90 times of 90. Most of that is the same law in other units. What changes is behaviour: where electrons are heavier beside the cores, ammonia turns over 25 to 87 times as often by its own clock. So a place can share a README's look and not all of its behaviour. Of ten forecasts written down before, five hit, three hit by half and two missed. Told in what is the same for everybody, the steps of the trip fit together, if the README comes in by every kind of charge. <b>Against it:</b> nothing in this shows that position n builds by a list.</li>
<li><b>The open questions, taken up again (1067).</b> What falls in along our plane can neither turn the far sides of the hole's inside nor spoil their turn, and that the inside is round needn't be taken as given any more. Whole protons can't bring the README in: the hole's own glow knocks them to pieces. With electrons and muons alone more glows out than goes in, and then the hole has to grow while the README goes in, to some one and a half times its room. A long hole with two ends leaves two only if something pulls its ends apart far harder than our plane's magnetism can. And if each field of the bulk comes home after one turn, your g, the 81 places and the 8 regions stay, and no unknown number is spared.</li>
<li><b>“Yes, a whole other universe is there” (1068).</b> That settles half of the last claim that is open. Their universe weighs far more than enough to stop our hole, and it has time to. What is missing is a hold, and its strength is a law: over 1.41 times the hole's own weight where gravity is half ours. Magnetic lines of theirs that end in the hole would do it, or threads that pull as hard. Their plane is then drawn out after the hole and brings it back. <b>Against it:</b> nobody has seen either, and such lines don't leave the hole by themselves at its end.</li>
<li><b>The 36, reviewed with what we now have (1069).</b> Most of it stands, and four sentences fell. <a href="#method902">What stands, what fell and what is new</a>.</li>
""")+T[C][i:]
# 3 where it stands
c('rulings through item 1066 ·','rulings through item 1070 ·'); c('Where it stands, at item 1066','Where it stands, at item 1070')
c('<h2>What each item did, 549 to 1066</h2>','<h2>What each item did, 549 to 1070</h2>'); c('961–1066 · The ground','961–1070 · The ground')
c('<h3 id="next">What comes next (1030 to 1066)</h3>','<h3 id="next">What comes next (1030 to 1070)</h3>')
c('The weakest spot is the way out at position n.','The weakest spot is the way out at position n. Their universe weighs far more than enough to stop the hole there, as you said (1068). What nobody knows is what of theirs takes hold of it.')
# 4 rulings, rows
c("seven changes of the theorem's words (1066)</p></details>","seven changes of the theorem's words (1066); on with the open questions (1067); a whole other universe is there, heavy enough (1068); the 36 reviewed with what we now have (1069); what carries an inverse charge, behaves like light and isn't light (1070)</p></details>")
R=(("1067","You said to go on with the open questions. Five were taken up. Turning round asks for a little less than we had. Whole protons don't help. A long hole with two ends is no second road. Coming home keeps your g and your map. <b>Against it:</b> the last claim, that the hole and position n's plane stay together, is still taken as given, and with few kinds of charge the hole has to grow, against your 162."),
("1068","We had written that something heavy has to lie at position n already. You said: “yes, a whole other universe is there”. It weighs far more than enough, and you had said so at 785. So the question is what of theirs takes hold of the hole. <b>Against it:</b> nobody has seen the ends of magnetic lines, or threads, that would do it."),
("1069","REVIEW36"),
("1070","You asked what can carry an inverse charge, behave like a form of light, and not be light. A charge of the other sign on a strong magnetic line does, and the end of a magnetic line would be one over the charge. What weighs nothing never brings one sign alone, a helper finds; the second reading comes next. <b>Against it:</b> whatever makes charge makes both signs, and nobody has seen a line's end."))
R69="You told us to review the 36 with what we now have. Most of it stands. How large the 36 are at a place doesn't matter to a README, only how gravity pulls and stretches there, how strong it is and how long the place lasts. Your sixteen are needed once on the trip, for the hole's own fall. <b>Against it:</b> light's strength, weights and charge aren't among the 36, and where those are wrong no gravity helps."
t=T[C]; m=re.search(r'<tr><td class="n">1066</td><td>.*?</td></tr>',t,re.S); assert m
T[C]=t[:m.end()]+''.join('\n<tr><td class="n">%s</td><td>%s</td></tr>'%(n,q(R69 if x=='REVIEW36' else x)) for n,x in R)+t[m.end():]
# 5 the bulk's map: small things at other places
for k in ('EXPB',):
    a='<p>Nobody knows whether each of these fields has two places of rest'; assert T[B].count(a)==1
c('Light\'s strength, weights and charge are in none of the 36, if light is held there as with us (1069).','Light\'s strength, weights and charge are in none of the 36, if light is held there as with us (1069). Small READMEs, such as water\'s, were tried by sums with the amounts of other places (1043). They name places of rest there as here; what counts is how warm a thing is beside the strength of its joins.',B)
c('REGISTER_1018, 100 rows) · 2027-01-01 ·','REGISTER_1018, 100 rows) · 2027-01-02 ·')
# 6 parts' item numbers
def items(tt,ps):
    for part,it in ps:
        m=re.search(r'id="%s" data-item="(\d+)"'%part,tt); assert m,part; tt=tt.replace(m[0],'id="%s" data-item="%d"'%(part,it),1)
    return tt
T[C]=T[C].replace('data-checked="1066"','data-checked="1070"')
T[C]=items(T[C],PARTS if 'PARTS' in globals() else (('now',1070),('since',1070),('open',1068)))
print('bad',bad)
out=D if '--write' in sys.argv else S+'r1070/map/'
if bad and '--write' in sys.argv: sys.exit(1)
for f,x in T.items(): open(out+f,'w',encoding='utf8').write(x)
print('written to',out)
