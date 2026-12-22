#!/bin/bash
# the WP-L4 patch against R-WP-D's fixed code (S/rwpd/code_fix = S/wpdp: wpd.py 1477e3e6, run/worker.sh dfb8bd63):
# wpd.py and run/worker.sh as unified diffs, l4/letters6.py and l4/phic_fast.py (R-PHI-F's phic.py, byte copy) as new
# files; wpd_run.sh, code/ and ref/ unchanged.  Source of the patched state: wpd5/.
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4
diff -u --label wpdp/wpd.py --label wpdp/wpd.py fix/wpd_fix.py wpd5/wpd.py > patch/wpd.py.diff
diff -u --label wpdp/run/worker.sh --label wpdp/run/worker.sh fix/worker_fix.sh wpd5/run/worker.sh > patch/worker.sh.diff
mkdir -p patch/l4; cp wpd5/l4/letters6.py patch/l4/letters6.py; cp wpd5/l4/phic_fast.py patch/l4/phic_fast.py
md5sum fix/wpd_fix.py wpd5/wpd.py fix/worker_fix.sh wpd5/run/worker.sh wpd5/l4/letters6.py wpd5/l4/phic_fast.py \
  ../rphif/code_fix/phic.py fix/wpd_run_fix.sh wpd5/run/wpd_run.sh patch/wpd.py.diff patch/worker.sh.diff > patch/MD5SUMS
for f in $(cd wpd5 && find code ref -type f | sort); do cmp -s wpd5/$f ../wpd/$f || echo "DIFFERS from S/wpd: $f"; done
cat patch/MD5SUMS; wc -l patch/*.diff; grep -c '^-[^-]' patch/wpd.py.diff
for f in $(cd wpd5 && find code -type f | sort); do cmp -s wpd5/$f ../wpdp/$f || echo "DIFFERS from S/wpdp (the long run): $f"; done
