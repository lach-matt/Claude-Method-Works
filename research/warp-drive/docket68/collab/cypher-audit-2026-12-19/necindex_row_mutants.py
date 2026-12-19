import sys, os, subprocess, shutil, re
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
P = "computational/necindex.py"; orig = open(P).read()
sys.path.insert(0, "computational")
import necindex as nx
rng = {0: 4, 1: 3, 2: 4, 3: 2, 4: 3, 5: 2}
def clean():
    for root, dirs, _ in os.walk("."):
        if "__pycache__" in dirs: shutil.rmtree(os.path.join(root, "__pycache__"))
def suite():
    a = subprocess.run([sys.executable, P, "--selftest"], capture_output=True, text=True).returncode
    b = subprocess.run([sys.executable, "-m", "unittest", "test_necindex_metadata"],
                       cwd="computational", capture_output=True, text=True).returncode
    return a, b
surv = []; total = 0
for r in nx.FAMILY:
    name = r[0]
    pat = re.compile(r'(\("%s",\s*)(\d+), (\d+), (\d+), (\d+), (\d+), (\d+)' % re.escape(name))
    m = pat.search(orig); assert m, name
    vals = [int(m.group(k)) for k in range(2, 8)]
    for i in range(6):
        nv = (vals[i] + 1) % rng[i]
        new = vals[:]; new[i] = nv
        mutated = orig[:m.start()] + m.group(1) + ", ".join(map(str, new)) + orig[m.end():]
        open(P, "w").write(mutated); clean(); total += 1
        a, b = suite()
        if a == 0 and b == 0: surv.append((name, "TVMQBA"[i], vals[i], nv))
open(P, "w").write(orig); clean()
print(f"{total} single-coordinate row mutants; survivors {len(surv)}")
for s in surv: print("  ", s)
