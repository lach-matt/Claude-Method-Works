"""write cplmod.py's PIN: the md5 of cpl.py, the engine files and the weight files (run once the code is final)"""
import os, re, glob, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
files = ['cpl.py'] + sorted(os.path.relpath(f, HERE) for f in glob.glob(os.path.join(HERE, 'eng', '*.py'))) + \
        ['ref/final3_s1.json', 'ref/final3_s2.json']
pin = {f: hashlib.md5(open(os.path.join(HERE, f), 'rb').read()).hexdigest() for f in files}
s = open(os.path.join(HERE, 'cplmod.py')).read()
s = re.sub(r'PIN = \{[^\n]*\}', 'PIN = ' + repr(pin), s, count=1)
open(os.path.join(HERE, 'cplmod.py'), 'w').write(s)
print(pin)
