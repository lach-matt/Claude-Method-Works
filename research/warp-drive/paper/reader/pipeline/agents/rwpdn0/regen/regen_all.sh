#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn0/regen/code || exit 9
echo "== derive.py (no phase A cache)"; python3 derive.py > ../derive.log 2>&1; echo "derive exit $?"
echo "== derive2.py"; python3 derive2.py > ../derive2.log 2>&1; echo "derive2 exit $?"
echo "== derive3.py"; python3 derive3.py > ../derive3.log 2>&1; echo "derive3 exit $?"
md5sum gen_n0.py gen_k.py gen_u.py gen_n0.pkl derive_phaseA.pkl
