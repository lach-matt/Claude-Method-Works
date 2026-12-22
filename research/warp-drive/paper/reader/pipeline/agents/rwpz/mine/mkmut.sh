#!/bin/bash
# R-WP-Z: build mutated code trees under rwpz/mut/<name>/code and a selftest pointing at each
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad; B=$S/rwpz
mk() { name=$1; rm -rf $B/mut/$name; mkdir -p $B/mut/$name; cp -r $B/run/code $B/mut/$name/code; cp -r $B/run/ref $B/mut/$name/ref
       sed "s#os.path.join(S_, 'rwpz', 'run', 'code')#os.path.join(S_, 'rwpz', 'mut', '$name', 'code')#" $B/wpz_selftest.py > $B/mut/$name/st.py; }
mk c2a; sed -i 's/        Fv = f \* 0.5$/        Fv = f * (0.5 * (1 + 1e-5))/' $B/mut/c2a/code/seedr.py
mk c2b; sed -i 's/        Fv = f \* 0.5$/        Fv = f * (0.5 * (1 + 1e-9))/' $B/mut/c2b/code/seedr.py
mk c2c; sed -i 's/        Fu = f \* ig \* (-1.0)$/        Fu = f * ig * (-1.0) * (1 + 1e-5)/' $B/mut/c2c/code/seedr.py
mk c5a; sed -i 's/        Rj = SR.seed_jets(Ut, Vt, uj, N)\[0\]$/        Rj = SR.seed_jets(Ut, Vt, uj, N)[0] * (1.0 + 1e-9)/' $B/mut/c5a/code/cpl.py
for n in c2a c2b c2c c5a; do echo "$n: $(diff -r $B/run/code $B/mut/$n/code | grep '^[<>]' | tr '\n' ' ')"; grep -c "mut', '$n'" $B/mut/$n/st.py; done
