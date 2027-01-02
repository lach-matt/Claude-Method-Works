"""Item 1075, second reader: own sums for CHECK-LEFT-1075.md, and a count of the mended list by own code.
--selftest (default), --mutants. numpy and scipy for k01 only. One thread."""
import collections, csv, math, os, sys
H = os.path.dirname(os.path.abspath(__file__)); D = '/home/user/Claude-Method-Works/research/warp-drive/docket68'
TSV = next(p for p in (os.path.join(H, '..', 'mended', 'LEFT-1075.tsv'), os.path.join(H, '..', 'LEFT-1075.tsv')) if os.path.exists(p))
C = dict(L=10.607, top95=14.5, E=(1.06e19, 4.2e17), near=(4.2e-18, 1.1e-16), T=(4.7e-26, 1.2e-24), laser=2.2e6, pw=2.4e15,
         bits=1.4e28, da=170000, m=1e-14, d=2e-4, eps=5.0, n_trip=(4, 5, 13, 3, 6, 7))
OWED = '''CHARGEREADME-1033.md|Not worked at our colours|LANE|1
CHARGEREADME-1033.md|weak and strong force not worked|LANE|0
BUILDC-1031.md|something that keeps its distance|WALLS|1
CHAINRUN-1043.md|An order is owed: our side ends|LETGO|1
KEEPER-1042.md|vortex, which nobody has worked in our law|THREAD|0
KEEPER-1042.md|through the state itself it isn't worked|RING|1
HOLLOW-1042.md|That they are near just then is owed|FLASH|1
FOURREAD-1059.md|its own waves may add (not worked)|FIELDS|0
SIDES-1053.md|how our plane closes behind it isn't worked|PASS|1
SIDES-1053.md|not worked for us|DOUBTS|0
STAND36-1069.md|the list of moves for a sky that is filled|MOVES36|1
MATTER-1043.md|the cores' own width (not worked)|WINDOWS|1
DEFINITION-1035.md|neighbours lie 4 kJ/mol apart|WINDOWS|1
CAN36-1069.md|felt only by what is held|DOUBTS|0
CHECK-HOLES-1051.md|with two ends nobody has worked it out|TWOENDS|1
CHECK-NOTLIGHT-1070.md|New, open:|RING|1
SHORTGRAV-1049.md|cold membrane 2026|WORLD|1
CHECK-INTURN-1067.md|no sum reaches|TURNBESIDE|1
TURNPLANE-1067.md|no sum reaches yet|TURNBESIDE|1
WHOLEPROTONS-1067.md|quarks among each other after the coming apart|LANE|0'''
def rs(r, L):
    from scipy.special import j1, y1; from scipy.integrate import quad
    return 8/(3*math.pi**2)*quad(lambda m: math.exp(-m*r/L)/(m*(j1(m)**2 + y1(m)**2)), 1e-9, 60*L/r, limit=500)[0]
def run(c):
    R = list(csv.DictReader(open(TSV, encoding='utf-8'), delimiter='\t')); E = {r['id']: r for r in R}; o = [r for r in R if r['standing'] == 'open']
    W = collections.Counter(r['who settles it'] for r in o if r['scope'] == 'trip'); near = lambda a, b, t: abs(a/b - 1) < t; pw = lambda a, b: round(math.log10(a/b))
    sh = [100*rs(x, c['L']) for x in (100, 50, 25)]
    k = {}
    k['k01 the pull by energy at 0.1 mm, 50, 25 um: 0.7, 2.4, 7.4 in 100'] = near(sh[0], .70, .06) and near(sh[1], 2.4, .03) and near(sh[2], 7.4, .03)
    k['k02 from 14.5 to 10.6 um: twice as fine; to 4.6: ten times'] = 1.7 < (c['top95']/c['L'])**2 < 2.1 and 9 < (c['top95']/4.6)**2 < 11
    k['k03 GATHER: 13; 11, 12; 10, 29; 26 powers'] = [pw(e, c['laser']) for e in c['E']] == [13, 11] and [pw(3e-6, x) for x in c['near']] == [12, 10] and [pw(e/t, c['pw']) for e, t in zip(c['E'], c['T'])] == [29, 26]
    k['k04 1.4e28 bits against 103: 26 powers'] = pw(c['bits'], 103) == 26
    k['k05 the largest weight in two places: 2.8e-22 kg; 1e-14 is 4e7 times that'] = near(c['da']*1.6605e-27, 2.8e-22, .02) and 3e7 < c['m']/(c['da']*1.6605e-27) < 4e7
    k['k06 a tie by gravity in some seconds (G m m / hbar d)'] = 1 < 1.0546e-34*c['d']/(6.674e-11*c['m']**2) < 10
    lb = 25.656/math.sqrt(10); gap = lambda B, eps: 197.33/300/(25.656/math.sqrt(B))*math.sqrt(2*300/137.036/(math.pi*eps))
    k['k07 the step at 10 T: 0.03 to 0.06 eV for eps 3 to 10 and one cone; twice that at 40'] = .025 < gap(10, 10) < gap(10, c['eps']) < gap(10, 3) < .07 and near(gap(40, 5)/gap(10, 5), 2, 1e-9)
    k['k08 the trip: N E P D S T'] = tuple(W[x] for x in 'NEPDST') == c['n_trip'] and sum(W.values()) == 38 and len(o) == 75
    bad = 0; named = 0
    for l in OWED.split('\n'):
        f, w, i, y = l.split('|'); t = open(os.path.join(D, f), encoding='utf-8').read(); t = ' '.join(t.split()).replace('*', '')
        bad += w not in t or i not in E; named += int(y)
    k['k09 twenty lines of the record: each stands there, its entry exists, 14 were named'] = bad == 0 and named == 14
    k['k10 EDGE isn\'t told by watching; LETGO is a sum first'] = 'EDGE' not in E['GATHER']['would also settle or ease'].split() and E['LETGO']['who settles it'] == 'P'
    return k
if __name__ == '__main__':
    k = run(C); [print('ok ' if v else 'NO ', n) for n, v in k.items()]; ok = all(k.values())
    if '--mutants' in sys.argv:
        for n, v in dict(L=14, top95=28, laser=2.2e3, bits=1e20, da=17000, m=1e-12, eps=100., n_trip=(4, 6, 12, 3, 6, 7)).items():
            b = [x[:3] for x, y in run({**C, n: v}).items() if not y]; print('  broken', n, 'caught by', b or 'NONE'); ok &= bool(b)
    sys.exit(0 if ok else 1)
