Frozen copy of the coupling module for the jets pass's store p1A, made 2026-12-12T09:38Z from S/wpz/run/code
(WP-Z's fixed module, CONFIRMED WITH THE FIXED COPY by R-WP-Z). Keep for the life of the store.
cplmod.py 2d86d7ddae457d524ffc2a8708bc6b09, cpl.py a0a5a88b, seedr.py b97e2e71, cplcheck.py 30b26e93.
Run order (R-WP-Z and R-WP-L4): after both p1A workers exit at DONE.json, under wpd.py 15288c29 (WP-GF's fix,
R-WP-GF m1), before WP-L4's install:
  D=$S/cplmod_p1A/code; M=$D/cplmod.py
  WPCPL_RUN=$R WPCPL_NAME=cpl timeout 5900 nice -n 19 python3 $S/wpdp/wpd.py addq $R cpl $M both   (repeat to 0 chunks)
  python3 $D/cplcheck.py $R cpl 2d86d7ddae457d524ffc2a8708bc6b09
  python3 $S/wpdp/wpd.py verify $R
