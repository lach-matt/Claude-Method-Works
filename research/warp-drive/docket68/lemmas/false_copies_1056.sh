#!/bin/bash
# eight false copies of Exclusion1056.lean; each has to be refused
cd "$(dirname "$0")"; n=0; T="$(mktemp -d)"
try() { python3.11 -B - "$1" "$2" > "$T/F.lean" <<'PY'
import sys; s = open('Exclusion1056.lean').read(); a, b = sys.argv[1:3]; assert s.count(a) >= 1, a; print(s.replace(a, b, 1))
PY
if /root/sci/bin/lean/lean "$T/F.lean" > /dev/null 2>&1; then echo "SLIPPED: $2"; else n=$((n+1)); fi; }
try 'f (m x) = - f x) (x' 'f (m x) = f x) (x'
try 'f (b, a) = - f (a, b)) (a' 'f (b, a) = f (a, b)) (a'
try '(-d) = a * b * c * d' '(-d) = - (a * b * c * d)'
try 'n * (n - 1) ≠ 2 * 4' 'n * (n - 1) ≠ 2 * 3'
try '- (a * d - b * c)' '(a * d - b * c)'
try 'kinds % 2 = 1)' 'kinds % 2 = 0)'
try '= - (m (t + 1) - m t)' '= (m (t + 1) - m t)'
try '[1, 4, 6, 4, 1]' '[1, 4, 9, 16, 25]'
echo "$n of 8 refused"
