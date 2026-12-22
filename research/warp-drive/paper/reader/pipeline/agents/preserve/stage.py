#!/usr/bin/env python3
"""PRESERVE: stage the pipeline's code and small records (read-only on every source; cp -p; md5 verified).

usage: python3 -I stage.py [--dry]
Writes S/preserve/stage/pipeline/<dest>/..., S/preserve/manifest.tsv (staged) and S/preserve/excluded.tsv (left out).
Never writes outside S/preserve/.
"""
import hashlib, os, subprocess, sys, fnmatch

S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
P = S + '/preserve'
STAGE = P + '/stage/pipeline'
MB = 1048576
LOGMAX = 200 * 1024
CODE_EXT = {'py', 'sh', 'c', 'cpp', 'h', 'md', 'txt', 'json', 'cfg', 'tsv', 'log', 'out', 'diff', 'md5', 'sha256',
            'prov', 'csv', 'patch'}
CODE_NAMES = {'Makefile', 'MD5SUMS', 'README', 'README.txt', 'README.md'}
NEVER_EXT = {'npz', 'npy', 'pkl', 'pyc', 'ckpt', 'so', 'o'}

# (dest, src, mode, include-prefixes or None, exclude-patterns, allow-bin-prefixes)
SPEC = [
    ('wpd', S + '/wpdp', 'all', None, ['runs/*'], ['ref/tB2/']),
    ('gf/wpgf', S + '/wpgf', 'all', ['fix/gf/', 'patch/', 'tests/', 'diag/', 'NOTES.md', 'orig_md5.txt', 'run.sh'],
     [], []),
    ('gf/rwpgf_code_fix', S + '/rwpgf/code_fix', 'all', None, ['code/*'], []),
    ('l4/wpl4_patch', S + '/wpl4/patch', 'all', None, ['old_v1/*', 'old_wpd3/*', 'old_wpd4/*'], []),
    ('l4/rwpl4_code_fix', S + '/rwpl4/code_fix', 'all',
     ['wpd.py.diff', 'wpd.py.rwpl4-over-wpl4.diff', 'wpdp/wpd.py', 'wpdp/run/', 'wpdp/l4/'], [], []),
    ('cplmod', S + '/cplmod_p1A', 'all', None, [], []),
    ('cpf2', S + '/cpfmod2gf_p1A', 'all', None, [], []),
    ('cpf', S + '/cpfmod_p1A', 'all', None, [], []),
    ('axmod', S + '/axmod_p1A', 'all', None, [], []),
    ('prov', S + '/prov_p1A', 'all', None, ['test/*', 'p1Acopy/*', 'pilot/*'], []),
    ('wpf/code_fix', S + '/rwpf/code_fix', 'all', None, [], []),
    ('wpf/builder', S + '/wpf', 'filter', None, [], []),
    ('wpp/code_fix', S + '/rwpp/code_fix', 'all', None, [], []),
    ('wpp/builder', S + '/wpp', 'filter', None, ['sg/*'], []),
    ('wpe/code_fix', S + '/rwpe/code_fix', 'all', None, [], []),
    ('wpe/builder', S + '/wpe', 'filter', None, [], []),
    ('wpek', S + '/wpek', 'filter', None, [], []),
    ('wph', S + '/rwph/code_fix/wph', 'all', None, [], []),
    ('prodbg/rphig_code_fix', S + '/rphig/code_fix', 'all', None,
     ['ck/*', 'ck_fix/*', 'ck_orig/*', 'ck_real/*', 'ckp_fix/*', 'ckp_orig/*', 'gres_P1/*', 'gres_P2/*', 'tB2/*'], []),
    ('prod-cfg', S + '/prodprep', 'filter',
     ['cfg/', 'prod/', 'run_s1A/', 'conv1/', 'tests/', 'build/make.log', 'costs.py', 'layouts.py', 'NOTES.md',
      'BRIEF.md'], ['run_s1A/build/*', '*.pid'], []),
    ('ref-cfg', S + '/bsolv', 'all',
     ['HANDOFF.md', 's1C_r/s1C.cfg', 's1C_r/s1C.log', 's1C_r/s1C.log.aborted', 's1B_r/s1B.cfg', 's1B_r/postB.sh',
      'post_run.sh'], [], []),
]


def md5(path):
    h = hashlib.md5()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def is_elf(path):
    try:
        with open(path, 'rb') as f:
            return f.read(4) == b'\x7fELF'
    except OSError:
        return False


def decide(rel, full, mode, incl, excl, allowbin):
    """Return None to stage, or a reason string to leave out."""
    if incl is not None and not any(rel == p or (p.endswith('/') and rel.startswith(p)) for p in incl):
        return 'not-selected'
    if any(fnmatch.fnmatch(rel, e) for e in excl):
        return 'excluded-dir'
    parts = rel.split('/')
    if '__pycache__' in parts:
        return 'pycache'
    if 'runs' in parts[:-1]:
        return 'runs'
    name = parts[-1]
    ext = name.rsplit('.', 1)[-1] if '.' in name else ''
    size = os.path.getsize(full)
    if ext in NEVER_EXT:
        return 'npz-or-binary-store'
    if size > MB:
        return 'over-1MB'
    if ext in ('log', 'out') and size > LOGMAX:
        return 'log-over-200KB'
    if ext == 'bin' and not any(rel.startswith(a) for a in allowbin):
        return 'binary-data'
    if is_elf(full):
        return 'executable-binary'
    if mode == 'filter' and not (ext in CODE_EXT or name in CODE_NAMES):
        return 'not-code-or-record'
    return None


def main():
    dry = '--dry' in sys.argv
    man = []
    exc = []
    for dest, src, mode, incl, excl, allowbin in SPEC:
        nsel = 0
        for root, dirs, files in os.walk(src, followlinks=False):
            dirs.sort()
            relroot = os.path.relpath(root, src)
            relroot = '' if relroot == '.' else relroot + '/'
            for d in list(dirs):
                rd = relroot + d + '/'
                if any(fnmatch.fnmatch(rd + 'x', e) for e in excl) or d == '__pycache__' or d == 'runs':
                    dirs.remove(d)
                    exc.append((dest, rd, os.path.join(root, d), 0, 'dir-not-walked'))
                elif incl is not None and not any(p.startswith(rd) or rd.startswith(p) for p in incl if p.endswith('/')) \
                        and not any(p.startswith(rd) for p in incl):
                    dirs.remove(d)
            for fn in sorted(files):
                full = os.path.join(root, fn)
                rel = os.path.relpath(full, src)
                if os.path.islink(full):
                    exc.append((dest, rel, full, 0, 'symlink'))
                    continue
                why = decide(rel, full, mode, incl, excl, allowbin)
                size = os.path.getsize(full)
                if why == 'not-selected':
                    nsel += 1
                    continue
                if why is not None:
                    exc.append((dest, rel, full, size, why))
                    continue
                man.append((dest, rel, full, size))
            # symlinked dirs are not followed; record them
            for d in list(dirs):
                fd = os.path.join(root, d)
                if os.path.islink(fd):
                    exc.append((dest, os.path.relpath(fd, src) + '/', fd, 0, 'symlink-dir'))
        if nsel:
            exc.append((dest, '(%d files outside the selected paths)' % nsel, src, 0, 'not-selected'))
    if dry:
        tot = sum(m[3] for m in man)
        print('would stage %d files, %d bytes' % (len(man), tot))
        by = {}
        for m in man:
            d = m[0]
            by.setdefault(d, [0, 0]); by[d][0] += 1; by[d][1] += m[3]
        for d, (n, b) in by.items():
            print('  %-24s %5d %10d' % (d, n, b))
        return
    bad = 0
    rows = []
    for dest, rel, full, size in man:
        out = os.path.join(STAGE, dest, rel)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        if os.path.exists(out):
            print('exists, refusing to overwrite:', out); bad += 1; continue
        subprocess.run(['cp', '-p', full, out], check=True)
        a, b = md5(full), md5(out)
        if a != b:
            print('MD5 MISMATCH', full, a, b); bad += 1
        rows.append((dest, rel, full, size, b, 'ok' if a == b else 'MISMATCH'))
    with open(P + '/manifest.tsv', 'w') as f:
        f.write('dest\trel\tsource\tbytes\tmd5\tverify\n')
        for r in rows:
            f.write('\t'.join(map(str, r)) + '\n')
    with open(P + '/excluded.tsv', 'w') as f:
        f.write('dest\trel\tsource\tbytes\treason\n')
        for r in exc:
            f.write('\t'.join(map(str, r)) + '\n')
    print('staged %d files, %d bytes, %d problems' % (len(rows), sum(r[3] for r in rows), bad))


if __name__ == '__main__':
    main()
