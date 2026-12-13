# PUB-REF: audit of the references, reader's edition (merged text of 2026-12-13)

Audited: `research/warp-drive/paper/reader/chapters/98-references.md` (95 entries, md5 41ba2c47…) against
every chapter file in `chapters/` (the assembled `PAPER.md` was only grepped). Nothing in the repository was
edited. Work files are in `pubaudit/ref/`.

## 1. Summary

| status | entries |
|---|---|
| VERIFIED | 93 |
| MISMATCH | 2 (HL19, CTG23) |
| NOT-FOUND | 0 |
| UNCHECKED | 0 |

Two VERIFIED rows carry a stated limit: **AB26**, where the year cannot be checked because the PDF prints no
date and no index holds the work, and **Mel96**, where the cited URL is the book's title and contents file
only.

| grade | findings |
|---|---|
| M (wrong work, wrong result, unresolved citation) | **0** |
| m (wrong or missing field; reference list defect) | **3** |
| n (style, newer version, minor) | 13 |

**m findings**

1. **HL19**: volume and pages are missing. zbMATH 1540.35394 gives *Ann. Sci. Éc. Norm. Supér. (4)* **57**
   (2024), no. 2, **385–472**; the Crossref record for the DOI carries no volume or pages. Fix applied:
   "(4) 57 (2024), 385–472."
2. **CTG23**: one word of the title is wrong. arXiv 2305.07306v1 (the latest version) is titled "… characteristic
   Cauchy problem in higher **dimension**"; the bibliography has "dimensions". Fix applied.
3. **IEEE19 and NIST15 are never cited.** No chapter cites them. In the assembled `PAPER.md` they occur only on
   their own bibliography lines (120517, 120554). They are cited only in `proofs/P-APPC2.md` (lines 714 and
   872), a proof file for an appendix that was never merged into `chapters/`; `notes/reviews/R-APPCPEND.md`
   records why they were added. **The author must decide:** delete both entries, or merge that appendix.
   Neither change is applied in the fixed file. Both entries are correct in themselves (Crossref: IEEE standard
   record 10.1109/IEEESTD.2019.8766229; NIST report 10.6028/NIST.FIPS.180-4, 2015).

**n findings**, recorded but not fixed unless marked *(applied)*:

- **Hin21, Hin24a, HV24**: the arXiv id lacks a version. The latest version is v1 in each case, so v1 was added
  *(applied)*.
- **Hin23a, Proposition 3.17** (`36-s17-null-infinity.md:1748`): the paper attributes the conjugated
  operator L := 2ρ_Iρ^(−(2+k))P′ρ^k to Proposition 3.17. That proposition (p. 15) is the energy estimate stated
  for the scalar operator L = ρ_Iρ⁻³□_{g_m}ρ of (3.20). The tensorial operator L_{g,E^C,E^Υ} = 2ρ_Iρ⁻³P′ρ is
  defined in Definition 3.27 (p. 21), and Hin23a applies the estimate to it (p. 26). Suggested wording:
  "[Hin23a, Proposition 3.17 and Definition 3.27]". This is a text change rather than a key change, so it is
  not applied.
- **COM81**: the journal byline prints "N. O'Murchadha"; the bibliography uses the Irish form "Ó Murchadha".
  Either form is acceptable.
- **Shu92**: the source title prints "non-compact"; the bibliography has "noncompact".
- **CCTW16**: Crossref gives pages 1–72, while zbMATH 1352.35182 gives 67 p. The bibliography's 1–67 follows
  zbMATH, so no change.
- **CD03**: Crossref's volume field reads "1". This is a Crossref artefact; arXiv's journal-ref and the
  bibliography both give no. 94, so no change.
- **Tre19**: Crossref dates the book 2019 and zbMATH 1437.41001 dates it 2020. The bibliography's 2019 matches
  the DOI record, so no change.
- **Hin26c**: arXiv capitalises the title as "(Non-)Linear". The bibliography uses sentence case, which is a
  style choice.
- **Mel96**: the cited file `daomwcf.ps` is the 1996 title and contents (6 pp., dvips 1996-09-11); the
  chapters sit in separate files. It is cited once, with no locator (`30-s11-myers-perry.md:1121`).
- **AB26**: the year 2026 is not printed on the author's PDF, and no arXiv or Crossref record exists to confirm
  it.
- **Preprints with no published version found** (Crossref bibliographic query, no arXiv journal-ref, as of
  2026-12-13): CTG23, Hin23b, Hin23c, Hin24a, Hin24b, Hin26, Hin26a, Hin26c, HL25, Hun19, HV24, LR20, Poi02,
  AB26. Nothing needs changing.
- **Key labels** follow the arXiv year, not the publication year (AG22, BH17, IT20, LY22, SY21, Sbi15, TTS09,
  Hol08, HKW18, CBCM10, GO13, DS23, AHW24, Tou24), and some keys carry a suffix with no partner (CLY03b,
  HV18b; Hin26/Hin26a/Hin26c/Hin26d without a Hin26b). Keys are labels only, so no change.
- **arXiv titles differ only in TeX markup** (AHW24's 𝔞, HL25's 𝕌(1)) or hyphenation (Hol08, where arXiv has
  "decay-rates" and the journal has "decay rates", as the bibliography does). No change.

## 2. Routes and method

- **The reference-lookup tools did not work.** OpenAlex and arXiv both failed with "Tunnel connection failed:
  403 Forbidden". Direct HTTPS to api.crossref.org, export.arxiv.org, api.openalex.org, arxiv.org and doi.org
  is refused by the egress proxy. These routes were used instead:
  - **CR (Crossref)**: `api.crossref.org/works?filter=doi:…` in two batches through Firecrawl (rawHtml), plus
    bibliographic queries through TinyFish. 73 of the 75 DOIs are in Crossref.
  - **DC (DataCite)**: `api.datacite.org/dois/…` through TinyFish, for the 2 Ars Inveniendi Analytica DOIs.
  - **AX (arXiv API)**: `export.arxiv.org/api/query?id_list=…` through TinyFish, in 2 batches covering all 55
    arXiv ids. The API reports the latest version of each id, so "latest" below means the cited vN equals the
    API's version.
  - **ZB (zbMATH Open)**: the API through TinyFish, for books, proceedings and papers without a usable DOI
    record.
  - **PDF**: the cited arXiv version, fetched from `storage.googleapis.com/arxiv-dataset` and read with
    `pdftotext -layout`.
- **DOI resolution.** doi.org could not be reached. A DOI counts as resolving to the work when its registry
  record (Crossref or DataCite) names this work, with the authors, title and container checked against the
  entry.
- **Queries carried only the cited works.** They contained cited titles, authors and identifiers, and nothing
  about the paper or its author.

## 3. Entry by entry

CR, DC, AX, ZB and PDF are the routes of §2. "AX vN latest" means the arXiv id exists, its title and authors
match, and the cited version is the latest. Pages read p., article numbers art.

| key | status | evidence | fix | grade |
|---|---|---|---|---|
| AB26 | VERIFIED | Author PDF at the cited URL (TinyFish): "Blowup for the Boussinesq equations with smooth forcing, Levent Alpöge and Tristan Buckmaster". AX search ti:Boussinesq AND au:Buckmaster: 0 hits. No CR record | Year not printed: unverifiable | n |
| ABK20 | VERIFIED | CR: Arendt; Bernhard; Kreuter, title exact, Illinois J. Math. 64(3) 331–347, 2020. AX 1904.03088v1 latest | — | |
| AG22 | VERIFIED | CR: Angeles, title exact, Commun. Pure Appl. Anal. 22(10) 2960–2999, 2023. AX 2204.01179v3 latest | — | |
| AHW24 | VERIFIED | CR: Andersson; Häfner; Whiting, JEMS 28(9) 3919–3981 (online 2024-10-04). AX 2207.12952v1 latest | — | |
| AO14 | VERIFIED | CR: Andersson; Oliynyk, JDE 256(6) 2023–2078, 2014. AX 1401.0277v1 latest | — | |
| BGP | VERIFIED | CR: monograph, ESI Lectures in Mathematics and Physics, EMS, 2007. ZB 1118.58016: EMS Publishing House, Zürich 2007, viii+194 pp., linked to arXiv 0806.1036. AX v1 latest | — | |
| BH17 | VERIFIED | CR: Behzadan; Holst, Mathematics 10(3) art. 522, 2022. AX 1704.07930v3 latest | — | |
| Bur89 | VERIFIED | CR: Burnett, J. Math. Phys. 30(1) 90–96, 1989 | — | |
| BVW15 | VERIFIED | CR: Baskin; Vasy; Wunsch, Amer. J. Math. 137(5) 1293–1364, 2015. ZB 1332.58009 | — | |
| BW15 | VERIFIED | CR: Bär; Tagne Wafo, MPAG 18(1) art. 7, 2015. AX 1408.4995v2 latest | — | |
| CBCM10 | VERIFIED | CR: Choquet-Bruhat; Chruściel; Martín-García, AHP 12(3) 419–482, 2011. AX 1006.4467v1 latest | — | |
| CCTW16 | VERIFIED | CR: Cabet; Chruściel; Tagne Wafo, Dissertationes Math. 2016, p. "1-72", no volume. ZB 1352.35182: 515, 67 p. AX 1406.3009v2 latest | none (pages follow ZB) | n |
| CD03 | VERIFIED | CR: Chruściel; Delay, Mém. SMF 2003, pp. 1–103 (volume field "1" is an artefact). AX journal-ref: no. 94. AX gr-qc/0301073v2 latest | — | |
| CLY03b | VERIFIED | CR: Cardoso; Lemos; Yoshida, JHEP 2003(12) 041. AX hep-th/0311260v2 latest | — | |
| COM81 | VERIFIED | CR: Christodoulou; O'Murchadha, CMP 80(2) 271–300, 1981 | optional: "N. O'Murchadha" as on the byline | n |
| CP12 | VERIFIED | CR: Chruściel; Paetz, CQG 29(14) 145006, 2012. AX 1203.4534v2 latest | — | |
| CTG23 | **MISMATCH** | AX 2305.07306v1 latest: authors and order match; title "… in higher dimension" (singular). No published version found | "dimensions" → "dimension" (applied) | **m** |
| CYDL03 | VERIFIED | CR: Cardoso; Yoshida; Dias; Lemos, PRD 68(6) 061503, 2003. AX hep-th/0307122v3 latest | — | |
| dHUV15 | VERIFIED | CR: de Hoop; Uhlmann (CR author field glitch "Gunther"); Vasy, ASENS (4) 48(2) 351–408, 2015 | — | |
| DLMF | VERIFIED | dlmf.nist.gov live fetch (ttl 0), footer "Version 1.2.8; Release date 2026-09-15". The About page names the ten editors listed | — | |
| DR08 | VERIFIED | AX 0811.0354v1 latest; journal-ref: Evolution equations, Clay Math. Proc. 17, AMS, Providence RI 2013, 97–205 | — | |
| DS23 | VERIFIED | CR: Disconzi; Shao, Asymptot. Anal. 140(3-4) 281–302, 2024. AX 2308.09851v1 latest | — | |
| DS41 | VERIFIED | CR: Duffin; Schaeffer, TAMS 50(3) 517–528, 1941 | — | |
| Dya16 | VERIFIED | CR: Dyatlov, Ann. Inst. Fourier 66(1) 55–82, 2016 | — | |
| DZ19 | VERIFIED | CR: monograph, Graduate Studies in Mathematics (DOI gsm/200), AMS, Providence RI, 2019 | — | |
| ER08 | VERIFIED | CR: Emparan; Reall, LRR 11 art. 6, 2008. AX 0801.3471v2 latest | — | |
| GO13 | VERIFIED | CR: Grafakos; Oh, CPDE 39(6) 1128–1157, 2014. AX 1303.5144v1 latest | — | |
| HHV21 | VERIFIED | CR: Häfner; Hintz; Vasy, Invent. Math. 223(3) 1227–1406 (online 2020). Correction CR: 236(1) 477–481, 2024. AX 1906.00860v2 latest | — | |
| Hig87 | VERIFIED | CR: Higuchi, JMP 28(7) 1553–1566, 1987 | — | |
| Hin17 | VERIFIED | CR: Hintz, J. Spectr. Theory 7(2) 519–557, 2017. AX 1502.03183v2 latest | — | |
| Hin21 | VERIFIED | CR: PMP 2(1) 71–126, 2021. AX 1811.07843: exists, latest v1 | add "v1" (applied) | n |
| Hin23a | VERIFIED | CR: ARMA 247(5) art. 99, 2023. AX 2302.13804v1 latest | — | |
| Hin23b | VERIFIED | AX 2306.07409v2 latest (updated 2024-08-13). No published version found | — | |
| Hin23c | VERIFIED | AX 2302.14647v1 latest. No published version found | — | |
| Hin23d | VERIFIED | DC 10.15781/yw47vq75: Hintz, title exact, Ars Inveniendi Analytica 2026, issued 2026-11-11, version-linked to arXiv 2302.13803. AX v2 latest; journal-ref "Ars Inveniendi Analytica (2026), Paper No. 5"; comment "159 pages … v2 is the version published by Ars Inveniendi Analytica" | — | |
| Hin23e | VERIFIED | CR: Pure Appl. Anal. 5(3) 729–766, 2023. AX 2112.08130v1 latest | — | |
| Hin24a | VERIFIED | AX 2408.06712: exists, latest v1. No published version found | add "v1" (applied) | n |
| Hin24b | VERIFIED | AX 2408.06715v1 latest. No published version found | — | |
| Hin25a | VERIFIED | CR: book, Graduate Texts in Mathematics, Springer, Cham 2025. ZB: GTM 304, xv+373 p. | — | |
| Hin26 | VERIFIED | AX 2606.28253v2 latest (2026-08-03). No published version found | — | |
| Hin26a | VERIFIED | AX 2606.27658v2 latest (2026-09-15). No published version found | — | |
| Hin26c | VERIFIED | AX 2606.28008v1 latest; arXiv capitalises "(Non-)Linear". No published version found | — | n |
| Hin26d | VERIFIED | CR: Hintz, CAMS 6(3) 153–243, 2026. AX 2408.06651v1 latest | — | |
| HKW18 | VERIFIED | CR: Hung; Keller; Wang, Ann. PDE 6(2) art. 7, 2020. AX 1809.05144v1 latest | — | |
| HL18 | VERIFIED | CR: Huneau; Luk, Duke Math. J. 167(18) 3315–3402, 2018. AX 1706.09501v1 latest | — | |
| HL19 | **MISMATCH** | CR: ASENS 2024, no volume or pages. ZB 1540.35394: (4) 57, no. 2, 385–472 (2024). AX 1907.10743v2 latest | add "57 (2024), 385–472" (applied) | **m** |
| HL21 | VERIFIED | CR: He; Lindblad, PAMQ 20(4) 1541–1600, 2024. AX 2107.01487v2 latest | — | |
| HL24 | VERIFIED | CR: Huneau; Luk, CQG 41(14) 143002, 2024. AX 2404.07659v1 latest | — | |
| HL25 | VERIFIED | AX 2506.21779v1 latest. No published version found | — | |
| Hö90 | VERIFIED | ZB 0712.35001: 2nd ed., Grundlehren 256, Springer, Berlin 1990. ZB 1028.35001: Classics in Mathematics reprint, Springer 2003 | — | |
| Hol08 | VERIFIED | CR: Holzegel, ATMP 14(5) 1245–1372, 2010. AX 0808.3246v1 latest | — | |
| HPS77 | VERIFIED | CR: book, LNM, Springer, Berlin/Heidelberg 1977. ZB 0355.58009: LNM 583, 149 p. | — | |
| Hun19 | VERIFIED | AX 1909.06733v1 latest. No published version found | — | |
| HV15 | VERIFIED | CR: Haber; Vasy, Bull. SMF 143(4) 679–726, 2015 | — | |
| HV16 | VERIFIED | CR: Hintz; Vasy, IMRN 2016(17) 5355–5426 | — | |
| HV18b | VERIFIED | CR: Hintz; Vasy, Acta Math. 220(1) 1–206, 2018 | — | |
| HV20 | VERIFIED | CR: Hintz; Vasy, Ann. PDE 6(1) art. 2, 2020 | — | |
| HV24 | VERIFIED | AX 2409.15460: exists, latest v1. No published version found | add "v1" (applied) | n |
| IEEE19 | VERIFIED | CR: standard, "IEEE Standard for Floating-Point Arithmetic", IEEE, Piscataway NJ | **never cited**: see §4 | **m** |
| IK03 | VERIFIED | CR: Ishibashi; Kodama, PTP 110(5) 901–919, 2003. AX hep-th/0305185v3 latest | — | |
| Isa68a | VERIFIED | CR: Isaacson, Phys. Rev. 166(5) 1263–1271, 1968 | — | |
| Isa68b | VERIFIED | CR: Isaacson, Phys. Rev. 166(5) 1272–1280, 1968 | — | |
| IT20 | VERIFIED | CR: Ifrim; Tataru, Bull. AMS 60(2) 167–194 (online 2022). AX 2008.05684v2 latest | — | |
| Kat75 | VERIFIED | CR: Kato, ARMA 58(3) 181–205, 1975 | — | |
| KI03 | VERIFIED | CR: Kodama; Ishibashi, PTP 110(4) 701–722, 2003. AX hep-th/0305147v3 latest | — | |
| KP88 | VERIFIED | CR: Kato; Ponce, CPAM 41(7) 891–907, 1988 | — | |
| Lau03 | VERIFIED | CR: Mem. AMS 163 no. 777, 2003. ZB 1024.58009: 92 p. | — | |
| LR20 | VERIFIED | AX 2009.08968v1 latest. No published version found | — | |
| LY22 | VERIFIED | CR: Lu; Yao, Math. Nachr. 297(3) 811–832 (online 2023). AX 2211.15567v2 latest | — | |
| Maz91 | VERIFIED | CR: Mazzeo, CPDE 16(10) 1615–1664, 1991 | — | |
| Mel93 | VERIFIED | CR: A K Peters/CRC 1993. ZB 0796.58050: Research Notes in Mathematics 4, A K Peters, Wellesley MA 1993 | — | |
| Mel94 | VERIFIED | ZB 0837.35107: Ikawa (ed.), Spectral and scattering theory (Sanda), Lect. Notes Pure Appl. Math. 161, Marcel Dekker 1994, 85–130. CR 10.1201/9781003072096-5: CRC chapter, pp. 85–130, 2020. Author URL exists, title matches | — | |
| Mel96 | VERIFIED | The URL exists (TinyFish). It is Melrose, "Differential analysis on manifolds with corners", title and contents file, dvips 1996-09-11 | content is title and contents only | n |
| MM87 | VERIFIED | CR: Mazzeo; Melrose, JFA 75(2) 260–310, 1987 | — | |
| MP86 | VERIFIED | CR: Myers; Perry, Ann. Physics 172(2) 304–347, 1986 | — | |
| NIST15 | VERIFIED | CR: report, "Secure hash standard", NIST, Washington DC, 2015 | **never cited**: see §4 | **m** |
| Poi02 | VERIFIED | AX gr-qc/0207101v1 latest ("Barrabes-Israel"). No published version found | — | |
| Rac16 | VERIFIED | CR: Rácz, CQG 33(1) 015014 (online 2015). AX 1508.01810v3 latest | — | |
| Ren90 | VERIFIED | CR: Rendall, Proc. R. Soc. Lond. A 427(1872) 221–239, 1990 | — | |
| RS1 | VERIFIED | ZB 0459.46001: revised and enlarged edition, Academic Press, New York 1980 | — | |
| Sbi15 | VERIFIED | CR: Sbierski, AHP 17(2) 301–329 (online 2015). AX 1309.7591v3 latest | — | |
| See64 | VERIFIED | CR: Seeley, PAMS 15(4) 625–626, 1964 | — | |
| Shu92 | VERIFIED | ZB 0793.58039: Astérisque 207, 35–108 (1992), Méthodes semi-classiques Vol. 1 (Nantes 1991); source title "non-compact" | optional hyphen | n |
| SR89 | VERIFIED | ZB 0702.58011: Enseign. Math. (2) 35, no. 3-4, 217–226 (1989) | — | |
| SY21 | VERIFIED | CR: Shi; Yao, Math. Nachr. 297(4) 1407–1443 (online 2023). AX 2110.14477v4 latest | — | |
| Tay11a | VERIFIED | CR: book, Applied Mathematical Sciences, Springer, New York 2011. ZB 1206.35002: 2nd ed., AMS 115 | — | |
| Tou23a | VERIFIED | CR: Touati, CMP 402(3) 3109–3200, 2023. AX 2206.12318v4 latest | — | |
| Tou23b | VERIFIED | CR: Touati, CMP 402(1) 97–140, 2023. AX 2206.13062v2 latest | — | |
| Tou24 | VERIFIED | CR: Touati, Ann. PDE 11(2) art. 22, 2025. AX 2402.17530v2 latest | — | |
| Tre19 | VERIFIED | CR: "…, Extended Edition", SIAM, Philadelphia PA, 2019. ZB 1437.41001: extended edition, Other Titles in Applied Mathematics 164 (dated 2020) | none | n |
| TTS09 | VERIFIED | CR: Tanabe; Tanahashi; Shiromizu, JMP 51(6) 062502, 2010. AX 0909.0426v2 latest | — | |
| Usu26 | VERIFIED | DC 10.15781/9f6mnb58: Usula, "Boundary Value Problems for 0-Elliptic Operators", Ars Inveniendi Analytica 2026, version-linked to arXiv 2412.06084. AX v2 latest; journal-ref "Ars Inveniendi Analytica (2026), Paper No. 4, 153 pp" | — | |
| Vas13 | VERIFIED | CR: Vasy, Invent. Math. 194(2) 381–513, 2013, title including "(with an appendix by Semyon Dyatlov)" | — | |
| Vas18 | VERIFIED | CR: book chapter, Asymptotic Analysis in General Relativity, CUP, pp. 219–374. ZB 1416.83026: LMS Lect. Note Ser. 443, Cambridge 2018 | — | |
| VZ00 | VERIFIED | CR: Vasy; Zworski, CMP 212(1) 205–217, 2000 | — | |

## 4. Mechanical results (task 1)

The checker is `ref/citecheck.py` (stdlib, run with `python3 -I`). Its output is `ref/citecheck.out`, every
use is in `ref/uses.tsv` and every locator in `ref/locators.tsv`. It scans each chapter's whole text, so
brackets that wrap across lines are caught. It skips `[[…]]` cross-references and `[text](url)` links, splits
bracket bodies on ";" and ",", and records every key-like token.

- **Entries:** 95. **Distinct keys:** 95. **Defined twice:** 0. **Bibliography lines over 121 characters:** none.
- **Citation occurrences:** 3,021 resolved, on 2,742 lines, across the chapter files.
- **Unresolved key-like tokens:** 0, so every key used in a chapter resolves to exactly one entry.
- **Suspicious brackets** (a defined key not in leading position, or inside code): 0.
- **Entries cited nowhere in a chapter:** 2. These are also the only keys that occur in 98-references.md
  alone:
  - `IEEE19`, defined at `98-references.md:123` and cited only at `proofs/P-APPC2.md:714`;
  - `NIST15`, defined at `98-references.md:160` and cited only at `proofs/P-APPC2.md:872`.
  `P-APPC2.md` is not part of `chapters/`. In `PAPER.md` each key occurs once, on its own bibliography line.
  Grade m; the author decides between removing the entries and merging the appendix.
- **Keys used inside 98-references.md's own text** (an entry citing another entry): none.
- **Locators:** 2,580 citations carry one, 1,880 distinct (key, locator) pairs over 75 works.
  `ref/locators-by-key.tsv` lists every distinct locator with its count and up to six sites. The most heavily
  located works, as citations/distinct locators: Hin26 883/646, Hin26c 763/513, Hin26d 173/125, Hin26a
  146/114, CD03 88/57, Hin23a 78/56, KI03 43/38, Mel94 37/31, HKW18 35/32, Sbi15 26/18, BGP 25/20.

## 5. Pinpoint citations (task 3)

**Method.** Each source is the cited arXiv version, fetched from the GCS arXiv bucket and converted with
`pdftotext -layout`; `ref/findloc.py` reports page-located context. Pages are the **printed** page numbers of
that version: the PDF page index minus 4 for Hin26 and Hin26c, minus 6 for BGP, and unchanged elsewhere. This
follows the paper's own convention at `95-standard-results.md:7–8` ("Pages are those of the arXiv versions
listed in the references; the arXiv text of [BGP] carries the book's page numbers"). PDF md5 prefixes: Tou23a
0ce23a5bed97, Tou23b 39f100d713c5, Tou24 5ec4f3565525, HL18 26f0ca6c354e, HL19 7c09019a07b2, HL25 634b90085bc6,
Hin17 92ad40ae3e37, Hin23a 5dea84f33940, Hin23c 125a054f9e5d, Hin26 afc7fccaa8b7, Hin26a 279ffddf43b7, Hin26c
571fb9048a7a, Hin26d 6358dee99200, HV24 5a24493ac63e, CD03 23ea6fd376bc, KI03 e2481336879e, HKW18 ef0a09a85187,
DS23 053f5b6158d4, LR20 e94aff320a67, BGP ec602daac144.

**Checked against the source text: 34 citation groups over 20 works. Every locator points to the result the paper
uses it for, except one imprecise locator (n, item 21).**

| # | citation | paper site | found in source | verdict |
|---|---|---|---|---|
| 1 | [Tou23a, Section 3.2.2, p. 20] | 06-uniform-existence.md:85 | §3.2.2 "The quasi-linear coupling and the loss of derivatives" begins p. 20 | ✓ |
| 2 | [Tou23a, Section 3.2.3, p. 21] | 05-inequalities.md:44; 06:10 | p. 21: "a spatial Fourier projector Π≤, … supported in \|ξ\| ≤ 1/λ" (verbatim) | ✓ |
| 3 | [Tou23b, (2.1), p. 7] | 07-data.md:91 | smallness ‖ḡ₀−e‖+‖K₀‖ ≤ ε, p. 7 | ✓ |
| 4 | [Tou23b, Theorem 2.1, p. 8] | 07-data.md:91 | main theorem with ε ≤ ε₀, p. 8 | ✓ |
| 5 | [Tou23b, Section 5.4.2, p. 29] | 07-data.md:92 | p. 29: "taking ε small enough ensures that Ψ is a contraction" (Prop. 5.1, pp. 28–29) | ✓ |
| 6 | [Tou24, (1.18), p. 9] | 80-two-dusts.md:637 | strong coherence min\|g₀⁻¹(dv,dv)\| ≥ c_coherence, p. 9 | ✓ |
| 7 | [Tou24, p. 4] | 82-vlasov.md:10 | p. 4: local existence "not uniform in \|A\|" | ✓ |
| 8 | [HL18, Definition 4.1, p. 10] | 81-class-system.md:100 | angular separation, quoted verbatim, p. 10 | ✓ |
| 9 | [HL18, Theorem 3.3, p. 9; p. 3 fn. 5] | 81-class-system.md:233–234 | (3.17) p. 9; "smallness is not needed for the higher norms" p. 9; fn. 5 p. 3 "do not depend on the variable x³" | ✓ |
| 10 | [HL25, Theorem 1.1, p. 2; (6.31), p. 22] | 81/82 chapters | main theorem p. 2; Raychaudhuri equation (6.31) p. 22 | ✓ |
| 11 | [HL25, p. 4; pp. 4–5] | 82-vlasov.md | p. 4 "local existence in the elliptic gauge requires a smallness assumption"; Raychaudhuri improvement on p. 5 (cited pp. 4–5) | ✓ |
| 12 | [HL25, Lemmas 4.15–4.16, (4.27), p. 18] | 82-vlasov.md | η′ ≳ 1/N² (Lemma 4.15); a_A = cN²a_{A−1} (4.27) in Lemma 4.16, p. 18 | ✓ |
| 13 | [HL19, pp. 1, 4, 13] | 81-class-system.md | p. 1 Burnett's conjecture under U(1) and elliptic gauge; p. 4 "(1.10) holds is due to the divergence structure"; p. 13 restricted Einstein–massless Vlasov | ✓ |
| 14 | [Hin23a, Definition 2.2, (2.4)–(2.5), (2.9), (2.10)] | 36-s17-null-infinity.md | Def. 2.2 and (2.4)–(2.5) p. 7; splitting (2.9) p. 7 in the paper's order; (2.10) p. 8 | ✓ |
| 15 | [Hin23c, Lemma 5.8, p. 106] | 24-s05-dynamics.md:640 | variable 3b orders, proof in App. C, p. 106 | ✓ |
| 16 | [Hin23c, Proposition B.1, p. 149; (C.1), (C.8)–(C.9)] | 24-s05-dynamics.md:850, 1165, 1226, 1731 | Prop. B.1 p. 149; (C.1) p. 150; (C.8)–(C.9) p. 152 give ξ̂ ≥ −δ/8, \|η̂\|² ≥ \|ξ̂\| − δ/8, ≤ 3δ as used | ✓ |
| 17 | [Hin17, Definition 3.8; Proposition 3.12; Proposition 4.1] | 21-s02, 24-s05, 34-s15 | Def. 3.8 p. 16 (subprincipal operator); Prop. 3.12 p. 19; Prop. 4.1 p. 20 S_sub(Δ_k) = −i∇^{π*T^kM}_{H_G} (verbatim) | ✓ |
| 18 | [Hin26d, Definitions 3.14, 3.17; Proposition 3.19; Theorem 3.21] | 23-s04-compactified.md:328 | pp. 34, 36, 37, 38 (Theorem 3.21: Rellich) | ✓ |
| 19 | [HV24, Theorem 4.2] with [HV18b, Proposition 3.10] | 45-s26-exterior.md:1844 | HV24 Thm. 4.2 p. 48; proof Step 1 builds Cauchy data with Υ = 0 "as in the proof of [HV18, Proposition 3.10]", g_b = a dt² + 2dt⊗b + γ_b | ✓ |
| 20 | [Hin26, Definition 2.8 and Notation 2.9; Definition 2.8, (2.3)] | 36-s17-null-infinity.md:150, 167 | Def. 2.8 (partial polyhomogeneity) and Notation 2.9, p. 48 | ✓ |
| 21 | [Hin23a, Proposition 3.17] | 36-s17-null-infinity.md:1748 | p. 15: scalar energy estimate for L = ρ_Iρ⁻³□ρ (3.20); the tensor operator 2ρ_Iρ⁻³P′ρ is Def. 3.27, p. 21 | **n: imprecise** (§1) |
| 22 | [Hin26, Theorem 10.1 (pp. 199–201); Section 10.2 (pp. 212–217)] | 37-s18-augmented.md:15 | Thm. 10.1 (2-admissibility) p. 199; §10.2 "Proof of 2-admissibility" pp. 212–217, ending "This proves (10.3) … and thus finishes" | ✓ |
| 23 | [Hin26, Proposition 10.6; Lemma 10.4] | 37-s18-augmented.md:8, 311 | Prop. 10.6 (zero energy operator, invertibility, Fredholm index 0) p. 208; Lemma 10.4 (Fourier transforms of source terms) p. 204 | ✓ |
| 24 | [Hin26c, Propositions 3.23 and 3.24 at k = 0 (pp. 69–71)] | 23-s04-compactified.md:1420, 1779, 2226 | Prop. 3.23 (e3b elliptic regularity) p. 69; Prop. 3.24 (real principal propagation) p. 70; its proof to p. 71 | ✓ |
| 25 | [Hin26c, Theorem 9.41, p. 198] and remark on (9.121) | 22-s03-spectral-low.md:1418 | Thm. 9.41 (uniform low-energy estimates) p. 198. In the proof the zero energy step writes orders (−N, α₊+2, 0) and (−N, α₊, −η) where (9.121) has α+2 and α, exactly as the paper's remark (7) says | ✓ |
| 26 | [Hin26a, Proposition 5.1, conditions (4)–(5)] | 33-s14-constraint-damping.md:557, 1162 | Prop. 5.1 (existence of suitable c and e): (4) saddle point at ∂K⁺, (5) sink in sf° | ✓ |
| 27 | [Hin26a, Theorem B.1] | 33-s14-constraint-damping.md:3048 | Thm. B.1 "Invertibility of □^{C_h}_g(σ)" (App. B) | ✓ |
| 28 | [CD03, Theorem 5.9 p. 25; Proposition 5.10 p. 26; Corollary 5.11 p. 27] | 47-s28-gluing.md:12, 299, 394, 457, 461 | Thm. 5.9 (exponentially weighted spaces) p. 25; Prop. 5.10 (Hölder version, k ≥ ⌊n/2⌋+1) p. 26; Cor. 5.11 (smooth data give a smooth solution) p. 27 | ✓ |
| 29 | [KI03, (3.11), pp. 9–10; (5.1)–(5.6), p. 13] | 64-rw-gauge.md:436 | master equation (3.11) p. 9, discussed p. 10; potentials through (5.6), p. 13 | ✓ |
| 30 | [HKW18, Theorem 1, p. 3; Theorem 2, (6)–(7), p. 4] | 64-rw-gauge.md:577, 605, 629 | Thm. 1 (ℓ<2 part is linearised mass plus gauge) p. 3; Thm. 2 with energy bound (6) and decay (7), p. 4 | ✓ |
| 31 | [DS23, Theorems 2.4, 2.5, 2.6] | 06-uniform-existence.md:271, 278, 388, 390 | Thm. 2.4 (existence, r > N/2+1) p. 4; Thm. 2.5 (continuous dependence) p. 5; Thm. 2.6 (continuation criterion) p. 5 | ✓ |
| 32 | [LR20, Theorem 4.6, p. 29] | 83-localised-data.md:704 | p. 29: "Given a strongly angularly regular reduced characteristic initial data set …" (the paper's quote) | ✓ |
| 33 | [BGP, Definition 3.4.1, pp. 88–89; Corollary 3.4.3, p. 89] | 95-standard-results.md:83, 104 | Green's operators, Def. 3.4.1, pp. 88–89 (quoted text matches); Cor. 3.4.3 p. 89 | ✓ |
| 34 | [BGP, Lemma A.5.9, p. 176] | 95-standard-results.md:38 | p. 176: "For any acausal hypersurface S in a timeoriented Lorentzian manifold the Cauchy development D(S) is a causally compatible and globally hyperbolic open subset of M" (verbatim) | ✓ |

**Corroborated second-hand** (Hintz's own papers cite the same locator for the same use; the source itself was
not opened):

| citation | where Hintz cites it the same way |
|---|---|
| [Vas18, Theorem 5.3] (variable orders) | Hin26c p. 75: "Variable orders are discussed in Vasy [Vas18, Theorem 5.3]" |
| [HV16, Theorem 4.7] | Hin26c pp. 179, 187, 194 |
| [HV15, Theorem 6.3] | Hin26 p. 170: "the first part of [HV15, Theorem 6.3]" |
| [HV18b, Proposition 3.10] | Hin26 p. 114 and HV24's proof of Thm. 4.2 (row 19) |
| [HV20, Proposition 4.3] | Hin23a p. 16: "discussed in detail in [HV20, Proposition 4.3]" |

**Burnett.** [Bur89] is cited once, at `01-introduction.md:7`, with no locator, so there is nothing to
pinpoint; its bibliographic data is VERIFIED (§3).

**Not checked.** The other ~1,840 distinct locators, among them Mel94's 31, Sbi15's 18, DLMF's 14 and
Hin23e's 15, were not opened. They are listed in `ref/locators-by-key.tsv`.

## 6. Files written

- `pubaudit/PUB-REF.md`: this report.
- `pubaudit/ref/98-references.fixed.md` (md5 9d853b69…): a complete copy of `98-references.md` with five
  changed lines, each 120 characters or fewer:
  - l. 40: CTG23 "dimension";
  - l. 70: Hin21 "v1";
  - l. 81: Hin24a "v1";
  - l. 97: HL19 "57 (2024), 385–472";
  - l. 122: HV24 "v1".
  IEEE19 and NIST15 are left in place for the author's decision.
- **No chapter file needs a key change**, so no chapter copy was written.
- Work files in `pubaudit/ref/`:
  - `citecheck.py` and its outputs `citecheck.out`, `uses.tsv`, `locators.tsv`, `locators-by-key.tsv`;
  - `parse_refs.py` and `refs.json`;
  - Crossref results `cr1.json`, `cr2.json`, `crossref.json`, and the comparison `compare1.txt`;
  - TinyFish results `tf1.json`–`tf3.json`;
  - `findloc.py`;
  - `pdf/`: the source PDFs with their text extractions, treated as untrusted data.
