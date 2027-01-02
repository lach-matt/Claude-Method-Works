#!/usr/bin/env python3.11
"""Every form of light that the project speaks of, what makes it, and who leans on it (item 1033).
Second reader: CHECK-LIGHTKINDS-1033.md; its corrections are worked in (the wave sum is check_lightkinds.py's).
Runs: --selftest (t01 to t25), --mutants (broken copies, all to be caught), --write DIR (the two tables), no flag: print.
Own code, standard library only. Pairs are for l = 0.667 nm, an example, and 10.607 um. Body: 2.5e28 bits."""
import csv, glob, math, os, re, sys

_up = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # the folder over lemmas/, if the register is there
D68 = _up if os.path.exists(os.path.join(_up, "ROWS-998.tsv")) else (glob.glob("/home/user/*/research/warp-drive/docket68") or [_up])[0]
# constants (CODATA, recalled)
c, hbar, G, kB = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.380649e-23
eV, me, mp, al = 1.602176634e-19, 0.51099895e6, 938.27209e6, 1/137.035999
hc = 2*math.pi*hbar*c/eV            # eV m
LP2 = hbar*G/c**3
ELL = (0.667e-9, 10.607e-6)
N = 2.5e28

def r_small(n, ell):  return (2*n*math.log(2)*LP2*ell/math.pi**2)**(1/3)      # 2 pi^2 r^3 = 4 N ln2 l5^3, l5^3 = l_P^2 ell
def E_small(n, ell):  return 3*math.pi*c**4*r_small(n, ell)**2/(8*G*ell)      # J
def heat(n, ell):     return hbar*c/(2*math.pi*r_small(n, ell))/eV            # eV, a round hole of five directions
def flash_q(n, ell, part=0.1): return hc/(part*r_small(n, ell))               # a wave that is a tenth of the radius
def spot_q(n, ell, part=0.1):  return math.sqrt(2)*hbar*c/(part*r_small(n, ell))/eV   # lowest wave light has, l = 1
def least_q(n, ell):  return 4.62*hbar*c/r_small(n, ell)/eV            # 4.62: check_lightkinds.py, k03
def readme_q(n, ell, k=1.035): return k*hbar*c/r_small(n, ell)/eV             # the record's choice of colour (795, 968)
def reach(k): return math.sqrt(2)/k                                           # how near to the middle l = 1 comes, in radii
def mean_heat_q(T): return 2.7011780*T                                        # mean quantum of heat's light, T in eV
def age(T, g):                                                                # s; T in eV; sky filled with g free kinds
    rho = math.pi**2/30*g*(T*eV)**4/(hbar*c)**3/c**2
    return math.sqrt(3/(32*math.pi*G*rho))
def atom_top(Z): return me*(1-math.sqrt(1-(Z*al)**2))                         # lowest step of one electron, Dirac
def push_top(): return 9/4*me/al                                              # electric push no harder than the magnet's
def ic_electron(q, soft): return math.sqrt(3*q/(4*soft))*me                   # electron that lifts soft light to q (slow end)
def ways_light(d): return d-2
def ways_grav(d): return d*(d-3)//2
def growth_power(d): return d-4                                               # Maxwell's law in d directions: size to this power
def pair_ok(a, b): return a*b >= me**2                                        # two quanta head on, electrons
TCMB = 2.72548*kB/eV
SUN = 5772*kB/eV

# ------------------------------------------------------------------------------------------------ the forms
H = ["code", "name in plain words", "what it is", "made by", "where the project uses it", "how sure",
     "the words to write for it"]
K = [
("F1","light on its way","the electromagnetic field running loose: an electric and a magnetic part that make each other, equally strong, crosswise; two ways to swing; no rest mass; any colour",
 "a charge that is pushed or steps down; two opposites that end each other; neutral pions and their like falling apart; a spin that flips; heat; a horizon (a magnetic pole that moves would do it too, by the same law; none is seen). Our sky's growth makes none (exact on Maxwell's law)",
 "WORLD, Z3a, B5pu; named in B7, ARRIVAL; 776, 1028, 1029; wherever no colour is told","seen; known law","«light» alone, if any colour will do and the sentence is about the light itself"),
("F2","a star's light","F1 of some 0.1 to 10 eV a quantum (Sun: 1.34 eV on the mean); what our eyes see, 1.6 to 3.3 eV, is part of it; heat's light, thinned on the way",
 "hot charges in the star's skin (5,772 K at the Sun); paid for by light cores that join in its middle","B5pu, Z3c, Z3d, DARK by what is measured; 891 and the black hole stars; skies of 689 to 801","seen","«starlight»; «light that we can see»"),
("F3","the oldest light","F1 as heat's light, 2.725 K, 6.3e-4 eV a quantum on the mean, 411 in a cm³; the most disorder light can have for its energy, 5.2 bits a quantum",
 "heat: charges knocking in the hot start; let go when atoms formed, at some 3,000 K","FLAT, Z3d, B5pu by what is measured; 41, 48, 882, 884, 891","seen","«the oldest light in our sky»"),
("F4","the flash that makes the hole","F1 kept to our plane, even all round, closing on one point, all in at most 2 beats, 1.01 E in all: for a body gamma rays of 0.1 TeV; 4 GeV a quantum at the very least (99 in 100 of it within the radius at one instant, estimate), 0.3 TeV; 13 GeV to lie within a third of it, 1.5 TeV; 58 GeV if the waves are a tenth of the radius (the record's case; 6.6e25 quanta). NOT 24; 0.95 GeV: of that at most 31 in 100 is ever within the radius. Next to none of the README in it",
 "its quanta: soft light hit by quick electrons (seen to 1,100 TeV), neutral pions, quarks knocked at each other. Its gathering, evenness and timing: gap (GATHER). The sums ask only for waves that run at light's pace along our plane, so it needn't be light; near the hole it is a soup of every kind, no light any more",
 "SOURCEs, ARRIVALs, OURS, B3s; named in B4ds, SETTLEs; GATHER, LOADED («the light brings none»), TURN; statement (H); 1019","such quanta: seen one by one; the flash: a premise (GATHER)","«a flash of gamma rays» the first time, then «the flash»"),
("F5","the README's energy come out as light","F1 of 24; 0.95 GeV a quantum, 4.0e27 quanta, 6.2 bits each: a choice of colour (1.035 c/r) made when the README was still taken for light",
 "gap (a premise, ASLIGHT): since 1024 the README goes in as charge along lines, and no row says that it comes out as light; by GLOW, once n's white face is gone, it comes as the hole's glow (N2), 2 to 7 in 100 of it light. Quanta so hard are made by pions, quick electrons and a hot start, and the hole's own glow has some",
 "TAKER and R5 if «what has come there» is light; 785, 795, 1006, 1009, 1022, 1023; not in the statement","a choice, not a find","«the README's energy, if it comes out as gamma rays (ASLIGHT)»"),
("F6","the light in the hole's glow","F1, 1.7; 2.4 to 7.4 in 100 of the glow, some 15; 0.6 GeV a quantum: heat's light of 3.7; 0.147 GeV, dimmed by the hill round the hole",
 "the horizon: light's unrest (U1), pulled apart where the edge has a pull","GLOW; 702, 743, 745","known law, never seen for a hole; seen for sound","«the light in the glow»; for the whole say «glow»"),
("F7","the light of one step","F1 in the colours of one step each: some 0.1 to 10 eV where atoms join, keV for the deepest electrons (0.13 MeV at the most in known atoms), MeV for cores (24 at the most); 1.2e10 J when 70 kg of loose atoms join",
 "a charge that steps down in an atom, a molecule or a core; taken up, it lifts one","builds at position n: 1002, 1006, 1009 part 5, 1022; named by E3","seen; known law","«the light that atoms give off as they join»; «light in the colour of that step»"),
("F8","light shut in a box","F1 that runs to and fro between walls; 2.45 GHz, 12.2 cm, 1.0e-5 eV a quantum in an oven; along its free ways it acts like a thing with weight; nearly no disorder",
 "electrons swinging in step (pushed charge)","1016 only, as an example of a field that is known","seen","«microwaves»; «light between walls»"),
("F9","light in very strong magnetic lines","F1 changed: along lines with charge on them light and charge run as one wave; above some 1e20 T our light gives way to a near relative, the part of it that the weak force has no share in",
 "F1 that runs into the lines on the hole, or charge moving there","751, 830, 850, 1005, 1023; second roads of MB","known law, never measured in such fields","«light in the hole's magnetic lines»"),
("F10","light to look at a body with","F1 with waves as short as what is to be seen: 2.8 keV and up to tell one atom from the next, MeV to go through",
 "quick electrons bent or stopped; cores that step down","the read (R0) and its pages; how: closed here","seen","«X-rays»; «gamma rays»"),
("F11","light stirred up inside the hole","F1 that was not sent in: what the turn at the middle and the falling shell shake loose",
 "room that changes quickly and unevenly, acting on light's unrest (U1)","734, 735, 742, 743; no row","known law on a given shape; never seen for room, seen for a mirror-like edge in a circuit","«light that the turn stirs up»"),
("B1","the electric pull of charges","the electromagnetic field that stays with a charge: no waves, nothing on its way; it holds atoms and bodies together",
 "charge that is there","R3, WORLD; TABLE; 1022 («held by n's light»)","seen","«electric pull», never «light»"),
("B2","a magnet's lines","the magnetic field that stays with a magnet or a current; closed lines",
 "charge in steady motion, and spin","WORLD; 676 to 679, 826, 1016","seen","«magnetic lines», never «light»"),
("B3","the magnetic lines on our hole","lines that come out of the hole's edge or run through it along our plane, in whole steps: 43,000 to 3.5e9; 8,600 to 1.3e8 on one plane, 7e19 T and far more",
 "gap (LOADED): a hole that opens alone keeps none. Charge in motion and spin make lines; what makes them stay on the hole isn't known: a field kept up, a hole that parts in two, or poles",
 "LOADED, MB, O3s, OURS, CLOSEs, END, E1us, E1u; GATHER's second half","premise (LOADED)","«the hole's magnetic lines»"),
("B4","a magnetic pole's lines","lines that begin or end in one spot, in whole steps of 68.5 electron charges",
 "gap: a pole, and nobody has seen one","MB, CLOSEs, HEAVY; 1005, 1011","not seen","«a magnetic pole's lines»"),
("U1","light's unrest","the motion that light's field keeps in empty space, half a quantum a wave; nobody at rest or in even motion catches any; no disorder",
 "none owed: no field is ever without it","EDGE, GLOW (where F6 comes from)","seen between two plates","«the unrest of empty space»"),
("U2","the bulk's unrest","the same motion in every field of the bulk, gravity's 20 ways first; no colour; most of it at the bulk's least length",
 "none owed (a field's least state); which fields there are is put in","STATE; 753, 817, 823, 824, 835, 908; no row's sum","deduced from known law, if the bulk is there","«the bulk's own unrest»; M's word «primordial light» in quotes"),
("H1","the W and the Z","the carriers of the weak force, 80.4 and 91.2 GeV; three ways to swing; the W has a charge","knocks and decays with that much energy to spare","CARRIERS, «but one»","seen","«the W» and «the Z», no light"),
("H2","light's unseen heavy partners","carriers of forces that nobody has seen; some with charge","none owed: CARRIERS only says how heavy they would have to be. Whoever needs one has a gap (MB's poles, 1011)","CARRIERS; 1011, 1015","not seen","«heavy partners of light, if there are any»"),
("H3","heavier copies of our light","the same wave with motion in a hidden way; over 5.9 TeV if as strong as ours","gap: charges that knock so hard would make them, but only if light has room in a hidden way (K1)","1016; no row","not seen","«heavy copies of light, if there are any»"),
("K1","a light field of the whole bulk","premise LIGHT8: an electromagnetic field in eight directions, 6 ways to swing, whose weightless wave is F1 and whose heavier ones are H3","gap: a premise; its waves would be made by charges as F1's are, and by room that changes as well (not so in four)","968 (BLIGHT), 1016, 1028; no row","premise, not in the register","«the bulk's light, if there is one (LIGHT8)»"),
("K2","M's primordial light, as something that travels","823 and 835: a light of the bulk that isn't ours and goes where ours can't","gap: if it is the unrest (U2) it needs no maker, but then it brings nothing and never arrives; as loose quanta nothing known makes it","770, 823, 824, 835; no row","M's hypothesis","«M's primordial light (a hypothesis)»"),
("K3","the light with three marks","the field whose own number names three directions; 20 ways in eight; takes no notice of size","gap: put in beside gravity by hand","639, 908; no row","candidate","«the field with three marks», no light"),
("K4","the count's light","a far-reaching field that would hold on to protons and neutrons less electrons and neutrinos; under 1.6e-13 of gravity if nothing takes up its lines","gap: every neutron would make it, if it is there; not seen","882 to 885; 879's «light of the kinds» is its cousin; no row","candidate","«a field of the count, if there is one»"),
("K5","another universe's own light","that universe's F1, with a strength of its own and a pace by its own metres","that universe's own charges, if its matter has any (MATTER, NMATTER)","775 (what is seen at n is n's own), 804 to 819, a(n) to e(n); named in B6'; «a quiet sky» in FACE2s, FACE2, RL says that next to none of it comes near","we can't see it","«n's own light»"),
("K6","the separate field's waves","waves of 649's field beside gravity, or of 664's, which is «light» by weight","gap: its kind and source were never told","649, 660, 664; no row","M's ruling, a premise","«the separate field», no light"),
("G1","gravity's waves in our sky","waves of the shape of space, two ways to swing, at light's pace; «our wave» in the rows is G4, not this","masses that are pushed","O3, SETTLE by ringing; named by none","seen since 2015","«gravity's waves», no light"),
("G2","gravity's waves in the bulk","the same with more ways: 5 in five directions, 20 in eight","masses that are pushed; the hole's glow, 0.7; 1 to 3 in 100 of it","E1us, E1u, RL, STEADY, WORLD; statement (O)","follows from WORLD; not seen","«gravity's waves into the bulk»"),
("G3","light turned into gravity's wave and back","F1 and G1 trading along strong magnetic lines","magnetic lines (B2) and light (F1) together","776 and its street; no row","known law, not seen","«light turned into gravity's wave»"),
("G4","gravity's one held wave","the shape that gravity keeps across the hidden ways, the same for all who share it; it stands and doesn't run; «our wave», «gravity's one wave», ψ₀","none owed: the bulk's shape has it, or not; that it has is WORLD","WORLD; H2, E1xs, E1x, E2xs, E2x; H2txs by its letter y","premise (WORLD)","«gravity's one wave», no light"),
("N1","free waves of every known kind","light, gluons, neutrinos, electrons, quarks and the rest, loose and hot: 106.75 ways in all, 108.75 with gravity's; light is two of them","heat, or a horizon, hotter than their weight; as one README's flash: gap (FLASH)","WRITEs, WRITE, CLOSEs, CLOSE, FACE2s, FACE2, RL, FLASH, ASONE","the kinds are seen; a flash of them is a premise","«free waves of every known kind»"),
("N2","the hole's glow","N1 given off by the hole, with gravity's waves into the bulk; mostly quarks and gluons (78 in 100) at the smaller ℓ","the horizon (the pull at the hole's edge)","GLOW and its rows, I3s, I3, E1us, E1u, PAIRS","known law, never seen for a hole","«the hole's glow»"),
("N3","the README's charge along the lines","electrons, positrons, muons and quarks in their lowest step, as quick as light along B3; 4 to 7e27 of them, half of each sign; no light","who sends them in: gap (GATHER)","GATHER, TAKER and R5; TURN; statement (K), (W); 1024","premise (GATHER)","«charge that runs along the hole's magnetic lines»"),
("N4","whatever moves as light does","a class and no thing: any wave without rest mass, or so quick that its weight doesn't count","none owed","B3, B4ds, B4d, ARRIVAL, SETTLEs, Z3bs, Z3b, B5cs, B7, SOURCE, QB; 386, 680, 752, 770","exact as a class","«what moves as light does»"),
("W6","a wave of chances","how likely each shape of the hole's inside is, in the bounce's sums: «smooth wave», «bell-shaped wave»","none owed","O1bs, O1cs, O1b, O1c, Z3q; QB by its letter ψ; BELL","the sums' own tool","«wave of chances», no light"),
("W1","light in weight","small weight","none owed","G1; «light neutrinos», «light cores»; 664","a word","«weighs little», «the lightest»"),
("W2","ways of speaking","in light of, come to light, light mode, a light touch","none owed","the pages; the maps' switch","a word","say it without «light»"),
("W3","light's pace","a speed, and the beats and light-years counted by it","none owed: the pace of anything without rest mass, gravity's waves too","O1a, H3, B7; every beat; 804 to 819","measured","«light's pace»; «light-year» may stand"),
("W4","a ray, a light cone","a line in space and time at light's pace, and the border such lines draw; nothing need run on it","none owed","Z1q to Z3q, B4a, B5a to B5b, O1cs, O1c, FARs, FAR","exact as geometry","«a ray of light» may stand, if one line in front says that nothing need run on it"),
("W5","light's strength","a number, 1/137: how hard charge and light hold on to each other","none owed","TIE, MB, R3","measured","«light's strength, 1/137»"),
]
CODE = {k[0]: dict(zip(H, k)) for k in K}

# ------------------------------------------------------------------------------- who leans on what
# row: (leans on, only names, holds for anything at light's pace?, flag, why). flag: "" none; "told": a gap that has a
# premise's name already; "untold": a form or maker that the words don't tell; "maker": maker known, never seen for a hole
R = {
"OURS": ("F4 B3","W1 N2",0,"untold","the flash's colour isn't told; its lines by LOADED"),
"G1": ("","W1",0,"",""), "G2": ("","",0,"",""), "G3": ("","",0,"",""), "H1": ("","",0,"",""),
"H3": ("W3","",0,"",""), "H2": ("G4","",0,"",""), "H2tu": ("","",0,"",""), "H2txs": ("","",0,"",""), "H2tx": ("","",0,"",""),
"O1a": ("W3","",1,"",""), "O1bs": ("W6","",0,"",""), "O1cs": ("W4 W6","",1,"",""), "O1b": ("W6","",0,"",""),
"O1c": ("W4 W6","",1,"",""), "O2": ("","",0,"",""),
"O3s": ("B3","",0,"told","what puts the lines there and keeps them: LOADED"),
"O3": ("G1","",0,"",""), "O3gs": ("","F1",0,"",""), "O3g": ("","",0,"",""),
"Z1q": ("W4","",1,"",""), "Z1ts": ("W4","",1,"",""), "Z1t": ("W4","",1,"",""), "Z2rs": ("W4","",1,"",""),
"Z2r": ("W4","",1,"",""), "Z3a": ("W4 F1","",1,"","that light's own weight is above nought: measured, and law"),
"Z3bs": ("W4 N4","F1",1,"","«only light falls in» holds for all that runs straight in at light's pace"),
"Z3b": ("W4 N4","F1",1,"","the same"), "Z3q": ("W4 W6","",1,"",""),
"Z3c": ("F2 F3","",0,"","measured by starlight and the oldest light"), "Z3d": ("F2 F3","",0,"","the same"),
"B1": ("","",0,"",""), "B2": ("","",0,"",""), "B2ts": ("","",0,"",""), "B2t": ("","",0,"",""),
"B3s": ("F4 N2","",0,"untold","the flash's colour isn't told"),
"B3": ("N4 N2","",1,"",""),
"B4a": ("W4","",1,"",""), "B4ds": ("F4 W4","N4",1,"untold","an if, so no maker is owed; but it holds only for waves far shorter than the hole, and doesn't say so"),
"B4d": ("N4","",1,"","print's run has a plain field, no light"),
"B5a": ("W4","",1,"",""), "B5cs": ("W4 N4","",1,"",""), "B5c": ("W4","",1,"",""),
"B5pu": ("F1 F2 F3","",0,"","«as far as anyone has seen»: by starlight and the oldest light"),
"B5px": ("F1","",0,"","light as one of the plain fields"), "B5b": ("W4","F1",1,"",""),
"B6": ("","",0,"",""), "B6'": ("","K5",0,"",""), "B8": ("","",0,"",""), "B9": ("","",0,"",""), "B10": ("","",0,"",""),
"B7": ("N4 W3","F1",1,"","any light will do"),
"I1": ("","N2",0,"",""), "I2": ("","",0,"",""), "I3s": ("N2","",0,"maker","the glow"), "I3": ("N2","",0,"maker","the glow"),
"E1us": ("N2 G2 B3","",0,"maker","the glow"), "E1u": ("N2 G2 B3","",0,"maker","the glow"),
"E2us": ("","",0,"",""), "E2u": ("","",0,"",""), "E1xs": ("G4","",0,"",""), "E1x": ("G4","",0,"",""),
"E2xs": ("G4","",0,"",""), "E2x": ("G4","",0,"",""),
"E3": ("","F7",0,"","energy in any form; that the copy can take it up is TAKER's"),
"E4rs": ("","",0,"",""), "E4r": ("","",0,"",""),
"R0": ("","F10",0,"",""), "R1": ("","",0,"",""), "R2": ("","",0,"",""),
"R3": ("B1 W5","",0,"","bonds are electric pull; charge makes it"), "R4": ("","",0,"",""),
"R5": ("N3","F5",0,"untold","«what has come there»: no form is told; by GLOW it is glow once the white face is gone"), "R6": ("","",0,"",""), "RECON": ("","",0,"",""),
"ENCODE": ("","",0,"",""), "M1s": ("","",0,"",""), "M1": ("","",0,"",""), "M1P2xs": ("","",0,"",""), "M1P2x": ("","",0,"",""),
"FARs": ("W4","",1,"",""), "FAR": ("W4","",1,"",""),
"WRITEs": ("N1 N2","B3",0,"maker","a bound, so no sender is owed"), "WRITE": ("N1 N2","B3",0,"maker","the same"),
"ARRIVALs": ("F4","",0,"untold","the flash's colour isn't told; light's two ways to swing are in its N^(3/4)"),
"ARRIVAL": ("N4","F1",1,"","an if; any colour whose waves are far shorter than the hole"),
"G0s": ("","",0,"",""), "GMID": ("","",0,"",""), "SETTLEs": ("N4","F4",1,"","its last clause only"),
"SETTLE": ("G1","",0,"",""), "SETTLEa": ("G1","",0,"",""),
"CLOSEs": ("N1 N2 B4","F1",0,"maker","the glow; its second clause is an if"), "FACE2s": ("N1","K5",0,"",""),
"CLOSE": ("N1 N2","",0,"maker","the glow"), "FACE2": ("N1","K5",0,"",""),
"SOURCEs": ("F4","",0,"untold","the flash's colour isn't told; who gathers it: GATHER"),
"SOURCE": ("N4","",1,"","any flash at all"),
"QB": ("N4","",1,"","what light does at the middle stands nowhere (its own note): TURN"),
"MB": ("B3 B4 W5","",0,"told","an if; lines by LOADED, poles seen by nobody"),
"RL": ("N1 G2","K5",0,"","a bound"),
}
P = {
"LAW": ("","",0,"",""), "ROOM": ("","",0,"",""),
"WORLD": ("F1 B1 B2 G4","",0,"told","what keeps light's field to one place isn't told; the premise says only that it is kept"),
"GLOW": ("N2 F6 U1","",0,"maker","known law; never seen for a hole"), "NOLOSS": ("","",0,"",""), "THERE": ("","",0,"",""),
"SIDES": ("","",0,"",""),
"TURN": ("F4 N3 N4","",0,"untold","the hole is made of light and fed with charge; its law turns matter that is round in the bulk; one thin shell of light turns by another sum, back into its own sky"),
"END": ("B3","",0,"told","LOADED"), "THIN": ("","",0,"",""),
"LOADED": ("B3","F4",0,"told","it is the gap's own name; «the light» in it is the flash"),
"NPLANE": ("","",0,"",""), "WEIGHT": ("","",0,"",""), "EDGE": ("U1","",0,"",""), "MATTER": ("","",0,"",""),
"HEAVY": ("B4","",0,"",""), "STATE": ("U2","",0,"",""), "QUANT": ("","",0,"",""), "CUT": ("","",0,"",""), "BLANK": ("","",0,"",""),
"PAIRS": ("N2","",0,"",""),
"TAKER": ("N3","F5",0,"untold","«what has come there»: no form is told; by GLOW it is glow once the white face is gone"),
"GATHER": ("F4 N3","",0,"untold","«the README's energy»: that it has to be gamma rays so hard isn't told"),
"BEND": ("","",0,"",""), "BELL": ("W6","",0,"",""), "HIDDEN": ("","",0,"",""),
"CARRIERS": ("H1 H2","F1",0,"",""), "TIE": ("W5","",0,"",""), "NMATTER": ("","",0,"",""),
"FLASH": ("N1","",0,"told","a flash of every known kind, set by one README; its maker is this premise"),
"ASONE": ("N1","F1",0,"told","«a hole that is all light» should say free waves"),
"FLAT": ("F3","F2",0,"",""), "DARK": ("F2 F3","",0,"",""), "CLASS": ("","",0,"",""), "STEADY": ("G2","",0,"",""),
"TIGHT": ("","",0,"",""), "THREAD": ("","",0,"",""), "TWOENDS": ("B3","",0,"told","its lines come with a birth in two ends, which nothing known brings about"),                 # since item 1066
}
# the ten of item 1032's first thoughts, and the sixteen of LIGHTREC-823, part 3, each in its place here
TEN = {"a":"F1 F4","b":"B1 B2 B3","c":"N1","d":"N2 F6","e":"N3","f":"H1 H2","g":"K1 H3","h":"K2 U2","i":"G1 G2","j":"W3 W4"}
SIXTEEN = ["F1","H3","G1","G2","G2","G3","G2","G2","K6","K6 W1","F5 N3","U2","U1 U2"]
# LIGHTREC's table, 13 lines for 16 kinds: ours; next waves, the filling's, the heavy field's; one held wave; other waves; shell;
# street; a bulk hole's heat; the mouth's glow into the bulk; the separate field's; the light field's; the README's; the quiet; the unrest
DROPPED = "the wiggle of a string (751): no such strings in the record, so no form"

# ------------------------------------------------------------------ makers and how hard a quantum they can give
GOALS = {"0.95 GeV": 0.952e9, "24 GeV": 23.9e9, "58 GeV": None, "1.5 TeV": None}
def makers():
    r = [r_small(N, e) for e in ELL]
    goals = [0.952e9, 23.9e9, flash_q(N, ELL[1]), flash_q(N, ELL[0])]
    INF = math.inf
    top = [   # name, hardest quantum by law (eV), hardest seen made so (eV), where, source
    ("an electron pushed across magnetic lines, no harder than the lines push", push_top(), 0.1e9, "Crab nebula: bursts over 0.1 GeV; the light fades from 0.158 GeV on", "READ 1011.3855, abstract; astro-ph/0003159, p. 13"),
    ("a proton pushed across them", push_top()*mp/me, 0.0, "fades from 0.29 TeV on, harder if its cloud runs at us; offered for bursts in far skies, not settled", "READ astro-ph/0003159, p. 13 (0.3 TeV), 15"),
    ("a charge led along bent lines", INF, 0.96e9, "dead stars that turn: over 0.1 GeV from 117 of them, a few GeV by this maker, as the sums read it", "READ 1305.4385, 1503.04060, abstracts"),
    ("a quick electron that a core stops or bends", INF, 100e9, "electrons of 149 to 287 GeV on metal", "READ hep-ph/0311063, p. 4, 7; 2005.14272, abstract"),
    ("a quick electron that hits soft light", INF, 1.1e15, "Crab nebula, 0.0005 to 1.1 PeV", "READ 2111.06545, abstract; 1006.5210, p. 4"),
    ("quarks knocked at each other", INF, 2.5e12, "proton on proton, single quanta in bins up to 2.5 TeV", "READ 1908.02746, p. 6, 20"),
    ("an electron and its opposite, quick, head on", INF, 94.5e9, "two quanta for 189 GeV", "READ hep-ex/9907064, p. 1"),
    ("the Higgs's quantum falling apart", INF, 63e9, "two quanta for 126 GeV", "READ 1207.7214, abstract"),
    ("neutral pions falling apart, in flight", INF, 5e12, "proton on proton, 0.2 to 6 TeV, nine quanta in ten from such; two clouds of dead stars to 100 GeV", "READ 1703.07678, p. 2, 19; 1302.3307, p. 6, 7"),
    ("a step down in an atom", atom_top(92), 0.132e6, "the deepest step on uranium is 0.13 MeV", "own sum, one electron on the core; seen: recalled"),
    ("a step down in a core", 24e6, 24e6, "24 MeV, two heavy hydrogens to helium", "own sum from weights (recalled)"),
    ("an electron and its opposite, at rest", me, me, "0.511 MeV, in our galaxy", "READ 1009.4620 (record)"),
    ("a proton and its opposite, at rest", mp, 0.9e9, "0.938 GeV at the very most; 0.16 GeV on the mean", "READ hep-ex/0501020 (record)"),
    ("heat", INF, mean_heat_q(0.297e9), "lead on lead, slope 0.297 GeV: 0.80 GeV on the mean, so single ones over 0.95", "READ 1509.07324, abstract; 2.6 sigma"),
    ("a horizon", INF, 0.0, "for sound in cold gas only; the README's own hole would give some 15; 0.6 GeV on the mean", "READ 1809.00913, abstract; record 743"),
    ("room that grows evenly, as our sky's", 0.0, 0.0, "never: light takes no notice (exact in four directions, on Maxwell's law)", "READ 1205.5616, p. 5, 20; own count"),
    ("room that changes unevenly; two of gravity's waves that meet", INF, 0.0, "never; far too weak to look for", "deduced: all that has energy pulls, and what pulls can make pairs"),
    ("a magnetic pole that moves, or meets its opposite", INF, 0.0, "no pole is seen", "exact by the law's own symmetry"),
    ]
    return goals, top

def register():
    def rd(f):
        with open(os.path.join(D68, f), encoding="utf-8") as h:
            return list(csv.reader(h, delimiter="\t", quoting=csv.QUOTE_NONE))
    return rd("ROWS-998.tsv"), rd("PREMISES-998.tsv")

def numbers():
    """one row a number: id, what, value, label, source"""
    o = []
    r = [r_small(N, e) for e in ELL]; E = [E_small(N, e) for e in ELL]
    f2 = lambda a: "; ".join(f"{x:.3g}" for x in a)
    add = lambda *a: o.append(a)
    add("n01","radius of a body's hole, m; its energy E, J",f2(r)+" | "+f2(E),"computed","record's law: 2π²r³ = 4N ln 2 · l_P²ℓ; G held")
    add("n02","a quantum of the flash, waves a tenth of the radius, TeV",f2([flash_q(N,e)/1e12 for e in ELL]),"computed","CHECK-SHEETLIGHT-998.md, 1 has 1.5 TeV; 59 GeV")
    add("n03","a quantum of the flash that turns back at a tenth of the radius, TeV: 99 in 100 within a third of the radius",f2([spot_q(N,e)/1e12 for e in ELL]),"estimate","lowest wave that light has: l = 1; what it means: check_lightkinds.py, k05")
    add("n03a","the least a quantum of the flash may have, TeV: 99 in 100 within the radius at one instant; by print's theorem alone",f2([least_q(N,e)/1e12 for e in ELL])+" | "+f2([2*hbar*c/r_small(N,e)/eV/1e12 for e in ELL]),"estimate; exact","check_lightkinds.py, k03, k08; READ 1110.2415, eq. 5, 13")
    add("n04","quanta in the flash at n02",f2([1.01*E[i]/(flash_q(N,ELL[i])*eV) for i in (0,1)]),"computed","0.0026 N, as SHEETLIGHT-998.md, 0.1")
    add("n05","a quantum of F5, GeV; its wave over the radius; how near the middle it comes, in radii",f2([readme_q(N,e)/1e9 for e in ELL])+f" | {2*math.pi/1.035:.3g} | {reach(1.035):.3g}","computed; estimate","colour: a choice (FIND-968-B.md, L134)")
    add("n06","warmth of the hole, GeV",f2([heat(N,e)/1e9 for e in ELL]),"computed","GLOW-743.md: 3.7; 0.147")
    a = (5.1e-29*E[0]*0.017*176/eV/1e9, 1.2e-29*E[1]*0.074*176/eV/1e9)
    add("n07","mean quantum of the light in the glow, GeV",f2(a),"computed from the record","GLOW-743.md, 3: E a beat, light's share, one of light each 176 beats")
    add("n08","where the light of a charge fades that is pushed no harder than the lines push, GeV: electron; proton",f"{push_top()/1e9:.3g}; {push_top()*mp/me/1e9:.3g}","exact: (9/4) mc²/α; no last quantum","READ astro-ph/0003159, p. 13")
    add("n09","deepest step of one electron on uranium; on any point core, MeV",f"{atom_top(92)/1e6:.3g}; {me/1e6:.3g}","exact (Dirac), point core","own sum")
    add("n10","light of 0.95 GeV against a proton and its opposite at rest",f"{0.952e9/mp:.4f} of the most","exact","CASE-795.md: no pair at rest gives over 0.94 GeV")
    for q, g in ((0.952e9,61.75),(23.9e9,86.25),(flash_q(N,ELL[1]),86.25),(flash_q(N,ELL[0]),106.75)):
        T = q/2.7011780
        add(f"n11.{q/1e9:.3g}",f"heat whose mean quantum is {q/1e9:.3g} GeV: GeV; K; age of our sky then, s",f"{T/1e9:.3g}; {T*eV/kB:.2g}; {age(T,g):.2g}","computed",f"{g} free kinds (recalled)")
    for q in (0.952e9,23.9e9,flash_q(N,ELL[1]),flash_q(N,ELL[0])):
        add(f"n12.{q/1e9:.3g}",f"electron that lifts a quantum of the oldest light to {q/1e9:.3g} GeV, TeV",f"{ic_electron(q,mean_heat_q(TCMB))/1e12:.2g}","computed, slow end","1006.5210, p. 4 for the law")
    add("n13","mean quantum: oldest light; Sun's skin; an oven, eV",f"{mean_heat_q(TCMB):.3g}; {mean_heat_q(SUN):.3g}; {hc/c*2.45e9:.3g}","computed","READ 0911.1955: 2.72548 K; 2609.17934 (record)")
    add("n14","ways to swing in 4, 5, 8 directions: light; gravity",f"{[ways_light(d) for d in (4,5,8)]}; {[ways_grav(d) for d in (4,5,8)]}","exact","count")
    add("n15","power of a sky's size in light's law, 4, 5, 8 directions",f"{[growth_power(d) for d in (4,5,8)]}","exact","nought only in four: there growth makes no light (READ 1205.5616, p. 5)")
    add("n16","can two quanta make electrons: F5 with F5; F4 with the oldest light; starlight with starlight",f"{pair_ok(.952e9,.952e9)}; {pair_ok(flash_q(N,ELL[0]),mean_heat_q(TCMB))}; {pair_ok(3,3)}","exact","energy and push kept")
    add("n17","bits a quantum: heat's light; F5; F4",f"{3.60157/math.log(2):.3g}; 6.22; 3e-20","computed; record; estimate","LIGHTMATTER-1009.tsv A2; CHECK-SHEETLIGHT-998.md, 2: 2e6 bits in the flash")
    add("n18","F5's light if the hole came out as it glows: share of light in 100","1.7; 2.4 to 7.4","record","GLOW-743.md, 3")
    return o

SOURCES = [
("s01","1006.5210","how gamma rays of TeV are made: quick electrons hitting soft light; pions, a sixth of a proton's energy; braking","pages 4, 6, 8"),
("s02","1302.3307","pion light seen in two clouds of dead stars, 60 MeV to 100 GeV; 67.5 MeV at rest","pages 6, 7"),
("s03","1508.05190","review: quick charges on gas, magnetic lines and light","page 3"),
("s04","2111.06545","Crab nebula: light from 5e-4 to 1.1 PeV; electrons of PeV, 2.5e36 erg a second","abstract"),
("s05","2310.08845","a burst with light up to 13 TeV","abstract"),
("s06","1011.3855","Crab's bursts over 100 MeV, electrons in magnetic lines; a challenge to theory","abstract"),
("s07","2005.14272","a beam of light of 9 GeV made by electrons","abstract"),
("s08","1908.02746","single quanta of light out of knocked protons, bins from 125 to 2,500 GeV","pages 6, 20"),
("s09","1509.07324","light out of lead on lead, slope 297 ± 12 ± 41 MeV, 2.6 sigma","abstract"),
("s10","0911.1955","oldest light: 2.72548 ± 0.00057 K","abstract"),
("s11","1302.6553","how its quanta were made: pairs ending, braking, one quantum into two at an electron","page 17"),
("s12","hep-th/0106111","a horizon's glow asks only quantum physics and a slowly changing horizon","abstract"),
("s13","1809.00913","a horizon for sound glows as warm as its pull says","abstract"),
("s14","1205.5616","even growth of a flat sky makes no light","pages 1, 5, 19, 20"),
("s15","1105.4714","empty space shaken by a quick mirror-like edge gives light: seen in a circuit","abstract"),
("s16","quant-ph/0203002","unrest felt between two metal plates, 0.5 to 3 µm","abstract"),
("s17","2006.01161","gravity's waves turn into light in magnetic lines and back; looked for","abstract"),
("s18","1910.12400","6,085 pairs of electrons out of two quanta of light","abstract"),
("s19","1904.03536","light off light, 59 cases","abstract"),
("s20","2004.06084","strong magnetic holes: charge without weight along the lines; the weak force's order gone","abstract"),
("s21","1009.1681","neutral pion into two quanta: 7.82 eV wide","abstract"),
("s22","1602.03837","gravity's waves seen","abstract"),
("s23","1110.2415","a quantum of light can't be small and soft at once: a sharp least","pages 1, 2"),
("s24","astro-ph/0003159","light of pushed charge fades from 0.16 GeV (electron), 0.3 TeV (proton)","page 13"),
("s25","1703.07678","single quanta of 0.2 to 6 TeV, nine in ten from neutral pions and their like","pages 2, 19"),
("s26","hep-ph/0311063","quanta from electrons of 149, 207, 287 GeV that metal stops","pages 4, 7"),
("s27","hep-ex/9907064","an electron and its opposite at 189 GeV end as two quanta","page 1"),
("s28","1207.7214","a new particle of 126.0 GeV, seen also by its two quanta of light","abstract"),
("s29","1305.4385","117 dead stars that turn, over 0.1 GeV","abstract"),
("s30","1503.04060","their light by charge led along bent lines, good to a few GeV","abstract"),
("s31","2612.30895","light from dark stuff, 1 GeV to 1 TeV: looked for in 17 years of data, none seen","abstract"),
("s32","hep-th/0007005","a thin shell of light, by quanta: it shrinks, turns and comes out again in the sky it came from","pages 1, 2, 17, 18"),
("s33","2604.27980","the law of 2412.02740 has no thin shells of light","abstract"),
]

def words_list():
    """the changes of words, from the second reader's list: (file, old, new)"""
    for d in (D68, _up, os.path.dirname(_up)):
        p = os.path.join(d, "WORDS-1033-R.tsv")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as h:
                return [tuple(y.replace("⏎", "\n") for y in x.split("\t")[1:4]) for x in h.read().rstrip("\n").split("\n")[1:]]
    return []
def gapped(code): return CODE[code]["made by"].startswith("gap") or ": gap (" in CODE[code]["made by"]

def selftest(quiet=False):
    bad = []
    def t(i, ok, what):
        if not ok: bad.append(i)
        if not quiet: print(("ok   " if ok else "FAIL ")+i, what)
    near = lambda a, b, e: abs(a/b-1) < e
    r = [r_small(N, e) for e in ELL]; E = [E_small(N, e) for e in ELL]
    t("t01", near(r[0],8.5e-18,.01) and near(r[1],2.13e-16,.01) and near(E[0],1.54e19,.01) and near(E[1],6.1e17,.01), "radius and energy as in EMLINES-1020, 1")
    t("t02", near(flash_q(N,ELL[0]),1.5e12,.05) and near(flash_q(N,ELL[1]),59e9,.05), "flash: 1.5 TeV; 59 GeV, as the record's second reader")
    t("t03", near(1.01*E[0]/(flash_q(N,ELL[0])*eV)/N,0.0026,.06) and near(1.01*E[1]/(flash_q(N,ELL[1])*eV)/N,0.0026,.06), "flash: 0.0026 quanta a bit, both lengths")
    t("t04", near(readme_q(N,ELL[0]),23.9e9,.02) and near(readme_q(N,ELL[1]),0.952e9,.02), "F5: 24; 0.95 GeV from the chosen colour")
    t("t05", reach(1.035) > 1.3 and all(spot_q(N,e) > 10*readme_q(N,e) for e in ELL), "F5's light can't be the flash: it turns back 1.4 radii off")
    t("t06", all(0.2 < spot_q(N,e)/flash_q(N,e) < 0.25 for e in ELL), "well within and the record's flash are √2/2π apart")
    t("t07", near(heat(N,ELL[0]),3.7e9,.01) and near(heat(N,ELL[1]),0.147e9,.01), "warmth 3.7; 0.147 GeV")
    nn = {a[0]: a for a in numbers()}
    g = [float(x) for x in nn["n07"][2].split(";")]
    t("t08", all(3 < g[i]*1e9/heat(N,ELL[i]) < 5 for i in (0,1)), "glow's light: 3 to 5 warmths a quantum at both lengths")
    t("t09", near(push_top(),157.6e6,.005) and near(push_top()*mp/me,289.5e9,.005), "pushed across lines: fades from 0.158 GeV, electrons; 0.29 TeV, protons")
    t("t10", near(atom_top(92),0.1323e6,.005) and all(atom_top(z) < me for z in range(1,138)), "steps in atoms: 0.132 MeV; never over 0.511")
    t("t11", 0.938e9 < 0.952e9 and near(0.952e9/mp,1.0146,.001), "F5 at the larger length is 1.5 in 100 over what a proton and its opposite can give at rest")
    a = [age(q/2.7011780, k) for q, k in ((0.952e9,61.75),(23.9e9,86.25))]
    t("t12", near(a[0],2.5e-6,.05) and near(a[1],3.3e-9,.05), "a hot start had such light within 2.5 µs; 3.3 ns")
    t("t13", near(mean_heat_q(TCMB),6.34e-4,.005) and near(mean_heat_q(SUN),1.343,.005), "oldest light, Sun")
    t("t14", [ways_light(d) for d in (4,5,8)] == [2,3,6] and [ways_grav(d) for d in (4,5,8)] == [2,5,20], "ways to swing")
    t("t15", [d for d in range(3,12) if growth_power(d) == 0] == [4], "growth leaves light alone in four directions only")
    goals, top = makers()
    law = [{m[0] for m in top if m[1] >= q} for q in goals]; seen = [{m[0] for m in top if m[2] >= q} for q in goals]
    t("t16", [len(x) for x in law] == [12,12,12,11] and [len(x) for x in seen] == [7,6,6,3] and all(m[2] <= m[1] for m in top),
      f"makers by law {[len(x) for x in law]}, seen {[len(x) for x in seen]}")
    rows, prem = register()
    names = [x[0] for x in rows[1:]]; pn = [x[0] for x in prem[1:]]
    t("t17", set(names) == set(R) and len(names) == len(R) == 100 and set(pn) == set(P) and len(pn) == 38, "all 100 rows and 38 premises (35 until item 1066) are in the list, no others")
    lit = [x[0] for x in rows[1:] if any(re.search("light|photon|flash|glow|\\brays?\\b", v, re.I) for v in x[1:])]
    lip = [x[0] for x in prem[1:] if re.search("light|flash|glow", " ".join(x), re.I)]
    cov = [x for x in lit if not (R[x][0] or R[x][1])] + [x for x in lip if not (P[x][0] or P[x][1])]
    t("t18", len(lit) >= 35 and not cov, f"each of the {len(lit)} rows and {len(lip)} premises with the word has a form: {cov}")
    used = set(" ".join(v[0]+" "+v[1] for v in list(R.values())+list(P.values())).split())
    t("t19", used <= set(CODE) and len(CODE) == len(K) == 40, f"every code stands in the list; {len(K)} forms")
    t("t20", all(len(k) == 7 and all(x.strip() and "\t" not in x for x in k) for k in K) and
      all(re.search(r"gap|none owed|charge|horizon|heat|mass|lines|knocks|electrons|sky|room|F1|universe", k[3]) for k in K), "no form without a maker, «gap» or «none owed»")
    # a row that leans on a form with a gap has to be flagged; and nothing is flagged without a reason
    fl = []
    for d in (R, P):
        for n, v in d.items():
            g_ = [x for x in v[0].split() if gapped(x)]
            if g_ and not v[3] and n not in ("FACE2s","FACE2","RL","HEAVY"): fl.append(n)
            if v[3] and not v[4]: fl.append(n)
    t("t21", not fl, f"each lean on a gap is flagged, each flag has a reason {fl}")
    al_ = set(" ".join(TEN.values()).split()) | set(" ".join(SIXTEEN).split())
    hid = [n for n, v in list(R.items())+list(P.items()) if v[3] == "untold"]
    t("t22", al_ <= set(CODE) and len(TEN) == 10 and hid == ["OURS","B3s","B4ds","R5","ARRIVALs","SOURCEs","TURN","TAKER","GATHER"], f"first thoughts and LIGHTREC's kinds have a place; untold: {hid}")
    import laterwords
    miss = []; WL = words_list()
    for fn, old, new in WL:
        with open(os.path.join(D68, fn), encoding="utf-8") as h: x = h.read()
        x, old, new = (" ".join(y.replace("\n> ", "\n").split()) for y in (x, old, new))                     # lines may have been filled anew since
        if x.count(old) != 1 and not laterwords.stands(fn, new): miss.append((fn, old[:40], x.count(old)))
    t("t23", not miss and len(WL) == 40, f"each old text of the 40 changes stands once in its file, or is mended {miss}")
    t("t24", all(3 < least_q(N,e)/readme_q(N,e) < 5 and 2.9 < spot_q(N,e)/least_q(N,e) < 3.2 for e in ELL), "the very least is 4 to 5 times the old colour, a third of «well within»")
    t("t25", least_q(N,ELL[1]) > 2*hbar*c/r_small(N,ELL[1])/eV > readme_q(N,ELL[1]), "the very least is over print's theorem, the old colour under it")
    if not quiet: print("selftest:", "all 25 pass" if not bad else "FAILED "+" ".join(bad))
    return bad

MUT = [
("/math.pi**2)**(1/3)      # 2 pi^2","/math.pi**2)**(1/2)      # 2 pi^2"), ("return 3*math.pi*c**4","return 4*math.pi*c**4"),
("hc/(part*r_small(n, ell))","hbar*c/eV/(part*r_small(n, ell))"), ("k=1.035","k=10.35"), ("math.sqrt(2)*hbar*c/(part","2*hbar*c/(part"),
("return math.sqrt(2)/k ","return 1/(2*k) "), ("return 4.62*hbar","return 1.62*hbar"), ("hbar*c/(2*math.pi*r_small(n, ell))/eV","hbar*c/(4*math.pi*r_small(n, ell))/eV"),
("def reach(k): return","def reach(k): return 0.1*"), ("0.017*176","0.17*176"), ("9/4*me/al","9/4*mp/al"), ("me*(1-math.sqrt(1-(Z*al)**2))","me*(Z*al)**2"),
("return 2.7011780*T","return 3.7011780*T"), ("math.sqrt(3/(32*math.pi*G*rho))","math.sqrt(3/(8*math.pi*G*rho))"),
("def ways_light(d): return d-2","def ways_light(d): return 2"), ("d*(d-3)//2","(d-1)*(d-2)//2"), ("return d-4 ","return d-2 "),
('("heat", INF, mean_heat_q(0.297e9)','("heat", INF, 1e9'), ('"RECON": ("","",0,"",""),\n',''), ('"FARs": ("W4","",1,"","")','"FARs": ("","",1,"","")'),
('"TIE": ("W5"','"TIE": ("W9"'), ('"B4ds": ("F4 W4","N4",1,"untold"','"B4ds": ("W4","N4",1,""'), ('"MB": ("B3 B4 W5","",0,"told","an if','"MB": ("B3 B4 W5","",0,"","an if'),
('"small weight","none owed"','"small weight","nobody knows"'), ('"TAKER": ("N3","F5",0,"untold"','"TAKER": ("N3","F5",0,"told"'), ('x.split("\\t")[1:4]','x.split("\\t")[2:5]'),
('"gap: a pole, and nobody has seen one"','" "'), ('0.938e9 < 0.952e9 and near(0.952e9/mp','0.938e9 > 0.952e9 and near(0.952e9/mp'),
]

def mutants():
    src = open(os.path.abspath(__file__), encoding="utf-8").read()
    head, tail = src.split("\nMUT = [", 1)
    missed = 0
    for i, (a, b) in enumerate(MUT, 1):
        assert head.count(a) == 1, (i, a, head.count(a))
        ns = {"__name__": "broken", "__file__": __file__}
        try:
            exec(compile(head.replace(a, b), "broken", "exec"), ns); bad = ns["selftest"](True)
        except Exception as e:
            bad = [type(e).__name__]
        print(f"m{i:02d}", "caught by "+" ".join(bad) if bad else "MISSED", "|", a[:60].replace("\n"," "))
        missed += not bad
    print("mutants:", len(MUT), "broken copies,", len(MUT)-missed, "caught"); return missed

def write(out):
    with open(os.path.join(out, "KINDS-1033.tsv"), "w", encoding="utf-8") as f:
        f.write("\t".join(H)+"\n"); f.writelines("\t".join(k)+"\n" for k in K)
    L = [("part","id","what","value, or what it leans on","only names","how sure, or flag","source, or why")]
    L += [("number",a[0],a[1],a[2],"",a[3],a[4]) for a in numbers()]
    goals, top = makers()
    for i, m in enumerate(top, 1):
        can = "; ".join(f"{q/1e9:.3g} GeV "+("seen" if m[2] >= q else "by law" if m[1] >= q else "no") for q in goals)
        L.append(("maker",f"k{i:02d}",m[0],can,"",m[3],m[4]))
    L += [("source",a,"arxiv.org "+b,d,"","READ, "+e,"") for a, b, d, e in SOURCES]
    for part, d in (("row",R),("premise",P)):
        for n, v in d.items():
            kind = "holds for anything at light's pace" if v[2] else ("leans on it" if v[0] else ("only names it" if v[1] else "has none in it"))
            L.append((part,n,kind,v[0],v[1],v[3],v[4]))
    with open(os.path.join(out, "LIGHTKINDS-1033.tsv"), "w", encoding="utf-8") as f:
        f.writelines("\t".join(x)+"\n" for x in L)
    print(len(K), "forms;", len(L)-1, "lines")

if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a: sys.exit(bool(selftest()))
    if "--mutants" in a: sys.exit(bool(mutants()))
    if "--write" in a: write(a[a.index("--write")+1]); sys.exit(0)
    for x in numbers(): print(*x, sep=" | ")
