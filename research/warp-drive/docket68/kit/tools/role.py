# python3.11 -B role.py : writes docket68/BOARD-ROLE-2027-01-02.md; M's words for each ruling are read from the record
import re, csv
D = '/home/user/Claude-Method-Works/research/warp-drive/docket68/'
t = open(D + 'M-RULINGS-2026-10-03.md', encoding='utf8').read()
blocks = {}
for b in re.split(r'(?m)^(?=\d{1,4}\. \*\*)', t):
    m = re.match(r'(\d{1,4})\. ', b)
    if m:
        blocks[int(m.group(1))] = ' '.join(b.split())


def words(n, k=210):
    b = blocks[n]
    h = re.match(r'\d+\. \*\*(.+?)\*\*', b)
    q = re.search(r'verbatim[^:]*:\s*(.+?)(?:Recorded as given|Carried as M)', b)
    title = re.sub(r'\s*\([^()]*\d{4}-\d\d-\d\d\)\.?$', '', h.group(1)).rstrip('.')
    s = (q.group(1).strip() if q else '')
    if not s:
        c = re.search(r'M chose: ("[^"]+")', b)
        s = 'M chose: ' + c.group(1) if c else ''
    if len(s) > k:
        s = s[:k].rsplit(' ', 1)[0] + ' …'
    return title, s.replace('|', '\\|')


# item: what it binds, in the board's words (empty: the title says it)
MAJOR = [
 ('The trip, and what crosses', [
  (86, 'Only information crosses: the README. Station by station, M\'s first answers.'),
  (94, 'One channel; no movement; instant for the object. And M\'s warning not to bend the theory.'),
  (126, 'No distance is crossed: position n is realized where we are while the corridor exists.'),
  (131, 'The throat is as big as the README in its shortest exact binary form.'),
  (148, 'Matter at position n rearranges to fit the README; then n\'s own laws govern.'),
  (160, ''), (162, 'The hole takes the README\'s own size, once. Gives way only if the math demands it (940).'),
  (163, ''), (198, 'Speaks for a hole that the README itself forms (see GROWN-1073).'),
  (276, ''), (109, ''), (390, ''), (719, 'Position n determines the final state of the body.'),
  (830, 'The hole in the middle is the README itself, for an instant, and comes back with its signs flipped.'),
  (861, 'The glow is part of the corridor.'), (849, ''), (985, 'A hypothesis of M\'s; never «no» by a Cauchy horizon.'),
  (1068, 'Never list weight at position n as missing. What is asked is a hold.'),
  (764, 'A charge may come out at n; «any residual from the bulk» that lets the README settle.'),
 ]),
 ('The bulk, the places and ℓ', [
  (230, 'The bulk does all the work.'), (246, 'The bulk holds infinitely many universes.'),
  (320, 'No bulk is ever empty. The map of the bulk may not use the word at all.'),
  (785, 'All gravity comes from the bulk. A whole universe with matter lies at n.'),
  (851, ''), (908, 'Never «at rest», «still» or «motionless» of the bulk. Say «one arrangement held fixed».'),
  (932, 'ℓ is each universe\'s own.'), (958, ''), (959, ''), (991, 'Nothing is outside the bulk.'),
  (992, 'Time is no line.'), (979, ''), (610, 'The bulk as its witness would see it. M\'s model is never made smaller.'),
  (639, ''), (1053, 'Never «the» one constant for like sides.'),
 ]),
 ('Entanglement, sharing and the README', [
  (686, 'The join is entanglement.'), (689, ''),
  (693, 'The other end is whatever we choose to entangle to. How a party finds its share is closed (part 8).'),
  (842, 'Entanglement comes first, and takes a quantum computer not yet built.'),
  (843, 'What both have in common is the fields of the bulk, not the leak.'),
  (1079, 'Never list «what ties the pairs» as open. Only an amount may be asked.'),
  (775, 'Light never crossed.'), (770, ''), (1024, 'The README isn\'t light and isn\'t sent by light.'),
  (1030, 'Sharing is the CAN: the geometry can form at n, from n\'s stock. Ties beforehand are «pairs».'),
  (1035, 'A README is a definition, never «a geometry».'), (1037, 'A body of n\'s own composition.'),
  (877, 'M\'s sentence, quoted as M\'s; the sums so far give one bit for the pole.'),
  (894, ''), (902, 'The work on the 36 as the method of entanglement and navigation goes on.'),
  (901, 'The device is amounts and conditions only: no design, no machine, no procedure; never the dial.'),
  (1072, 'DEVICE-1072.md is the device\'s standing list.'),
 ]),
 ('What counts as shown', [
  (149, 'Ask M nothing that the rulings let the board decide.'), (156, ''),
  (441, 'No ruling counts as proof. Each definition must be proved.'), (442, ''),
  (538, 'What can\'t be proved is built and computed, and labelled computed and theorized.'),
  (459, 'Search the record before calling anything open: «I should never have to rule on anything more than once».'),
  (484, 'No Cauchy horizons.'), (982, 'The Cauchy horizon is no gap and no blocker.'),
  (746, 'Never close a door. Nothing is ruled out yet.'),
  (767, 'What was studied stays, with why it is no longer used. Dropped isn\'t denied.'),
  (940, '162 and 163 give way if the math demands it, and only then.'),
  (971, 'Nothing underivable in the theorem. The rulings that weren\'t borne out were dropped from its ground.'),
  (976, ''), (999, 'The theorem\'s opening words, word for word.'),
  (1044, 'Givens are no fault. Mathematics first, then small experiments on a desk.'),
  (1045, 'The trip is computed and theorized until the device is tested or outside data comes. Support isn\'t proof.'),
  (1046, 'No number without whose clocks and rulers; no «rests» or «near» without relative to what.'),
  (1050, 'The same for «late» and «slowly».'),
  (1051, ''), (1052, ''),
 ]),
 ('How the board works', [
  (455, 'The whole map is updated each time it is shown.'),
  (657, 'Every part of the warp map follows the work. Light and dark switch.'),
  (700, '«Where it stands» comes after the nine stations and before what is open.'),
  (666, 'Helpers within the session are allowed.'), (678, 'Background helpers yes, workflows no.'),
  (737, 'Which model the helpers run on. Read it and keep to it.'),
  (1018, 'The register of 100 rows. It changes only on M\'s yes.'),
  (1032, 'Wherever «light» stands, say which form, made by what.'),
  (1066, 'Fourteen givens; like sides are none of them.'), (1071, 'The last change of the theorem\'s words.'),
 ]),
]

G = 'WORLD LAW ROOM GATHER LOADED THIN HEAVY GLOW TURN EDGE NOLOSS END PAIRS TAKER'.split()
P = {r['name']: r['general statement'] for r in csv.DictReader(open(D + 'PREMISES-998.tsv', encoding='utf8'), delimiter='\t',
                                                                 quoting=csv.QUOTE_NONE)}
givens = '| given | the register\'s own words |\n|---|---|\n' + '\n'.join('| %s | %s |' % (g, P[g].replace('|', '\\|')) for g in G)
tables = []
for head, rows in MAJOR:
    L = ['### %s' % head, '| item | the record\'s title | M\'s words (cut at …) | what it binds |', '|---|---|---|---|']
    for n, bind in rows:
        title, s = words(n)
        L.append('| %d | %s | %s | %s |' % (n, title, s, bind))
    tables.append('\n'.join(L))
body = open('/tmp/claude-0/s/274122499401/scratchpad/r1082/role_body.md', encoding='utf8').read()
out = body.replace('@@GIVENS@@', givens).replace('@@MAJOR@@', '\n\n'.join(tables))
assert '@@' not in out
bad = [(k + 1, len(l)) for k, l in enumerate(out.split('\n')) if len(l) > 121 and not l.startswith('|')]
print('long lines', bad[:10], '| lines', out.count('\n'), '| rulings in the tables', sum(len(r) for _, r in MAJOR))
if not bad:
    open(D + 'BOARD-ROLE-2027-01-02.md', 'w', encoding='utf8').write(out)
    print('written')
