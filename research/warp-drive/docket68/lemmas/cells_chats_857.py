#!/usr/bin/env python3
"""Item 857, brief 36-A: the 36 cells in the first conversations.

READ: every quote below, word for word, from the conversation export (drive/chats, read only).
COMPUTED here: the table's 36 gaps and how they move with the drawing; the cylinder's 976 cells; the beat of the
June equation; gravity's 36 parts in eight dimensions under the bulk's mirrors and swaps.
ASSUMED: nothing. Times are the export's own (UTC). Message numbers count from 0 in the export's order.

  python3 cells_chats_857.py             writes CELLS-CHATS-857.tsv beside this file
  python3 cells_chats_857.py --selftest  checks the quotes against the export, and the sums
  python3 cells_chats_857.py --mutants   broken copies, each of which must be caught
"""
import json
import math
import os
import re
import sys
from itertools import combinations_with_replacement as cwr
from itertools import permutations, product

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = '/home/user/'
CHATS = next(HOME + r + '/drive/chats/' for r in sorted(os.listdir(HOME))
             if os.path.isfile(HOME + r + '/drive/chats/INDEX.tsv'))
CONV = {
    '0da8fd78': ('2026-06', 'A theory to explore'),
    'f5fb44a9': ('2026-06', 'Cold fusion exploration'),
    '35d529f0': ('2026-07', 'indexing without prediction'),
    '5f7147b4': ('2026-07', 'The Method 1.4'),
    '2664a3b0': ('2026-07', 'cold fusion'),
    'f5080084': ('2026-07', 'genetic sinquencing'),
    '90e1dabf': ('2026-07', 'electromagnetism'),
    '71fbff63': ('2026-08', 'time travel'),
    '764406b9': ('2026-08', 'transitions'),
    '3851d6dc': ('2026-08', 'The Method 1.6'),
    'f2069859': ('2026-08', 'The Method 1.6.1'),
    '4945af0e': ('2026-08', 'The Method 1.7'),
    '182637ad': ('2026-08', '52'),
    '9c22daf0': ('2026-08', 'Void and transitions in the original-works project'),
}
# conversation, message, who (M, A = the assistant of that day, P = pasted in by M), words, about, says, became
ROWS = [
    ('0da8fd78', 2, 'M', 'It pertains to the current two dimensional model of the periodic table of the known elements',
     'start', 'the whole work starts at the wall chart', 'kept'),
    ('0da8fd78', 10, 'M', 'zero is a construct representation of nothing, I propose we consider making our origin point '
     'of this model be the closet measurable distance to zero',
     'nothing', 'nothing has no seat; the first seat is the nearest one to it', 'kept (hydrogen is the least cell)'),
    ('0da8fd78', 28, 'M', 'each element represented in color, and the negative spaces between and around the elements '
     'represented transparently',
     'empty cells', 'first time the empty places are drawn', 'kept; 512 empty places, not yet 36'),
    ('0da8fd78', 30, 'M', 'so can we surmise that the empty spaces contained within the model, are possible '
     'elements not '
     'yet discovered?',
     'empty cells', 'an empty place is a possible element', 'narrowed: most are shut by l under n or by the '
     'shell limit'),
    ('0da8fd78', 32, 'M', "let's treat these cells as indeed firm reservations rather than predicted addresses of low "
     'confidence',
     'empty cells', 'an empty place is a kept seat', 'withdrawn on 23 July (says nothing of how long a nucleus lasts)'),
    ('0da8fd78', 33, 'A', 'Math checks out (118 + 14 + 180 + 240 + 78 = 630).',
     'empty cells', 'the June count: 180 that cannot be, 240 overfull, 78 kept, 14 reached by lifting',
     'corrected on 23 July: 92 kept'),
    ('0da8fd78', 68, 'M', 'the empty space exist still as a measurable quantitative state, thus, there exists within a '
     'certain mathematical probability that other elements, not yet known, may exist within that space',
     'empty cells', 'each empty place carries a chance of being filled', 'laid aside in July; comes back at 851, 852'),
    ('0da8fd78', 71, 'M', 'we can further our exploration of unknown elements by the probably of its occurrence in a '
     'defined space at any particular point in time',
     'empty cells', 'search by the chance at a place and a time', 'laid aside in July; comes back at 852, 856'),
    ('0da8fd78', 78, 'M', 'Simplify it into a singular mathematical expression',
     'equation', 'the field equation in its one-line form is the answer to this', 'see section 1 of the page'),
    ('0da8fd78', 86, 'M', "Let's assign the name THE LACH ELEMENTAL FEILD EQUATION to this original equation.",
     'equation', 'the name', 'kept as a name; the paper took the lattice for its title on 24 July'),
    ('f5fb44a9', 93, 'A', 'the summation carries no element label and the prefactor is element-independent, so all 118 '
     'elements share one envelope',
     'equation', 'the equation tells no element from another', 'accepted by M (24, 25 July)'),
    ('f5fb44a9', 160, 'M', 'we can certainly down play the equation to a sort of honorable mention, or part of the '
     'process in creating the lattice',
     'equation', 'the equation steps back behind the lattice', 'stands'),
    ('f5fb44a9', 352, 'M', 'Try to fill in the voids contained within the 5d model',
     'empty cells', "M's first use of the word void", 'answer: whole columns are empty, none half full'),
    ('f5fb44a9', 396, 'M', 'each dimension of the 5 is a different perception of the same definition of an individual '
     'element',
     'lattice', 'each axis is one view of one thing', 'kept; the lattice grew to 8 axes that night'),
    ('35d529f0', 611, 'M', 'What if the shape of truly complete index is similar to a mobius form',
     'cylinder', 'the question that led to the cylinder', 'tested the same hour: two sides, so no twist'),
    ('35d529f0', 614, 'A', 'So it is a cylinder, not a Möbius band.',
     'cylinder', 'one side holds what grows up a series, the other what shrinks', 'kept'),
    ('35d529f0', 623, 'M', 'The Lach Index Lattice - A v-graded hydrogenic cylinder',
     'cylinder', 'the first name', 'became "over v", then on 29 July the name below'),
    ('35d529f0', 641, 'M', 'the goal is to describe what is occupying the voids the exist in perspective of each cell',
     'empty cells', 'something occupies the voids', 'answer then: the shell limit and l under n, seen as gaps'),
    ('35d529f0', 753, 'M', 'nothing does not mean nothing. In this case nothing is something definable',
     'nothing', 'nothing has a definition', 'kept; opens the book'),
    ('35d529f0', 776, 'A', 'The periodic table is not a closed index. E(X) = 36.',
     '36 cells', 'first count of the 36: the gaps in periods 1 to 3', 'kept; opens Part II of the book'),
    ('35d529f0', 1015, 'M', 'once an index is fully defined there is nothing to predict',
     '36 cells', 'what an index can still guess at is its gaps', 'kept: the 36 are its "prediction budget", all '
     'impossible'),
    ('35d529f0', 1053, 'M', 'when we have a void, it can be defined by definitions of its containment',
     'nothing', 'an empty place is known by what stands round it', 'kept as a way of working'),
    ('35d529f0', 1074, 'A', 'is a property of a *layout*, not of the table.',
     '36 cells', '36 with the usual chart, 106 with the f-block in line, 0 in the left-step table', 'kept'),
    ('35d529f0', 1297, 'M', 'the physical geometric shape is similar to a cylinder. Taking all aspects into play is the '
     'whole shape better represented as a two-body system?',
     'cylinder', 'two ends and what passes between them', 'proved the same hour: 165 + 330 + 345 + 136 = 976'),
    ('35d529f0', 1335, 'M', 'The Lach Cylinder: an index of transitions please',
     'cylinder', 'the name; its cells are passages, not states', 'kept'),
    ('35d529f0', 1366, 'A', 'The 36 vanish under a reordering of the group axis alone.',
     '36 cells', 'the gaps belong to the order in which groups are printed', 'kept; M asks on 3 August if they '
     'are gone'),
    ('2664a3b0', 5, 'A', 'fusion output cells and missing cells coincide',
     'empty cells', 'the chart of nuclei has gaps (9 up to Z = 9); fusion passes through three of them', 'kept'),
    ('f5080084', 19, 'M', 'an open index, is always trying to close itself',
     'empty cells', 'gaps pull', 'replaced the same evening by the next row'),
    ('90e1dabf', 4, 'M', 'An open index does not close itself, except where the closure operator is realised in the '
     "object's own structure.",
     'empty cells', 'gaps close from within only if the thing holds its own rule', 'kept as a law of the book'),
    ('90e1dabf', 7, 'A', "the memristor was named from the empty cell exactly as Chapter 1 reads the table's 36",
     'empty cells', 'in electricity one gap was a real thing not yet built', 'kept in the electromagnetism paper'),
    ('5f7147b4', 270, 'M', 'If we were to accept a null as a definition, which is what the book does, it would '
     'have to be '
     'an entirely other universe of physicality, which is currently unobservable to us, because we limited by our side '
     'of a braket',
     'nothing', 'a null, if it is anything, is another universe', 'written down as M\'s; "unclosable" by the book'),
    ('5f7147b4', 272, 'M', '14D is that null, and we can define to a limit, because of our perspective to it in the '
     'lattice framework',
     'nothing', 'the null has a place in the tower: the fourteenth', 'its fill lies between 0 and 0.42 in 100; no more'),
    ('5f7147b4', 276, 'M', 'merely because 13D exists there in the same way 1D exists in its own index',
     'nothing', 'a whole lattice is one point of a larger one', 'kept in the paper; the bulk of now has the '
     'same thought'),
    ('71fbff63', 10, 'M', "It's not a transfer of anything between two points on 9D, it's a connection, a bridge, that "
     'can only exist while none other do.',
     'corridor', 'the bridge, one at a time', 'comes back as 126 and the one corridor'),
    ('71fbff63', 76, 'M', "It's a bridge to a different universe, that is why it runs through 13D",
     'corridor', 'the bridge leads to another universe', 'kept as M\'s reading'),
    ('71fbff63', 122, 'M', 'it is physically possible so long as nothing physical is occupying the destination space?',
     'empty cells', 'a passage needs an empty place to arrive at', 'answer: enough, and not needed; "room left" is'),
    ('764406b9', 6, 'M', 'the input required to reach a destination is an input that breaks with at least one '
     'of our laws '
     'of physics, known and unidentified within this universe',
     'corridor', 'a universe is addressed by the law that differs there', 'led to the index of broken laws'),
    ('764406b9', 196, 'M', 'all universes are closed indecies which exist in the only truly open index which is the '
     'multiverse dimension',
     'bulk', 'many closed ones in one open one', '641: closed or open, by how it is written'),
    ('764406b9', 258, 'M', 'It is where transition occurs, but nothing occupies the space because it is open.',
     'empty cells', 'the unoccupied place is where passage happens', 'comes back on 28 August and at 641'),
    ('764406b9', 389, 'M', 'We assume the 36 just vanish. But what if actually they stay, just not where we can '
     'see them? '
     'Or the 36 might be occupied by factor/force that all these mechanisms act upon rather than an object',
     '36 cells', "M's own answer: hidden, not gone; a force, not a thing",
     'half kept: "where a law acts"; read again at 641 for the bulk\'s pull'),
    ('764406b9', 390, 'A', 'it decomposes **26 law + 10 convention**',
     '36 cells', 'most gaps are the mark of a law, ten are put off', 'corrected 23 hours later: 25 + 11'),
    ('764406b9', 391, 'M', 'The 36 are all the laws of physics that apply in this universe, each contained and defined. '
     'These are the changable parameters that allow and limit both time travel and multiverse travel',
     '36 cells', 'the 36 are the changeable settings of a universe', 'not kept then: two laws make them, not '
     'thirty-six'),
    ('764406b9', 392, 'A', 'E counts the cells on which a law acts that the index has no coordinate for.',
     '36 cells', 'the meaning that was kept', 'stands in the book and in Transitions 3.2'),
    ('764406b9', 409, 'A', 'A universe with exotic matter, no preferred frame, and unitary evolution.',
     'corridor', 'the index of broken laws has one cell it cannot hold', 'on 6 September the warp drive is '
     'seated there'),
    ('3851d6dc', 130, 'A', 'On the standard eighteen-column table it names, the split is **25 + 11**',
     '36 cells', "helium's own seat moves one cell from shut to put off", 'stands (Register 448)'),
    ('3851d6dc', 159, 'M', 'a closed index to contain its own open index multiverse',
     'bulk', 'the closed holds the open', 'granted; stays on the title page'),
    ('3851d6dc', 247, 'M', '1D is the destination. A 1D that can only be reached by traveling through 13D into 14D.',
     'corridor', 'through the null to a new beginning', "recorded as M's"),
    ('3851d6dc', 584, 'M', 'Nothing can exist out side of a universe.',
     'nothing', 'outside is no place', 'comes back at 769, 852'),
    ('f2069859', 60, 'M', 'So all nulls are just waiting for their true definition to be known',
     'nothing', 'no null is final', 'half granted'),
    ('4945af0e', 633, 'P', 'the 36-cell null matrix naturally acts as an inter-electronic perturbation operator',
     '36 cells', 'text from talks with another assistant: 6 by 6, full, called null matrix and corridor',
     'read, kept, not used; background only (28 August)'),
    ('182637ad', 120, 'M', 'The equation was developed in a 14D index built from the original 2D classroom '
     'periodic table.',
     'start', 'all of it was built up from the wall chart', 'stands'),
    ('182637ad', 200, 'M', 'no intention of absorbing that paper. It to give you an idea of how human '
     'observation is built',
     '36 cells', 'on the pasted text (2 : 10 : 24)', 'loosened at 856 for one comparison'),
    ('182637ad', 265, 'M', 'The void what how we describe the 36 empty cells in the 2D periodic table. Because '
     'the don\'t '
     'contain any element, then end up being the transition cells between measured dimension',
     '36 cells', "M's last word on them: the void is the 36, and they are the passages between dimensions",
     'not found in the compendia; left open by M (next but one row)'),
    ('9c22daf0', 1, 'A', 'The void↔transition↔dimension relationship is **written nowhere**',
     '36 cells', 'verdict of a search through the compendia only', 'the seated paper and 3 August were not looked at'),
    ('182637ad', 271, 'M', "this concept's grounding becomes apparent or derivable, then we must acknowledge "
     "and build that "
     'in, as it adds a level of further completion',
     '36 cells', 'a standing order of M: watch for its ground', 'open to this day'),
]
WHO = {'M': 'M', 'A': 'the assistant', 'P': 'pasted in by M'}


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def export(rows):
    """{(conversation, message): (time, sender, text)} for the messages the rows name, read from the export itself."""
    need = {}
    for r in rows:
        need.setdefault(r[0], set()).add(r[1])
    out = {}
    for c, ids in need.items():
        folder = CHATS + CONV[c][0] + '/'
        name = [f for f in os.listdir(folder) if f.startswith(c)][0]
        with open(folder + name, encoding='utf-8') as fh:
            msgs = json.load(fh)['chat_messages']
        for i in ids:
            m = msgs[i]
            t = '\n'.join(b.get('text') or '' for b in m['content'] if b.get('type') == 'text') or m.get('text') or ''
            out[(c, i)] = (m['created_at'], m['sender'], norm(t))
    return out


def bad_quotes(rows, ex):
    bad = []
    for c, i, who, words, *_ in rows:
        _, sender, text = ex[(c, i)]
        if (sender == 'human') != (who in 'MP') or norm(words) not in text:
            bad.append((c, i, words[:40]))
    return bad


# ---- the table's gaps ------------------------------------------------------------------------------------------------
def closure(cells):
    """The Method's R: every pair of values that the cells' own running maxima let in."""
    cells = set(cells)
    a = sorted({c[0] for c in cells})
    b = sorted({c[1] for c in cells})
    up = {x: max(c[1] for c in cells if c[0] <= x) for x in a}
    back = {y: max(c[0] for c in cells if c[1] <= y) for y in b}
    return {(x, y) for x in a for y in b if y <= up[x] and x <= back[y]}


def wall(helium=18, long_form=False):
    w = 32 if long_form else 18
    rows = {1: [1, w], 2: [1, 2] + list(range(w - 5, w + 1)), 3: [1, 2] + list(range(w - 5, w + 1)),
            4: list(range(1, 19)), 5: list(range(1, 19))}
    if long_form:
        rows[4] = rows[5] = [1, 2] + list(range(17, 33))
    rows[6] = rows[7] = list(range(1, w + 1))
    t = {(p, g) for p, gs in rows.items() for g in gs}
    if helium == 2:
        t = (t - {(1, 18)}) | {(1, 2)}
    return t


def gaps(t):
    return closure(t) - set(t)


def l_of(g):
    return 0 if g <= 2 else 2 if g <= 12 else 1


def left_step():
    return {(r, i) for r, n in enumerate([2, 2, 8, 8, 18, 18, 32, 32], 1) for i in range(1, n + 1)}


def slid(t):
    out = set()
    for p in {c[0] for c in t}:
        for i, _ in enumerate(sorted(c for c in t if c[0] == p), 1):
            out.add((p, i))
    return out


def by_occupancy(t):
    """The same table with its groups printed in order of how many elements they hold."""
    n = {}
    for _, g in t:
        n[g] = n.get(g, 0) + 1
    order = {g: k for k, g in enumerate(sorted(n, key=lambda g: (-n[g], g)), 1)}
    return {(p, order[g]) for p, g in t}


# ---- the cylinder ----------------------------------------------------------------------------------------------------
def cylinder(pauli=lambda l: 4 * l + 2):
    """Lambda-8 at caps n, e to 3; l, f to 1; k to 3: cells by q, the number that passes over."""
    by_q = {}
    for n, l, k, s in product(range(1, 4), range(2), range(1, 4), range(4)):
        if l > n - 1 or k > pauli(l) or s > k:
            continue
        for q, e, f, g in product(range(4), range(1, 4), range(2), range(4)):
            if q <= k and f <= e - 1 and g <= q and g <= pauli(f):
                by_q[q] = by_q.get(q, 0) + 1
    return by_q


# ---- the June equation -----------------------------------------------------------------------------------------------
def size(x, w=(1.0, math.sqrt(.5), math.sqrt(.5))):
    """|forward + backward|^2 at beat x, with June's own amplitudes: cos, sin/2^.5, sin/2^.5 and back."""
    a = [w[0] * (math.cos(x) + math.sin(x)), w[1] * (math.sin(x) + math.cos(x)), w[2] * (math.sin(x) + math.cos(x))]
    return sum(v * v for v in a)


# ---- gravity's parts -------------------------------------------------------------------------------------------------
def parts(d=8, ours=4):
    p = list(cwr(range(d), 2))
    return (len(p), sum(j < ours for i, j in p), sum(i < ours <= j for i, j in p), sum(i >= ours for i, j in p))


def left_alone(swaps=True):
    """How many of the 36 parts the bulk's mirrors (4 outside directions) and swaps (3 walls) leave alone."""
    tot = n = 0
    for sg in product((1, -1), repeat=4):
        for pm in (permutations(range(3)) if swaps else [(0, 1, 2)]):
            m = [[0] * 8 for _ in range(8)]
            for i in range(4):
                m[i][i] = 1
            m[4][4] = sg[0]
            for i, j in enumerate(pm):
                m[5 + i][5 + j] = sg[1 + i]
            tr = sum(m[i][i] for i in range(8))
            tr2 = sum(m[i][j] * m[j][i] for i in range(8) for j in range(8))
            tot += (tr * tr + tr2) / 2
            n += 1
    return tot / n


def checks(rows=ROWS, gap=gaps, cyl=cylinder, sz=size, prt=parts, alone=left_alone, ex=None):
    ex = ex or export(rows)
    w = wall()
    g = gap(w)
    per = [sum(1 for c in g if c[0] == p) for p in (1, 2, 3)]
    shut = sum(1 for p, q in g if l_of(q) >= p)
    c = cyl()
    beat = [sz(math.pi * i / 4) for i in range(8)]
    return [
        ('every quote stands word for word in the export', not bad_quotes(rows, ex)),
        ('the wall chart holds 90 and lets in 126', (len(w), len(w) + len(g)) == (90, 126)),
        ('36 gaps: 16 in period 1, 10 in 2, 10 in 3', (len(g), per) == (36, [16, 10, 10])),
        ('25 shut by l under n, 11 put off', (shut, len(g) - shut) == (25, 11)),
        ('helium over beryllium: 20', len(gap(wall(2))) == 20),
        ('f-block in line, 118 elements: 106', len(wall(long_form=True)) == 118 and
         len(gap(wall(long_form=True))) == 106),
        ('left-step table: 0', len(gap(left_step())) == 0),
        ('the same 90, slid to the left: 0', len(gap(slid(w))) == 0),
        ('the same 90, groups by how many they hold: 0', len(gap(by_occupancy(w))) == 0),
        ('the cylinder: 165, 330, 345, 136; 976', [c[q] for q in range(4)] == [165, 330, 345, 136]
         and sum(c.values()) == 976),
        ('the June sum swings between 4 and 0', abs(max(beat) - 4) < 1e-9 and abs(min(beat)) < 1e-9),
        ('nought at three eighths of a turn', abs(sz(3 * math.pi / 4)) < 1e-12),
        ('eight dimensions: 36 = 10 ours + 16 mixed + 10 theirs', prt() == (36, 10, 16, 10)),
        ('mirrors and swaps leave 12 alone: our 10 and 2', abs(alone() - 12) < 1e-9),
    ]


def mutants(ex):
    bad = [list(r) for r in ROWS]
    bad[7][3] = bad[7][3].replace('probably', 'probability')
    liar = [list(r) for r in ROWS]
    liar[0][2] = 'A'
    return [
        ('a quote with its spelling mended', dict(rows=bad)),
        ('a quote given to the wrong speaker', dict(rows=liar)),
        ('gaps counted without the running maximum', dict(gap=lambda t: {(p, g) for p in {c[0] for c in t}
                                                                         for g in {c[1] for c in t}} - set(t))),
        ('a cylinder with half the seats in a shell', dict(cyl=lambda: cylinder(lambda l: 2 * l + 1))),
        ('a June sum of equal weights', dict(sz=lambda x: size(x, (1, 1, 1)))),
        ('five directions of ours', dict(prt=lambda: parts(ours=5))),
        ('mirrors without the swaps', dict(alone=lambda: left_alone(False))),
    ], ex


def write_tsv(ex):
    path = os.path.join(HERE, 'CELLS-CHATS-857.tsv')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write('nr\tdate_utc\tconversation\tconv_id\tmessage\twho\twords_verbatim\tabout\twhat_it_says\twhat_became\n')
        for k, (c, i, who, words, about, says, became) in enumerate(ROWS, 1):
            when = ex[(c, i)][0][:16].replace('T', ' ')
            fh.write('\t'.join([str(k), when, CONV[c][1], c, str(i), WHO[who], norm(words), about, says, became]) + '\n')
    return path


if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else ''
    EX = export(ROWS)
    if arg == '--selftest':
        res = checks(ex=EX)
        for name, ok in res:
            print('ok  ' if ok else 'FAIL', name)
        for b in bad_quotes(ROWS, EX):
            print('     not found:', b)
        print(sum(ok for _, ok in res), 'of', len(res), 'and', len(ROWS), 'quotes')
        sys.exit(not all(ok for _, ok in res))
    if arg == '--mutants':
        ms, EX = mutants(EX)
        caught = 0
        for name, kw in ms:
            hit = [n for n, ok in checks(ex=EX, **kw) if not ok]
            caught += bool(hit)
            print('caught' if hit else 'MISSED', '-', name, '->', '; '.join(hit)[:80])
        print(caught, 'of', len(ms))
        sys.exit(caught != len(ms))
    print(write_tsv(EX), len(ROWS), 'rows')
