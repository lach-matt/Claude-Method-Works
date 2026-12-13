#!/bin/bash
# queue 3: after q2, validation at WPE's four tightest cells: TMK m <= 1 at 2^-6, 2^-8, 2^-10 over seven x (chart A
# and B), float m <= 1 at centre and coarse corners, m = 0 at every level's corners; then 2^-12 at x = -0.5
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf
while pgrep -f "q2.sh" > /dev/null; do sleep 15; done
X="-0.953125,-0.75,-0.5,-0.25,-0.046875,0.25,0.75"
./job.sh logs/val1.log 5400 python3 code/val.py val/va_s1.json 1 1 1 6,8,10 coarse "-0.3005160093307495,0.23199999332427979;0.7442479729652405,0.41756701469421387" "$X"
./job.sh logs/val2.log 5400 python3 code/val.py val/va_s2.json 2 1 1 6,8,10 coarse "-0.8196449875831604,-0.24800002574920654;-0.6617149710655212,0.6209999918937683" "$X"
echo "$(date -u +%FT%TZ) q3 done" >> logs/q3.log
