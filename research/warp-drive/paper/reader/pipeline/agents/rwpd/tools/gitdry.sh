#!/bin/bash
# Dry run of wpd_run.sh move against local repositories only (never GitHub).
# usage: gitdry.sh SCRIPT CASE   (SCRIPT: path of the wpd_run.sh to test; CASE: plain|race_push|race_lsr|signfail|ignore)
set -u
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
SCRIPT=$1; CASE=$2; G=$S/rwpd/git/$CASE.$(basename $(dirname $(dirname $SCRIPT)))
rm -rf $G; mkdir -p $G; cd $G
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=$G/gitconfig HOME=$G
cat > $G/gitconfig <<EOC
[user]
	name = Test
	email = test@example.invalid
[commit]
	gpgsign = false
[init]
	defaultBranch = main
[protocol "file"]
	allow = always
EOC
git init -q --bare origin.git
git -C origin.git config uploadpack.allowFilter true
git -C origin.git config uploadpack.allowAnySHA1InWant true
ORIGIN=file://$G/origin.git
# commit A: what the session repository holds
git init -q seed; cd seed; git checkout -q -b ccr-test-ckpt
mkdir -p jets/old elem; echo old > jets/old/x.txt; head -c 1000000 /dev/urandom > elem/small.bin
[ "$CASE" = ignore ] && printf '*.part*\n' > .gitignore
git add -A; git commit -q -m A; git push -q $ORIGIN ccr-test-ckpt; cd $G
git clone -q $ORIGIN session; git -C session checkout -q ccr-test-ckpt
# commit B on the origin only: a 40 MB blob the session repository does not have (production's later element files)
cd seed; mkdir -p scratch; head -c 40000000 /dev/urandom > scratch/big.bin; git add -A; git commit -q -m B; git push -q $ORIGIN ccr-test-ckpt; cd $G
# a packed run
RUN=$G/t1; mkdir -p $RUN/pack; TAG=wpd_t1
echo '{"background": "prov:test"}' > $RUN/config.json; echo "verify ok" > $RUN/verify.out
head -c 3000000 /dev/urandom > $RUN/pack/$TAG.tar
(cd $RUN/pack && sha256sum $TAG.tar > $TAG.tar.sha256 && split -b 1M -d -a 2 $TAG.tar $TAG.tar.part && sha256sum $TAG.tar.part* > parts.sha256 && rm -f $TAG.tar)
# the shim: a competing push by "production" just before our push (race_push) or before ls-remote (race_lsr)
REALGIT=$(command -v git); mkdir -p $G/shim
cat > $G/shim/git <<EOS
#!/bin/bash
# race_lsr: production pushes after our push and before our check (the original's ls-remote, the fixed code's fetch)
for a in "\$@"; do
  if { [ "$CASE" = race_lsr ] && [ "\$a" = push ]; }; then touch $G/pushed_seen; continue; fi
  if { [ "$CASE" = race_push ] && [ "\$a" = push ]; } || { [ "$CASE" = race_lsr ] && [ -e $G/pushed_seen ] && { [ "\$a" = ls-remote ] || [ "\$a" = fetch ]; }; }; then
    if [ ! -e $G/raced ]; then touch $G/raced
      (cd $G/seed && $REALGIT fetch -q $ORIGIN ccr-test-ckpt && $REALGIT reset -q --hard FETCH_HEAD && echo prod >> prod.txt && $REALGIT add prod.txt && $REALGIT commit -q -m P && $REALGIT push -q $ORIGIN ccr-test-ckpt) >&2
      echo "[shim] production pushed before our \$a" >&2; fi; fi
done
exec $REALGIT "\$@"
EOS
chmod +x $G/shim/git
if [ "$CASE" = signfail ]; then
  printf '[commit]\n\tgpgsign = true\n[gpg]\n\tformat = ssh\n[gpg "ssh"]\n\tprogram = /bin/false\n[user]\n\tsigningkey = /nonexistent.pub\n' >> $G/gitconfig
fi
echo "== move ($CASE) with $SCRIPT"
PATH=$G/shim:$PATH WPD_ORIGIN=$ORIGIN WPD_REPO=$G/session WPD_CKBR=ccr-test-ckpt bash $SCRIPT move $RUN; echo "rc=$?"
echo "== after"
echo "clone objects: $(du -sk $RUN/ckpt_clone/.git/objects | cut -f1) KB; alternates: $(cat $RUN/ckpt_clone/.git/objects/info/alternates 2>/dev/null)"
echo "worktree files: $(cd $RUN/ckpt_clone && find . -path ./.git -prune -o -type f -print | sort | tr '\n' ' ')"
echo "local parts left: $(ls $RUN/pack | tr '\n' ' ')"; [ -f $RUN/MOVED.md ] && cat $RUN/MOVED.md
echo "origin head: $(git -C origin.git log --oneline ccr-test-ckpt | head -3 | tr '\n' '|')"
echo "parts in origin head: $(git -C origin.git ls-tree -r --name-only ccr-test-ckpt | grep -c 'jets/t1/wpd_t1.tar.part')"
B=$(git -C origin.git rev-parse ccr-test-ckpt:scratch/big.bin 2>/dev/null); have=no   # looked up in the files: cat-file would lazy-fetch it
[ -e $RUN/ckpt_clone/.git/objects/${B:0:2}/${B:2} ] && have=loose
for i in $RUN/ckpt_clone/.git/objects/pack/*.idx; do [ -e "$i" ] && git show-index < $i | grep -q $B && have=packed; done
echo "big.bin in clone's own objects: $have"
if [ -n "${RERUN:-}" ]; then echo "== rerun"; rm -f $G/raced $G/pushed_seen; touch $G/raced; PATH=$G/shim:$PATH WPD_ORIGIN=$ORIGIN WPD_REPO=$G/session WPD_CKBR=ccr-test-ckpt bash $SCRIPT move $RUN; echo "rc=$?"
  echo "local parts left: $(ls $RUN/pack | tr '\n' ' ')"; echo "parts in origin head: $(git -C origin.git ls-tree -r --name-only ccr-test-ckpt | grep -c 'jets/t1/wpd_t1.tar.part')"; fi
du -sh $G
