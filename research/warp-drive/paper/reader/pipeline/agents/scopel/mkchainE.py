# SCOPE-L: write chainE1..E6 (queue after chainA). Each waits (bounded) for the previous chain's PID file and for no levelL.py, then memory, then timeout 5900.
import os
G = os.path.dirname(os.path.abspath(__file__))
EK = "SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1"
E6 = "SH_ROT=1 SH_CSTAR=0.375 SK_JNT=1"
D1 = "SL_DG=1e-05,0.001870858654694431,0.01,3e-4,0.14"; D2 = "SL_DG=3e-05,0.0005612575964083293,0.003,1e-4,0.12"
LA = "SL_SCH=2 SL_K1L2=1"
A1 = "1 4 -2.0 1e-05"; A2 = "2 4 -2.0 3e-05"; S1 = "1 4 -1.1 1e-06"; S2 = "2 4 -1.1 3e-06"
Q = {
 'E1': [("_LF0", EK + " G0U_SFS=1e-6", A1), ("_LF0", EK + " G0U_SFS=1e-6", A2), ("_LNW", EK + " G0V_NW=0.76", A1), ("_LNF", EK + " G0V_NW=0.76 SL_NWF=1", A1)],
 'E2': [("_LNF5", EK + " G0V_NW=0.5 SL_NWF=1", A1), ("_LLA", EK + " " + LA + " " + D1, A1), ("_LLA", EK + " " + LA + " " + D2, A2), ("_LNF5", EK + " G0V_NW=0.5 SL_NWF=1", A2), ("_LNW6", EK + " G0V_NW=0.6", A1)],
 'E2b': [("_LLAc", EK + " " + LA + " G0U_SFS=0.6412", A1), ("_LLAc", EK + " " + LA + " G0U_SFS=0.3565", A2)],
 'E2c': [("_LCT", EK + " G0U_SFS=0.6412", A1), ("_LCT", EK + " G0U_SFS=0.3565", A2)],
 'E3': [("_LKJ", EK, S1), ("_LLA", EK + " " + LA, S1), ("_LK0", EK + " SL_KRS=1e-30", S1)],
 'E4': [("_LKJ", EK, S2), ("_LLA", EK + " " + LA, S2), ("_LK0", EK + " SL_KRS=1e-30", S2)],
 'E5': [("_LLA", E6 + " " + LA, "1 6 -2.0 1e-05"), ("_LK0", E6 + " SL_KRS=1e-30", "1 6 -2.0 1e-05"), ("_LLA", E6 + " " + LA, "1 6 -1.1 1e-06")],
 'E6': [("_LLA", "SH_ROT=1 SH_CSTAR=0.375 " + LA, "2 6 -2.0 3e-05"), ("_LLA", E6 + " " + LA, "2 6 -1.1 3e-06")],
}
prev = {'E1': 'cat:chainA.pid', 'E2': 'E1', 'E2b': 'E2', 'E2c': 'E2b', 'E3': 'E2c', 'E4': 'E3', 'E5': 'E4', 'E6': 'E5'}
import sys
ONLY = sys.argv[1:]
for k, jobs in Q.items():
    if ONLY and k not in ONLY: continue
    p = prev[k]; pf = 'chainA.pid' if p.startswith('cat:') else 'chain%s.pid' % p
    args = ' '.join('"%s|%s|%s|"' % j for j in jobs)
    s = f'''#!/bin/sh
cd {G}
echo $$ > chain{k}.pid
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
T0=$(date +%s)
while [ ! -s {pf} ] || kill -0 $(cat {pf}) 2>/dev/null || pgrep -f "scopel/levelL.py" >/dev/null; do
  sleep 20; if [ $(( $(date +%s) - T0 )) -gt 36000 ]; then echo "$(date +%T) chain{k} gave up waiting" >> runs.done; exit 3; fi
done
T0=$(date +%s)
while [ $(free -m | awk 'NR==2{{print $7}}') -lt 4000 ]; do echo "$(date +%T) chain{k} waits for memory" >> runs.done; sleep 60;
  if [ $(( $(date +%s) - T0 )) -gt 5400 ]; then echo "$(date +%T) chain{k} gave up on memory" >> runs.done; exit 4; fi; done
echo "$(date +%T) chain{k} starts" >> runs.done
JT=1800 exec timeout 5900 ./chainL.sh none {args}
'''
    open(os.path.join(G, 'chain%s.sh' % k), 'w').write(s); os.chmod(os.path.join(G, 'chain%s.sh' % k), 0o755)
print('ok')
