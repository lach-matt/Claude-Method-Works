#!/bin/bash
# does a fetch by URL in a blobless clone apply the clone's filter?  local repositories only
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
G=$S/rwpd/git/urlfetch; rm -rf $G; mkdir -p $G; cd $G
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=$G/gitconfig HOME=$G
printf '[user]\n\tname = Test\n\temail = test@example.invalid\n[commit]\n\tgpgsign = false\n[init]\n\tdefaultBranch = main\n' > $G/gitconfig
git init -q --bare origin.git; git -C origin.git config uploadpack.allowFilter true; git -C origin.git config uploadpack.allowAnySHA1InWant true
O=file://$G/origin.git
git init -q seed; cd seed; git checkout -q -b br; mkdir -p jets/t1; echo a > jets/t1/a.txt; git add -A; git commit -q -m A; git push -q $O br; cd $G
for c in byurl byname; do git clone -q --no-checkout --single-branch --branch br --filter=blob:none $O $c; git -C $c sparse-checkout set --cone jets/t1; git -C $c checkout -q br; done
cd seed; mkdir -p elem; head -c 20000000 /dev/urandom > elem/big.bin; git add -A; git commit -q -m B; git push -q $O br; cd $G
git -C byurl fetch -q $O br; git -C byname fetch -q origin br
for c in byurl byname; do echo "$c: objects $(du -sk $c/.git/objects | cut -f1) KB"; done
rm -rf $G
