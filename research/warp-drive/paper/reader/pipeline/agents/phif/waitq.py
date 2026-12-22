"""Wait (poll every 15 s, at most ARG1 seconds) until the queue log grows or no q2.sh is running; print the new lines."""
import os, sys, time, subprocess
L = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/phif/out/queue.log'
n0 = os.path.getsize(L); t0 = time.time(); lim = float(sys.argv[1])
def q2_alive():
    return subprocess.run(['pgrep', '-f', 'phif/q2.sh'], capture_output=True).returncode == 0
while time.time() - t0 < lim:
    if os.path.getsize(L) != n0 or not q2_alive():
        break
    time.sleep(15)
with open(L) as f:
    f.seek(n0); print(f.read().rstrip())
print('q2 alive:', q2_alive(), '| waited %.0f s' % (time.time() - t0))
