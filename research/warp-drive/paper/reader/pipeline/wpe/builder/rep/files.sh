#!/bin/sh
# md5 table for the report's file section (run at assembly)
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad; cd $S/wpe || exit 1
for f in ev/levelM_ref.py ev/levelM_wpe.py ev/run1.sh ev/runR.sh ev/chainR.sh ev/rd.py \
  m/wpelib.py m/margins.py m/cdecomp.py m/r1m.py m/r1c.py m/nodecheck.py \
  r1/build_r1.py r1/ucheck.py r1/scalephi.py r1/mkpairs.py r2/ratetest.py r2/stub.py r2/selftest.py r2/validate.py \
  lib/slabg.py lib/phi.py lib/provider.py lib/ball.py jr.py pipe1.sh pipe2.sh pipe3.sh pipe4.sh pipe5.sh \
  r2/selftest.log jobs.log ev/cpu.log NOTES.md \
  m/margins_*.json m/cdecomp_*.json m/r1m_*_m4_1.01.json m/r1c_*_d*.json m/nodecheck.log r1/rates_*.json r1/ucheck_*.json \
  r1/phi_*_t.npz r1/phi_*_m4_1.01.npz r1/phi_*_c*.npz r2/validate_*.json ev/levelV_s*_B0.json ev/levelV_s*_R1t.json ev/levelV_s*_R1c2.json ev/levelV_s*_R1c2p.json ev/levelV_s*_R1c2px.json rep/assemble_wpe.sh rep/files.sh; do
  [ -f "$f" ] && printf '| `%s` | %s | %s |\n' "$f" "$(md5sum "$f" | cut -c1-8)" "$(stat -c %s "$f")"
done
