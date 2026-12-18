"""R-W-RR49: apply patch sets, in order, to a scratch copy of the reader's edition and check them.

Copies assemble.py, lint.py, STYLE.md, OUTLINE.md and chapters/ of the edition (read only) into BUILD, then applies
each patch file named on the command line, in the order given. For every patch, at the moment it is applied:
  * its old string must occur exactly once in its file;
  * no line of the result that the patch touches and that was not already there may exceed 120 characters;
  * no such line may start (after leading blanks) with |, =, -, +, *, > or "N." (a wrapped line that Markdown would
    read as a table, a heading underline, a list item or a quotation);
  * the new string must not contain a file or program name or code (a .py, .json, .md or .tsv name, a backtick).
Then runs `python3 assemble.py --check` and `python3 lint.py --chapters` in BUILD (never in the edition).

--selftest runs the checks on four deliberately bad patches (an absent old string, a doubled one, a 121-character
line, a wrapped line starting with "- ") and on one good one, and fails unless exactly the bad ones are refused.

Run: python3 apply_all.py BUILD PATCHFILE...      or      python3 apply_all.py --selftest
"""
import json
import os
import re
import shutil
import subprocess
import sys

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
BAD_START = re.compile(r'^\s*([|=\-+*>]|\d+\.(\s|$))')
CODEY = re.compile(r'`|\b[\w-]+\.(py|json|md|tsv|sh)\b')


def check_one(text, p):
    """return (problems, new_text)"""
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
        probs.append('file or program name or code in the new text')
    return probs, text[:i] + p['new'] + text[j:]


def apply_files(build, files):
    total_bad = 0
    for f in files:
        ps = json.load(open(f, encoding='utf-8'))
        bad = 0
        for p in ps:
            path = os.path.join(build, 'chapters', p['file'].split('chapters/')[-1])
            text = open(path, encoding='utf-8').read()
            probs, new = check_one(text, p)
            if probs:
                bad += 1
                print(f"  BAD {p.get('id', '?')}: {'; '.join(probs)}")
            else:
                open(path, 'w', encoding='utf-8').write(new)
        print(f'{f}: {len(ps)} patches applied in order, {bad} refused')
        total_bad += bad
    return total_bad


def copy_edition(build):
    if os.path.exists(build):
        shutil.rmtree(build)
    os.makedirs(build)
    for name in ('assemble.py', 'lint.py', 'STYLE.md', 'OUTLINE.md'):
        shutil.copy2(os.path.join(P, name), build)
    shutil.copytree(os.path.join(P, 'chapters'), os.path.join(build, 'chapters'))


def run_tools(build):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    ok = True
    for cmd in (['python3', 'assemble.py', '--check'], ['python3', 'lint.py', '--chapters']):
        r = subprocess.run(cmd, cwd=build, capture_output=True, text=True, env=env)
        out = (r.stdout + r.stderr).strip()
        print(f"$ {' '.join(cmd)}   (exit {r.returncode})")
        print(out[-3000:] if out else '(no output)')
        ok = ok and r.returncode == 0
    return ok


def selftest():
    text = 'alpha beta gamma\ndelta epsilon\nbeta again\n'
    cases = [
        ({'id': 'absent', 'old': 'zeta', 'new': 'eta'}, True),
        ({'id': 'doubled', 'old': 'beta', 'new': 'b'}, True),
        ({'id': 'long', 'old': 'delta epsilon', 'new': 'x' * 121}, True),
        ({'id': 'wrapped-dash', 'old': 'delta epsilon', 'new': 'delta\n- epsilon'}, True),
        ({'id': 'code', 'old': 'delta epsilon', 'new': 'delta lint.py'}, True),
        ({'id': 'good', 'old': 'delta epsilon', 'new': 'delta\nepsilon, wrapped'}, False),
    ]
    ok = True
    for p, should_fail in cases:
        probs, _ = check_one(text, p)
        got = bool(probs)
        print(f"  {p['id']:13} refused={got} expected={should_fail} {'OK' if got == should_fail else 'FAIL'}")
        ok = ok and got == should_fail
    print('SELFTEST OK' if ok else 'SELFTEST FAILED')
    return ok


if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']:
        sys.exit(0 if selftest() else 1)
    build, files = sys.argv[1], sys.argv[2:]
    copy_edition(build)
    nbad = apply_files(build, files)
    tools_ok = run_tools(build)
    print('ALL APPLIED AND CLEAN' if nbad == 0 and tools_ok else 'NOT CLEAN')
    sys.exit(0 if nbad == 0 and tools_ok else 1)
