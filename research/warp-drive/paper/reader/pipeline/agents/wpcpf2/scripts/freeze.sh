#!/bin/bash
# make the frozen copy for p1A: W/cpfmod2_p1A/{code,vm.py,code.md5}; refuses if it exists
set -eu
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf2
D=$W/cpfmod2_p1A
[ -e $D ] && { echo "exists: $D"; exit 1; }
mkdir -p $D
cp -a $W/code $D/code
find $D/code -name __pycache__ -type d -prune -exec rm -rf {} +
cp -a $W/vm.py $D/vm.py
( cd $D/code && find . -type f | sort | xargs md5sum ) > $D/code.md5
python3 - $D/code <<'PY'
import sys, os, re, ast, hashlib
d = sys.argv[1]
s = open(os.path.join(d, 'cpfmod2.py')).read()
pin = ast.literal_eval(re.search(r'PIN = (\{[^\n]*\})', s).group(1))
bad = [f for f, m in pin.items() if hashlib.md5(open(os.path.join(d, f), 'rb').read()).hexdigest() != m]
print('PIN files', len(pin), 'mismatch', bad)
sys.exit(1 if bad else 0)
PY
md5sum $D/code/cpfmod2.py $D/code/cpfcheck2.py $D/code/cpfself2.py $D/code/cpfq.py $D/code/cpfsplit.py $D/vm.py
