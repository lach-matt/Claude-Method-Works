# push.sh "<title>" : add research/warp-drive, commit, push with retries, compare the remote head with ours
# Before use: put the two attribution lines that the session's own notes give in place of the line marked TRAILER,
# and take the author from the last commit (git log -1 --format='%an <%ae>'); neither is kept in this file.
cd /home/user/Claude-Method-Works; git add -A research/warp-drive
git commit -q -F - <<M
$1

TRAILER
M
for w in 0 2 4 8 16; do sleep $w; git push -q -u origin claude/warp-drive-theory-ditjk4 && break; done
git ls-remote origin claude/warp-drive-theory-ditjk4 | cut -c1-12; git rev-parse --short=12 HEAD; git status --short | head -3
