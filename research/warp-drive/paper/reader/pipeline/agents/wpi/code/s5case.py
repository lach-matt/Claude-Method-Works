"""S5 (WP-I): binding to the case.  Reads case.txt (def:appc-canonical) and digests.txt (def:appc-digest, eq:appc-sums)
and refuses unless every check below passes.

  * the sha256 of case.txt equals the case line of digests.txt and the expected case digest given by the caller
    (the production default is the digest of the (1, D_A) production, PROD-PREP / assemble.log);
  * the sha256 of digests.txt equals the expected one (if the caller gives one);
  * a block is located by its header line "block i j F p N_t N_s M_e"; the header must name the element and field asked
    for (a wrong element is refused);
  * the sha256 of the block's bytes equals its digest in digests.txt; the integers parsed from those bytes, written back in
    the canonical form, give the same bytes (so the digest binds the integers used, not only the file);
  * the number of nonzero z, the sums S1, S2, S0 (eq:appc-sums) and z000, z100, z010, z001 equal digests.txt's.

Every output of S5 records the case digest, the digests.txt digest and the digest of every block it read, and the run's
parameters (set_run): the case row, p, (N_t, N_s) and the angular degrees M_e admitted.  set_run refuses unless every
block header of case.txt carries that p and (N_t, N_s) and an admitted M_e, and the blocks are exactly the five fields
of each element of the row's layout; check_binding refuses an output bound to another row, p or degrees.
"""
import hashlib, os, sys
import numpy as np

FIELDS = ('R', 'm', 'n', 'W', 's')
PROD_CASE_SHA = '51bac7e8da23544268f2415448d5a0ff34828dcd1bb3bb6f467b96a3b2d235d3'
PROD_DIGESTS_SHA = 'c96e8a09d04d7aa61fb94c008793307c638da091c4cbce5f6fdd275b31e42601'


class Refused(Exception):
    pass


def sha256_file(path, bufsize=1 << 22):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        while True:
            b = f.read(bufsize)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def load_digests(path):
    """digests.txt -> dict(case=sha, blocks={(i, j, F): dict(sha, nonzero, S1, S2, S0, z000, z100, z010, z001)})"""
    out = dict(case=None, blocks={}, handoff={})
    with open(path) as f:
        for line in f:
            w = line.split()
            if not w:
                continue
            if w[0] == 'case' and w[1] == 'sha256':
                out['case'] = w[2]
            elif w[0] == 'handoff':
                out['handoff'][int(w[1])] = w[3]
            elif w[0] == 'block':
                i, j, F = int(w[1]), int(w[2]), w[3]
                d = {}
                k = 4
                while k < len(w):
                    key = w[k]; val = w[k + 1]
                    d[key] = val if key == 'sha256' else int(val)
                    k += 2
                out['blocks'][(i, j, F)] = d
    if out['case'] is None or not out['blocks']:
        raise Refused('digests file %s has no case digest or no block lines: nothing binds' % path)
    return out


class Case:
    """A bound case.  Construction checks the case and digests.txt digests; read_block checks one block."""

    def __init__(self, case_path, digests_path, expect_case=PROD_CASE_SHA, expect_digests=PROD_DIGESTS_SHA):
        self.case_path, self.digests_path = case_path, digests_path
        if not (os.path.exists(case_path) and os.path.exists(digests_path)):
            raise Refused('case.txt or digests.txt missing (digests.txt is required: nothing binds without it)')
        self.digests_sha = sha256_file(digests_path)
        if expect_digests is not None and self.digests_sha != expect_digests:
            raise Refused('digests.txt sha256 %s is not the expected %s' % (self.digests_sha, expect_digests))
        self.D = load_digests(digests_path)
        self.case_sha = sha256_file(case_path)
        if self.case_sha != self.D['case']:
            raise Refused('case.txt sha256 %s differs from digests.txt case line %s' % (self.case_sha, self.D['case']))
        if expect_case is not None and self.case_sha != expect_case:
            raise Refused('case.txt sha256 %s is not the expected case %s' % (self.case_sha, expect_case))
        # block offsets from the header lines
        self.offsets = {}
        self.headers = {}
        self.run = None
        order = []
        off = 0
        with open(case_path, 'rb') as f:
            for line in f:
                if line.startswith(b'block '):
                    w = line.split()
                    key = (int(w[1]), int(w[2]), w[3].decode())
                    if key in self.offsets:
                        raise Refused('block %s appears twice in case.txt' % (key,))
                    self.offsets[key] = off
                    self.headers[key] = tuple(int(q) for q in w[4:8])
                    order.append(key)
                off += len(line)
        self.size = off
        self.order = order
        if set(order) != set(self.D['blocks']):
            raise Refused('the blocks of case.txt and of digests.txt differ')
        canon = sorted(order, key=lambda k: (k[0], k[1], FIELDS.index(k[2])))
        if order != canon:
            raise Refused('case.txt blocks are not in the canonical order')

    def set_run(self, row, p, NtNs, Ms, elements):
        """bind the run's parameters: refuse unless every block header carries p, (N_t, N_s) and an admitted M_e, and the
        blocks are the five fields of each element (1-based (i, j)) of the row's layout"""
        want = {(i, j, F) for (i, j) in elements for F in FIELDS}
        if set(self.order) != want:
            raise Refused('case.txt holds blocks %s, not the five fields of the elements %s of row %s' % (
                sorted(set(self.order) ^ want)[:4], sorted(elements), row))
        for key in self.order:
            hp, hNt, hNs, hMe = self.headers[key]
            if hp != p:
                raise Refused('block %s carries p = %d, not the run\'s p = %d' % (key, hp, p))
            if (hNt, hNs) != tuple(NtNs):
                raise Refused('block %s carries (N_t, N_s) = (%d, %d), not the run\'s %s' % (key, hNt, hNs, tuple(NtNs)))
            if hMe not in Ms:
                raise Refused('block %s carries M_e = %d, not one of the run\'s %s' % (key, hMe, list(Ms)))
        self.run = dict(row=row, p=int(p), NtNs=[int(q) for q in NtNs], M=[int(q) for q in Ms])
        return self.run

    def ends(self, key):
        """the bytes of a block: from its header to the next header (or the end of the file)"""
        a = self.offsets[key]
        later = [o for o in self.offsets.values() if o > a]
        b = min(later) if later else self.size
        return a, b

    def read_block(self, i, j, F, want_object=False):
        """returns dict(p, shape=(Nt+1, Ns+1, Me+1), Z=flat list of ints (a-major, then b, then k), sha, ...)"""
        key = (i, j, F)
        if key not in self.offsets:
            raise Refused('no block %s in the case' % (key,))
        a, b = self.ends(key)
        with open(self.case_path, 'rb') as f:
            f.seek(a)
            raw = f.read(b - a)
        sha = hashlib.sha256(raw).hexdigest()
        dg = self.D['blocks'][key]
        if sha != dg['sha256']:
            raise Refused('block %s: sha256 %s differs from digests.txt %s' % (key, sha, dg['sha256']))
        lines = raw.split(b'\n')
        if lines[-1] != b'':
            raise Refused('block %s does not end with a line feed' % (key,))
        lines = lines[:-1]
        h = lines[0].split()
        if h[0] != b'block' or (int(h[1]), int(h[2]), h[3].decode()) != key:
            raise Refused('block header %r does not name element (%d,%d) field %s' % (lines[0], i, j, F))
        p, Nt, Ns, Me = (int(q) for q in h[4:8])
        if self.run is not None and (p != self.run['p'] or [Nt, Ns] != self.run['NtNs'] or Me not in self.run['M']):
            raise Refused('block %s header (p %d, N_t %d, N_s %d, M_e %d) is not the run\'s %s' % (key, p, Nt, Ns, Me, self.run))
        n1, n2, n3 = Nt + 1, Ns + 1, Me + 1
        Z = [0] * (n1 * n2 * n3)
        nz = 0; S1 = 0; S2 = 0; S0 = 0
        prev = (-1, -1)
        out_lines = [lines[0]]
        for ln in lines[1:]:
            w = ln.split(b' ')
            aa, bb = int(w[0]), int(w[1])
            if not (0 <= aa < n1 and 0 <= bb < n2) or (aa, bb) <= prev:
                raise Refused('block %s: line (a, b) = (%d, %d) out of range or out of order' % (key, aa, bb))
            prev = (aa, bb)
            vals = [int(q) for q in w[2:]]
            if not vals or vals[-1] == 0 or len(vals) > n3:
                raise Refused('block %s: line (%d, %d) is not canonical' % (key, aa, bb))
            base = (aa * n2 + bb) * n3
            sab = (-1) ** (aa + bb)
            for k, z in enumerate(vals):
                if z:
                    Z[base + k] = z
                    nz += 1
                    S1 += z
                    S2 += z if (k % 2 == 0) == (sab == 1) else -z
                    if aa % 2 == 0 and bb % 2 == 0 and k % 2 == 0:
                        S0 += z if ((aa + bb + k) // 2) % 2 == 0 else -z
            out_lines.append(b' '.join([w[0], w[1]] + [str(z).encode() for z in vals]))
        # the integers written back canonically give the same bytes
        if b'\n'.join(out_lines) + b'\n' != raw:
            raise Refused('block %s: the parsed integers do not reproduce the canonical string' % (key,))
        got = dict(nonzero=nz, S1=S1, S2=S2, S0=S0, z000=Z[0], z100=Z[1 * n2 * n3], z010=Z[1 * n3], z001=Z[1])
        for kk, v in got.items():
            if kk in dg and dg[kk] != v:
                raise Refused('block %s: %s = %d differs from digests.txt %d' % (key, kk, v, dg[kk]))
        out = dict(key=key, p=p, shape=(n1, n2, n3), Z=Z, sha=sha, checks=got)
        if want_object:
            out['z'] = np.array(Z, dtype=object).reshape(n1, n2, n3)
        return out

    def check_values(self, blk):
        """re-check S1, S2, S0, nonzero and the four spot coefficients on integers held in memory (a second guard: a
        coefficient altered after the block was read is refused here)"""
        n1, n2, n3 = blk['shape']; Z = blk['Z']; key = blk['key']
        nz = S1 = S2 = S0 = 0
        for idx, z in enumerate(Z):
            if z:
                aa, rem = divmod(idx, n2 * n3); bb, k = divmod(rem, n3)
                nz += 1; S1 += z
                S2 += z if (aa + bb + k) % 2 == 0 else -z
                if aa % 2 == 0 and bb % 2 == 0 and k % 2 == 0:
                    S0 += z if ((aa + bb + k) // 2) % 2 == 0 else -z
        got = dict(nonzero=nz, S1=S1, S2=S2, S0=S0, z000=Z[0], z100=Z[n2 * n3], z010=Z[n3], z001=Z[1])
        dg = self.D['blocks'][key]
        for kk, v in got.items():
            if kk in dg and dg[kk] != v:
                raise Refused('block %s (in memory): %s = %d differs from digests.txt %d' % (key, kk, v, dg[kk]))
        return True

    def binding(self, keys):
        """the record that every output carries"""
        out = dict(case_sha256=self.case_sha, digests_sha256=self.digests_sha,
                   blocks={'%d %d %s' % k: self.D['blocks'][k]['sha256'] for k in keys})
        if self.run is not None:
            out['run'] = dict(self.run)
        return out


def check_binding(rec, case):
    """refuse an output whose binding record does not match the bound case"""
    b = rec.get('binding')
    if not b:
        raise Refused('output carries no binding record')
    if b['case_sha256'] != case.case_sha or b['digests_sha256'] != case.digests_sha:
        raise Refused('output bound to case %s / digests %s, not to %s / %s' % (b['case_sha256'][:12], b['digests_sha256'][:12],
                                                                               case.case_sha[:12], case.digests_sha[:12]))
    if case.run is not None and b.get('run') != case.run:
        raise Refused('output bound to the run %s, not to this run %s (row, p, (N_t, N_s), M)' % (b.get('run'), case.run))
    for k, s in b['blocks'].items():
        i, j, F = k.split()
        if case.D['blocks'].get((int(i), int(j), F), {}).get('sha256') != s:
            raise Refused('output records block %s with digest %s, not the case\'s' % (k, s[:12]))
    return True


if __name__ == '__main__':
    c = Case(sys.argv[1], sys.argv[2])
    print('case', c.case_sha, 'digests', c.digests_sha, len(c.order), 'blocks')
    for key in c.order[:int(sys.argv[3]) if len(sys.argv) > 3 else 0]:
        b = c.read_block(*key)
        print(key, b['p'], b['shape'], b['checks']['nonzero'], 'OK')
