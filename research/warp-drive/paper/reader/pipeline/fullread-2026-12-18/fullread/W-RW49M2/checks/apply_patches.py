"""W-RW49M2: apply patches.json to a copy of the base and check it with the paper's own tools.

  python3 apply_patches.py --selftest
      the per-patch checks on deliberately bad patches (absent, doubled, 121 characters, wrapped "- ", wrapped "N.",
      a file name) and one good one; fails unless exactly the bad ones are refused.
  python3 apply_patches.py BASE PATCHES OUT
      copies BASE (a chapters/ directory built by merge/run.sh) to OUT, applies PATCHES in order, each checked at the
      moment it is applied (old string exactly once; touched new lines at most 120 characters; no wrapped line starting
      with |, =, -, +, *, > or "N."; no file, program or code in the new text), then runs `sh merge/check.sh OUT`
      (assemble.py --check and lint.py --chapters) and requires "problems 0", "0 hit(s)" and assemble rc 0.
      Also checks that no patch touches the lines of RR45-r2-1 (a confirm step may replace that patch).
  python3 apply_patches.py --negative BASE PATCHES OUT
      negative controls: (i) the patches applied twice: every one must be refused the second time; (ii) the patches
      applied to the repository's own chapter (without the merged patch lists): the two whose old text is RR49-r2-2's
      wording (W-RW49M2-3, -4) must be refused; the others are reported.
"""
import json
import os
import re
import shutil
import subprocess
import sys

S = '/tmp/claude-0/s/973586964190/scratchpad'
REPO_CH = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
BAD_START = re.compile(r'^\s*([|=\-+*>]|\d+\.(\s|$))')
CODEY = re.compile(r'`|\b[\w-]+\.(py|json|md|tsv|sh|txt|out)\b|(?i:\bprograms?\b|\bcode\b|\bscripts?\b|\bcomputations?\b|'
                   r'\bcomputer\b|\bnumerically\b|\bsympy\b)')
RR45 = f'{S}/fullread/C-X/patches.final.json'


def check_one(text, p):
    probs = []
    n = text.count(p['old'])
    if n != 1:
        return [f'old occurs {n} times'], text
    i = text.index(p['old'])
    a = text.rfind('\n', 0, i) + 1
    j = i + len(p['old'])
    b = text.find('\n', j)
    b = len(text) if b < 0 else b
    seg = text[a:i] + p['new'] + text[j:b]
    old_lines = set(text[a:b].split('\n'))
    for k, line in enumerate(seg.split('\n')):
        if line in old_lines:
            continue
        if len(line) > 120:
            probs.append(f'line of {len(line)} characters: {line[:40]}...')
        if k > 0 and BAD_START.match(line):
            probs.append(f'wrapped line starts badly: {line[:40]}...')
    if CODEY.search(p['new']) and not CODEY.search(p['old']):
        probs.append('file, program or code in the new text')
    return probs, text[:i] + p['new'] + text[j:]


def apply(chdir, patches, quiet=False):
    refused = []
    for p in patches:
        path = os.path.join(chdir, p['file'])
        text = open(path, encoding='utf-8').read()
        probs, new = check_one(text, p)
        if probs:
            refused.append(p['id'])
            if not quiet:
                print(f"  REFUSED {p['id']}: {'; '.join(probs)}")
        else:
            open(path, 'w', encoding='utf-8').write(new)
            if not quiet:
                print(f"  applied {p['id']}")
    return refused


def fresh(src, dst):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def rr45_clear(base, patches):
    """no patch's old span may meet the lines that RR45-r2-1 wrote (with a margin of 8 lines each side)"""
    text = open(os.path.join(base, '83-localised-data.md'), encoding='utf-8').read()
    r = [p for p in json.load(open(RR45, encoding='utf-8')) if p['id'] == 'RR45-r2-1'][0]
    assert text.count(r['new']) == 1, 'RR45-r2-1 text not found once in the base'
    i = text.index(r['new'])
    lo, hi = text.count('\n', 0, i) + 1, text.count('\n', 0, i + len(r['new'])) + 1
    ok = True
    for p in patches:
        k = text.index(p['old'])
        a, b = text.count('\n', 0, k) + 1, text.count('\n', 0, k + len(p['old'])) + 1
        clash = not (b < lo - 8 or a > hi + 8)
        ok = ok and not clash
        print(f"  {p['id']:12} base lines {a}-{b}{'   CLASHES with RR45-r2-1' if clash else ''}")
    print(f'  RR45-r2-1 occupies base lines {lo}-{hi}; {"no patch near it" if ok else "A PATCH IS NEAR IT"}')
    return ok


def run_check(out):
    r = subprocess.run(['sh', f'{S}/merge/check.sh', out], capture_output=True, text=True)
    o = r.stdout + r.stderr
    print('\n'.join('  ' + l for l in o.strip().splitlines()[-4:]))
    good = (re.search(r'problems 0\b', o) and re.search(r'\b0 hit\(s\)', o) and 'assemble rc=0' in o)
    return bool(good)


def selftest():
    text = 'alpha beta gamma\ndelta epsilon\nbeta again\n'
    cases = [
        ({'id': 'absent', 'old': 'zeta', 'new': 'eta'}, True),
        ({'id': 'doubled', 'old': 'beta', 'new': 'b'}, True),
        ({'id': 'long', 'old': 'delta epsilon', 'new': 'x' * 121}, True),
        ({'id': 'wrapped-dash', 'old': 'delta epsilon', 'new': 'delta\n- epsilon'}, True),
        ({'id': 'wrapped-num', 'old': 'delta epsilon', 'new': 'delta\n3. epsilon'}, True),
        ({'id': 'file-name', 'old': 'delta epsilon', 'new': 'delta lint.py'}, True),
        ({'id': 'program', 'old': 'delta epsilon', 'new': 'delta by a computation'}, True),
        ({'id': 'good-120', 'old': 'delta epsilon', 'new': 'y' * 120}, False),
        ({'id': 'good', 'old': 'delta epsilon', 'new': 'delta\nepsilon, wrapped'}, False),
    ]
    ok = True
    for p, should in cases:
        probs, _ = check_one(text, p)
        got = bool(probs)
        print(f"  {p['id']:13} refused={got} expected={should} {'OK' if got == should else 'FAIL'}")
        ok = ok and got == should
    print('SELFTEST OK' if ok else 'SELFTEST FAILED')
    return ok


def main(base, pfile, out):
    patches = json.load(open(pfile, encoding='utf-8'))
    print(f'{len(patches)} patches; base 83 md5 checked by the caller')
    print('RR45-r2-1 region:')
    clear = rr45_clear(base, patches)
    fresh(base, out)
    print('applying:')
    refused = apply(out, patches)
    print('check.sh:')
    tools = run_check(out)
    ok = clear and not refused and tools
    print('ALL APPLIED AND CLEAN' if ok else 'NOT CLEAN')
    return ok


def negative(base, pfile, out):
    patches = json.load(open(pfile, encoding='utf-8'))
    ok = True
    fresh(base, out)
    apply(out, patches, quiet=True)
    again = apply(out, patches, quiet=True)
    c1 = sorted(again) == sorted(p['id'] for p in patches)
    print(f'(i) second application: {len(again)} of {len(patches)} refused  {"OK" if c1 else "FAIL"}')
    fresh(REPO_CH, out)
    ref = apply(out, patches, quiet=True)
    c2 = {'W-RW49M2-3', 'W-RW49M2-4'} <= set(ref)
    print(f'(ii) on the repository chapter (no merged lists): refused {ref}  '
          f'{"OK (the r2-2 sites refuse)" if c2 else "FAIL"}')
    shutil.rmtree(out)
    ok = c1 and c2
    print('NEGATIVE CONTROLS OK' if ok else 'NEGATIVE CONTROLS FAILED')
    return ok


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--selftest']:
        sys.exit(0 if selftest() else 1)
    if a and a[0] == '--negative':
        sys.exit(0 if negative(*a[1:]) else 1)
    sys.exit(0 if main(*a) else 1)
