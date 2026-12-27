import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = ["line", "key", "answer", "number at the small l", "number at the large l", "verdict", "label", "source"]
SAME = {
 "before": ("A weight with no body, read as we read it; a dark spot; an unseen Earth that pulls 19 times harder than "
            "their ground.", "172 kg; spot 1.7e-17 m; 9.8 m/s^2", "6.8 kg; spot 4.3e-16 m; 9.8 m/s^2",
            "no difference", "exact, estimate", "WHITE-756 4; CASE-795 0.3; Y2, Y7"),
 "lines": ("One line is one whole line: one field, one unit of charge, whatever light's strength. Each weighs 3.2 times "
           "ours; they bear 0.56 as many.", "8.4e8 to 1.1e9 whole lines", "3.2e7 to 4.2e7 whole lines",
           "by itself", "exact, computed", "BORN-675 3; CORE-792 4.3; Y4"),
 "light": ("Their own light, 0.31 as strong. Same grains, 10.4 times bluer against their atoms, felt a tenth as long. A "
           "sharp step turns back 28%.", "24 GeV; 2.5e16 W; 624 s, felt as 60 s",
           "0.95 GeV; 9.2e12 W; 18.4 h, felt as 1.8 h", "by itself", "exact, READ",
           "775; WHITE-756 4; BRIDGE-790 0.8 (15 in 100); Y5, Y7"),
 "not_theirs": ("An old small hole at its end: same weight, size and blaze. But it would have shone the day before, and "
                "this spot was dark.", "18 E due the day before; seen: E, dark", "3 E due the day before; seen: E, dark",
                "no difference", "computed", "CASE-795 2, D3"),
 "chance": ("As for every position: only the hole's own disorder counts, and light's strength isn't in it.",
            "1 in 10^(7.6e27)", "1 in 10^(7.5e27)", "no difference", "exact", "CASE-795 2; Y7"),
 "must_be": ("Something beside us that shares our pull and our lines let a weight go over. Nothing in it shows that "
    "light "
             "is stronger there.", "0 marks of our light", "0 marks of our light", "no difference", "deduced",
             "CASE-795 3; Y4, Y7"),
 "flip": ("It matters not. The bounce turns signs and sides. 0.31 is an amount and comes through as it was, so the "
    "bounce "
          "doesn't explain it.", "0.31 before, 0.31 after", "0.31 before, 0.31 after", "no difference", "READ, deduced",
          "QB-793 2; PLANE-CHANGE-728 2.6; BRIDGE-790 1"),
 "place": ("Beside ours only if something steps light's strength. The hole then sits three times nearer their plane, "
    "and "
           "the planes within 1.3 radii, not 2.0.", "gap at most 1.1e-17 m", "gap at most 2.8e-16 m", "needs a change",
           "computed, READ", "CORE-792 4.3; NEIGHBOURS-788 3; Y6"),
}
E_ = {
 "differs": ("Light alone, 0.31 of ours. So atoms are 3.2 times as wide, bonds a tenth as firm, beats 10.4 times "
    "longer, and "
             "240 elements last.", "0.31", "0.31", "needs a change", "exact, computed",
             "TABLES-689 2; POSITIONS-691 6; Y1, Y3"),
 "carried": ("Light lives on the plane, so a field there could set its strength. No law for one is known. The bulk's "
    "own "
             "light is one.", "tube with such a step: 1.2e-7 E at most",
             "tube with such a step: 1.8e-10 E at most", "not known", "READ, deduced",
             "BRIDGE-790 1, 2; OPEN-COPY-761 6; Y13"),
 "names": ("It stands as written, 1 to 120 under their own names. Rule: count lengths in atoms' widths and times in "
    "atoms' "
           "beats, never in metres.", "metres x 3.23; seconds x 10.4", "metres x 3.23; seconds x 10.4", "by itself",
           "exact", "POSITIONS-691 6; Y1"),
 "body": ("The same person, 5.5 m tall, 70 kg, 30 degrees above nought, a heartbeat in 9 s. Lives on their ground; "
          "ours would break it.", "5.5 m; 29.8 K; burden 1.8, on our Earth 34",
          "5.5 m; 29.8 K; burden 1.8, on our Earth 34", "by itself", "exact, estimate", "POSITIONS-691 6; Y1, Y2, Y8"),
 "rest": ("E reads there as here, beside ours. The body's own rest energy comes from their stock, 70 g short of ours, "
    "for "
          "light weighs less.", "E = 2.45 of the body's m c^2", "E = 0.097 of the body's m c^2", "by itself",
          "exact, computed", "ENERGY-785 1, 2; Y8"),
 "stay": ("Not by itself. Bonds hold a ten-millionth of E; the lines' ends stay for good. The rest flies off, and their "
          "matter hardly stops it.", "bonds 1e-7 E; poles 2e7 J; 27 km of water to catch it",
          "bonds 1e-7 E; poles 7e3 J; 27 km of water to catch it", "needs a change", "exact, estimate",
          "OPEN-COPY-761 0.1, 1; Y10, Y12"),
 "bar": ("What makes light 0.31? A thicker plane thins the strong force too and leaves no nuclei; the bulk's light is "
    "ours "
         "as well. A gap.", "strong force's scale 3e-9 of ours", "strong force's scale 3e-9 of ours", "not known",
         "estimate, assumed", "OPEN-COPY-761 6; Y13"),
 "story": ("An unseen weight stood there always. It blazed for a minute, as we feel it, harder than any star, and was "
           "gone. Nothing of ours lit it. Something next door let go, and what it holds fits us.",
           "felt as 60 s", "felt as 1.8 h", "not known", "deduced", "all lines above"),
}
Y_ = {
 "differs": ("e(n)'s law to the letter, light 0.31. Only the stock is poorer: 121 to 240 and nothing lighter, so no "
             "hydrogen, no carbon, no iron.", "0.31; 120 names of 240", "0.31; 120 names of 240", "needs a change",
             "exact, computed", "TABLES-689 2; POSITIONS-691 1, 6; Y3"),
 "carried": ("Light as in e(n). That 1 to 120 are missing is carried by nothing: it is a lack of stock, and no law bars "
             "them.", "0 laws that bar 1 to 120", "0 laws that bar 1 to 120", "not known", "READ, deduced",
             "POSITIONS-691 6; BRIDGE-790 1; Y3"),
 "names": ("n becomes 120 + n: one to one as a list, not as bonds. Carbon, nitrogen and oxygen have likes there; "
    "hydrogen "
           "has none.", "62 in 100 atoms have no like", "62 in 100 atoms have no like", "needs a change", "computed",
           "TABLES-689 5; Y9"),
 "body": ("None: no water, no sugar, no fat. By number alone the README gives a lump of heavy metals with other bonds. "
          "Nothing there lives.", "3.0 t in place of 70 kg", "3.0 t in place of 70 kg", "barred",
          "computed, deduced", "TABLES-689 5; Y9"),
 "rest": ("E reads as here. Against the lump that the list gives by number it is small: their stock brings 43 times a "
          "body's rest energy.", "E = 0.057 of the lump's m c^2", "E = 0.0023 of the lump's m c^2", "by itself",
          "exact, computed", "ENERGY-785 1, 2; Y9"),
 "stay": ("As e(n), but where a grain strikes it knocks protons loose: the first hydrogen there. From then on y(n) is "
    "on "
          "its way to e(n).", "a grain 2,200 times what a proton's hold asks", "a grain 87 times what a proton's hold "
          "asks",
          "needs a change", "computed, estimate", "OPEN-COPY-761 1; Y10, Y12"),
 "bar": ("No hydrogen: no body, no burning star, nobody to see it. A lack, not a law. With its own 1 to 120 it is "
    "e(n).", "62 in 100 of a body's atoms missing", "62 in 100 of a body's atoms missing", "barred",
         "computed, deduced", "POSITIONS-691 1, 6; Y3, Y9"),
 "story": ("Nobody was there. In a dark world of heavy lumps one spot blazed. Where its light struck, atoms broke and "
    "the "
           "first light ones were left. It came from next door and built nothing.", "4.0e27 grains", "4.0e27 grains",
           "barred", "deduced", "all lines above"),
}
KEYS = ["differs", "carried", "before", "lines", "light", "not_theirs", "chance", "must_be", "flip", "names", "body",
        "rest", "place", "stay", "bar", "story"]
for who, own in (("y", Y_), ("e", E_)):
    with open(os.path.join(HERE, "SHEET-%s.tsv" % who), "w", encoding="utf-8") as f:
        f.write("\t".join(H) + "\n")
        for i, k in enumerate(KEYS, 1):
            f.write("\t".join((str(i), k) + (own.get(k) or SAME[k])) + "\n")
