import csv,textwrap,glob
exec(open('/tmp/claude-0/s/274122499401/scratchpad/seat1023.py').read().split("page('Q/mended/'")[0])
S='/tmp/claude-0/s/274122499401/scratchpad/r1054/X2/'
for p in glob.glob(S+'mended/*/**/*',recursive=True):
    n=re.sub(r'^mended/\w/','',p[len(S):])
    if os.path.isfile(p) and re.fullmatch(r'((ALLPLACES|EXCLUSION|FOURPAIRS|TWOSTATES|CANNOTS|GKEY)-[\w-]+\.(md|tsv)|lemmas/[\w]+\.(py|lean|sh))',n): assert n not in new,n; new[n]=rd(p)
for n in ['CHECK-GSHELL-1055.md','CHECK-PAIRS-1060.md','lemmas/check_gshell_1055.py','lemmas/CheckGShell1055.lean']: new[n]=rd(S+n)
def carry(f,a,b,w):
    if f not in rec: rec[f]=rd(D+f)
    rec[f]=one(rec[f],a,b,f+' '+w)
carry('NUCLEUS-973.md',"and a closed bulk needn't add up to nought (exact, v09, v10)","and a closed bulk needn't add up to nought (exact, v09, v10) *[1056: that counts turns; the hand of matter held goes to and fro all the same]*",'11')
carry('CLOUD-972.md',"That none with weight is held isn't proved for sheets that cross (753).","That none with weight is held isn't proved for sheets that cross (753). *[1055: proved for each wave cut along a sheet, if sheets are thin, square and with like sides; open for the uncut one.]*",'12')
carry('BULKLAW-1047.md',"So until somebody gives the hill, they foretell no shape.","So until somebody gives the hill, they foretell no shape. *[1057: shape and hill are one given, not two, where only the four fields are (`CANNOTS-1057.md`).]*",'13')
carry('BULKLAW-1047.md',"and the functions V, γ, f; the list of matter. No sum here gives them","and the functions V, γ, f; the list of matter. No sum here gives them *[1057: a shape that is known, sizes and all, gives κV and κγ where the fields take a value]*",'14')
carry('TABLES-689.md',"**How its shells fill (computed).**","**How its shells fill (computed).** *[1056: that each orbit has two seats, so a 5g has 18, is exclusion, a theorem: `EXCLUSION-1056.md`.]*",'15')
R=[l.split('\t') for l in rd(S+'CHECK-GSHELL-1055.tsv').rstrip('\n').split('\n')]; O=[R[0]+['became']]
for r in R[1:]:
    k=int(r[0]); f,kind=r[1],r[2]
    d=('told in a dated note under the item; its first words stay' if f.startswith('M-RUL') else 'told in a note at the head of LAWS-962.md; the table keeps its 307' if k==16 else 'carried' if kind=='record' else 'worked into the page' if kind=='page' else 'for the next step of the maps' if kind=='map' else 'no change')
    if kind in('page','no') and '/' in f: r[1]=f.split('/')[-1]
    O.append(r+[d])
new['CHECK-GSHELL-1055.tsv']='\n'.join('\t'.join(r) for r in O)+'\n'
L=rd(D+'LAWS-962.md'); a='*[2026-12-29. The second reader over the six in `laws-962/`; no second reader of its own.]*'; assert L.count(a)==1
rec['LAWS-962.md']=L.replace(a,'*[1056, 2027-01-01: one law more, used unsaid until now and not counted in the table: «No two alike half-turn things are ever in one state.» In print a theorem (0803.2003), measured for electrons; rows TABLE, R3, E3 and the ⅞ in 106.75 (WRITEs, CLOSEs, FACE2s, RL) use it. `EXCLUSION-1056.md`.]*\n'+a)
c='CHECK-GSHELL-1055.md'
for a,b in (('My own sums were saved before I opened a page (`work/own_first.md`), ten of the 66 rows were marked blind (`work/blind_ten.md`).','My own sums were saved before I opened a page, and ten of the 66 rows were marked blind (neither is seated).'),
 ('Mended copies in `mended/`; their self-tests and broken copies run clean,','What is seated are the mended pages; their self-tests and broken copies run clean,')): new[c]=one(new[c],a,b,c)
c='CHECK-PAIRS-1060.md'
for a,b in (('were saved before I opened it (`work/own_two.md`).','were saved before I opened it (not seated).'),('mended copies in `mended/P` (self-tests, broken copies, Lean run clean).','the mended pages are what is seated (self-tests, broken copies, Lean run clean).')): new[c]=one(new[c],a,b,c)
new['GKEY-1056.md']=one(new['GKEY-1056.md'],"My marks were saved before I opened the other helpers' pages (`work/own-part2/`).","My marks were saved before I opened the other helpers' pages (not seated).",'k')
q='lemmas/false_copies_1056.sh'; new[q]=new[q].replace('> ../work/F.lean <<','> "$T/F.lean" <<').replace('/root/sci/bin/lean/lean ../work/F.lean','/root/sci/bin/lean/lean "$T/F.lean"').replace('cd "$(dirname "$0")"; n=0','cd "$(dirname "$0")"; n=0; T="$(mktemp -d)"')
assert '../work' not in new[q]
q='lemmas/check_gshell_1055.py'; t=new[q]
for a,b in (('PAGES = os.path.dirname(os.path.dirname(HERE))','PAGES = os.path.dirname(HERE)'),("table('K/GKEY-1056.tsv')","table('GKEY-1056.tsv')"),("table('B/CANNOTS-1057.tsv')","table('CANNOTS-1057.tsv')")): assert t.count(a)==1,a; t=t.replace(a,b)
new[q]=t
p='M-RULINGS-2026-10-03.md'; rec[p]=rd(D+p)
def note(n,text):
    t=rec[p]; i=t.index('\n%d. '%n); m=re.search(r'\n(?=%d\. )'%(n+1),t[i+1:]); j=i+1+m.start() if m else len(t); b=t[i:j].rstrip('\n')
    rec[p]=t[:i]+b+'\n'+textwrap.fill(text.replace('\n',' '),120,initial_indent='    ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)+'\n'+t[j:]
note(1055,"""*[2027-01-01, worked and second-read:]* `ALLPLACES-1055.md`, `CHECK-GSHELL-1055.md`. **Half.** With the three walls alike and mirrored, a g tells regions 3, 4 and 6 apart, which s to f can't; with a d all eight come apart, but at their middles only (elsewhere in a region it takes degree six). It doesn't join them: what runs through nearly all positions, and turns an amount at one into that at another, is gravity's one wave, an s. The wave cut along all four is nought at 21 of the 24 positions; at our own place its first three slopes are nought, too. *The note above is itself set right:* forget one way, and *eight* of the sixteen are lost, each that is cut along it; the g is the one that is lost whichever way is forgotten.""")
note(1056,"""*[2027-01-01, worked and second-read:]* `EXCLUSION-1056.md`, `GKEY-1056.md`, `CHECK-GSHELL-1055.md`. **Principle or law: a law.** It is proved from relativity, quanta and a floor under energy, it holds in the bulk's seven ways of space, and the name is older than the proof. **The tie holds as one law used twice:** what turns its sign under a move is nought where that move moves nothing. Matter is densest just where the field is nought, as M had it; what holds it there is that the field has unlike signs on the two sides, and the nought follows from that. *(a) is too wide:* the g is the wave of four pairs only if they are of four unlike kinds; to two alike things in the four ways exclusion forbids it. **Is the g the key? No, not to everything:** of 66 open questions it answers one (which hand matter has at position n, on three ifs, and a p does that as well), shuts out a wrong answer in 6, bears on 13, says nothing in 44, and 2 can't be told. Where the four fields cross it is a good guard: 18 cannots, five of them new.""")
note(1057,"""*[2027-01-01, worked and second-read:]* `CANNOTS-1057.md`, `CHECK-GSHELL-1055.md`; every open question against the g: `GKEY-1056.md`. **M is right, and further than the board had it.** What can reach what gives the whole shape but for sizes (35 of 36 amounts a spot). A second kind of cannot, «a thing let go can't take another way», sets all sizes beside each other, so (b) was too narrow: one number is left for the whole bulk, and not one at each spot. With Einstein's law the fields' energy follows, too, wherever only the four fields are. *What goes against it:* nobody can ask most of these questions off our plane; a bulk that is many shapes at once has odds in place of yes and no; and one number, a length, never comes out of answers that are alike at every size. Of our own 91 cannots five are the g's kind and four are of reach.""")
note(1060,"""*[2027-01-01, worked and second-read:]* `FOURPAIRS-1060.md`, `CHECK-PAIRS-1060.md`. **Half.** Full ties with four positions do take four different things here, as M saw. But the g's pairs aren't those ties: the g is odd in where things are, and oddness that comes only from being alike and in two places ties nothing (in print). M's sharing (1030) needs no tie. Four positions at once would take four times the pairs and the room, and 2.52 times the energy of the hole.""")
note(1062,"""*[2027-01-01, worked and second-read:]* `TWOSTATES-1062.md`, `CHECK-PAIRS-1060.md`. **It can be, and it doesn't help.** How many states there are goes by one pure number, the grip (matter's weight far off the plane times the plane's half thickness): one state up to 1, two up to 2. Nothing known gives it. The second state would be a copy of each kind with both hands, 4.9 TeV heavy or more, and gone in 1e-26 s. Two sheets side by side share a pair only within some 110 thicknesses; c(n)'s spot lies 19,000 or more away. A tie in it is possible by count, one bit a thing, at tens of thousands of times the README's energy. Nothing changes in the theorem. *Its forecast on a third state is mended by 1064.*""")
def wrapnew(t,o):
    L=[]
    for l in t.split('\n'):
        if len(l)>120 and not l.startswith('|') and not l.startswith('    (') and l not in o:
            ind=re.match(r' *',l)[0]; ind=ind+'  ' if l[len(ind):len(ind)+2]=='- ' else ind; L+=textwrap.wrap(l,120,subsequent_indent=ind,break_long_words=False,break_on_hyphens=False)
        else: L.append(l)
    return '\n'.join(L)
for n in list(rec): rec[n]=wrapnew(rec[n],set(rd(D+n).split('\n')))
for n in ('CHECK-GSHELL-1055.md','CHECK-PAIRS-1060.md','GKEY-1056.md'): new[n]=wrapnew(new[n],set())
for n in new:
    if any(z in new[n] for z in('mended/','work/','/tmp/claude','scratchpad','S/r10')): print('MENTION',n,[l[:200] for l in new[n].split('\n') if any(z in l for z in('mended/','work/','scratchpad','S/r10'))][:6])
    if n.endswith('.md'): print(n,'long',[k+1 for k,l in enumerate(new[n].split('\n')) if len(l)>121 and not l.startswith('|')])
for n,t in rec.items():
    o=rd(D+n).split('\n'); print(n,'new long',[k+1 for k,l in enumerate(t.split('\n')) if len(l)>121 and not l.startswith('|') and l not in o])
print('bad',bad,sorted(new),sorted(rec))
for n in new:
    if os.path.exists(D+n): print('TAKEN',n); bad+=1
if bad: sys.exit(1)
if not dry:
    for n,t in new.items(): open(D+n,'w',encoding='utf8').write(t)
    for n,t in rec.items(): open(D+n,'w',encoding='utf8').write(t)
