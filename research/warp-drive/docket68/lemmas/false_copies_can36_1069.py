"""false copies of Can361069.lean: each has one word changed and must be refused. python3.11 -B false_copies_can36_1069.py"""
import subprocess, os, tempfile
HERE=os.path.dirname(os.path.abspath(__file__)); t=open(HERE+"/Can361069.lean",encoding="utf-8").read(); LEAN="/root/sci/bin/lean/lean"
CH=[("(a*d - b*b)*(y*y) := by grind","(a*d + b*b)*(y*y) := by grind"),("a*x*x + 2*b*x*0 + d*0*0 = a*x*x","a*x*x + 2*b*x*0 + d*0*0 = a*x*x + b"),("48 - (6 + 6) = 36","48 - (6 + 3) = 36"),("10*10 - 4*20 = 20","10*10 - 4*20 = 10"),
("D - 2*2 = 0 ↔ D = 4","D - 2*2 = 0 ↔ D = 5"),("(h : ¬ C p.cst) : ∀ g f","(h : ¬ S p.cst p.six p.fil) : ∀ g f"),("(y : c + (g + h) ≤ N) : k*c + (k*g + k*h) ≤ M*N","(y : c + (g + h) ≤ N) : k*c + (k*g + k*h) ≤ k*M"),
("(y2 : c + h ≤ N) :\n    k*c + k*g ≤ M*N ∧ k*c + k*h","(y2 : c + h ≤ N) :\n    k*c + k*g + k*h ≤ M*N ∧ k*c + k*h"),("(∃ m, h ≤ m ∧ g*m ≤ N) ↔ g*h ≤ N","(∃ m, h ≤ m ∧ g*m ≤ N) ↔ g + h ≤ N"),("7 + 3 + 14 = 24","6 + 3 + 14 = 24"),("4 + 8 + 3 + 1 = 16","4 + 7 + 3 + 1 = 16"),
("(good : C c0) (p : Place) (h : p.cst = c0)","(good : C c0) (p : Place) (h : p.six = c0)")]
n=0
for a,b in CH:
    assert t.count(a)==1,a
    d=tempfile.mkdtemp(); f=d+"/F.lean"; open(f,"w",encoding="utf-8").write(t.replace(a,b)); r=subprocess.run([LEAN,f],capture_output=True,text=True); bad="error" in r.stdout+r.stderr; n+=bad
    os.remove(f); os.rmdir(d)
    if not bad: print("NOT REFUSED",b)
print("%d of %d false copies refused"%(n,len(CH)))
