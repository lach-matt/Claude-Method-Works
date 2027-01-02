import sys
D='/home/user/Claude-Method-Works/research/warp-drive/docket68/'; rd=lambda p:open(D+p,encoding='utf8').read(); T={}; bad=0
def sub(f,a,b,n=1):
    global bad
    if f not in T: T[f]=rd(f)
    k=T[f].count(a)
    if k!=n: bad+=1; print('BAD',k,f,a[:110]); return
    T[f]=T[f].replace(a,b)
f='lemmas/laterwords.py'
sub(f,'did a later item (1040, 1041, 1066) change','did a later item (1040, 1041, 1066, 1071) change')
sub(f,'"WORDS-1040.tsv", "WORDS-1066.tsv")','"WORDS-1040.tsv", "WORDS-1066.tsv", "WORDS-1071.tsv")')
sub(f,'"carried (1041)", "carried (1066)")]','"carried (1041)", "carried (1066)", "carried (1071)")]')
f='lemmas/register_1018.py'
sub(f,'(items 1018, 1032, 1036, 1040, 1041 and 1066)?','(items 1018, 1032, 1036, 1040, 1041, 1066 and 1071)?')
sub(f,'three second roads have a name\n','three second roads have a name\n  r17 five      1071 is in the record with M\'s yes; each of its changes stands, in the theorem\'s page too; TURN asks no round inside, B3s says from when\n                it is round, and the table\'s program does what its line t9 says\n')
sub(f,'put the words of 1066, 1041,','put the words of 1071, 1066, 1041,')
sub(f,'"mend5": mended("1066"),','"mend5": mended("1066"), "mend6": mended("1071"),')
sub(f,'"1066": ("WORDS-1066.tsv",)}','"1066": ("WORDS-1066.tsv",),\n         "1071": ("WORDS-1071.tsv",)}')
sub(f,'item 1032, 1036, 1040, 1041 or 1066: (file','item 1032, 1036, 1040, 1041, 1066 or 1071: (file')
sub(f,'in s["mend5"][::-1] + s["mend4"]','in s["mend6"][::-1] + s["mend5"][::-1] + s["mend4"]')
sub(f,'lists=("mend2", "mend3", "mend4", "mend5")):\n    """a text of 1032 as 1036, 1040, 1041 and 1066 left it, or one of 1036 as the later three did"""','lists=("mend2", "mend3", "mend4", "mend5", "mend6")):\n    """a text of 1032 as 1036, 1040, 1041, 1066 and 1071 left it, or one of 1036 as the later four did"""')
sub(f,'later(one(new), s, f, ("mend3", "mend4", "mend5"))','later(one(new), s, f, ("mend3", "mend4", "mend5", "mend6"))')
sub(f,'later(now(new, f), s, f, ("mend5",))','later(now(new, f), s, f, ("mend5", "mend6"))')
sub(f,'t.count(later(one(new), s, f, ("mend5",)))','t.count(later(one(new), s, f, ("mend5", "mend6")))')
sub(f,'if later(one(new), s, f, ("mend5",)) not in text[f] or','if later(one(new), s, f, ("mend5", "mend6")) not in text[f] or')
sub(f,'''CHECKS = [r01,''','''def r17(s):
    it = one(s["rec"][s["rec"].index("\\n1071. "):])
    wt = one(s["wt"][:s["wt"].index("## The theorem as it stands (item 331)")])
    text = {"ROWS-998.tsv": one(s["rowstext"]), "PREMISES-998.tsv": one(s["premtext"]), "STATEMENT-998.md": one(s["state"]), "WARPTHEOREM.md": wt,
            "TABLE-998.md": one(rd("TABLE-998.md")), "JOINS-998.tsv": one(s["joins"]), "lemmas/table_998.py": one(s["tabprog"])}
    left = [(f, old[:50]) for f, old, new in s["mend6"] if later(one(new), s, f, ("mend6",)) not in text[f] or (one(old) not in one(new) and one(old) in text[f])]
    turn, b3s = next(p for p in s["prem"] if p["name"] == "TURN"), next(r for r in s["rows"] if r["row"] == "B3s")
    asks = "That asks two things, each a yes or no for every observer: our side ends as the README is in, and the hole and position n's plane meet and stay together till all is out."
    return "Yes, put all five changes into the register and warp map" in it and len(s["mend6"]) == %d and not left \\
        and turn["rows"].split()[0] == "5:" and "inside is round" not in str(turn) and "26 beats" in str(b3s) and "26β after the flash" in str(b3s) \\
        and all(asks in t and "and room for whatever more glows out than comes in" in t for t in (text["STATEMENT-998.md"], wt))


CHECKS = [r01,'''%int(sys.argv[1]))
sub(f,'r12, r13, r14, r15, r16]','r12, r13, r14, r15, r16, r17]')
sub(f,'"waits": [(k,','"joins": rd("JOINS-998.tsv"), "tabprog": rd("lemmas/table_998.py"),\n            "waits": [(k,')
sub(f,'("the head doesn\'t say how it stands", r16,','("M\'s seventh yes isn\'t there", r17, sub("rec", "Yes, put all five changes into the register", "Put all five changes into the register")),\n         ("TURN asks for a round inside again", r17, lambda s: [p.update(**{k: v.replace("turns round as one", "turns round, the inside is round, and goes as one") for k, v in p.items()}) for p in s["prem"]]),\n         ("the way out asks nothing", r17, sub("state", "meet and stay together", "stay together")),\n         ("the table\'s line and its program disagree", r17, lambda s: s.update(tabprog=s["tabprog"].replace("16 in (s.Z[a], s.Z[b])", "8 in (s.Z[a], s.Z[b])"))),\n         ("the head doesn\'t say how it stands", r16,')
print('bad',bad,sorted(T))
if '--write' in sys.argv and not bad:
    for f,t in T.items(): open(D+f,'w',encoding='utf8').write(t)
    print('written')
