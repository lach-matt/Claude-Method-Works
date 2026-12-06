#!/bin/sh
# PREFLIGHT: section 10, the files with md5 (first 8 hex)
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt
cd $S
m() { for f in "$@"; do [ -f "$f" ] && printf '%s `%s`; ' "$(md5sum "$f" | cut -c1-8)" "$f"; done | sed 's/; $//'; }
echo '## 10. Files (all under S/pflt/; md5, first eight hex digits)'
echo
echo "- **The evaluators (copies of comb27/levelM_dz.py, md5 38c26247, patched):**"
echo "  - run/levelM_dz.py = patch1 applied; it holds PF_K3T/PF_K3FAC, PF_GRES, PF_HMAX/PF_R22/PF_R22Q and PF_HCAP."
echo "  - run/levelM_pf5.py = patch5 (PF_TAU, PF_SLABM) + patch6 (PF_CELLF) + PF_G1X."
echo "  - run/levelM_pf7.py = pf5 + patch7, the recorded front."
echo "  - run/levelM_pf8.py = pf7 + patch8, PF_K3SET."
echo "  - Controls: patch1 is inert without its switches (F0 = XSC, computed); on pf5, R5 reproduces XSC in all four cases (computed); pf7's C7p equals pf5's C7 in all four cases (computed); patch8 changes nothing unless PF_K3SET = 1 (deduced from the code)."
echo "  - md5s: $(m run/levelM_dz.py run/levelM_pf5.py run/levelM_pf7.py run/levelM_pf8.py run/patch1.py run/patch5.py run/patch6.py run/patch7.py run/patch8.py)"
echo "- **The run drivers:** $(m run/pf.sh run/runR.sh run/one.sh), and the batch scripts run/batch*.sh. Every start and end, with rc and peak RSS, is in run/runs.done, and each run's log is run/j_*.log."
echo "- **Analysis:** $(m run/cost.py run/collect.py run/front.py run/frontsel.py run/t7.py run/mk6.py run/mk6r.py run/s5tab.py run/s5attr.py run/ceq.py run/rd.py item8.py runstats.py)"
echo "- **K₃ lower bounds:** $(m k3scan/scan.py k3scan/reform.py k3scan/cmpfinal.py probe/probe.py k3scan/L_1A.json k3scan/L_2A.json k3scan/L_1S.json k3scan/L_2S.json). The scans are k3scan/scan_*_{glob,fine,final}.npz."
echo "- **Records:** run/levelV_s<seed>_4_<u>_vq_dDK_<run>.json, for the runs F0, R0–R5, RGE, RGG, KF1, KF1.05, KF1.10, KF1.32, XF1, T5step_tau_strip, T5step_tau_opt_strip, T5all, C7, C7p, C7g, C7r, C7s1.02 and C7s1.08 (u = −2.0 for D_A, −1.1 for D*). The XSC records are COMB27's, in S/comb27/ (read only)."
echo "- **Notes and drafts:** NOTES.md and draft/."
