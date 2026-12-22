### The output and its digest {#sec:appc-digest}

The integers of a case are not printed. This section fixes a canonical form of them, a digest of that form, and three
exact checks per block.

**Definition {#def:appc-canonical}** (The canonical string.) A block is the set of integers z^(ij,F)_abk of one element
(i, j) and one field F, with its p. The canonical string of a block consists of ASCII characters: the digits, the
letters, the space (character 32), the hyphen-minus (character 45) and the line feed (character 10). It is the
following lines, each ended by a line feed:
- a header line: the word "block", then i, j, the letter R, m, n, W or s of F, p, N_t, N_s and M_e;
- for each pair (a, b) for which some z_abk ≠ 0, in the order of a and then b, a line with a, b and then
  z_ab0, z_ab1, …, z_abK, where K is the largest k with z_abk ≠ 0 (entries with k ≤ K that are zero are written 0).

Integers are written in decimal without leading zeros (zero as 0), a negative integer with a hyphen-minus before it, and
consecutive items of a line are separated by one space. The canonical string of the case is the concatenation of the
canonical strings of its blocks, in the order of i, then j, then F in the order R, m, n, W, s.

The canonical string carries the same information as the integers, and the integers can be read back from it.

**Definition {#def:appc-digest}** (The digest.) The digest of a string of ASCII characters is the hash function SHA-256
of the Secure Hash Standard [[pending:ref-fips-180-4]] applied to the sequence of its character numbers, one byte per
character, written as 64 hexadecimal digits 0–9, a–f (the 32 bytes of the hash, each as two digits). The digest of a
case, of a block and of a hand-off state ([[def:appc-handoff]]) is the digest of its canonical string.

The three block sums of a block are the integers

    S₁ := Σ z_abk = 10^p G(1, 1, 1),      S₂ := Σ (−1)^(a+b+k) z_abk = 10^p G(−1, −1, −1),
    S₀ := Σ_(a, b, k even) (−1)^((a+b+k)/2) z_abk = 10^p G(0, 0, 0),                                     {#eq:appc-sums}

the identities holding because T_n(1) = 1, T_n(−1) = (−1)^n and T_n(0) = cos(nπ/2); G is the block's G^F_ij of
[[eq:appc-fields]].

**Remark {#rem:appc-digest}** (What the digest and the sums check.) SHA-256 is a fixed function, so the equation
"digest of the canonical string of Z = the printed digest" is a definite statement about a set Z of integers, which
anyone can test. If it fails, Z is not the rule's output. If it holds, Z equals the rule's output unless the two collide
under SHA-256; no collision of SHA-256 is known, but a digest of 256 bits cannot separate all sets of integers, and the
inference is not a theorem. Nothing in this appendix rests on it: the certificate of [[sec:appc-certification]] is a
theorem about the rule's exact output, and whoever carries out the rule and the certification on its output has the
whole argument, digest or not. The digest says that the certified numbers printed in [[sec:appc-outcomes]] belong to
the integers in hand, and the block digests and hand-off digests locate a discrepancy. The block sums are exact
checks: they are values of the block's polynomial at three points, a match proves those three values equal, and a
mismatch proves that the blocks differ.

### The residual in a form regular at the axes {#sec:appc-regular}
