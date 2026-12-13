import difflib, sys, subprocess
W = sys.argv[1]
pairs = [("36-s17-null-infinity.parent.md","36-s17-null-infinity.head.md"),
         ("45-s26-exterior.parent.md","45-s26-exterior.head.md"),
         ("40.parent.md","40.head.md")]
for a,b in pairs:
    A = open(f"{W}/{a}",encoding="utf-8").read().split()
    B = open(f"{W}/{b}",encoding="utf-8").read().split()
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    print("=====", a)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op != "equal":
            print(op, "| OLD:", " ".join(A[max(i1-3,0):i1]), "[[", " ".join(A[i1:i2]), "]]", " ".join(A[i2:i2+3]))
            print("   ", "| NEW:", " ".join(B[max(j1-3,0):j1]), "[[", " ".join(B[j1:j2]), "]]", " ".join(B[j2:j2+3]))
