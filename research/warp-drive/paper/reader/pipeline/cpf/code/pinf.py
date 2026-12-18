"""write cpfmod.py's PIN: the md5 of cpf.py, cpfp.py, cpl.py, the engine files and the data files (run once the code is final)"""
import os, re, glob, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
files = ['cpf.py', 'cpfp.py', 'cpl.py', 'memguard.py', 'elements.py', 'elemfile.py', 'phic.py', 'prodbg.py', 'g0/jets.py', 'g0/sources.py',
         'g0/appC2_R528_264_40_48.npz', 'g0/appC_R528_264_40_48.npz', 'ref/final3_s1.json', 'ref/final3_s2.json'] + \
        sorted(os.path.relpath(f, HERE) for f in glob.glob(os.path.join(HERE, 'eng', '*.py')))
pin = {f: hashlib.md5(open(os.path.join(HERE, f), 'rb').read()).hexdigest() for f in files}
s = open(os.path.join(HERE, 'cpfmod.py')).read()
s = re.sub(r'PIN = \{[^\n]*\}', 'PIN = ' + repr(pin), s, count=1)
open(os.path.join(HERE, 'cpfmod.py'), 'w').write(s)
print(pin)
