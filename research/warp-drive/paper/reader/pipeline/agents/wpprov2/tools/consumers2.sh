#!/bin/bash
# WP-PROV2 item 2 (step 2c) and item 6: the consumer runs, one at a time, each through job.sh (stub, no store) or drun.sh
# (bound to the p1A copy's digest), every one reading its s1 from a file.  usage: consumers.sh STEP...
#   F_stub   F on the stub at the dump's s1, from the file s1_dump.json        (adopted: 11.928497971430534)
#   F_p1A    F on the p1A copy, hybrid, at s1_dump.json, drun pass_0/F         (adopted: 12.321921895471224)
#   F_s1h    F on the p1A copy, hybrid, at s1_h_demo.json, drun pass_0/F_s1h   (another s1: the figure moves)
#   G_stub   G on the stub at s1_dump.json, result to pass_0/G_stub.json       (adopted SF_o: 14.560788566205085)
#   G_s1h    G at s1_h_demo.json: refused (SLAB-G's dump is at the dump's s1)
#   G_p1A    G on the p1A copy, hybrid, at s1_dump.json, drun pass_0/G         (adopted SF_o: 15.69463915381859)
#   WL2      W-L2's final variant ad_wpf on the stub at s1_dump.json (cached build) (adopted: query 11.435774124039838,
#            deep 11.406814498097589, covq 11.402180695328438)
#   WL2_p1A_build  item 6, phase 1: the provider's build on the p1A copy, hybrid, kept under a store-bound cache
#            (WD_STORE_CACHE=1, WD_PHASE=build; tools/patch6.py), drun pass_0/WL2_p1A_build
#   WL2_p1A  the same through the provider on the p1A copy, hybrid, from that build (or a fresh one), drun pass_0/WL2_p1A
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2
O=$P/out/pass_0; RUN=$P/p1Acopy; L=$P/logs/consumers.log
EV=ev/wppdump_s1_-2.0_mu1e-05_sb0.0003_x0.2.npz; SG=sg/sgdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz
log() { echo "$(date -u +%FT%TZ) $*" >> $L; }
for s in "$@"; do
  log "start $s"
  case $s in
    F_stub) cd $P/cons/wpf && WPF_OUT=$O/F_stub WPPROV_S1=$O/s1_dump.json $P/job.sh pass_0_F_stub.log 5400 python3 wpfrun.py 1 A ;;
    F_p1A)  cd $P/cons/wpf && $P/drun.sh $RUN pass_0/F $O/F/wpfrun_s1_A.json pass_0_F.log 5400 env WPF_OUT=$O/F \
              WPPROV_STORE=$RUN WPPROV_CASE=1A WPPROV_TRACE=60 WPPROV_ACCT=$O/F/acct.json WPPROV_S1=$O/s1_dump.json python3 wpfrun.py 1 A ;;
    F_s1h)  cd $P/cons/wpf && $P/drun.sh $RUN pass_0/F_s1h $O/F_s1h/wpfrun_s1_A.json pass_0_F_s1h.log 5400 env WPF_OUT=$O/F_s1h \
              WPPROV_STORE=$RUN WPPROV_CASE=1A WPPROV_TRACE=60 WPPROV_ACCT=$O/F_s1h/acct.json WPPROV_S1=$O/s1_h_demo.json python3 wpfrun.py 1 A ;;
    G_stub) cd $P/cons/wpp && WPP_RW=0 WPP_OUT=$O/G_stub.json WPPROV_S1=$O/s1_dump.json $P/job.sh pass_0_G_stub.log 5400 python3 wpp_e2e.py $EV $SG 50 ;;
    G_s1h)  cd $P/cons/wpp && WPP_RW=0 WPP_OUT=$O/G_s1h.json WPPROV_S1=$O/s1_h_demo.json $P/job.sh pass_0_G_s1h.log 600 python3 wpp_e2e.py $EV $SG 50 ;;
    G_p1A)  cd $P/cons/wpp && $P/drun.sh $RUN pass_0/G $O/G.json pass_0_G.log 5400 env WPP_RW=0 WPP_OUT=$O/G.json \
              WPPROV_STORE=$RUN WPPROV_CASE=1A WPPROV_TRACE=60 WPPROV_S1=$O/s1_dump.json python3 wpp_e2e.py $EV $SG 50 ;;
    WL2)    cd $P/cons/wl2 && WPF_OUT=$O/WL2 WPPROV_S1=$O/s1_dump.json $P/job.sh pass_0_WL2.log 5900 python3 wdrun2.py $O/WL2/var1_ad_wpf.json ;;
    WL2_p1A_build) cd $P/cons/wl2 && $P/drun.sh $RUN pass_0/WL2_p1A_build $O/WL2_p1A/wdv_ad_wpf_build.json pass_0_WL2_p1A_build.log 5900 \
              env WPF_OUT=$O/WL2_p1A WPPROV_STORE=$RUN WPPROV_CASE=1A WPPROV_TRACE=60 WPPROV_S1=$O/s1_dump.json WD_STORE_CACHE=1 WD_PHASE=build \
              python3 wdrun2.py $O/WL2_p1A/var1_ad_wpf.json ;;
    WL2_p1A) cd $P/cons/wl2 && $P/drun.sh $RUN pass_0/WL2_p1A $O/WL2_p1A/wdv_ad_wpf.json pass_0_WL2_p1A.log 5900 env WPF_OUT=$O/WL2_p1A \
              WPPROV_STORE=$RUN WPPROV_CASE=1A WPPROV_TRACE=60 WPPROV_S1=$O/s1_dump.json WD_STORE_CACHE=1 python3 wdrun2.py $O/WL2_p1A/var1_ad_wpf.json ;;
    *) echo "unknown step $s"; rc=2 ;;
  esac
  rc=$?
  log "end $s rc $rc"
done
