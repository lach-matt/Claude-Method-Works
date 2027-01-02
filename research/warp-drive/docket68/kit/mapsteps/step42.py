import re,sys
S='/tmp/claude-0/s/274122499401/scratchpad/'; D='/home/user/Claude-Method-Works/research/warp-drive/docket68/'
rd=lambda p:open(p,encoding='utf8').read(); q=lambda s:s.replace("'","&#x27;")
T={f:rd(D+f) for f in ('chainmap.html','bulkmap.html')}; bad=0; C='chainmap.html'; B='bulkmap.html'
def c(a,b,f=C,n=1):
    global bad
    if f==C: a,b=q(a),q(b)
    p=re.compile(r'\s+'.join(re.escape(w) for w in a.split())); k=len(p.findall(T[f]))
    if k!=n: bad+=1; print('BAD',k,f,a[:110]); return
    T[f]=p.sub(lambda _:b,T[f])
# 1 the second reader's rows
c('They bear on magnetic charges (1011, 1015)',"They bear on magnetic charges (1011, 1015). The W doesn't bring your README in and adds nothing to the hole's glow: outside the strongest lines it's too heavy (1070)")
c('Their plane is then drawn out after the hole and brings it back.','Their plane is then drawn out after the hole and brings it back. By the laws we know those ends have to be heavy: where they weighed nothing, their opposite would come out of empty space for nothing (1070).')
c("How much the bulk's magnetic filling is. We have the law and no figure.","How much the bulk's magnetic filling is. We have the law and no figure. To keep light on our plane it has to be gathered in one state, as charge is in a superconductor; loose ends wouldn't do (1070).",B)
# 2 what is done, what is owed next
t=T[C]; i=t.index('<p><b>Being worked now, each by a helper, with a second reader after:</b></p>'); j=t.index('<p><b>Done since 1013, each read by a second helper:</b></p>',i); assert j-i<1600,j-i
T[C]=t[:i]+q("""<p><b>Owed next, nothing of it worked yet:</b></p>
<ul>
<li><b>What sets the spot and the moment at position n</b> for the ends of its magnetic lines, and how a device that is here could reach them there (1072).</li>
<li><b>Whether the README's order comes unharmed through the ring round our hole where W's gather</b> (1070). At the smaller ℓ everything that goes in along the lines has to pass it.</li>
<li><b>A hole that grows on the README itself.</b> By a first sum it needs no pairs then, and 1.54 times the lightest hole's energy in all, if every kind of charge comes (1067).</li>
</ul>
""")+t[j:]
a=q('<li><b>Your experiment (1043).</b> Small READMEs come to rest'); assert T[C].count(a)==1
T[C]=T[C].replace(a,q("""<li><b>What carries an inverse charge, behaves like light and isn't light (1070)?</b> With the opposite sign: an electron or a positron that rides a strong magnetic line. Your README goes in as that. With one over the charge: the end of a magnetic line, heavy, and so fast toward the hole at position n that it runs as light does. The W, which we had thought of first, brings nothing in. By the laws we know nothing weightless holds the hole there, for its opposite comes out of empty space for nothing. <b>Against it:</b> nobody has seen such an end, and nothing known makes one. It's on the device's list now (<a href="#device1072">what it must be able to do</a>).</li>
""")+a)
# 3 the device's list
c("""<p><b>What goes against it.</b> Three demands no maker meets: that our side ends as the README is in, that the hole and position n's plane stay together, and that it turns, opens white there and the matter of position n builds. By known law our side glows on.</p>
<p class="src"><span class="id">CHECK-HOLES-1051.md, MAKERS-1051.md, STATEBORN-1051.md, CHECK-GIVENS-1044.md</span></p>""",
"""<p><b>What goes against it.</b> Three demands no maker meets: that our side ends as the README is in, that the hole and position n's plane stay together, and that it turns, opens white there and the matter of position n builds. By known law our side glows on.</p>

<h3 id="device1072">Noted for the device: the end of a magnetic line (1072)</h3>
<p><b>You asked for a note of what the device must be able to do with one.</b> It is for the second of those three demands. Let go here, the hole falls and passes position n's plane. Their universe weighs enough to stop it (1068), but something has to hold on. <b>Any hold</b> has to pull the hole back with over 1.41 times its weight there, where gravity is half ours, till all is out: 6.7 × 10²⁸; 1.7 × 10²³ N, if their plane isn't a top of its own. Magnetic lines of theirs that end in the hole would be one such hold. Then this is asked, by their clocks and rulers:</p>
<div class="tw"><table class="steps">
  <thead><tr><th>What it must be able to do</th><th>Amounts, where gravity there is half ours</th><th>How sure</th></tr></thead>
  <tbody>
    <tr><td><b>Have such ends there, all of one sign</b></td><td>1.7 × 10⁹; 6.6 × 10⁷ of them, a third of that if their plane is a top</td><td>computed. Nobody has measured light in lines so dense</td></tr>
    <tr><td><b>Each heavy by itself</b></td><td>over some 35,000; 290 TeV, as much as 40 million; 300,000 protons, or the hold tears</td><td>estimate</td></tr>
    <tr><td><b>At the spot where the hole comes by</b></td><td>within 1.7 × 10⁻¹⁷; 4.2 × 10⁻¹⁶ m of its way</td><td>exact in five directions</td></tr>
    <tr><td><b>In time</b></td><td>the first within 3 × 10⁻²⁶; 8 × 10⁻²⁵ s after the hole has left their plane, for then the plane shuts behind it. All of them while the hole is still within a few of its radii</td><td>computed</td></tr>
    <tr><td><b>So fast that it runs as light does</b></td><td>like ends push each other away. The last one needs some 36,000; 7,000 times its weight in push toward the hole, and falls short of light's pace by 4 in 10¹⁰; 1 in 10⁸</td><td>computed</td></tr>
    <tr><td><b>Keep them in till all is out</b></td><td>up to a millionth; a thousandth of a second</td><td>estimate</td></tr>
    <tr><td><b>Then let them go</b></td><td>all of them, or a tiny hole stays there for good, against your 109 and 390</td><td>that they would be torn out at the end isn't shown</td></tr>
  </tbody>
</table></div>
<p><b>What would do as well:</b> threads that pull as hard, or a hole with two mouths in their sky, whose lines need no ends (1008). The theorem names none of them. It only asks that the hole and their plane meet and stay together till all is out (1071).</p>
<p><b>What goes against it.</b> The device is here, and these ends are asked there. An end of ours counts as none for their magnetism. So either the device reaches theirs through what both have from the bulk (843, 844), or position n has such ends by itself. No sum shows either, and nothing worked says what would set the spot and the moment. Nobody has seen the end of a magnetic line, and nothing known makes one. Whoever brings ends of one sign leaves as many of the other sign in the same sky (exact).</p>
<p class="src"><span class="id">DEVICE-1072.md, NOTLIGHT-1070.md, CHECK-NOTLIGHT-1070.md, GRIP-1068.md, CHECK-HOLES-1051.md, MAKERS-1051.md, STATEBORN-1051.md, CHECK-GIVENS-1044.md</span></p>""")
c("What nobody knows is what of theirs takes hold of it.","What nobody knows is what of theirs takes hold of it. What the end of a magnetic line would have to do for that is <a href=\"#device1072\">noted for the device</a> (1072).")
c("A charge of the other sign on a strong magnetic line does, and the end of a magnetic line would be one over the charge. What weighs nothing never brings one sign alone, a helper finds; the second reading comes next.","A charge of the other sign on a strong magnetic line does, and the end of a magnetic line would be one over the charge. By the laws we know nothing weightless would hold the hole at position n.")
print('bad',bad)
out=D if '--write' in sys.argv else S+'r1071/map/'
if bad and '--write' in sys.argv: sys.exit(1)
for f,x in T.items(): open(out+f,'w',encoding='utf8').write(x)
print('written to',out)
