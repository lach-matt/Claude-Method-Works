"""write cplmod.py's PIN: the md5 of every file already pinned there, plus cpl.py, seedr.py (WP-Z: the seed radius of the
(u, v) weights), the engine files and the weight files (run once the code is final)"""
import os, re, ast, glob, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(HERE, 'cplmod.py')).read()
old = ast.literal_eval(re.search(r'PIN = (\{[^\n]*\})', s).group(1))
files = sorted(set(old) | {'cpl.py', 'seedr.py', 'ref/final3_s1.json', 'ref/final3_s2.json'} |
               {os.path.relpath(f, HERE) for f in glob.glob(os.path.join(HERE, 'eng', '*.py'))})
pin = {f: hashlib.md5(open(os.path.join(HERE, f), 'rb').read()).hexdigest() for f in files}
s = re.sub(r'PIN = \{[^\n]*\}', lambda m: 'PIN = ' + repr(pin), s, count=1)
open(os.path.join(HERE, 'cplmod.py'), 'w').write(s)
print(pin)
