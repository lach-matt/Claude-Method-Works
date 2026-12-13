import shutil, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pd0texts
REPO = pd0texts.REPO
HERE = os.path.dirname(os.path.abspath(__file__))
dst = os.path.join(HERE, 'base')
if os.path.exists(dst): shutil.rmtree(dst)
shutil.copytree(REPO, dst, ignore=shutil.ignore_patterns('PAPER.md', 'build', 'render', '__pycache__', 'solver', 'maps'))
p = os.path.join(dst, 'chapters', '71-explicit-constants.md')
t = open(p, encoding='utf-8').read()
t = pd0texts.apply(t, pd0texts.parse())
open(p, 'w', encoding='utf-8').write(t)
print('base written')
