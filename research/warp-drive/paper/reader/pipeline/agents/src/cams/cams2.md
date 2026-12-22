# PSEUDODIFFERENTIAL OPERATORS ON MANIFOLDS WITH SCALED BOUNDED GEOMETRY

PETERHINTZ

Abstract. Weproveageneralblackboxresultwhichproducesalgebrasofpseudodifferential operators (ps.d.o.s) on noncompact manifolds, together with a precise principalsymbolcalculus. Ourconstruction(whichalsoappliesinparameter-dependent
settings,withphasespaceweightsandvariabledifferentialanddecayorders)recovers
(mild generalizations of) most of the ps.d.o. algebras which have been introduced in
recentyearsastoolsforthemicrolocalanalysisofnonellipticpartialdifferentialequations. This includes those used for provingresolvent bounds (b- and scattering algebrasandresolvedorsemiclassicalversionsthereof),studyingwavesonasymptotically
flatspacetimes(3b-, edge-b-, anddesc-algebras), invertinggeodesicX-raytransforms
(semiclassicalfoliationand1-cuspalgebras),andmanyothers.

Our main result rests on the novel notion of manifolds with scaled bounded geometry. A scaling encodes, in each distinguished chart of a manifold with bounded
geometry,theamountsin (0, 1\] bywhichthecomponentsofauniformlyboundedvectorfieldarescaled. Thisdecouplestheregularityofthecoefficientsofelementsofthe
resulting Lie algebra 𝒱 of vector fields from the pointwise size of their coefficients.
Whenthescalingtendsto 0 atinfinity,theapproximateconstancyofcoefficientsofelementsof 𝒱 onincreasinglylarge(asmeasuredusing 𝒱)cubesgivesrisetoaprincipal
symbolwhichcaptures 𝒱-operatorsmodulooperatorsoflowerdifferentialorderand
moredecay.

## 1\. Introduction

1.1. **Settingthestage.**
ofalloperators 𝐴 ∶ 𝒞∞ (ℝ

Themostbasicclassofdifferentialoperatorson ℝ
∞
𝑛) → 𝒞 (ℝ𝑛) oftheform

𝑛 consists

## ofalloperators 𝐴 ∶ 𝒞 ∞ (ℝ

$$
\\mathbb{R}^n
$$

$$
A: \\mathcal {C} ^ {\\infty} (\\mathbb {R} ^ {n}) \\rightarrow \\mathcal {C} ^ {\\infty} (\\mathbb {R} ^ {n})
$$

(1.1)

$$
A=\\sum\_{\|\\alpha\|\\leq m}a\_{\\alpha}(x)D^{\\alpha},\\quad\\alpha\\in\\mathbb{N} _{0}^{n},;\|\\alpha\|=\\sum_{i=1}^{n}\\alpha\_{i},D^{\\alpha}=\\prod\_{i=1}^{n}D\_{x^{i}}^{\\alpha\_{i}},D=\\frac{1}{i}\\partial,
$$

∞
where the coefficients 𝑎𝛼 are of class 𝒞 (ℝ𝑛), i.e., they are infinitely differentiable;
here 𝑚 ∈ ℕ0 isthe(differential)orderof 𝐴. AnexampleistheLaplaceoperator Δℝ𝑛 =
𝑛
∑ 𝐷2𝑥𝑖(with 𝑚 = 2). This is an acceptable class for considerations regarding, say,
𝑖=1
the regularity properties of solutions of the partial differential equation (PDE) 𝐴𝑢 =
𝑓 in bounded subsets of ℝ𝑛. If one is interested in uniform properties of 𝑢, such as
membershipsof 𝑢 anditsderivativesin 𝐿2-spacesonunboundedsets(suchassectorsor
allof ℝ𝑛),thisclassisfartoolarge: thecoefficients 𝑎𝛼 canbearbitrarilywildatinfinity
(e.g., grow or oscillate arbitrarily fast), which precludes any possibility of analyzing
solutionsof 𝐴𝑢 = 𝑓 uniformly.

(ℝ 𝑛 ), i.e., they are infinitely differentiable;

$$
a\_{\\alpha}
$$

$$
\\mathcal{C}^{\\infty}(\\mathbb{R}^{n})
$$

$$
n \\in \\mathbb {N} \_ {0}
$$

$$
\\Delta\_{\\mathbb{R}^n}=
\\sum\_{i=1}^{n}D\_{x^{i}}^{2}
$$

$$
m = 2)
$$

$$
A u =
\\mathbb{R}^n
$$

$$
u,
$$

$$
L^{2}.
$$

$$
a\_{\\alpha}
$$

ReceivedbytheeditorsSeptember9,2024,and,inrevisedform,August27,2025.

2020 _MathematicsSubjectClassification._ Primary58J40;Secondary35S05,35A17.

AnearlyrevisionofthispaperwasmadewithsupportoftheSNSFConsolidatorGrantTMCG-2\_223167.

©2026bytheauthor(s)underCreativeCommonsAttribution3.0License(CCBY3.0)

* * *

1.1.1. _Differentialoperatorsandtheircoefficients._ Inordertohaveanychanceatana-
∞
lyzingoperators(1.1)uniformly,oneneedstorestrictthecoefficientspace ℱ ⊊ 𝒞 (ℝ𝑛).
Letuswrite Diff𝑚ℱ (ℝ𝑛) forthespaceofalloperatorsoftheform(1.1)with 𝑎𝛼 ∈ ℱ. In
order for the space Diffℱ(ℝ𝑛)≔⨁ Diff𝑚ℱ (ℝ𝑛) to be an algebra (with multipli𝑚∈ℕ0
cation being given by the composition of differential operators), it is necessary and
sufficientthat ℱ beanalgebra(underpointwisemultiplication)andthat ℱ beclosed
underdifferentiationalongthecoordinatevectorfields 𝜕𝑥1,..., 𝜕𝑥𝑛 appearingin(1.1).
Onesuchcoefficientspaceisthespace

$$
\\mathrm{Diff}\_{\\mathcal{F}}^{m}(\\mathbb{R}^{n})
$$

$$
\\mathcal {F} \\subsetneq \\mathcal {C} ^ {\\infty} (\\mathbb {R} ^ {n})
$$

$$
a \_ {\\alpha} \\in \\mathcal {F}
$$

$$
\\mathrm{Diff} _{\\mathcal{F}}(\\mathbb{R}^n):=\\bigoplus_{m\\in\\mathbb{N} _0}\\mathrm{Diff}_{\\mathcal{F}}^m(\\mathbb{R}^n)
$$

$$
\\mathcal{F}
$$

$$
\\partial\_ {x ^ {1}}, \\dots , \\partial\_ {x ^ {n}}
$$

$$
\\mathcal {F} \_ {0} := \\left{u \\in \\mathcal {C} ^ {\\infty} \\left(\\mathbb {R} ^ {n}\\right): \\sup \_ {x \\in \\mathbb {R} ^ {n}} \| \\partial^ {\\gamma} u (x) \| < \\infty \\forall \\gamma \\in \\mathbb {N} \_ {0} \\right}
$$

ofsmoothfunctionsthatareuniformlyboundedtogetherwithalloftheircoordinate
derivatives. Onethencalls Diffℱ0(ℝ𝑛) thealgebraof uniformdifferentialoperatorson
ℝ𝑛. Examples include Δℝ𝑛 and periodic operators such as cos (𝛼𝑥1)𝐷𝑥2 (for 𝑛 ≥ 2)
where 𝛼 ∈ ℝ.

$$
\\mathrm{Diff}\_{\\mathcal{F}\_0}(\\mathbb{R}^n)
$$

$$
\\mathbb{R}^n
$$

$$
\\Delta\_ {\\mathbb {R}} n
$$

$$
\\cos \\left(\\alpha x ^ {1}\\right) D \_ {x ^ {2}}
$$

$$
n \\geq 2)
$$

$$
\\alpha\\in\\mathbb{R}
$$

(1.2)

Anotheroptionthatfrequentlyoccursinapplicationsisthespace

$$
\\mathcal{F} _{1}:=\\Big{u\\in\\mathcal{C}^{\\infty}(\\mathbb{R}):\\sup_{x\\in\\mathbb{R}^{n}}\\langle x\\rangle^{\|\\gamma\|}\|\\partial^{\\gamma}u(x)\|<\\infty\\forall\\gamma\\in\\mathbb{N}\_{0}^{n}\\Big},\\quad\\langle x\\rangle:=(1+\|x\|^{2})^{\\frac{1}{2}},
$$

ofsmoothfunctionsthatgainapowerof 𝑥-decaywitheverycoordinatederivative. Ex𝑘
amplesoffunctionsin ℱ1 include 1, ⟨𝑥⟩−𝜂 (𝜂 ≥ 0),and ⟨𝑥⟩−𝜂 log ⟨𝑥⟩ (𝜂 > 0, 𝑘 ∈ ℕ0),
and, more generally, smooth functions that admit Taylor-like expansions into (fractional)powersof \|𝑥\|−1 (anditslogarithm)as \|𝑥\| → ∞. While Δℝ𝑛 ∈ Diff2ℱ1(ℝ𝑛) (and
similarlyforgeometricoperatorsarisinginthestudyof _asymptoticallyflatmanifolds),_
theoperator cos (𝛼𝑥1)𝐷𝑥2 is not ofclass Diffℱ1(ℝ𝑛) anymore.

$$
\\mathcal{F}\_{1}
$$

$$
1,\\langle x\\rangle^{-\\eta}\\left(\\eta\\geq0\\right)
$$

$$
\\langle x \\rangle^ {- \\eta} \\log^ {k} \\langle x \\rangle (\\eta > 0, k \\in \\mathbb {N} \_ {0})
$$

$$
\| x \| ^ {- 1}
$$

$$
\|x\|\\to\\infty
$$

$$
\\Delta\_ {\\mathbb {R} ^ {n}} \\in \\operatorname {D i f f} \_ {\\mathcal {F} \_ {1}} ^ {2} (\\mathbb {R} ^ {n})
$$

$$
(\\alpha x^{1})D\_{x^{2}}
$$

$$
\\mathrm{Diff}\_{\\mathcal{F}\_1}(\\mathbb{R}^n)
$$

Noticethattheclasses Diffℱ(ℝ𝑛) ofdifferentialoperatorsarebuiltfrom two pieces
ofdata:

$$
\\mathrm{Diff}\_{\\mathcal{F}}(\\mathbb{R}^n)
$$

(1) thebasicderivatives/vectorfields 𝜕𝑥1,..., 𝜕𝑥𝑛;

(2) thecoefficientspace ℱ.

$$
\\partial\_ {x ^ {1}}, \\dots , \\partial\_ {x n};
$$

$$
\\mathcal{F}
$$

Thechoice ℱ0 tiesthecoefficientspacedirectlytothebasicderivatives,asitisboundednessunderrepeatedapplicationsofthebasicvectorfieldsthatcharacterizesmembership of a function on ℝ𝑛 to ℱ0. In the case of Diffℱ on the other hand, the two
1
piecesofdataare _decoupled:_ membershipin ℱ1 ischaracterizedbyboundednessunderrepeatedapplicationofthevectorfields ⟨𝑥⟩𝜕𝑥1, . . . , ⟨𝑥⟩𝜕𝑥𝑛;thebasicvectorfieldsare
⟨𝑥⟩−1-rescalingsofthose,i.e.,theyaremuchshorterwhen \|𝑥\| getslarge.

$$
\\mathcal{F}\_{0}
$$

$$
\\mathbb{R}^n
$$

$$
\\mathrm {D i f f} \_ {\\mathcal {F} \_ {1}}
$$

$$
\\mathcal{F}\_{0}
$$

$$
\\mathcal{F}\_{1}
$$

$$
\\langle x\\rangle\\partial\_{x^1},\\ldots,\\langle x\\rangle\\partial\_{x^n}
$$

$$
\\langle x \\rangle^ {- 1}
$$

Wecandefinemanycoefficientspacesbyspecifyingthe _coefficientvectorfields_ that
determinetheunderlyingnotionofregularity,i.e.,for ℱ0 and ℱ1 wecantakeascoefficientvectorfields 𝜕𝑥𝑖 and ⟨𝑥⟩𝜕𝑥𝑖 (𝑖 = 1,..., 𝑛),respectively; otherexamplesinclude
(for 𝑛 = 2)

$$
\\mathcal{F}\_{0}
$$

$$
\\langle x \\rangle \\partial\_ {x ^ {i}} (i = 1, \\dots , n)
$$

$$
\\mathcal{F}\_{1}
$$

$$
\\partial\_{x^{i}}
$$

(1.3)

$$
\\mathcal{F} _{2}:\\langle x^{1}\\rangle\\partial_{x^{1}},\\langle x^{2}\\rangle\\partial\_{x^{2}},\\qquad\\mathcal{F} _{3}:\\langle x^{1}\\rangle\\partial_{x^{1}},\\partial\_{x^{2}}.
$$

Thus,unitsizevariationsofthecoefficientsofoperatorsin Diffℱ𝑗 (ℝ𝑛) onlyhappenon
scaleswhicharelarger(possiblybydifferentamountsindifferentdirections)thanthe
unitscaledeterminedbythebasicvectorfieldsalongwhichdifferentialoperatorsdifferentiate. Thiscanbevisualizedasfollows: aroundapoint 𝑥 in ℝ𝑛,wedrawacuboid
withsidelengthinthe 𝑥𝑖-directiongivenby(afixedscalefactortimes)thecoefficientof
𝜕𝑥𝑖;thecorrespondingclassofcoefficientsthenconsistsofallfunctionswhichremain

$$
\\mathrm{Diff}\_{\\mathcal{F}\_j}(\\mathbb{R}^n)
$$

$$
\\mathbb{R}^n
$$

$$
x^{i}
$$

$$
\\partial\_{x^{i}}
$$

* * *

F0 F1
F2 F3

Figure1.1. Visualizationofsomeofthecuboidsdeterminedbythe
coefficient vector fields of ℱ𝑗, 𝑗 = 0, 1, 2, 3, drawn in red, and the
(Euclidean)unit cubes inside of them, drawn in blue (or not drawn
atallwhenthecontainingcuboidalreadyisaunitcube)

$$
\\mathcal {F} \_ {j}, j = 0, 1, 2, 3,
$$

uniformlyboundedinallcuboidsuponapplying,ineachcuboid,arbitrarilymanydirectional derivatives along the cuboid axes. By contrast, the basic vector fields have
length 1 ineachcoordinatedirection, so theirscalecan bevisualizedby subdividing
thecuboidsinto(Euclidean)unitcubes. SeeFigure 1.1.

Inthemainpartofthepaper,wewillregardthecuboidsasunitcubesinadifferent
(non-Euclidean)geometry,andthe(Euclidean)unitcubescontainedinthesearethen
littlecuboids;seeFigure 1.2.

1.1.2. _Howcommutativeisthecompositionofoperators?_ Thealgebraofdifferentialoperators with constant coefficients is commutative: for 𝐴 = ∑ 𝑎𝛼𝐷𝛼 and 𝐵 =
\|𝛼\|≤𝑚
∑ 𝑏𝛽𝐷𝛽 with 𝑎𝛼, 𝑏𝛽 ∈ ℂ,wehave 𝐴 ∘ 𝐵 = 𝐵 ∘ 𝐴. Forvariablecoefficients 𝑎𝛼, 𝑏𝛽 ∈
\|𝛽\|≤𝑘
∞ d
𝒞 (ℝ𝑛), thisisnolongertrue, astandardexamplebeing 𝐴 = d𝑥, 𝐵 = 𝑥, for 𝑛 = 1.

$$
A = \\sum\_ {\| \\alpha \| \\leq m} a \_ {\\alpha} D ^ {\\alpha}
$$

$$
B =
\\sum\_ {\| \\beta \| \\leq k} b \_ {\\beta} D ^ {\\beta}
$$

$$
a\_{\\alpha},b\_{\\beta}\\in\\mathbb{C}
$$

$$
a \_ {\\alpha}, b \_ {\\beta} \\in
$$

$$
\\mathcal {C} ^ {\\infty} \\left(\\mathbb {R} ^ {n}\\right)
$$

$$
A=\\frac{\\mathrm{d}}{\\mathrm{d}x}
$$

$$
n=1
$$

* * *

Figure1.2. Wecanmapthecuboidsattachedtothecoefficientvectorfieldsfor ℱ3 into (−2, 2)𝑛 (here 𝑛 = 2);theimagesof(Euclidean)
unitcubesarethenrescalingsof (−2, 2)𝑛 alongthecoordinateaxes

$$
\\mathcal {F} \_ {3}
$$

$$
(-2,2)^{n}
$$

$$
n = 2)
$$

Nonetheless,commutativitydoesholdatthelevelofthe _principalsymbol,definedby_

$$
A = \\sum\_ {\| \\alpha \| \\leq m} a \_ {\\alpha} (x) D ^ {\\alpha} \\Longrightarrow \\sigma^ {m} (A) (x, \\xi) := \\sum\_ {\| \\alpha \| = m} a \_ {\\alpha} (x) \\xi^ {\\alpha}.
$$

$$
B = \\sum\_ {\| \\beta \| \\leq k} b \_ {\\beta} (x) D ^ {\\beta}
$$

Namely,for 𝐵 = ∑ 𝑏𝛽
\|𝛽\|≤𝑘

(𝑥)𝐷𝛽,consider

$$
(A\\circ B)u=\\sum\_{\|\\alpha\|\\leq m\\atop\|\\beta\|\\leq k}a\_{\\alpha}(x)D^{\\alpha}(b\_{\\beta}(x)D^{\\beta}u(x))
$$

(1.4)

andexpandthederivative 𝐷𝛼 usingtheproductrule;theonlytimethatthisproduces
𝑚 \+ 𝑘 many derivatives falling on 𝑢 is when no derivative falls on 𝑏𝛽, and \|𝛼\| = 𝑚,
\|𝛽\| = 𝑘. Therefore,

$$
D^{\\alpha}
$$

$$
m + k
$$

$$
b\_{\\beta}
$$

$$
\|\\alpha\|=m
$$

$$
\| \\beta \| = k
$$

$$
\\sigma^{m+k}(A\\circ B)(x,\\xi)=\\sum\_{\\substack{\|\\alpha\|=m\ \|\\beta\|=k}}a\_{\\alpha}(x)b\_{\\beta}(x)\\xi^{\\alpha+\\beta}=\\sigma^{m}(A)(x,\\xi)\\cdot\\sigma^{k}(B)(x,\\xi).
$$

Sinceoperatorsofclass Diffℱ(ℝ𝑛) inthecases ℱ = ℱ1, ℱ2, ℱ3 (inthenotationof (1.2)
and(1.3))haveapproximatelyconstantcoefficientsonincreasinglylargesetsaround
points 𝑥 ∈ ℝ𝑛 going off to infinity (in various directions), one naturally wonders
whetheronecaninterpolatebetweentheconstantandthevariablecoefficientresults,
i.e., whetheroperatorcompositionis‘more’commutativethaninthecaseofgeneral
variable coefficients. The following result answers this question in a simple special
case.

$$
\\operatorname {D i f f} \_ {\\mathcal {F}} \\left(\\mathbb {R} ^ {n}\\right)
$$

$$
\\mathcal{F}=\\mathcal{F} _{1},\\mathcal{F}_{2},\\mathcal{F}\_{3}
$$

$$
x \\in \\mathbb {R} ^ {n}
$$

Theorem 1.1 (An example of a refined principal symbol). Let 𝜌̄ ≔ ⟨𝑥⟩−1. Define
𝜌−𝑙̄ 𝑃𝑚 to be the space of all smooth functions 𝑎(𝑥, 𝜉) = 𝜌−𝑙̄ 𝑎0(𝑥, 𝜉) where 𝑎0(𝑥, 𝜉) =
∑ 𝑎0,𝛼(𝑥)𝜉𝛼 with 𝑎0,𝛼 ∈ ℱ1 (see (1.2)). Define the refined principal symbol of
\|𝛼\|≤𝑚
𝐴 = ∑ 𝑎𝛼(𝑥)𝐷𝛼 ∈ Diff𝑚ℱ1(ℝ𝑛) tobetheequivalenceclass
\|𝛼\|≤𝑚

$$
\\bar {\\rho} := \\langle x \\rangle^ {- 1}
$$

$$
\\bar {\\rho} ^ {- l} P ^ {m}
$$

$$
a (x, \\xi) = \\bar {\\rho} ^ {- l} a \_ {0} (x, \\xi)
$$

$$
\\sum\_{\|\\alpha\|\\leq m}a\_{0,\\alpha}(x)\\xi^{\\alpha}
$$

$$
a\_{0}(x,\\xi)=
a\_{0,\\alpha}\\in\\mathcal{F}\_1
$$

$$
A=\\sum\_{\|\\alpha\|\\leq m}a\_{\\alpha}(x)D^{\\alpha}\\in\\mathrm{Diff}\_{\\mathcal{F}\_1}^{m}(\\mathbb{R}^n)
$$

$$
\\sigma\_ {\\mathcal {F} \_ {1}} ^ {m} (A) := \[ a \] \\in P ^ {m} / \\bar {\\rho} P ^ {m - 1}, \\quad a (x, \\xi) = \\sum\_ {\| \\alpha \| \\leq m} a \_ {\\alpha} (x) \\xi^ {\\alpha}.
$$

_Thentherefinedprincipalsymboliscommutativeunderoperatorcomposition,i.e.,_

$$
A\\in\\mathrm{Diff}\_{\\mathcal{F} _1}^m(\\mathbb{R}^n),B\\in\\mathrm{Diff}_{\\mathcal{F} _1}^k(\\mathbb{R}^n)\\implies\\sigma_{\\mathcal{F} _1}^{m+k}(A\\circ B)=\\sigma_{\\mathcal{F} _1}^m(A)\\sigma_{\\mathcal{F}\_1}^k(B).
$$

_(The right hand side is well-defined as the equivalence class of the pointwise product of_
_representativesoftherefinedprincipalsymbolsof_ 𝐴 _and 𝐵.)_

Theorem 1.1 follows from the fact that every derivative falling on 𝑏𝛽 in (1.4) produces a factor of 𝜌̄ = ⟨𝑥⟩−1 (since 𝐷𝑥𝑏𝛽 = ⟨𝑥⟩−1 ⋅ ⟨𝑥⟩𝐷𝑥𝑏𝛽 and ⟨𝑥⟩𝐷𝑥𝑏𝛽 ∈ ℱ1). A

$$
b\_{\\beta}
$$

$$
\\bar{\\rho}=\\langle x\\rangle^{-1}
$$

$$
D\_{x}b\_{\\beta}=\\langle x\\rangle^{-1}\\cdot\\langle x\\rangle D\_{x}b\_{\\beta}
$$

$$
\\langle x\\rangle D\_x b\_{\\beta}\\in\\mathcal{F}\_1)
$$ concreteexamplefor 𝑛 = 1, 𝑚 = 1, 𝑘 = 0 isgivenby

$$
n = 1, m = 1, k = 0
$$

$$
A = \\partial\_ {x}, B = \\sin \\log (1 + x ^ {2}) \\Longrightarrow A B = B A + \\partial\_ {x} \\sin \\log (1 + x ^ {2}) = B A + \\frac {2 x}{1 + x ^ {2}} \\cos \\log (1 + x ^ {2}),
$$

2𝑥
where2cos log (1 + 𝑥2) ∈ 𝜌 Diff̄0ℱ getsmappedto 0 by σ1ℱ indeed.
1+𝑥 1 1

$$
\\frac {2 x}{1 + x ^ {2}} \\cos \\log \\left(1 + x ^ {2}\\right) \\in \\bar {\\rho} \\operatorname {D i f f} \_ {\\mathcal {F}} ^ {0}
$$

Onecanproveananalogousresultalsofor ℱ2: derivativesfallingon 𝑏𝛽 producea
factorof 𝜌 ≔ max (⟨𝑥̄1⟩−1, ⟨𝑥2⟩−1) = min (⟨𝑥1⟩, ⟨𝑥2⟩)−1,andthusthereisarefinedprincipal symbol capturing an operator in Diff𝑚ℱ2(ℝ𝑛) modulo operators of class
Diff𝑚−1ℱ (ℝ𝑛) whosecoefficientsareboundedby 𝜌. Inthecasē ℱ3,theredoesnotexist
2
arefinementofthestandardprincipalsymbol; thegeometricreasonisthatforevery
sequence of cuboids (in the bottom right panel of Figure 1.1) escaping to infinity, at
least one edge (namely, the vertical one) has uniformly bounded size. Analytically,
thistranslatesintothefactthatderivativesfallingon 𝑏𝛽 ∈ ℱ3 in(1.4)typicallyfailto
producedecay.

$$
\\sigma\_{\\mathcal{F}}^{1}.
$$

$$
\\mathcal{F}\_{2};
$$

$$
b\_{\\beta}
$$

$$
\\bar{\\rho}:=\\max(\\langle x^1\\rangle^{-1},\\langle x^2\\rangle^{-1})=\\min(\\langle x^1\\rangle,\\langle x^2\\rangle)^{-1}
$$

$$
\\mathrm{Diff}\_{\\mathcal{F}\_2}^m(\\mathbb{R}^n)
$$

$$
\\operatorname {D i f f} \_ {\\mathcal {F} \_ {2}} ^ {m - 1} \\left(\\mathbb {R} ^ {n}\\right)
$$

$$
\\mathcal{F}\_{3}
$$

$$
\\bar{\\rho}.
$$

$$
b \_ {\\beta} \\in \\mathcal {F} \_ {3}
$$

Themainpurposeoftherefinedprincipalsymbolforananalystisnotthatitelucidatesthestructureofthealgebra Diffℱ(ℝ𝑛);rather,itallowsforarefinedsymbolic(i.e.,
onlybasedonconsiderationsinvolvingtherathersimpleobject σ𝑚ℱ)analysisofpartial
differentialoperators 𝐴. Relegatingdetailstothebulkofthepaper, animportantexampleiswhen 𝐴 is elliptic,i.e.,thereexistsafunction 𝑏 ∈ 𝑆−𝑚 (𝑥-regularityasfor 𝑃𝑚,
butpolynomialbehaviorin 𝜉 replacedbyboundsby ⟨𝜉⟩−𝑚−\|𝛾\| for 𝛾-fold 𝜉-derivatives)
suchthat 𝑎𝑏 − 1 ∈ 𝜌𝑆̄−1. (Anexampleis 𝐴 = Δ + 1 + 𝑉 ∈ Diff2ℱ1(ℝ𝑛), 𝑉 ∈ 𝒞c∞(ℝ𝑛)
or 𝑉 ∈ ⟨𝑥⟩−1ℱ1,whereonecantake 𝑏(𝑥, 𝜉) = (\|𝜉\|2 \+ 1)−1.) Onecanthenconstructa
(pseudodifferential)operator 𝐵 = 𝑏(𝑥, 𝐷) ∈ Ψ−2ℱ1(ℝ𝑛) oforder −2 suchthat 𝐴𝐵 (which
hasprincipalsymbol σ0ℱ1(𝐴 ∘ 𝐵) = σ2ℱ1(𝐴) ⋅ σ−2ℱ1(𝐵) = \[𝑎 ⋅ 𝑏\] = \[1\])equalstheidentity
operatorplusanoperator 𝑅 oflower(thus,negative)differentialorderandwhosecoefficientsareboundedby 𝜌. Incertaincases(suchasfor̄ ℱ = ℱ1),thisimpliesthat 𝑅
isacompactmapon 𝐿2,andhence 𝐴 isaFredholmoperator;thisisthenverystrong
informationaboutitsmappingproperties.

$$
\\mathrm{Diff}\_{\\mathcal{F}}(\\mathbb{R}^n);
$$

$$
\\sigma\_ {\\mathcal {F}} ^ {m})
$$

$$
b\\in S^{-m}
$$

$$
P^{m}
$$

$$
\\xi
$$

$$
\\langle\\xi\\rangle^{-m-\|\\gamma\|}
$$

$$
\\xi
$$

$$
A=\\Delta+1+V\\in\\mathrm{Diff}\_{\\mathcal{F}\_1}^2(\\mathbb{R}^n),V\\in\\mathcal{C}\_c^\\infty(\\mathbb{R}^n)
$$

$$

- 1 \\in \\bar {\\rho} S ^ {- 1}
  $$

$$
V \\in \\langle x \\rangle^ {- 1} \\mathcal {F} \_ {1}
$$

$$
b (x, \\xi) = \\left(\| \\xi \| ^ {2} + 1\\right) ^ {- 1}.)
$$

$$
B = b (x, D) \\in \\Psi\_ {\\mathcal {F} \_ {1}} ^ {- 2} (\\mathbb {R} ^ {n})
$$

$$
\\sigma\_{\\mathcal{F} _{1}}^{0}(A\\circ B)=\\sigma_{\\mathcal{F} _{1}}^{2}(A)\\cdot\\sigma_{\\mathcal{F}\_{1}}^{-2}(B)=\[a\\cdot b\]=\[1\])
$$

$$
\\mathcal{F}=\\mathcal{F}\_1)
$$

$$
\\bar{\\rho}.
$$

$$
L^{2}
$$

Theutilityofcoefficientclassessuchas ℱ3,whicharestrictlysmallerthan ℱ0 but
forwhichtheredoesnotexistanontrivialrefinementoftheprincipalsymbol,ismore
subtle;seeRemark 1.8 and§1.4.3.

$$
\\mathcal{F}\_{3}
$$

$$
\\mathcal{F}\_{0}
$$

1.1.3. _Objective._ In this paper we generalize the idea of cubes (on which coefficients
areroughlyconstant)andlittlecuboidscontainedinthem(withsidelengthsgivenby
aclassofbasicvectorfields)forthedefinitionofclassesofdifferentialoperatorstogeneral smooth manifolds equipped with extra structure (namely, suitable collections of
unitcubesanddataconcerningtherelativesizesofthelittlecuboids). Moreover,we
generalizethisconstructionalsotoalgebrasof _pseudodifferential_ operators(ps.d.o.s),
whicharethenpowerfultoolstostudy(uniform)regularityandboundednesspropertiesofsolutionstoPDEsofthecorrespondingclass. (Wewillnotmotivatetheuseof
pseudodifferentialoperatorsfortheimportantpurposeofmicrolocalizationinthispaper. Forthis,thereadershouldconsulttextbookssuchas\[Zwo12, DZ19, Hin25\].) We
willalsousemoreeasilygeneralizablenotation;insteadof Diffℱ,weshallwrite Diff𝒱
𝑛
where 𝒱 isthespace(infact,Liealgebra)ofvectorfieldsoftheform ∑ 𝑎𝑖(𝑥)𝜕𝑖 where
𝑖=1
𝑎𝑖 ∈ ℱ.

$$
\\mathrm {D i f f} \_ {\\mathcal {F}}
$$

$$
\\sum\_ {i = 1} ^ {n} a \_ {i} (x) \\partial\_ {i}
$$

$$
a \_ {i} \\in \\mathcal {F}
$$

* * *

1.2. **Pseudodifferentialoperatorsonnoncompactspaces.** Weproveablackbox
resultwhichproducesalgebrasofpseudodifferentialoperators(ps.d.o.s)onnoncompactmanifolds,togetherwithaprecise(principal)symbolcalculus,inalargevarietyof
settingsincludingthesemiclassicalcalculus,b-andscatteringcalculi,andmanyothers. Thisresultobviatestheneedtoconstruct,byhand,ps.d.o.algebrasassociatedwith
(structured)singularitiesorends,aslongasitisonlythe _local_ and _symbolic_ behavior
ofps.d.o.sthatonecaresabout. Globaleffects,asoftenariseintheinversionofelliptic
partialdifferentialoperators,arenotaddressedhere;neitherarenormaloperators.

Thenoncompactmanifoldsofinterestareequippedwithtwopiecesofdata:

(1) aboundedgeometry(b.g.) structure—roughlyspeaking,acoverbyunitcube
coordinatechartswithuniformlyboundedtransitionfunctions. (Metricsare
notinvolved,cf.Remark 1.3.)

(2) Scalings—roughly speaking, a subdivision of each unit cube into cuboids
aligned with the local coordinate axes, in a manner compatible across unit
cubes.

The differential operators of interest are then built from vector fields which have
boundedsizeineachcuboid,butwhosecoefficientsvaryonlyonthescaleoftheunit
cubes. Inparticular,whenthecuboidsbecomeverysmall,suchoperatorshaveroughly
constantcoefficientsonincreasinglylargecollectionsofcuboids,whichgivesrisetoa
furtherprincipalsymbolwhich,inacertainsense,capturesthelimitingconstantcoefficientmodels;thiswasalreadydiscussedinaspecialcaseinTheorem 1.1. Thereader
mayjumpdirectlytoDefinitions 1.2 and 1.4,Figure 1.3,andTheorem 1.5 fordetails.

Wefirstpresentsomebroadercontextforthepresentpaper. Intheanalysisofpartial
differential equations (PDE), pseudodifferential operators typically serve one of two
purposes.

(1) Preciseapproximateinverses(parametrices),ortrueinverses,of _elliptic_ (pseudo)differential operators can often be constructed within a calculus of pseudodifferential operators tailored to the partial differential operator (or, more
accurately,totheunderlyingLiealgebraofvectorfields)athand.

(2) One can use ps.d.o.s as _tools_ to microlocalize the study of the PDE in phase
space. This is particularly convenient for applications to _nonelliptic_ PDEs
(whoseparametricesaremorecomplicatedobjects,suchaspairedLagrangian
distributions\[MU79\]).

For PDEs on compact manifolds without boundary, the standard ps.d.o. calculus
\[Hör07\]servesbothpurposes. ForPDEsonnoncompact(andalsoonsingular)spaces
𝑀 however,ps.d.o.calculiappropriateforthefirstpurposeareingeneralsignificantly
moredelicatethanthoseforthesecond: Schwartzkernelsofinverses,orofparametricespreciseenoughtoimplyFredholmproperties,oftenhavenontrivialbehaviorfar
from the diagonal diag𝑀 ⊂ 𝑀×𝑀, cf. the Schwartz kernel ℝ3 × ℝ3 ∋ (𝑥, 𝑥′) ↦
(4𝜋\|𝑥 − 𝑥′\|)−1 of Δ−1ℝ3which does not decay rapidly as \|𝑥 − 𝑥′\|→∞ (let alone have
compact support in 𝑥 − 𝑥′). A well-established method to encode the (off-diagonal)
behaviorofSchwartzkernels,originatinginMelrose’swork\[Mel81, MM83, Mel93\],is
todescribethemasdistributionsonappropriateresolutions(iteratedblow-ups)ofthe
doublespace 𝑀 ×̄ 𝑀̄ where 𝑀̄ isacompactificationof 𝑀 toamanifoldwithcorners.

$$
\\mathrm {g} \_ {M} \\subset M \\times M
$$

$$
\\mathbb {R} ^ {3} \\times \\mathbb {R} ^ {3} \\ni (x, x ^ {\\prime}) \\mapsto
$$

$$
(4 \\pi \| x - x ^ {\\prime} \|) ^ {- 1}
$$

$$
\\Delta\_{\\mathbb{R}^3}^{-1}
$$

$$
\| x - x ^ {\\prime} \| \\rightarrow \\infty
$$

$$
x - x ^ {\\prime})
$$

When using ps.d.o.s as tools, only the behavior of their Schwartz kernelsnear the
diagonal diag𝑀 ⊂ 𝑀 × 𝑀,includinginasuitableuniformsensenearinfinityin diag𝑀,

$$
\\operatorname {d i a g} \_ {M} \\subset M \\times M
$$ matters,andonecanattempttouseaboundedgeometryapproachtoencodeuniformity
nearinfinitywithoutintroducingcompactificationsandboundariesorcorners.

1.3. **The bounded geometry perspective and its shortcomings.** We define a
_bounded geometry structure,_ which encodes a certain type of uniform structure of a
smoothmanifoldatinfinity,asfollows.

**Definition1.2** (Bounded geometry structure). (Cf. \[Shu92\].) Let 𝑀 be a smooth 𝑛dimensional manifold (without boundary). Then a _bounded geometry structure_ (b.g.
structure) on 𝑀 is a set {(𝑈𝛼, 𝜙𝛼) ∶ 𝛼 ∈ 𝒜} where 𝒜 is a countable index set and for
each 𝛼 ∈ 𝒜, 𝑈𝛼 isanopensubsetof 𝑀 and 𝜙𝛼 ∶ 𝑈𝛼 → (−2, 2)𝑛 isadiffeomorphism;
and

$$
{(U \_ {\\alpha}, \\phi\_ {\\alpha}): \\alpha \\in \\mathcal {A} }
$$

$$
\\alpha\\in\\mathcal{A},U\_{\\alpha}
$$

$$
\\phi\_ {\\alpha}: U \_ {\\alpha} \\rightarrow (- 2, 2) ^ {n}
$$

(1) thereexists 𝐴 ∈ ℕ suchthatforallpairwisedistinct 𝛼1
𝐴+1
⋂ 𝑈𝛼 = ∅;
𝑎=1 𝑎

,..., 𝛼𝐴+1 ∈ 𝒜,wehave

$$
A \\in \\mathbb {N}
$$

$$
\\alpha\_{1},\\ldots,\\alpha\_{A+1}\\in\\mathcal{A}
$$

$$
\\bigcap\_{a=1}^{A+1}U\_{\\alpha\_{a}}=\\varnothing;
$$

$$
M=\\bigcup\_{\\alpha\\in\\mathcal{A}}\\phi\_{\\alpha}^{-1}((-1,1)^n);
$$

(2) 𝑀 = ⋃ 𝜙−1𝛼 ((−1, 1)
𝛼∈𝒜

𝑛);

(3) the transition functions 𝜏𝛽𝛼 ≔ 𝜙𝛽 ∘ 𝜙−1𝛼 ∶ 𝜙𝛼(𝑈𝛼 ∩ 𝑈𝛽) → 𝜙𝛽(𝑈𝛼 ∩ 𝑈𝛽) are
∞
uniformlybounded in 𝒞, i.e., for all 𝑘 ∈ ℕ0 thereexists 𝐶𝑘 < ∞ suchthat
‖𝜏𝛽𝛼𝑗 ‖𝒞𝑘(𝜙 (𝑈 ∩𝑈))≤ 𝐶𝑘 for all 𝛼, 𝛽, where 𝜏𝛽𝛼𝑗 denotes the 𝑗-th component
𝛼 𝛼 𝛽
(𝑗 = 1,..., 𝑛)of 𝜏𝛽𝛼,and ‖ ⋅ ‖𝒞𝑘 isthemaximumofthesupremumnormsofa
functionanditsupto 𝑘-foldcoordinatederivatives.

$$
\\tau\_ {\\beta \\alpha} := \\phi\_ {\\beta} \\circ \\phi\_ {\\alpha} ^ {- 1}: \\phi\_ {\\alpha} \\left(U \_ {\\alpha} \\cap U \_ {\\beta}\\right) \\rightarrow \\phi\_ {\\beta} \\left(U \_ {\\alpha} \\cap U \_ {\\beta}\\right)
$$

$$
\\mathcal {C} ^ {\\infty}, \\mathrm {i . e}.
$$

$$
k \\in \\mathbb {N} \_ {0}
$$

$$
C \_ {k} <
$$

$$
\|\\tau\_{\\beta\\alpha}^{j}\| _{\\mathcal{C}^{k}(\\phi_{\\alpha}(U\_{\\alpha}\\cap U\_{\\beta}))}\\leq C\_{k}
$$

$$
\\alpha,\\beta
$$

$$
\\tau\_{\\beta\\alpha}^{j}
$$

$$
(j = 1, \\dots , n)
$$

$$
\\tau\_{\\beta\\alpha}
$$

$$
\| \\cdot \| \_ {\\mathcal {C} ^ {k}}
$$

We shall frequently refer to the sets 𝑈𝛼 (and the maps 𝜙𝛼) as unit cells or distin-
_guishedcharts._ Givenab.g.structure,atypicalprocedureistoconstructobjects(e.g.,
functions 𝑓𝛼 ∈ 𝒞0((−2, 2)𝑛))ineachunitcell 𝑈𝛼 with 𝛼-independentbounds(ontheir
supremumnorm)andtoaddthemupusingauniformpartitionofunity(thusobtaining 𝑓 ∈ 𝒞0(𝑀)). The finite multiplicity property (1) ensures appropriate bounds for
theresultingobject(theboundednessof 𝑓).

$$
U \_ {\\alpha}
$$

$$
\\phi\_ {\\alpha})
$$

$$
f \_ {\\alpha} \\in \\mathcal {C} ^ {0} ((- 2, 2) ^ {n})
$$

$$
U\_{\\alpha}
$$

$$
f \\in \\mathcal {C} ^ {0} (M))
$$

_Remark_ 1.3(Metrics). ThemorecommondefinitionofamanifoldwithboundedgeometryisthatofaRiemannianmanifold (𝑀, 𝑔) withpositiveinjectivityradiusforwhichthe
Riemann curvaturetensor and all of its covariantderivatives areuniformly bounded
\[CGT82\], \[Shu92, Appendix 1\]. That this gives rise to a b.g. structure is shown in
\[Shu92,pp.63–66\](usingballsinsteadofcubesinDefinition 1.2,whichiseasilyseen
to lead to an equivalent notion); see also \[Eld24\]. Conversely, given a b.g. structure,
a metric of bounded geometry can be constructed as 𝑔 ≔ ∑𝛼 𝜙∗𝛼(𝜒 d𝑥2) where 𝜒 ∈
𝒞c∞((−2, 2)𝑛) equals 1 on (−1, 1)𝑛,and d𝑥2 denotestheEuclideanmetric. Forourpurposeshowever,Riemannianstructuresareirrelevant.

$$
g := \\sum\_ {\\alpha} \\phi\_ {\\alpha} ^ {\*} (\\chi \\mathrm {d} x ^ {2})
$$

$$
\\mathcal {C} \_ {\\mathrm {c}} ^ {\\infty} \\left((- 2, 2) ^ {n}\\right)
$$

$$
(-1,1)^{n}
$$

$$
\\chi \\in
$$

$$
\\mathrm {d} x ^ {2}
$$

$$
\\mathfrak{B}=\\left{\\left(U\_{\\alpha},\\phi\_{\\alpha}\\right)\\right}
$$

Givenab.g.structure 𝔅 = {(𝑈𝛼, 𝜙𝛼)},wedefinethespaces

$$
\\mathcal{C} _{\\mathrm{uni},\\mathfrak{g}}^{\\infty}(M)\\quad\\mathrm{resp.}\\quad\\mathcal{C}_{\\mathrm{uni},\\mathfrak{g}}^{\\infty}(M;T M)
$$

of 𝔅- _uniform_ (or 𝔅- _uniformlysmooth_) _functions_ and 𝔅- _uniformvectorfields,meaning_
thatthey,resp.theircoefficients,haveuniformlybounded 𝒞∞ seminormsinthecharts
𝑈𝛼. Uniform(orboundedgeometry)differentialoperatorsarethenfinitesumsofupto
∞
𝑚-foldcompositionsofelementsof 𝒞uni,𝔅(𝑀; 𝑇𝑀),witha 0-foldcompositiondefined
∞
to be multiplication with an element of 𝒞uni,𝔅(𝑀). Ps.d.o.s on 𝑀, which act bound-
∞
edlyon 𝒞uni,𝔅(𝑀),canbedefinedbypatchingtogetherstandardquantizationson ℝ𝑛
(see(1.6))inthecharts 𝑈𝛼.

$$
\\mathcal{C}^{\\infty}
$$

$$
U \_ {\\alpha}
$$

$$
\\mathcal{C}\_{\\mathrm{uni},\\mathfrak{B}}^{\\infty}(M;T M)
$$

$$
\\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M)
$$

$$
\\mathcal{C}\_{\\mathrm{uni},\\mathfrak{B}}^{\\infty}(M)
$$

$$
\\mathbb{R}^n
$$

$$
U\_{\\alpha}
$$

* * *

However,theboundedgeometryperspectiveistooimpreciseandinflexibletocapturecrucialpropertiesofmanystandardalgebrasof(pseudo)differentialoperators. For
example,itcannotcapturethetypicalregularityatinfinityofcoefficientsofdifferential
operatorson ℝ𝑛 (cf.(1.7)),norcan(aparameterizedversionof)itcapturetheprincipal
symbol in the semiclassical calculus (see §1.3.2). We proceed to explain these shortcomingsinsomedetailbygivingtwoexamples,whichwillalsoservetomotivateour
novelnotions.

$$
\\mathbb{R}^n
$$

1.3.1. OperatorsonEuclideanspace. Abasicexampleis 𝑀 = ℝ𝑛,withboundedgeometrystructure 𝔅 = {(𝑈𝛼, 𝜙𝛼) ∶ 𝛼 ∈ 𝒜} where

$$
M = \\mathbb {R} ^ {n}
$$

$$
\\mathfrak {B} = \\left{\\left(U \_ {\\alpha}, \\phi\_ {\\alpha}\\right): \\alpha \\in \\mathcal {A} \\right}
$$

(1.5)

$$
\\mathcal{A}=\\Big(\\frac{1}{2}\\mathbb{Z}\\Big)^{n},\\quad U\_{\\alpha}=\\alpha+(-2,2)^{n},\\quad\\phi\_{\\alpha}\\colon U\_{\\alpha}\\ni x\\mapsto x-\\alpha\\in(-2,2)^{n}.
$$

∞
Then 𝒞uni,𝔅(ℝ𝑛) isthespaceofallsmoothfunctions 𝑢 on ℝ𝑛 suchthat 𝜕𝑥𝛼𝑢 isuniformly
boundedforall 𝛼 ∈ ℕ0𝑛. OnecanalsoassociateascaleofSobolevspacesandalgebras
of(pseudo)differentialoperatorswithab.g.structure. Inthecaseof ℝ𝑛,thesearethe
standard Sobolev spaces 𝐻𝑠(ℝ𝑛) and, slightly imprecisely (as far as the off-diagonal
behaviorisconcerned),spacesof(uniform)ps.d.o.s Ψ𝑚(ℝ𝑛). Thelatteraredefinedas
quantizations1

$$
\\mathcal{C}\_{\\mathrm{uni},\\mathfrak{B}}^{\\infty}(\\mathbb{R}^n)
$$

$$
\\mathbb{R}^n
$$

$$
\\partial\_ {x} ^ {\\alpha} u
$$

$$
\\alpha \\in \\mathbb {N} \_ {0} ^ {n}
$$

$$
\\mathbb{R}^n
$$

$$
H^{s}(\\mathbb{R}^{n})
$$

$$
\\Psi^{m}(\\mathbb{R}^{n})
$$

(1.6)

$$
\\mathrm{Op}(a)(x,x'):=(2\\pi)^{-n}\\int\_{\\mathbb{R}^n}e^{i(x-x')\\xi}a(x,\\xi)\\mathrm{d}\\xi
$$

ofsymbols 𝑎 ∈ 𝑆𝑚(ℝ𝑛; ℝ

𝑛) satisfyingtheuniformbounds

$$
a\\in S^{m}(\\mathbb{R}^{n};\\mathbb{R}^{n})
$$

$$
\\left\| \\partial\_ {x} ^ {\\beta} \\partial\_ {\\xi} ^ {\\gamma} a (x, \\xi) \\right\| \\leq C \_ {\\beta \\gamma} \\langle \\xi \\rangle^ {m - \| \\gamma \|} \\quad \\forall \\beta , \\gamma \\in \\mathbb {N} \_ {0} ^ {n}, x \\in \\mathbb {R} ^ {n}, \\xi \\in \\mathbb {R} ^ {n}, \\langle \\xi \\rangle := (1 + \| \\xi \| ^ {2}) ^ {\\frac {1}{2}}.
$$

Onemayinadditionenforcethat \|𝑥 − 𝑥′\| isuniformlyboundedon supp Op (𝑎) byinsertingacutoff 𝜒(𝑥 −𝑥′) in(1.6),where 𝜒 ∈ 𝒞c∞(ℝ𝑛) equals 1 near 0. (Thespaceofuniformps.d.o.sassociatedwiththeb.g.structure 𝔅 isdefinedin\[Shu92,Definition3.2\]to
consistofalloperatorswhoseSchwartzkernelsareoftheform 𝜒(𝑥 − 𝑥′) Op (𝑎)(𝑥, 𝑥′).
Equivalently, uniform ps.d.o.s are sums of quantizations 𝜒(𝜙𝛼(𝑥))𝜒(𝜙𝛼(𝑥′)) Op (𝑎𝛼)
wherenow 𝜒 ∈ 𝒞c∞((−2, 2)𝑛) equals 1 on \[−1, 1\]𝑛 and {𝑎𝛼 ∶ 𝛼 ∈ 𝒜} isaboundedsubsetof 𝑆𝑚(ℝ𝑛; ℝ𝑛). Itisoftenconvenienttoalsoaddresidualoperatorswhicharethose
operators mapping 𝐻−𝑁 (ℝ𝑛)→𝐻𝑁 (ℝ𝑛) for all 𝑁, and this is indeed what we shall
do here as well, cf. Definition 3.34. The Schwartz kernels of such residual operators
aresmoothbutnotnecessarilyrapidlydecayingas \|𝑥 − 𝑥′\|→∞,hencethequalifier
‘slightlyimprecisely’above.)
𝑛

$$
\\left\| x - x ^ {\\prime} \\right\|
$$

$$
\\mathrm{Op}(a)
$$

$$
\\chi \\in \\mathcal {C} \_ {\\mathrm {c}} ^ {\\infty} (\\mathbb {R} ^ {n})
$$

$$
\\chi(x-x')
$$

$$
\\chi \\left(x - x ^ {\\prime}\\right) \\operatorname {O p} (a) \\left(x, x ^ {\\prime}\\right)
$$

$$
\\chi \\left(\\phi\_ {\\alpha} (x)\\right) \\chi \\left(\\phi\_ {\\alpha} \\left(x ^ {\\prime}\\right)\\right) \\operatorname {O p} \\left(a \_ {\\alpha}\\right)
$$

$$
\\chi\\in\\mathcal{C}\_{\\mathfrak{c}}^{\\infty}((-2,2)^{n})
$$

$$
\[-1,1\]^n
$$

$$
S ^ {m} \\left(\\mathbb {R} ^ {n}; \\mathbb {R} ^ {n}\\right)
$$

$$
{a \_ {\\alpha}: \\alpha \\in \\mathcal {A} }
$$

$$
H ^ {- N} \\left(\\mathbb {R} ^ {n}\\right)\\rightarrow H ^ {N} \\left(\\mathbb {R} ^ {n}\\right)
$$

$$
\| x - x ^ {\\prime} \| \\rightarrow \\infty
$$

ConsidernowtheshiftedLaplacian 𝐿 ≔ Δℝ𝑛 +1 = ∑ 𝐷2𝑥𝑗 +1\. Thisisauniformly
𝑗=1
ellipticoperator,i.e.,itsprincipalsymbol ℝ𝑛×ℝ𝑛 ∋ (𝑥, 𝜉) ↦ \|𝜉\|2,regardedasanequivalenceclassin 𝑆2(ℝ𝑛; ℝ𝑛)/𝑆1(ℝ𝑛; ℝ𝑛), isinvertible. Moregenerally, wecanconsider
𝑛
a variable coefficient version 𝐿 = ∑ 𝑔𝑖𝑗(𝑥)𝐷𝑥𝑖 𝐷𝑥𝑗 \+ 1 where (𝑔𝑖𝑗) is everywhere
𝑖,𝑗=1
positivedefiniteand,forsome 𝜂 > 0,

$$
L := \\Delta\_ {\\mathbb {R}} ^ {n} + 1 = \\sum\_ {j = 1} ^ {n} D \_ {x j} ^ {2} + 1
$$

$$
\\mathbb {R} ^ {n} \\times \\mathbb {R} ^ {n} \\ni (x, \\xi) \\mapsto \| \\xi \| ^ {2}
$$

$$
S ^ {2} \\left(\\mathbb {R} ^ {n}; \\mathbb {R} ^ {n}\\right) / S ^ {1} \\left(\\mathbb {R} ^ {n}; \\mathbb {R} ^ {n}\\right)
$$

$$
L = \\sum\_ {i, j = 1} ^ {n} g ^ {i j} (x) D \_ {x ^ {i}} D \_ {x ^ {j}} + 1
$$

$$
\\left(g ^ {i j}\\right)
$$

(1.7)

$$
\\eta > 0,
$$

$$
\|\\partial\_{x}^{\\beta}(g^{i j}(x)-\\delta^{i j})\|\\leq C\_{\\beta}\\langle x\\rangle^{-\\eta-\|\\beta\|}\\quad\\forall\\beta\\in\\mathbb{N}\_{0}^{n}.
$$

(Onecanalsoallow 𝜂 = 0 ifoneadditionallyrequires 𝐶(0,. . .,0)< 1.) Usingthespaces
of functions and ps.d.o.s arising from the b.g. structure on ℝ𝑛, one can show elliptic

$$
\\eta = 0
$$

$$
C\_{(0,\\ldots,0)}<1.)
$$

$$
\\mathbb{R}^n
$$

1Throughoutthepaper,wetacitlyidentifyoperatorswiththeirSchwartzkernels.

* * *

estimates

(1.8)

$$
\|u\| _{H^s}\\leq C_{s,N}\\left(\|L u\| _{H^{s-2}}+\|u\|_{H^{-N}}\\right).
$$

However, such an ellipticity consideration _within the class of uniform ps.d.o.s_ (which
here amounts to using only the principal symbol in 𝑆2/𝑆1) is not precise enough to
establish the Fredholm property of 𝐿. (The failure of compactness of the inclusion
𝐻𝑠 ↪ 𝐻−𝑁 isthereasonwhy(1.8)doesnotimplythefinite-dimensionalityof ker 𝐿.)
Whatismissingisarecordofthefactthatthecoefficientsof 𝐿,nearanysequenceof
points 𝑝𝑖 → ∞,areessentiallyconstanton increasinglylargecubes ofsidelength 21 \|𝑝𝑖\|
(whicharethusunionsofanincreasinglylargenumberofunitcells)2;putdifferently,
theregularityofthecoefficientsof 𝐿 is _stronger_ thanmereuniformboundedness,with
allderivatives,inthecharts (𝑈𝛼, 𝜙𝛼). Thiscannotbeencodedonlyusingtheb.g.structure(1.5)3;weshall,however,beabletocapturethisusingournotionofscaledbounded
_geometrystructures._ Theconstantcoefficientmodelsthenappearintheguiseofamore
preciseprincipalsymbol(which,inthepresentsetting,recoverstheboundaryprincipal
symbolofthescatteringcalculus,see§1.4.1). Onlythismorepreciseprincipalsymbol
ispreciseenoughtodistinguish 𝐿 = Δ + 1 fromtheoperator Δ or Δ − 1 whosemapping
propertiesaredramaticallydifferent. (Theoperator 𝐿 consideredabovecanofcourse
beeasilyanalyzedusingintegrationbyparts. Sinceouraimhereisthedevelopmentof
ageneral-purposemicrolocaltoolwithapowerfulprincipalsymbolcalculus, wepay
noheedtothisspecialfeature.)

$$
S ^ {2} / S ^ {1})
$$

$$
H ^ {s} \\hookrightarrow H ^ {- N}
$$

$$
L.)
$$

$$
p\_{i}\\rightarrow\\infty
$$

$$
\\frac {1}{2} \\left\| p \_ {i} \\right\|
$$

$$
\\left(U\_{\\alpha},\\phi\_{\\alpha}\\right)
$$

$$
L = \\Delta + 1
$$

$$
\\Delta
$$

$$
\\Delta - 1
$$

Intheconcretesettingof ℝ𝑛,onecanencodethisstrongerregularityofthecoefficients of 𝐿 directly in the symbol class; the resulting symbols are then called _scatteringsymbols_ \[Vas18\],andtheirquantizationsare _scatteringpseudodifferentialoperators,_
firstintroducedunderthestrongestpossiblenotionofregularitynearinfinity(namely,
𝑥
smoothness in \|𝑥\|−1, for \|𝑥\| > 1) by Melrose\[Mel94\] and generalized in \[MM99\].
\|𝑥\|
Wegiveadetailedcomparisonwiththegeometricmicrolocalperspectivein§1.5.

$$
\\mathbb{R}^n
$$

$$
\| x \| ^ {- 1}, \\frac {x}{\| x \|}
$$

$$
\| x \| > 1)
$$

## 1.3.2. _Semiclassicaloperators._ Wenextconsidersemiclassicalps.d.o.s

(1.9)

$$
\\operatorname {O p} \_ {h} (a) \\left(x, x ^ {\\prime}\\right) := \\left(2 \\pi h\\right) ^ {- n} \\int\_ {\\mathbb {R} ^ {n}} e ^ {i \\left(x - x ^ {\\prime}\\right) \\xi / h} a \\left(h, x, \\xi\\right) \\mathrm {d} \\xi
$$

on ℝ𝑛,where ℎ ∈ (0, 1\] isthesemiclassicalparameter. Theseareusedtostudysemiclassicaloperators,suchas 𝐿ℎ = ℎ2Δℝ𝑛 \+ 𝑉 where 𝑉 = 𝑉 (𝑥) isasmoothpotential,in
auniformfashionas ℎ → 0 \[Zwo12\].

$$
\\mathbb{R}^n
$$

$$
h \\in (0, 1 \]
$$

$$
L\_{h}=h^{2}\\Delta\_{\\mathbb{R}^{n}}+V
$$

$$
V = V (x)
$$

We first attempt to recover this class of operators using a bounded geometry perspective with parameter ℎ: for ℎ ∈ (0, 1\] and 𝛼 ∈ (21 ℤ)𝑛, we define the set 𝑈ℎ,𝛼 =
ℎ(𝛼 \+ (−2, 2)𝑛) (of size ∼ ℎ in each coordinate direction) together with the chart

$$
h\\in(0,1\]
$$

$$
\\alpha \\in (\\frac {1}{2} \\mathbb {Z}) ^ {n}
$$

$$
U \_ {h, \\alpha} =
h \\left(\\alpha + (- 2, 2) ^ {n}\\right)
$$

2Thisallowsforanapproximateinversionof 𝐿 nearinfinityviatheinversionofitsconstantcoefficient
models—herethesinglemodel Δℝ𝑛 + 1—bymeansofthe(inverse)Fouriertransform.

$$
\\Delta\_ {\\mathbb {R}} n + 1
$$

3Forthe(uniform)ps.d.o.algebra Ψ(ℝ𝑛) = ⋃ Ψ𝑚(ℝ𝑛),itisnotpossibletodefineaprincipalsymbol
𝑚∈ℝ
∞ 𝑛
capturingaps.d.o.modulooperatorwithdecayingcoefficients:forany 𝜌 ∈ 𝒞uni,𝔅(ℝ) with lim\|𝑥\|→∞𝜌(𝑥) =
0,themap Ψ𝑚(ℝ𝑛) ∋ 𝐴 = Op (𝑎) ↦ \[𝑎\] ∈ 𝑆𝑚(ℝ𝑛; ℝ𝑛)/𝜌𝑆𝑚(ℝ𝑛; ℝ𝑛) failstogiverisetoahomomorphism.
(Take, e.g., 𝐴 = Op (𝜉) = 𝐷 and 𝐵 = Op (cos 𝑥) = cos 𝑥, then 𝐴𝐵 = cos (𝑥)𝐷 + 𝑖 sin (𝑥) = Op (cos (𝑥)𝜉 +
𝑖 sin (𝑥)), but 𝜉 cos (𝑥) and cos (𝑥)𝜉 + 𝑖 sin (𝑥) differ by 𝑖 sin (𝑥), which does not decay.) Thus, no notion of
principal symbol (valued in a quotient of 𝑆𝑚(ℝ𝑛; ℝ𝑛)) for elements of Ψ𝑚(ℝ𝑛) can distinguish Δ − 𝑧 for
differentvaluesof 𝑧,suchas 𝑧 = −1, 0, 1.

$$
\\Psi \\left(\\mathbb {R} ^ {n}\\right) = \\bigcup\_ {m \\in \\mathbb {R}} \\Psi^ {m} \\left(\\mathbb {R} ^ {n}\\right)
$$

$$
\\rho \\in \\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (\\mathbb {R} ^ {n})
$$

$$
\\lim \_ {\| x \| \\rightarrow \\infty} \\rho (x) =
\\Psi^{m}(\\mathbb{R}^{n})\\ni A=\\mathrm{Op}(a)\\mapsto\[a\]\\in S^{m}(\\mathbb{R}^{n};\\mathbb{R}^{n})/\\rho S^{m}(\\mathbb{R}^{n};\\mathbb{R}^{n})
$$

$$
\\mathrm{e}.\\mathrm{g}.,A=\\mathrm{Op}(\\xi)=D
$$

$$
AB=\\cos(x)D+i\\sin(x)=\\mathrm{Op}(\\cos(x)\\xi+
B = \\operatorname {O p} (\\cos x) = \\cos x,
$$

$$
S^{m}(\\mathbb{R}^{n};\\mathbb{R}^{n}))
$$

$$
\\Psi^ {m} \\left(\\mathbb {R} ^ {n}\\right)
$$

* * *

𝜙ℎ,𝛼(𝑥) = ℎ−1

𝑥 − 𝛼. The corresponding class of uniform ps.d.o.s then contains operatorsdefinedasquantizations

$$
\\phi\_ {h, \\alpha} (x) = h ^ {- 1} x - \\alpha
$$

(1.10)

$$
(2\\pi h)^{-n}\\int e^{i\\frac{x-x^{\\prime}}{h}\\xi}a(h,x,\\xi)\\chi\\left(\\frac{x-x^{\\prime}}{h}\\right)\\mathrm{d}\\xi,
$$

where 𝜒 ∈ 𝒞c∞((−2, 2)𝑛) equals 1 on \[−1, 1\]𝑛;thecutoff 𝜒 localizes 𝑥, 𝑥′ toessentially
the same unit cell 𝑈ℎ,𝛼. (The space of uniform ps.d.o.s is the space of all operators
whicharethesumofsuchquantizations,pulledbackusingthecharts 𝜙ℎ,𝛼,ofsymbols
𝑎𝛼 withuniformboundsin 𝛼,plusaresidualoperator. Inthepresentsetting,residual
operatorsarethosewhichareuniformly(in ℎ)boundedasmaps 𝐻ℎ−𝑁(ℝ𝑛) → 𝐻ℎ𝑁(ℝ𝑛)
forevery 𝑁; here ‖𝑢‖𝐻𝑠(ℝ𝑛)≔ ‖⟨ℎ𝐷⟩𝑠𝑢‖𝐿2(ℝ𝑛).) Considerthesimplestcaseofmultiℎ
plication operators, so 𝑎 = 𝑎(ℎ, 𝑥): then the function 𝑎 on (0, 1\]ℎ × ℝ𝑥𝑛 is uniformly
smoothwithrespecttothis _parameterized_ boundedgeometrystructureifandonlyif
it is uniformly bounded upon applying any number of vector fields (𝜙ℎ,𝛼)∗𝜕𝑥 ∼ ℎ𝜕𝑥;
thus, 𝑎 isallowedtooscillateonspatialscales ∼ ℎ.

$$
\\chi\\in\\mathcal{C}\_{\\mathfrak{c}}^{\\infty}((-2,2)^{n})
$$

$$
\[ \- 1, 1 \] ^ {n};
$$

$$
\\chi
$$

$$
x, x ^ {\\prime}
$$

$$
U \_ {h, \\alpha}
$$

$$
\\phi\_ {h, \\alpha}
$$

$$
a\_{\\alpha}
$$

$$
H \_ {h} ^ {- N} \\left(\\mathbb {R} ^ {n}\\right)\\rightarrow H \_ {h} ^ {N} \\left(\\mathbb {R} ^ {n}\\right)
$$

$$
\| u \| \_ {H \_ {h} ^ {S} \\left(\\mathbb {R} ^ {n}\\right)} := \| \\langle h D \\rangle^ {s} u \| \_ {L ^ {2} \\left(\\mathbb {R} ^ {n}\\right)}.)
$$

$$
a = a (h, x)
$$

$$
(0, 1\] \_ {h} \\times \\mathbb {R} \_ {x} ^ {n}
$$

$$
(\\phi\_{h,\\alpha})^{\*}\\partial\_{x}\\sim h\\partial\_{x};
$$

Typicalsemiclassicaloperators(suchas 𝐿ℎ above)howeverhavecoefficientswhich
are smooth in 𝑥 uniformly as ℎ → 0. Put differently, the coefficients are essentially
constant on _increasingly large cubes,_ i.e., unions of an increasingly large number ∼
ℎ−1 × ⋯ × ℎ−1 = ℎ−𝑛 ofunitcells 𝑈ℎ,𝛼. Thisstrongerregularityisresponsibleforthe
crucialfactthatsemiclassicalps.d.o.sdefinedby(1.9)haveaprincipalsymbolwhich
iswell-definedmodulosymbols _withextradecay_ as ℎ → 0 \[Zwo12,§9.3.3\].

$$
L\_{h}
$$

$$
h\\to0
$$

$$
h ^ {- 1} \\times \\dots \\times h ^ {- 1} = h ^ {- n}
$$

$$
U \_ {h, \\alpha}
$$

1.4. **Scaledboundedgeometrystructures;mainresult.** Inthispaper,wewillrectifytheshortcomingsoftheboundedgeometryapproachviatheintroductionof _(parameterized)scaledboundedgeometrystructures._ Werecoverallthosepseudodifferentialalgebras4 onmanifoldswithcorners(possiblyallowingforparameterdependence)
whicharecharacterizedviaSchwartzkernelsonresolveddoublespaces,includingthe
associatedsharpprincipalsymbolmaps. Moreprecisely,werecoverthe‘fairlysmall’
subalgebras consisting of operators whose Schwartz kernels are supported in appropriate (not necessarily collar) neighborhoods of the lifted diagonal, and which have
(atbest)conormalcoefficients5 downtotheboundaryatinfinity. Inparticular,byusing our general construction, it becomes obsolete to define double and triple spaces
\[Mel90, Mel96\] for the purpose of constructing novel ps.d.o. algebras—provided one
onlyneedsthisalgebrainthesenseof (2) above. Theexamplesfrom§1.3 arerevisited
from our new perspective in §§1.4.1–1.4.2. Further examples (as well as some nonexamples)arediscussedin§§1.4.3–1.4.4. Therelationshipofourapproachwiththat
ofMelroseandotherapproachesisdiscussedin§1.5.

The discussion of the regularity of coefficients in §§1.3.1–1.3.2 might suggest the
introductionofastructureontopofab.g.structurewhichdescribestheincreasingly
largecollectionsofunitcellsonwhichcoefficientsofvectorfieldsandoperatorsshould
beroughlyconstant. However, inordertoavoidhavingtodescribehowincreasingly
largenumbersofunitcellsfittogether,itismoreconvenienttosetthisuptheotherway
around. Thatis,weelevatetheb.g.structure 𝔅 whichgivesrisetothedesirednotion
of smoothness of coefficients to the central object. The class of operators of interest

4Atleastallthoseknowntotheauthor!

5By the regularity of ‘coefficients’ of a ps.d.o. on ℝ𝑛, we mean the 𝑥-regularity, as \|𝑥\| → ∞, of its full
symbol 𝑎(𝑥, 𝜉). See(1.6)andtheexamplearound(1.7).

$$
\| x \| \\rightarrow \\infty ,
$$

$$
a (x, \\xi)
$$ thenarisesfromcoordinatevectorfieldswhosecomponents(intheunitcellsof 𝔅)are
rescaledbyamountsin (0, 1\] (i.e.,shrunk)andthenmultipliedbycoefficientswhich
are 𝔅-uniformlysmooth.

Moreover,whileintheexamplesof§1.3 thecoefficientsofnaturallyarisingoperatorsareessentiallyconstantoncubeswhosesizeincreasesbythesameamountinall
directions(as \|𝑥\| → ∞ or ℎ → 0),itisimportanttoallowformoregeneralanisotropic
scalings(see§1.4.3 foranexample). Wethusarriveatthefollowingnotion.

$$
\| x \| \\rightarrow \\infty
$$

$$
h \\rightarrow 0)
$$

**Definition 1.4** (Scaled bounded geometry structure). Let 𝑀 be a smooth 𝑛-dimensional manifold. Then a _scaled bounded geometry structure_ ( _scaled b.g. structure_ for
short)on 𝑀 isaset 𝔅×= {(𝑈𝛼, 𝜙𝛼, 𝜌𝛼) ∶ 𝛼 ∈ 𝒜} suchthat 𝔅 = {(𝑈𝛼, 𝜙𝛼) ∶ 𝛼 ∈ 𝒜} isa
b.g.structureon 𝑀 (calledtheunderlyingb.g.structure)and 𝜌𝛼 = (𝜌𝛼,𝑖)𝑖=1,. . .,𝑛∈ (0, 1\]𝑛
foreach 𝛼 ∈ 𝒜,withthepropertythatthereexistconstants 𝐶𝛾 < ∞ for 𝛾 ∈ ℕ0𝑛 such
thatforall 𝛼, 𝛽,

$$
\\mathfrak {B} \_ {\\times} = \\left{\\left(U \_ {\\alpha}, \\phi\_ {\\alpha}, \\rho\_ {\\alpha}\\right): \\alpha \\in \\mathcal {A} \\right}
$$

$$
\\mathfrak {B} = \\left{\\left(U \_ {\\alpha}, \\phi\_ {\\alpha}\\right): \\alpha \\in \\mathcal {A} \\right}
$$

$$
\\rho\_ {\\alpha} = \\left(\\rho\_ {\\alpha , i}\\right) \_ {i = 1, \\dots , n} \\in (0, 1 \] ^ {n}
$$

$$
\\alpha \\in \\mathcal {A}
$$

$$
C \_ {\\gamma} <
$$

$$
\\gamma \\in \\mathbb {N} \_ {0} ^ {n}
$$

(1.11)

$$
\\alpha,\\beta,
$$

$$
\|\\partial^{\\gamma}(\\rho\_{\\alpha,i}\\partial\_{i}\\tau\_{\\beta\\alpha}^{j}(x))\|\\leq C\_{\\gamma}\\rho\_{\\beta,j}\\qquad\\forall x\\in\\phi\_{\\alpha}(U\_{\\alpha}\\cap U\_{\\beta}),\\quad i,j=1,\\dots,n,\\quad\\gamma\\in\\mathbb{N}\_{0}^{n}.
$$

Herewerecall 𝜏𝛽𝛼 = 𝜙𝛽 ∘ 𝜙−1𝛼

. (Wecall {𝜌𝛼} a scaling.) Given 𝔅×,wefurtherdefine6:

$$
\\tau\_{\\beta\\alpha}=\\phi\_{\\beta}\\circ\\phi\_{\\alpha}^{-1}
$$

$$
\\mathfrak{B}\_{\\times}
$$

$$
{\\rho\_ {\\alpha} }
$$

(1) 𝜌𝛼̄ ≔ max1≤𝑖≤𝑛𝜌𝛼,𝑖;

$$
\\bar {\\rho} \_ {\\alpha} := \\max \_ {1 \\leq i \\leq n} \\rho\_ {\\alpha , i};
$$

(2) the _coefficientLiealgebra_

∞
𝒲 ≔ 𝒞uni,𝔅(𝑀; 𝑇𝑀);

$$
\\mathcal {W} := \\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M; T M)
$$

(3) _theoperatorLiealgebra_

𝒱 ⊂ 𝒲 consistingofall 𝑉 ∈ 𝒲 suchthat,uponwriting

$$
\\mathcal {V} \\subset \\mathcal {W}
$$

$$
V \\in \\mathcal {W}
$$

(1.12)

$$
\\left(\\phi\_ {\\alpha}\\right) \_ {\*} V = \\sum\_ {i = 1} ^ {n} V \_ {\\alpha} ^ {i} \\rho\_ {\\alpha , i} \\partial\_ {i}, \\quad V \_ {\\alpha} ^ {1}, \\dots , V \_ {\\alpha} ^ {n} \\in \\mathcal {C} ^ {\\infty} ((- 2, 2) ^ {n}),
$$

thefunctions 𝑉𝛼1,..., 𝑉𝛼𝑛

areuniformlyboundedwithallderivatives;

$$
V\_{\\alpha}^{1},\\ldots,V\_{\\alpha}^{n}
$$

$$
\\mathcal{V}'
$$

(4) the _largeoperatorLiealgebra_
suchthatthecomponents 𝑉
value,andsoarethederivatives (𝜌

𝒱′ consistingofallsmoothvectorfields 𝑉 on 𝑀
𝛼𝑖 in(1.12)areuniformly(in 𝛼)boundedinabsolute
𝛼,1𝜕1)𝛾1⋯ (𝜌𝛼,𝑛𝜕𝑛)𝛾𝑛𝑉𝛼𝑖 forevery 𝛾 ∈ ℕ0𝑛.

$$
V\_{\\alpha}^{i}
$$

$$
(\\rho\_{\\alpha,1}\\partial\_{1})^{\\gamma\_{1}}\\cdots(\\rho\_{\\alpha,n}\\partial\_{n})^{\\gamma\_{n}}V\_{\\alpha}^{i}
$$

$$
\\gamma\\in\\mathbb{N}\_0^n
$$

Boundedgeometrystructuresariseasthespecialcasewhenall 𝜌𝛼,𝑖 areequalto 1
(or bounded away from 0): then 𝒱′ =𝒱=𝒲. The crucial condition (1.11) means
that the vector fields 𝜌𝛼,𝑖𝜕𝑖 push forward under 𝜏𝛽𝛼 to linear combinations of 𝜌𝛽,𝑗𝜕𝑗
with uniformly bounded (with all derivatives) coefficients. Thus, (1.11) is precisely
the condition which ensures that (1.12) is compatible across distinguished charts. A
geometricinterpretationof (1.11)for 𝛾 = (0, . . . , 0) isthatthetransitionfunctions 𝜏𝛽𝛼
map 𝜌𝛼-cuboids(i.e.,cuboidswithsidelengths 𝜌𝛼,𝑖 inthe 𝑥𝑖-direction)intosetswhich
contain a 𝐶−1𝜌𝛽-cuboid and are contained in a 𝐶𝜌𝛽-cuboid where 𝐶 = 𝐶(0,. . .,0)is
independentof 𝛼, 𝛽.

$$
\\rho\_ {\\alpha , i}
$$

$$
\\mathcal{V}'=\\mathcal{V}=\\mathcal{W}
$$

$$
\\rho\_ {\\alpha , i} \\partial\_ {i}
$$

$$
\\tau\_ {\\beta \\alpha}
$$

$$
\\rho\_ {\\beta , j} \\partial\_ {j}
$$

$$
\\gamma = (0, \\dots , 0)
$$

$$
\\tau\_{\\beta\\alpha}
$$

$$
\\rho\_ {\\alpha}
$$

$$
\\rho\_{\\alpha,i}
$$

$$
x^{i}.
$$

$$
C ^ {- 1} \\rho\_ {\\beta}
$$

$$
C;=;C\_{(0,\\cdots,0)}
$$

$$
C \\rho\_ {\\beta}
$$

$$
\\alpha,\\beta
$$

∞
Note that the space 𝒞uni,𝔅(𝑀) of 𝔅-uniformly smooth functions consists precisely
of those functions which remain uniformly bounded upon application of any finite
numberofelementsof 𝒲. Wemaythusalsocallsuchfunctions 𝒲-regular;theyvary
slowly in that they are approximately constant on the ‘large’ 𝔅-unit cells (which we
shall also refer to as unit cells for 𝒲). Concerning 𝒱′, we show in Proposition 3.3
that 𝔅 and the scaling give rise to a b.g. structure 𝜌𝔅 whose unit cells are obtained
𝑛
fromthe 𝔅-unitcells 𝑈𝛼 viasubdivisioninto ∼ ∏ 𝜌𝛼,𝑖−1 many 𝜌𝛼-cuboids; werefer
𝑖=1
tothesesmallcuboidsasunitcellsfor 𝒱′. Notethatthespacesof 𝒱′-regularfunctions
and 𝒱-regularfunctionscoincide: afterall, in 𝔅-unitcells, elementsof 𝒱 and 𝒱′ are

$$
\\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M)
$$

$$
\\mathcal{V}'
$$

$$
\\rho\\mathfrak{B}
$$

$$
U\_{\\alpha}
$$

$$
\\sim \\prod\_ {i = 1} ^ {n} \\rho\_ {\\alpha , i} ^ {- 1}
$$

$$
\\rho\_ {\\alpha}
$$

$$
\\mathcal{V}'
$$

$$
\\mathcal{V}'.
$$

$$
\\mathcal{V}'
$$

6That 𝒲, 𝒱, 𝒱′areindeedLiealgebras,astheirnameindicates,isshownin§3.1.

$$
w, v, v ^ {\\prime}
$$

* * *

ρα,1
Uα
ρα,2
Uβ

Figure1.3. Ontheleft: theparts 𝜙−1𝛽 ((−1, 1)𝑛) offourunitcells 𝑈𝛽
for 𝒲 aredrawninred. Thesmallercuboidsofsidelengths 𝜌𝛼,𝑖 are
1
drawninblue; inthisexample 𝜌𝛼,1 = and 𝜌𝛼,2 = 21. Ontheright:
4
thetopleftunitcellfor 𝒲 fromtheleft,nowdrawnrescaledsothat
thelittlecuboids(i.e.,theunitcellsfor 𝒱′)appearasunitsquares.

$$
\\phi\_ {\\beta} ^ {- 1} \\left((- 1, 1) ^ {n}\\right)
$$

$$
U\_{\\beta}
$$

$$
\\rho\_{\\alpha,i}
$$

$$
\\rho\_ {\\alpha , 1} = \\frac {1}{4}
$$

$$
\\rho\_ {\\alpha , 2} = \\frac {1}{2}
$$

bothbuiltoutoftherescaledvectorfields 𝜌𝛼,𝑖𝜕𝑖. Thecrucialdifferencebetween 𝒱 and
𝒱′ ⊃ 𝒱 isthattheconditionsonthecoefficients 𝑉𝛼𝑖 in(1.12)capturethe 𝒲-regularity
ofthecoefficientsofavectorfieldin 𝒱 whenexpressedrelativetotherescaledcoordinatederivatives 𝜌𝛼,𝑖𝜕𝑖,ratherthanmerelythe 𝒱′-regularityrequiredinpart (4). See
Figure 1.3.

$$
\\rho\_ {\\alpha , i} \\partial\_ {i}
$$

$$
\\mathcal {V} ^ {\\prime} \\supset \\mathcal {V}
$$

$$
V\_{\\alpha}^{i}
$$

$$
\\rho\_ {\\alpha , i} \\partial\_ {i}
$$

$$
\\mathcal{V}'.
$$

Wedenoteby

$$
\\mathrm{Diff}\_{\\mathcal{V}}^{m}(M)
$$

the space of finite sums of up to 𝑚-fold compositions of elements of 𝒱; 0-fold com-
∞
positions are defined to be multiplication operators by elements of 𝒞uni,𝔅(𝑀). One
mayregard Diff𝒱(ℝ𝑛) = ⨁ Diff𝑚𝒱 (𝑀) asmakingrigorousthenotionofaspaceof
𝑚∈ℕ0
𝒱′-differential operators with 𝒲-regular coefficients; see for example the discussion
following(1.18).

$$
\\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M)
$$

$$
\\operatorname {D i f f} \_ {\\nu} \\left(\\mathbb {R} ^ {n}\\right) = \\bigoplus\_ {m \\in \\mathbb {N} \_ {0}} \\operatorname {D i f f} \_ {\\nu} ^ {m} (M)
$$

Moregenerally,wecandefinespacesofweightedoperators. Therelevantweights
will, in each unit cell for 𝒲, be powers of 𝜌𝛼̄. Intuitively, it is simpler to think of
powersofasinglescalingweight𝜌 ∈ 𝒞̄∞ (𝑀) (definedupto 𝔅-uniformfactorswhichare
boundedawayfrom 0),with 𝜌 ∼̄ 𝜌𝛼̄ on 𝑈𝛼. (See§3.3 forprecisedefinitions.) Elements
of 𝜌−𝑙̄ Diff𝑚𝒱 (𝑀) arethenoftheform 𝜌−𝑙̄ 𝑃0 where 𝑃0 ∈ Diff𝑚𝒱 (𝑀). Theprecisedefinition
isasfollows:

$$
\\bar {\\rho} \_ {\\alpha}
$$

$$
\\bar {\\rho} \\in \\mathcal {C} ^ {\\infty} (M)
$$

$$
\\bar{\\rho}\\sim\\bar{\\rho}\_{\\alpha}
$$

$$
U\_{\\alpha}
$$

$$
\\bar {\\rho} ^ {- l} \\operatorname {D i f f} \_ {\\mathcal {V}} ^ {m} (M)
$$

$$
\\bar {\\rho} ^ {- l} P \_ {0}
$$

$$
P \_ {0} \\in \\operatorname {D i f f} \_ {\\mathcal {V}} ^ {m} (M)
$$

$$
P \\in \\bar {\\rho} ^ {- l} \\operatorname {D i f f} \_ {\\nu} ^ {m} (M) \\text {i f a n d o n l y i f} (\\phi\_ {\\alpha}) \_ {\*} P = \\sum\_ {\| \\gamma \| \\leq m} p \_ {\\alpha \\gamma} (x) \\left(\\rho\_ {\\alpha , 1} \\partial x ^ {1}\\right) ^ {\\gamma\_ {1}} \\dots \\left(\\rho\_ {\\alpha , n} \\partial x ^ {n}\\right) ^ {\\gamma\_ {n}}
$$

∞
wheretheweightedcoefficients (𝜌𝛼̄)−𝑙𝑝𝛼𝛾 areuniformlyboundedin 𝒞.

$$
\\left(\\bar {\\rho} \_ {\\alpha}\\right) ^ {- l} p \_ {\\alpha \\gamma}
$$

$$
\\mathcal{C}^{\\infty}
$$

Todescribeprincipalsymbolsof 𝒱-operators,wedefine 𝜌−𝑙̄ 𝑆𝑚(𝒱𝑇∗𝑀) for 𝑙, 𝑚 ∈ ℝ
∞
toconsistofallsmoothfunctions 𝑝 ∈ 𝒞 (𝑇∗𝑀) withthefollowingproperty: forthe
localcoordinaterepresentations

$$
\\bar{\\rho}^{-l}S^{m}(^{v}T^{\*}M)
$$

$$
l, m \\in \\mathbb {R}
$$

$$
p\\in\\mathcal{C}^{\\infty}(T^\*M)
$$

$$
p\_{\\alpha}:(-2,2)^{n}\\times\\mathbb{R}^{n}\\ni(x,\\xi)\\mapsto p\\left(x,\\sum\_{i=1}^{n}\\xi\_{i}\\frac{\\mathrm{d}x^{i}}{\\rho\_{\\alpha,i}}\\right),
$$

−𝑚+\|𝛾\|
thesymbolseminorms 𝜌𝑙𝛼̄sup𝑥,𝜉(⟨𝜉⟩ \|𝜕𝑥𝛽𝜕𝜉𝛾𝑝𝛼\|) are,foreach 𝛽, 𝛾 ∈ ℕ0𝑛,uniformly
boundedin 𝛼. Wewrite 𝜌−𝑙̄ 𝑃𝑚(𝒱𝑇∗𝑀) ⊂ 𝜌−𝑙̄ 𝑆𝑚(𝒱𝑇∗𝑀) forthesubspaceofsymbols
whichoneachfiberof 𝑇∗𝑀 arepolynomialsofdegree 𝑚.

$$
\\bar {\\rho} \_ {\\alpha} ^ {l} \\sup \_ {x, \\xi} \\left(\\langle \\xi \\rangle^ {- m + \| \\gamma \|} \\mid \\partial\_ {x} ^ {\\beta} \\partial\_ {\\xi} ^ {\\gamma} p \_ {\\alpha} \|\\right)
$$

$$
\\beta , \\gamma \\in \\mathbb {N} \_ {0} ^ {n}
$$

$$
\\bar{\\rho}^{-l}P^{m}\\left(^{v}T^{ _}M\\right)\\subset\\bar{\\rho}^{-l}S^{m}\\left(^{v}T^{_}M\\right)
$$

* * *

**Theorem 1.5** (Main result, rough and abridged version)
_surjectiveprincipalsymbolmap_

**.** _There exists a well-defined_

$$
\\sigma\_{\\mathcal{V}}^{m}:\\mathrm{Diff}\_{\\mathcal{V}}^{m}(M)\\rightarrow P^{m}(^{\\mathcal{V}}T^{ _}M)/\\bar{\\rho}P^{m-1}(^{\\mathcal{V}}T^{_}M),
$$

withkernel 𝜌 Diff̄𝑚−1𝒱 (𝑀),similarlyforweightedoperators. Thismapismultiplicativein
_thesensethat_

$$
\\bar {\\rho} \\operatorname {D i f f} \_ {\\mathcal {V}} ^ {m - 1} (M)
$$

$$
\\begin{array}{r l r}{\\sigma\_{\\mathcal{V}}^{m\_{1}+m\_{2}}(A\_{1}\\circ A\_{2})=\\sigma\_{\\mathcal{V}}^{m\_{1}}(A\_{1})\\cdot\\sigma\_{\\mathcal{V}}^{m\_{2}}(A\_{2}),}&{{}}&{A\_{j}\\in\\mathrm{Diff} _{\\mathcal{V}}^{m_{j}}(M),;j=1,2.}\\end{array}
$$

_Moreover,thereexistsaspace_

$$
\\Psi\_ {\\mathcal {V}} ^ {m} (M) \\supset \\operatorname {D i f f} \_ {\\mathcal {V}} ^ {m} (M)
$$

_ofpseudodifferentialoperators‘microlocalizing’_
_cipalsymbolmap_

Diff𝑚𝒱 (𝑀),togetherwithasurjectiveprin-

$$
\\operatorname {D i f f} \_ {\\mathcal {V}} ^ {m} (M)
$$

(1.13)

$$
\\sigma\_{\\mathcal{V}}^{m}:\\Psi\_{\\mathcal{V}}^{m}(M)\\rightarrow S^{m}(^{\\mathcal{V}}T^{ _}M)/\\bar{\\rho}S^{m-1}(^{\\mathcal{V}}T^{_}M)
$$

withkernel 𝜌Ψ̄𝒱𝑚−1(𝑀),andaquantizationmap

$$
\\bar{\\rho}\\Psi\_{\\mathcal{V}}^{m-1}(M)
$$

$$
\\mathrm {O p} \_ {\\nu}: S ^ {m} \\left(^ {\\nu} T ^ {\*} M\\right)\\rightarrow \\Psi\_ {\\nu} ^ {m} (M)
$$

_whichmaps1totheidentityoperatorandwhichissurjectivemoduloaspace𝜌∞̄Ψ𝒱−∞_ (𝑀)
_ofresidualoperators;similarlyforweightedoperatorsandsymbols. Thespace_ Ψ𝒱 (𝑀) =
⋃ Ψ𝒱𝑚(𝑀) isagradedalgebraundercomposition, andtheprincipalsymbolmapis
𝑚∈ℝ
multiplicative; this generalizes also to ⋃ 𝜌−𝑙̄ Ψ𝒱𝑚(𝑀). The principal symbol of the
𝑚,𝑙∈ℝ
_commutatoroftwooperatorsisgivenbythePoissonbracketoftheirprincipalsymbols._

$$
\\bar {\\rho} ^ {\\infty} \\Psi\_ {\\mathcal {V}} ^ {- \\infty} (M)
$$

$$
\\Psi\_ {\\mathcal {V}} (M) =
\\bigcup\_{m\\in\\mathbb{R}}\\Psi\_{\\mathcal{V}}^m(M)
$$

$$
\\bigcup\_ {m, l \\in \\mathbb {R}} \\bar {\\rho} ^ {- l} \\Psi\_ {\\mathcal {V}} ^ {m} (M)
$$

SeeTheorem 3.10 forthecaseofdifferentialoperators,andDefinition 3.44 (basedon
Definitions 3.31 and 3.34)forthedefinitionof Ψ𝒱𝑚(𝑀) (andweightedversions 𝑤Ψ𝒱𝑚(𝑀)
thereof) and the principal symbol map. The algebra and symbolic properties of
(weighted versions of) Ψ𝒱 (𝑀) are the content of Theorem 3.52. We define 𝒱𝑇∗𝑀 as
avectorbundle _withdistinguishedtrivializations_ inDefinition 3.7; itisisomorphicto
𝑇∗𝑀 asasmoothvectorbundle(but,forgeneralscalings,notinthecategoryofvector
bundlesofboundedgeometry). Furthermore,

$$
\\Psi\_{\\mathcal{V}}^{m}(M)
$$

$$
w \\Psi\_ {\\mathcal {V}} ^ {m} (M)
$$

$$
\\Psi\_{\\mathcal{V}}(M)
$$

$$
^ {\\mathcal {V}} T ^ {\*} M
$$

$$
T ^ {\*} M
$$

(1) wedefineassociatedscalesof _weighted_ 𝒱- _Sobolevspaces_ (Definition 3.14)and
provetheboundednessof 𝒱-ps.d.o.sbetweenthem(Theorem 3.45);

$$
\\mathcal {V} - \\mathrm {p s}. \\mathrm {d}. \\mathrm {o}.
$$

(2) weprovetheFredholmpropertyofellipticoperatorswhen 𝒱 is _fullysymbolic,_
which means that 𝜌𝛼̄ tends to 0 as 𝛼 leaves every finite subset of 𝒜, i.e., as
𝑈𝛼 leaves every compact subset of 𝑀 (see Definition 3.27). This implies that
the principal symbol controls the mapping properties of an elliptic 𝒱-ps.d.o.
modulocompacterrors(seeTheorem 3.21 fortherelevantRellichcompactness
theorem);

$$
\\bar{\\rho}\_{\\alpha}
$$

$$
\\alpha
$$

$$
U \_ {\\alpha}
$$

(3) weintroducethe 𝒱- _wavefrontset_ (Definition 3.55);

(4) foroperatorsactingonsectionsof(𝔅- _)uniformvectorbundles,seeRemarks_ 3.13
and 3.47;

(5) wedefinealocallyconvextopologyon Ψ𝒱𝑚(𝑀) anditsweightedversionssuch
that Op𝒱 iscontinuous,compositionof 𝒱-ps.d.o.sisacontinuousbilinearoperation, and operator norms on weighted Sobolev spaces are bounded by
Ψ𝒱𝑚(𝑀)-seminorms;seeRemark 3.48.

$$
\\Psi\_ {\\mathcal {V}} ^ {m} (M)
$$

$$
\\mathrm {O p} \_ {\\nu}
$$

$$
\\Psi\_ {\\mathcal {V}} ^ {m} (M)
$$

* * *

_Remark_ 1.6(Liealgebrapropertiesof 𝒱). Wehave

(1.14)

$$
\\left\[\\mathcal{V},\\mathcal{V}\\right\]\\subseteq\\bar{\\rho}\\mathcal{V},
$$

which is typically stronger than the Lie algebra property \[𝒱, 𝒱\] ⊆ 𝒱. Indeed, (1.14)
followsfromalocalcoordinatecomputationusing(1.12). Thus,Theorem 1.5 justifies,
inconsiderablegenerality,theheuristicthatimprovedcommutationpropertiesofthe
Liealgebra 𝒱 implytheexistenceofanimprovedprincipalsymbol(1.13)fortheassociatedpseudodifferentialcalculus. Noteherethatfor 𝑃 ∈ Ψ𝒱𝑚(𝑀),theimageof σ𝒱𝑚(𝑃)
inthequotient
(𝑆𝑚/𝜌𝑆̄𝑚−1) / (𝑆𝑚−1/𝜌𝑆̄𝑚−1) = 𝑆𝑚/𝑆𝑚−1

$$
\[ \\mathcal {V}, \\mathcal {V} \] \\subseteq \\mathcal {V}.
$$

$$
P \\in \\Psi\_ {\\mathcal {V}} ^ {m} (M)
$$

$$
\\sigma\_{\\mathcal{V}}^{m}(P)
$$

$$
\\left(S^{m}/\\bar{\\rho}S^{m-1}\\right)/\\left(S^{m-1}/\\bar{\\rho}S^{m-1}\\right)=S^{m}/S^{m-1}
$$

isthe‘standard’principalsymbolof 𝑃 (whichistheonlyoneavailableinthebounded
geometrysetting);itcaptures 𝑃 modulo Ψ𝒱𝑚−1(𝑀),unliketherefinedprincipalsymbol
whichcaptures 𝑃 modulo 𝜌Ψ̄𝒱𝑚−1(𝑀).

$$
\\Psi\_ {\\mathcal {V}} ^ {m - 1} (M)
$$

$$
\\bar {\\rho} \\Psi\_ {\\mathcal {V}} ^ {m - 1} (M)
$$

Roughlyspeaking,elementsof Ψ𝒱𝑚(𝑀) aredefinedassumsover 𝛼 ∈ 𝒜 ofquantizationsinlocalchartswhichareoftheform Op𝛼(𝑎𝛼) = 𝑎𝛼(𝑥1, . . . , 𝑥𝑛, 𝜌𝛼,1𝐷1, . . . , 𝜌𝛼,𝑛𝐷𝑛)
forsymbols 𝑎𝛼 = 𝑎𝛼(𝑥, 𝜉) whichareuniformlyboundedinstandardsymbolclasseson
ℝ𝑛;thatis,

$$
\\Psi\_ {\\mathcal {V}} ^ {m} (M)
$$

$$
\\alpha\\in\\mathcal{A}
$$

$$
\\mathrm{Op} _{\\alpha}(a_{\\alpha})=a\_{\\alpha}(x^{1},\\ldots,x^{n},\\rho\_{\\alpha,1}D\_{1},\\ldots,\\rho\_{\\alpha,n}D\_{n})
$$

$$
a \_ {\\alpha} = a \_ {\\alpha} (x, \\xi)
$$

$$
\\mathbb{R}^n;
$$

$$
\\left(\\operatorname {O p} \_ {\\alpha} \\left(a \_ {\\alpha}\\right) u\\right) (x) = (2 \\pi) ^ {- n} \\int\_ {\\mathbb {R} ^ {n} \\times \\mathbb {R} ^ {n}} \\exp \\left(i \\sum\_ {j = 1} ^ {n} \\left(x ^ {j} - x ^ {\\prime j}\\right) \\frac {\\xi\_ {j}}{\\rho\_ {\\alpha , j}}\\right) a \_ {\\alpha} (x, \\xi) u \\left(x ^ {\\prime}\\right) \\mathrm {d} \\xi \\frac {\\mathrm {d} x ^ {\\prime 1}}{\\rho\_ {\\alpha , 1}} \\dots \\frac {\\mathrm {d} x ^ {\\prime n}}{\\rho\_ {\\alpha , n}}
$$

(omittingcutoffsin 𝑥 − 𝑥′ forbrevityhere). Suitable residualoperators mustbeadded
tocapturetheoff-diagonalbehaviorof 𝒱-ps.d.o.s. Thedefinitionofaworkableclassof
residualoperatorsturnsouttobesomewhatsubtle:wecharacterizethemthroughtheir
mapping properties (𝒱-smoothing, weight-improving, but 𝒲-regularity-preserving)
ratherthanthroughtheirSchwartzkernels.

$$
x - x ^ {\\prime}
$$

_Remark_ 1.7(Boundedgeometryps.d.o.s). Thesimplestexampleofascaledb.g.structureisgivenbyab.g.structuretogetherwiththescalings 𝜌𝛼,𝑖 = 1 forall 𝛼, 𝑖. Inthis
case,Theorem 1.5 recoverstheusualpropertiesofboundedgeometry(pseudo)differentialoperators\[Shu92\].

$$
\\rho\_ {\\alpha , i} = 1
$$

_Remark_ 1.8(Mixed 𝒱-𝒲-Sobolevspaces). ItmayhappenthatsolutionsofaPDE 𝑃𝑢 =
𝑓, where 𝑃 is a 𝒱-differential operator, have stronger regularity than what is immediately accessible using 𝒱-tools, namely regularity with respect to applications of elements of 𝒲 ⊋ 𝒱. Examples include the regularity at infinity of (Δ − 𝜆2)−1𝑓 on
asymptoticallyEuclideanspaces\[Mel94, §12\]oronasymptoticallyhyperbolicspaces
\[GZ03, Zwo16\](forcompactlysupported 𝑓,say),andtheregularityofwavesonasymptoticallydeSitter\[Vas10\],anti-deSitter\[Vas12\],andasymptoticallyflatandasymptoticallystationaryspacetimes\[Hin23a\]. Insuchinstances,itcanbeofinteresttobeable
towork 𝒱-microlocallybutonfunctionspaceswhichencodeadditionalintegerorder
𝒲-regularity. Suchmixedfunctionspaces 𝐻𝒱;𝒲 arediscussedinthepresentgeneral(𝑠;𝑘)
settinginDefinition 3.17. Theorem 3.45 showsthat 𝒱-ps.d.o.sdefineboundedmaps
between such mixed function spaces (with the 𝒲-regularity order 𝑘 being the same
fortheinputandoutputspaces). Intheliterature,proofsofthisstatementinspecial
cases required the introduction of an algebra of 𝒲-differential 𝒱-pseudodifferential
operators. This is not necessary in our approach. Instead, we check this directly for
quantizationsinlocalcoordinates;seetheproofofProposition 3.32.

$$
P u =
f,
$$

$$
(\\Delta - \\lambda^ {2}) ^ {- 1} f
$$

$$
\\mathcal {V} \\supsetneq \\mathcal {M}
$$

$$
H \_ {\\mathcal {V}; \\mathcal {W}} ^ {(s; k)}
$$

* * *

_Remark_ 1.9 (Microlocalization locus). Defining a suitable notion of elliptic sets and
(operator)wavefrontsets,andmoregenerallythelocus 𝔐 ofmicrolocalizationwhich
captures where the 𝒱-algebra is commutative to leading order, is rather delicate; for
example,ifin(1.13)theweight 𝜌̄ hasinfimumequalto 0,thenthe 𝒱-algebraiscommutativetoleadingorderat‘𝜌 = 0̄.’ Whileonecaneasilymakesenseofthisifacompactification of 𝑀 (or more precisely 𝒱𝑇∗𝑀) to a reasonable space, e.g., a manifold
withcorners, is specified(inwhich case {𝜌̄ = 0} maybeaboundary hypersurfaceor
a union of such), there typically exist many such compactifications. See §3.8. In ordertoavoidrequiringarbitrarychoices,wetakeanabstractapproachandworkwitha
universalcompactificationoftheuniformspace 𝑀 calledthe _uniform_ or _Samuelcompactification_ \[Sam48\],definedasthespectrumofthe\*-algebraofuniformlycontinuous and bounded functions on 𝑀; this maps onto every other compactification (see
Lemma 2.16). Thenthe _compact_ set 𝔐 consistsofpointsintheboundaryoftheuniform compactification of 𝒱𝑇∗𝑀 which lie at fiber infinity and/or where 𝜌̄ = 0; see
Definition 3.25. The compactness of 𝔐 is conceptually crucial, as local control of a
distributionneareachpointin 𝔐 automaticallygivesuniformcontrolmodulodistributionswithhigherregularityandmoredecay; see, e.g., Proposition 3.56(1). —The
pricetopayforworkingwithauniversalcompactificationisthat 𝔐 doesnothavean
explicitdescriptionandhasverylargecardinality. (Seealsothediscussionpreceding
Proposition 2.10.) We do not mean for 𝔐 to be used in any application; we only introduceitduetoitsuniversalandconvenienttopologicalproperties. Thereadermay
aswellthinkofaconcretecompactificationof 𝒱𝑇∗𝑀 toamanifoldwithboundaryor
cornersinsteadof 𝔐.

$$
\\bar{\\rho}
$$

$$
\`\`\\bar{\\rho}=0.''
$$

$$
^{v}T^{\*}M)
$$

$$
{\\bar {\\rho} = 0 }
$$

$$
^{v}T^{\*}M
$$

$$
\\bar {\\rho} = 0;
$$

$$
^{v}T^{\*}M
$$

Inordertocaptureparameter-dependentsettings,weintroduce:

**Definition 1.10** (Parameterized scaled bounded geometry structure). Let 𝑀 be a
smooth 𝑛-dimensional manifold, and let 𝑃 be a set. Then a _parameterized scaled_
_bounded geometry structure_ on (𝑀, 𝑃) is a collection {𝔅𝑝,×} of scaled bounded geometrystructures 𝔅𝑝,×= {(𝑈𝛼𝑝, 𝜙𝛼𝑝, 𝜌𝛼𝑝) ∶ 𝛼𝑝 ∈ 𝒜𝑝} on 𝑀 foreach 𝑝 ∈ 𝑃 suchthatthe
∞
quantities 𝐴 andthe 𝒞 boundsontransitionfunctionsinDefinition 1.2 aswellasthe
constants 𝐶𝛾 in (1.11) are uniform also in 𝑝 ∈ 𝑃. We define parameterized bounded
_geometrystructures_ analogously.

$$
{\\mathfrak {B} \_ {p, \\times} }
$$

$$
\\mathfrak{A} _{p,x}=\\left{\\left(U_{\\alpha\_{p}},\\phi\_{\\alpha\_{p}},\\rho\_{\\alpha\_{p}}\\right):\\alpha\_{p}\\in\\mathcal{A}\_{p}\\right}
$$

$$
p\\in P
$$

$$
\\mathcal{C}^{\\infty}
$$

$$
C\_{\\gamma}
$$

$$
p \\in P
$$

This includes scaled b.g. structures as the special case when 𝑃 is a singleton set.
Furthermore,itincludessemiclassicalboundedgeometrysettingswhen 𝑃 = (0, 1\]ℎ if
all 𝔅ℎ,×feature the same b.g. structure {(𝑈𝛼, 𝜙𝛼)}, and the scalings are 𝜌𝛼,𝑖= ℎ for
ℎ
ℎ ∈ (0, 1\].

$$
P = (0, 1 \] \_ {h}
$$

$$
\\left{\\left(U \_ {\\alpha}, \\phi\_ {\\alpha}\\right) \\right}
$$

$$
\\mathfrak {B} \_ {h, \\times}
$$

$$
\\rho\_ {\\alpha\_ {h}, i} = h
$$

$$
h \\in (0, 1 \]
$$

The generalization of Theorem 1.5 for parameterized scaled b.g. structures, discussedin§3.7,assertstheexistenceofanalgebra Ψ𝒱 (𝑀) of 𝒱-pseudodifferentialoperatorswiththeusualproperties(principalsymbolcalculus,boundednessonweighted
Sobolevspaces). Thekeypointisthatsuchoperatorsare _families_

$$
\\Psi\_{\\mathcal{V}}(M)
$$

$$
\\left(A \_ {p}\\right) \_ {p \\in P} \\in \\Psi\_ {\\mathcal {V}} (M)
$$

ofoperators 𝐴𝑝 ∈ Ψ𝒱𝑝(𝑀) whicharequantizationsofsymbolson 𝒱𝑝𝑇∗𝑀 obeyinguniform (in the parameter 𝑝 ∈ 𝑃) bounds; here 𝒱𝑝 is the operator Lie algebra associatedwith 𝔅𝑝,×. Similarly,therelevantSobolevspacesare 𝑝-dependentfunctionspaces
(corresponding to the scaled b.g. structure 𝔅𝑝,×), and the boundedness of ps.d.o.s is

$$
A \_ {p} \\in \\Psi\_ {\\mathcal {V} \_ {p}} (M)
$$

$$
v \_ {p} T ^ {\*} M
$$

$$
p\\in P)
$$

$$
\\mathcal{V}\_{p}
$$

$$
\\mathfrak {B} \_ {p, \\times}
$$

$$
\\mathfrak {B} \_ {p, \\times})
$$ understood as _uniform_ (in 𝑝) boundedness. In the semiclassical bounded geometry
setting,thisrecoverstoalargeextentthedefinitionofBahuaud–Guenther–Isenberg–
Mazzeo\[BGIM22,§4\]ofsemiclassicaloperatorsonmanifoldswithboundedgeometry;
themaindifferenceisthatouroperatorsdonotfeatureregularityintheparameter ℎ.

Thefollowingfurthertopicsareaddressedin§4:

(1) §4.1:operatorsandspacescorrespondingtocertainphasespaceweights,which
forexampleallowsustorecoverVasy’ssecondmicrolocalb-scatteringalgebra
\[Vas21a\];

(2) §4.2: variable regularity (and decay, when inf𝛼 𝜌𝛼̄ = 0) orders, with important applications in scattering theory on asymptotically conic spaces \[Mel94,\
Vas18\];

$$
\\inf \_ {\\alpha} \\bar {\\rho} \_ {\\alpha} = 0)
$$

(3) §4.3: theinteractionofcertaintranslation-invariantscaledb.g.structuresand
the Fourier transform, leading for instance to generalizations of the Mellin
transformonb-Sobolevspaces\[Mel93\],\[Vas13,§3.1\]ortheFouriertransform
on3b-Sobolevspaces\[Hin23b,§4.4\];

∞
(4) §4.4: whenthereexistsasubspaceof 𝒲 whichspans 𝒲 over 𝒞uni,𝔅(𝑀) and
which contains 𝒱 as an ideal, one can sharpen the class of 𝒱-ps.d.o.s
slightly. This improvement is important in some applications (see, e.g.,
\[Hin24a,§2.5.4\]).

$$
\\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M)
$$

1.4.1. _Operators on Euclidean space revisited._ We return to the setting of §1.3.1 and
𝑛
wishtorealizeoperatorssuchas 𝐿 = Δℝ𝑛 + 1 and 𝐿 = ∑ 𝑔𝑖𝑗(𝑥)𝐷𝑥𝑖 𝐷𝑥𝑗 \+ 1 (inthe
𝑖,𝑗=1
notation of (1.7)) as elements of Diff2𝒱(ℝ𝑛) for a suitable scaled b.g. structure which
capturestheslowlyvaryingnatureofthecoefficientsof 𝐿 oneverlargercollectionsof
theunitcells(1.5). Thus,wewanttheelementsof 𝒱 tohaveuniformlyboundedlengths
whenexpressedintermsof 𝜕𝑥1,..., 𝜕𝑥𝑛,andcoefficientswhichareslowlyvaryingon
sphericalshells 𝑅 < \|𝑥\| < 2𝑅 for 𝑅 ≥ 1.7 AsdiscussedpriortoDefinition 1.4,weshall
thusstartwithab.g.structureon ℝ𝑛 forwhich,roughlyspeaking,unitcellscentered
at points with distance 𝑅 to the origin are cubes with side lengths 𝑅/2 (these being
diffeomorphic to (−2, 2)𝑛, unlike the shell {𝑅 < \|𝑥\| < 2𝑅}); and all scalings will be
equalto 1/𝑅.

$$
L = \\Delta\_ {\\mathbb {R} ^ {n}} + 1
$$

$$
L = \\sum\_ {i, j = 1} ^ {n} g ^ {i j} (x) D \_ {x ^ {i}} D \_ {x ^ {j}} + 1
$$

$$
\\operatorname {D i f f} \_ {\\mathcal {V}} ^ {2} \\left(\\mathbb {R} ^ {n}\\right)
$$

$$
\\partial\_ {x ^ {1}}, \\dots , \\partial\_ {x ^ {n}}
$$

$$
R < \| x \| < 2 R
$$

$$
R\\geq1.^{7}
$$

$$
\\mathbb{R}^n
$$

$$
(-2,2)^{n}
$$

$$
\\left{R<\|x\|<2R\\right}
$$

Thedetailsareasfollows. Wecover ℝ
and,for 𝑗 = 1,..., 𝑛 and 𝑘 ∈ ℕ0

𝑛
,

bytheset 𝑈0

≔ (−4, 4)𝑛 with 𝜙0(𝑥) = 𝑥/2

$$
\\mathbb{R}^n
$$

$$
U \_ {0} := (- 4, 4) ^ {n}
$$

$$
\\phi\_ {0} (x) = x / 2
$$

$$
k\\in\\mathbb{N}\_0
$$

$$
U \_ {j, k, \\pm} := \\left{x \\in \\mathbb {R} ^ {n}: \\pm x ^ {j} \\in (2 ^ {k - 2}, 2 ^ {k + 2}), \\frac {x ^ {l}}{x ^ {j}} \\in (- 4, 4) \\forall l \\neq j \\right},
$$

(1.15a)

$$
\\phi\_{j,k,\\pm}(x):=\\Bigl(\\pm2^{-k}x^{j},\\frac{x^{1}}{x^{j}},\\ldots,\\frac{x^{j}}{x^{j}},\\ldots,\\frac{x^{n}}{x^{j}}\\Bigr)\\in({\\frac{1}{4}},4) _{X^{1}}\\times(-4,4)_{(X^{2},\\ldots,X^{n})}^{n-1};
$$

here the hat denotes the omission of a term. (The index set for this b.g. structure is
𝒜 = {0} ⊔ ({1, . . . , 𝑛} × ℕ0 × {+, −}).) Ifwefurthermap (41, 4),resp. (−4, 4) to (−2, 2) via
𝑧 ↦ 16𝑧−34,resp. 𝑧 ↦ 𝑧/2 (whichweshallnotdofornotationalsimplicity),weobtain
15
ab.g.structure 𝔅 = {(𝑈𝛼, 𝜙𝛼)} on ℝ𝑛,andwiththeweights

$$
\\mathcal{A}={0}\\sqcup({1,\\ldots,n}\\times\\mathbb{N}\_0\\times{+,-}).
$$

$$
(\\frac {1}{4}, 4)
$$

$$
z \\mapsto \\frac {1 6 z - 3 4}{1 5}
$$

$$
\\mathfrak {B} = \\left{\\left(U \_ {\\alpha}, \\phi\_ {\\alpha}\\right) \\right}
$$

(1.15b)

$$
\\mathbb{R}^n
$$

$$
\\rho\_{0,i}=1,\\quad\\rho\_{\\left(j,k,\\pm\\right),i}=2^{-k}\\quad\\left(\\forall i\\right)
$$

(∀ 𝑖)

7 ∞ 𝑛 𝑛
For a smooth function 𝑢 ∈ 𝒞 (ℝ), we mean by this that for every 𝛼 ∈ ℕ0, there exists an
𝑅-independent constant 𝐶 < ∞ such that sup \|(𝑅𝜕)𝛼𝑢\| < 𝐶 for all 𝑅 ≥ 1; equivalently,
𝑅≤\|𝑥\|≤2𝑅 𝑥
sup \|⟨𝑥⟩\|𝛼\|𝜕𝛼𝑢\| < ∞. Notethat(1.7)issimplyaweightedversionofthis.
𝑥∈ℝ𝑛 𝑥

$$
u \\in \\mathcal {C} ^ {\\infty} (\\mathbb {R} ^ {n})
$$

$$
\\alpha \\in \\mathbb {N} \_ {0} ^ {n},
$$

$$
C < \\infty
$$

$$
\\sup \_ {R \\leq \| x \| \\leq 2 R} \| (R \\partial\_ {x}) ^ {\\alpha} u \| < C
$$

$$
R\ \\geq\ 1;
$$

$$
\\sup \_ {x \\in \\mathbb {R} ^ {n}} \| \\langle x \\rangle^ {\| \\alpha \|} \\partial\_ {x} ^ {\\alpha} u \| < \\infty
$$

* * *

U1,1,− U0 U1,1,+

Figure 1.4. Illustration of some unit cells for the b.g. structure(1.15a)aredrawninred. (Nottoscale,anddrawnsoastoavoid
overlaps.) The cuboids of side lengths 𝜌𝛼,𝑖 contained in them are
drawninblue. Allbluecuboidsarecomparableinsizetoastandard
unitsquare,correspondingtotheoperatorLiealgebrabeingspanned
bystandardcoordinatevectorfieldswith 𝒲-regularcoefficients.

$$
\\rho\_{\\alpha,i}
$$

a scaled b.g. structure. (Note that since the scales 𝜌𝛼,𝑖 are independent of 𝑖, condition (1.11) follows directly from Definition 1.2(3).) See Figure 1.4. Note that \|𝑥𝑗\| ∼
⟨𝑥⟩ ∼ 2𝑘 on 𝑈𝑗,𝑘,±,andthus

$$
\\rho\_{\\alpha,i}
$$

$$
\\langle x \\rangle \\sim 2 ^ {k}
$$

$$
\| x ^ {j} \| \\sim
$$

$$
U \_ {j, k, \\pm}
$$

(1.16)

$$
\\phi\_{j,k,\\pm}^{ _}(\\partial\_{X^{1}})=\\pm2^{k}\\Big(\\partial\_{x^{j}}+\\sum\_{l=2}^{n}X^{l}\\partial\_{x^{l}}\\Big),\\qquad\\phi\_{j,k,\\pm}^{_}(\\partial\_{X^{l}})=x^{j}\\partial\_{x^{l}}\\quad(l\\geq2)
$$

areequivalentto ⟨𝑥⟩𝜕𝑥𝑖, 1 ≤ 𝑖 ≤ 𝑛,inthateithersetofvectorfieldscanbeexpressedas
alinearcombinationoftheotherwithuniformlyboundedsmooth(withrespectto 𝔅)
coefficients. Thus,thecoefficientLiealgebrais

$$
\\langle x \\rangle \\partial\_ {x ^ {i}}, 1 \\leq i \\leq n
$$

(1.17)

$$
\\mathcal{W}=\\left{\\sum\_{i=1}^{n}a^{i}(x)\\langle x\\rangle\\partial\_{x^{i}}:\\forall\\beta,i;\\exists C\_{\\beta,i};\\mathrm{s.t.};\|\\partial\_{x}^{\\beta}a^{i}\|\\leq C\_{\\beta,i}\\langle x\\rangle^{-\|\\beta\|};\\forall x\\in\\mathbb{R}^{n}\\right}.
$$

Rescalingthevectorfieldsin(1.16)by 2−𝑘 givesthecoordinatevectorfieldson ℝ𝑛 (up
toequivalenceasabove),andthustheoperatorLiealgebrais

$$
2 ^ {- k}
$$

$$
\\mathbb{R}^n
$$

$$
\\mathcal{V}=\\left{\\sum\_{i=1}^{n}a^{i}(x)\\partial\_{x^{i}}:\\forall\\beta,i;\\exists C\_{\\beta,i};\\mathrm{s.t.};\|\\partial\_{x}^{\\beta}a^{i}\|\\leq C\_{\\beta,i}\\langle x\\rangle^{-\|\\beta\|};\\forall x\\in\\mathbb{R}^{n}\\right}.
$$

Weights, i.e., powers of 𝜌, are powers of̄ ⟨𝑥⟩
principalsymbolofanelementof Ψ𝒱𝑚(ℝ𝑛

−1. According to Theorem 1.5 then, the
) liesinthequotientspace

$$
\\bar{\\rho},
$$

$$
\\langle x \\rangle^ {- 1}
$$

$$
\\Psi\_{\\mathcal{V}}^{m}(\\mathbb{R}^{n})
$$

$$
S^{m}(^{v}T^{ _}\\mathbb{R}^{n})/\\langle x\\rangle^{-1}S^{m-1}(^{v}T^{_}\\mathbb{R}^{n}).
$$

(ThedifferentialversionofthisisthecontentofTheorem 1.1.) FortheshiftedLaplacian 𝐿 = Δ + 1 ∈ Diff2𝒱(ℝ𝑛),itisgivenby (𝑥, 𝜉) ↦ \|𝜉\|2 \+ 1 (wherewewritecovectors
𝑛
as ∑ 𝜉𝑗 d𝑥𝑗). Thisiselliptic(i.e.,invertible)inthisquotientspace. The 𝒱-principal
𝑗=1
symbols (𝑥, 𝜉) ↦ \|𝜉\|2 of Δ or (𝑥, 𝜉) ↦ \|𝜉\|2 − 1 of Δ − 1 ontheotherhandarenotelliptic.

$$
L = \\Delta + 1 \\in \\operatorname {D i f f} \_ {\\nu} ^ {2} \\left(\\mathbb {R} ^ {n}\\right)
$$

$$
(x, \\xi) \\mapsto \| \\xi \| ^ {2} + 1
$$

$$
\\sum\_ {j = 1} ^ {n} \\xi\_ {j} \\mathrm {d} x ^ {j})
$$

$$
(x, \\xi) \\mapsto \| \\xi \| ^ {2}
$$

$$
\\Delta
$$

$$
(x,\\xi)\\mapsto\|\\xi\|^2-1
$$

$$
\\Delta - 1
$$

Finally,thelargeoperatorLiealgebrais

(1.18)

$$
\\mathcal {V} ^ {\\prime} = \\left{\\sum\_ {i = 1} ^ {n} a ^ {i} (x) \\partial\_ {x ^ {i}}: \\forall \\beta , i \\exists C \_ {\\beta , i} \\mathrm {s . t .} \| \\partial\_ {x} ^ {\\beta} a ^ {i} \| \\leq C \_ {\\beta , i} \\forall x \\in \\mathbb {R} ^ {n} \\right}.
$$

* * *

Figure 1.5. Some unit cells for the b.g. structure for semiclassical
operatorswithsmoothcoefficientsinred,andcubesofsidelengths ℎ
inblue. Ontheleft: ℎ = 21. Ontheright: ℎ = 81.

$$
h = \\frac {1}{2}
$$

$$
h = \\frac {1}{8}
$$

This is thus the Lie algebra of uniformly bounded vector fields on ℝ𝑛 corresponding
to the b.g. structure (1.5). This explains the sense in which Diff𝒱(ℝ𝑛) comprises all
𝒱′-differentialoperatorswith 𝒲-regularcoefficients.

$$
\\mathbb{R}^n
$$

$$
\\operatorname {D i f f} \_ {\\mathcal {V}} \\left(\\mathbb {R} ^ {n}\\right)
$$

$$
\\mathcal{V}'
$$

_Remark_ 1.11 (Other terminology). In the language of \[Mel93, Mel94\], 𝒲, resp. 𝒱 in
thisexampleisthespaceofb-,resp.scatteringvectorfieldsontheradialcompactification ℝ𝑛 ≔ ℝ𝑛 ⊔ (\[0, ∞)𝜌 × 𝕊𝑛−1)/ ∼, 0 ≠ 𝑥 = 𝑟𝜔 ∼ (𝑟−1, 𝜔),withconormalcoefficients.\
Thatis, 𝒲 = 𝒱b(ℝ𝑛) ⊗𝒞∞ 𝑛𝒜(ℝ𝑛) and 𝒱 = 𝒱sc(ℝ𝑛) ⊗𝒞∞ 𝑛𝒜(ℝ𝑛),where 𝒜(ℝ𝑛)\
(ℝ) (ℝ)\
∞\
isthespaceof 𝐿-conormalfunctions(inpresentterminology: 𝒲-regularfunctions).\
Furthermore, Ψ𝒱𝑚(ℝ𝑛) isthespaceofscatteringps.d.o.soforder 𝑚 withconormalcoefficients. (Thiscoincideswiththedefinitionof Ψ𝑚,0(ℝ𝑛) in\[Vas18\];weuseherethefact\
∞ −∞\
thatthespace 𝜌̄Ψ𝒱 (ℝ𝑛) ofresidualps.d.o.sconsistsofalloperatorswhoseSchwartz\
kernelsareSchwartz.)\
\
$$\
\\mathcal{V}\
$$\
\
$$\
\\overline {{\\mathbb {R} ^ {n}}} := \\mathbb {R} ^ {n} \\sqcup (\[ 0, \\infty) \_ {\\rho} \\times \\mathbb {S} ^ {n - 1}) / \\sim , 0 \\neq x = r \\omega \\sim (r ^ {- 1}, \\omega)\
$$\
\
$$\
\\mathcal {W} = \\mathcal {V} \_ {\\mathrm {b}} \\left(\\overline {{\\mathbb {R} ^ {n}}}\\right) \\otimes\_ {\\mathcal {C} ^ {\\infty} \\left(\\overline {{\\mathbb {R} ^ {n}}}\\right)} \\mathcal {A} \\left(\\overline {{\\mathbb {R} ^ {n}}}\\right)\
$$\
\
$$\
\\mathcal {V} = \\mathcal {V} \_ {\\mathrm {s c}} \\left(\\overline {{\\mathbb {R} ^ {n}}}\\right) \\otimes\_ {\\mathcal {C} ^ {\\infty} \\left(\\overline {{\\mathbb {R} ^ {n}}}\\right)} \\mathcal {A} \\left(\\overline {{\\mathbb {R} ^ {n}}}\\right)\
$$\
\
$$\
\\mathcal {A} \\left(\\overline {{\\mathbb {R} ^ {n}}}\\right)\
$$\
\
$$\
L^{\\infty}\
$$\
\
$$\
\\mathcal{W}.\
$$\
\
$$\
\\Psi\_{\\mathcal{V}}^{m}(\\mathbb{R}^{n})\
$$\
\
$$\
\\Psi^ {m, 0} \\left(\\mathbb {R} ^ {n}\\right)\
$$\
\
$$\
\\bar {\\rho} ^ {\\infty} \\Psi\_ {\\mathcal {V}} ^ {- \\infty} \\left(\\mathbb {R} ^ {n}\\right)\
$$\
\
1.4.2. _Semiclassicaloperatorsrevisited._ Consideragainthesettingin§1.3.2. Forsimplicity, weconsider 𝑀 = ℝ𝑛. Weset 𝑃 = (0, 1\] fortheparameterspace. Wewishto\
considersemiclassicaloperators(builtfrom ℎ𝜕𝑥)whosecoefficientsareslowlyvarying\
on unit cubes in 𝑥 (i.e., uniformly bounded with all 𝑥-derivatives). Thus, for ℎ ∈ 𝑃,\
wedefinethescaledboundedgeometrystructure 𝔅ℎ,×usingthe ℎ-independentcharts\
𝑈𝑗 = (−2, 2)𝑛 \+ 𝑗, 𝑗 ∈ (21 ℤ)𝑛, 𝜙𝑗(𝑥) = 𝑥 − 𝑗,and 𝑗-independentscalings 𝜌ℎ,1 =⋯=\
𝜌ℎ,𝑛 = ℎ. SeeFigure 1.5. Then\
\
$$\
P = (0, 1 \]
$$

$$
M = \\mathbb {R} ^ {n}
$$

$$
h \\partial\_ {x})
$$

$$
h \\in P
$$

$$
\\mathfrak {B} \_ {h, \\times}
$$

$$
U\_{j}=(-2,2)^{n}+j,;j\\in(\\frac{1}{2}\\mathbb{Z})^{n},;\\phi\_{j}(x)=x-j
$$

$$
\\rho\_ {h, 1} = \\dots =
\\rho\_ {h, n} = h
$$

$$
\\begin{array}{l} \\mathcal {W} = \\left{\\sum\_ {i = 1} ^ {n} a ^ {i} (h, x) \\partial\_ {x ^ {i}}: \\forall \\beta , i \\exists C \_ {\\beta , i} \\mathrm {s . t .} \| \\partial\_ {x} ^ {\\beta} a ^ {i} (h, x) \| \\leq C \_ {\\beta , i} \\forall h \\in (0, 1 \], x \\in \\mathbb {R} ^ {n} \\right}, \ \\mathcal {V} = \\left{\\sum\_ {i = 1} ^ {n} a ^ {i} (h, x) h \\partial\_ {x ^ {i}}: \\forall \\beta , i \\exists C \_ {\\beta , i} \\mathrm {s . t .} \| \\partial\_ {x} ^ {\\beta} a ^ {i} (h, x) \| \\leq C \_ {\\beta , i} \\forall h \\in (0, 1 \], x \\in \\mathbb {R} ^ {n} \\right}. \ \\end{array}
$$

ThelargeoperatorLiealgebrais

$$
\\mathcal {V} ^ {\\prime} = \\left{\\sum\_ {i = 1} ^ {n} a ^ {i} (h, x) h \\partial\_ {x ^ {i}}: \\forall \\beta , i \\exists C \_ {\\beta , i} \\mathrm {s . t .} \| \\left(h \\partial\_ {x}\\right) ^ {\\beta} a ^ {i} (h, x) \| \\leq C \_ {\\beta , i} \\forall h \\in (0, 1 \], x \\in \\mathbb {R} ^ {n} \\right}.
$$

Thus, 𝒱-differentialoperatorscanberegardedas 𝒱′-differentialoperatorswhosecoefficientsareslowlyvaryingonunitcubesin 𝑥 (ratherthanmerelyoncubesin 𝑥 with
sidelengths ∼ ℎ).

$$
\\mathcal{V}'
$$

$$
\\sim h)
$$

Ascalingweightisgivenby 𝜌 = ℎ̄. Theprincipalsymbolmapon Ψ𝒱𝑚(ℝ𝑛) thustakes
valuesin 𝑆𝑚(𝒱𝑇∗ℝ𝑛)/ℎ𝑆𝑚−1(𝒱𝑇∗ℝ𝑛) wherewewrite 𝑆𝑚(𝒱𝑇∗ℝ𝑛) forthespaceofall

$$
\\bar {\\rho} = h
$$

$$
\\Psi\_ {\\mathcal {V}} ^ {m} \\left(\\mathbb {R} ^ {n}\\right)
$$

$$
S ^ {m} \\left(^ {\\mathcal {V}} T ^ { _} \\mathbb {R} ^ {n}\\right) / h S ^ {m - 1} \\left(^ {\\mathcal {V}} T ^ {_} \\mathbb {R} ^ {n}\\right)
$$

$$
S ^ {m} \\left(\\mathcal {V} T ^ {\*} \\mathbb {R} ^ {n}\\right)
$$ functions 𝑎 = 𝑎(ℎ, 𝑥, 𝜉) obeyinguniformbounds

$$
a = a (h, x, \\xi)
$$

$$
\|\\partial\_{x}^{\\alpha}\\partial\_{\\xi}^{\\beta}a(h,x,\\xi)\|\\leq C\_{\\alpha\\beta}\\langle\\xi\\rangle^{m}\\quad\\forall h\\in P,x\\in\\mathbb{R}^{n},\\xi\\in\\mathbb{R}^{n},\\quad\\forall\\alpha,\\beta\\in\\mathbb{N}\_{0}^{n}.
$$

Forexample,theprincipalsymbol \|𝜉\|2 \+ 1 of ℎ2Δℝ𝑛 \+ 1 iselliptic,butthatof ℎ2Δℝ𝑛 − 1
isnot.

$$
\|\\xi\|^{2}+1
$$

$$
h ^ {2} \\Delta\_ {\\mathbb {R} ^ {n}} + 1
$$

$$
h ^ {2} \\Delta\_ {\\mathbb {R} ^ {n}} - 1
$$

1.4.3. _Ananisotropicexample._ Weconsiderasymptoticallyhyperbolicspacesandwish
toencodetheconormalityoftheoutputoftheresolventon‘nice’inputs(cf.Remark 1.8).
Forsimplicity,letusworkontheupperhalfspace 𝑀 = (0, ∞)𝑥 × ℝ𝑦 (withfocusonthe
region 𝑥 < 1);thespectralfamilyofinterestis (𝑥𝐷𝑥)2 \+ (𝑥𝐷𝑦)2 − 𝜆 (orageneralization
thereof),andtheresolventisitsinverseonsuitablefunctionspaces(dependingonthe
valueof 𝜆 ∈ ℂ). Astheb.g.structure,wetake

$$
M = (0, \\infty) \_ {x} \\times \\mathbb {R} \_ {v}
$$

$$
x < 1)
$$

$$
(x D \_ {x}) ^ {2} + (x D \_ {y}) ^ {2} - \\lambda
$$

$$
\\lambda \\in \\mathbb {C})
$$

$$
U \_ {j, k} := \\left(2 ^ {- j - 2}, 2 ^ {- j + 2}\\right) \_ {x} \\times (k - 2, k + 2) \_ {y}, \\quad U \_ {j, k} ^ {\\prime}: = (j, j + 4) \_ {x} \\times (k - 2, k + 2) \_ {y}
$$

for 𝑗 ∈ ℕ0, 𝑘 ∈ ℤ;wedefinethescaling

$$
j \\in \\mathbb {N} \_ {0}, k \\in \\mathbb {Z}
$$

$$
\\rho\_ {(j, k), 1} = 1, \\quad \\rho\_ {(j, k), 2} = 2 ^ {- j}, \\quad \\rho\_ {(j, k), i} ^ {\\prime} = 1 \\quad (i = 1, 2).
$$

ThecoefficientLiealgebra 𝒲 (restrictedto 𝑥 < 1)thusconsistsofb-vectorfields(linear
combinationsof 𝑥𝜕𝑥, 𝜕𝑦)withconormalcoefficients(regularitywithrespecttob-vector
fields), while 𝒱 consists of 0-vector fields \[MM87\] (linear combinations of 𝑥𝜕𝑥, 𝑥𝜕𝑦)
withconormalcoefficients.

$$
x < 1)
$$

$$
x\\partial\_{x},\\partial\_{y})
$$

$$
x \\partial\_ {x}, x \\partial\_ {y})
$$

1.4.4. _Furtherexamples._ Wedemonstratetheversatilityof(parameterized)scaledb.g.
structuresbygivingalistofexamplescomplementingthosediscussedin§§1.4.1–1.4.3.
Intheseexamples,weshallbesomewhatimpreciseinthatweshallonlywritedownthe
distinguishedchartsandscalingsintheregionsofinterestintheinteriors 𝑀 = 𝑀̄∘ of
variousmanifolds 𝑀̄ withboundariesorcorners,ratherthanprovidingfullb.g.structuresontheentiretyof 𝑀. Fornotationalclarity,weshalloccasionallywrite 𝜌𝛼,𝑥 = 𝜌𝛼,𝑖
when 𝑥 isthesymbolforthe 𝑖-thlocalcoordinatefunction.

$$
M = \\bar {M} ^ {\\circ}
$$

$$
\\rho\_ {\\alpha , x} = \\rho\_ {\\alpha , i}
$$

(1) _b-Algebra on manifolds with boundary,_ introduced in \[Mel81, MM83, Mel93\].
Here 𝑀̄ isamanifoldwithboundary;weonlyconsiderthelocalmodelneara
boundarypoint, so 𝑀̄ = \[0, 1)𝑥 × ℝ𝑦𝑛−1. The b-vector fields are 𝑥𝜕𝑥, 𝜕𝑦ℓ, with\
coefficientswhichwerequiretobeconormal. Thus,weset\
\
$$\
\\bar {M} = \[ 0, 1) \_ {x} \\times \\mathbb {R} \_ {y} ^ {n - 1}\
$$\
\
$$\
x \\partial\_ {x}, \\partial\_ {y ^ {\\ell}}\
$$\
\
(1.19)\
\
$$\
\\boldsymbol{U} _{j,k}:=(2^{-j-2},2^{-j+2})_{x}\\times(k+(-4,4)^{n-1})\_{y},\\qquad\\mathbb{N}\\ni j\\geq2,;k\\in\\mathbb{Z}^{n},\
$$\
\
andthescalingsareall 1. (Thisboundedgeometryperspectiveontheb-algebra\
isofcoursenotnew;see,e.g.,\[Maz91, ALN07\].) Thisadmitsastraightforward\
generalizationtomanifoldswithcorners, solocally 𝑀̄ = \[0, 1)𝑞 × ℝ𝑛−𝑞 with\
unitcells\
\
$$\
\\bar {M} = \[ 0, 1) ^ {q} \\times \\mathbb {R} ^ {n - q}\
$$\
\
(1.20)\
\
$$\
U\_{j\_{1},\\cdots,j\_{q},k}=(2^{-j\_{1}-2},2^{-j\_{1}+2}) _{x^{1}}\\times\\cdots\\times(2^{-j_{q}-2},2^{-j\_{q}+2}) _{x^{q}}\\times(k+(-4,4)^{n-q})_{y},\
$$\
\
where (𝑗1, . . . , 𝑗𝑞) ∈ ℤ𝑞\
\
and 𝑘 ∈ ℤ𝑛−𝑞.\
\
$$\
\\left(j \_ {1}, \\dots , j \_ {q}\\right) \\in \\mathbb {Z} ^ {q}\
$$\
\
$$\
k \\in \\mathbb {Z} ^ {n - q}\
$$\
\
(2) _Scatteringalgebraonmanifoldswithboundary,introducedin\[Mel94\]forgeo_-\
metric scattering theory on (generalizations of) asymptotically conic manifolds. Here 𝑀̄ isamanifoldwithboundary;weonlyconsiderthelocalmodel\
near a boundary point, so 𝑀̄ = \[0, 1)𝑥 × ℝ𝑦𝑛−1. The vector fields are 𝑥2𝜕𝑥,\
𝑥𝜕𝑦ℓ,withcoefficientswhichwerequiretobeconormal. Thus,weusetheunit\
\
$$\
\\bar {M} = \[ 0, 1) \_ {x} \\times \\mathbb {R} \_ {y} ^ {n - 1}\
$$\
\
$$\
x ^ {2} \\partial\_ {x}\
$$\
\
$$\
x\\partial\_{y^{\\ell}}\
$$ cells (1.19) with scalings 𝜌(𝑗,𝑘),𝑖 = 2−𝑗. Applied to the radial compactification of ℝ𝑛, this generalizes the example in §1.4.1 (cf. Remark 1.11): writing\
𝑧 = (𝑧1, . . . , 𝑧𝑛) forlinearcoordinateson ℝ𝑛 andworkingintheregionwhere\
12𝑧𝑛\
𝑧1 \> max (\|𝑧2\|, . . . , \|𝑧𝑛\|),take 𝑥 =1and 𝑦 = (𝑧𝑧1, . . . , 1). Thentheunitcells\
𝑧 𝑧\
in(1.15a)(with 𝑧 replacing 𝑥 there)areessentiallythesameas(1.19),andthe\
scalingsagreeaswell.\
\
$$\
\\rho\_ {(j, k), i} = 2 ^ {- j}\
$$\
\
$$\
z=(z^1,\\ldots,z^n)\
$$\
\
$$\
\\mathbb{R}^n\
$$\
\
$$\
(\|z^{2}\|,\\ldots,\|z^{n}\|)\
$$\
\
$$\
z ^ {1} >\
$$\
\
$$\
x = \\frac {1}{z ^ {1}}\
$$\
\
$$\
y = \\left(\\frac {z ^ {2}}{z ^ {1}}, \\dots , \\frac {z ^ {n}}{z ^ {1}}\\right)\
$$\
\
(3) Semiclassicalscatteringalgebraon ℝ𝑛,usedforhighenergyresolventestimates\
inasymptoticallyEuclideanscattering\[VZ00\]. On ℝ𝑛 withtheb.g.structure\
(1.15a), we only modify the scaling (1.15b) to depend on the parameter ℎ ∈\
(0, 1\] via 𝜌ℎ,0,𝑖 = ℎ and 𝜌ℎ,(𝑗,𝑘,±),𝑖= ℎ2−𝑘. Principal symbols of semiclassicalscatteringps.d.o.s(withcoefficientswhichareuniformlyboundedtogether\
withallderivativesalong ⟨𝑥⟩𝜕𝑥)in Ψ𝒱𝑚(ℝ𝑛) arethusequivalenceclassesin\
\
$$\
\\mathbb{R}^n\
$$\
\
$$\
\\mathbb{R}^n\
$$\
\
$$\
h \\in\
$$\
\
$$\
\\rho\_{h,0,i}=h\
$$\
\
$$\
\\rho\_ {h, (j, k, \\pm), i} = h 2 ^ {- k}\
$$\
\
$$\
\\Psi\_ {\\mathcal {V}} ^ {m} \\left(\\mathbb {R} ^ {n}\\right)\
$$\
\
$$\
\\langle x \\rangle \\partial\_ {x})\
$$\
\
$$\
S ^ {m} / h \\langle x \\rangle^ {- 1} S ^ {m - 1} \\left(\\mathcal {V} T ^ {\*} \\mathbb {R} ^ {n}\\right),\
$$\
\
similarlyforweightedoperators. Thesemiclassicalversionofthealgebrain (2)\
canbedefinedsimilarly.\
\
(4) _Edge algebra_ \[Maz91\], already briefly discussed from the bounded geometry\
perspectiveintheproofof\[Maz91,Corollary(3.23)\]. Thelocalmodelis 𝑀̄ =\
𝑌 𝑍\
\[0, 1)𝑥 × ℝ𝑦𝑛 × ℝ𝑛𝑧 withthebasic edgevectorfields being 𝑥𝜕𝑥, 𝑥𝜕𝑦ℓ, 𝜕𝑧𝑚. Ifone\
wishestoworkwithedge-regularcoefficients,onetakesasunitcells\
\
$$\
\\bar {M} =\
\[ 0, 1) \_ {x} \\times \\mathbb {R} \_ {y} ^ {n \_ {Y}} \\times \\mathbb {R} \_ {z} ^ {n \_ {Z}}\
$$\
\
$$\
x\\partial\_{x},x\\partial\_{y^{\\ell}},\\partial\_{z^{m}}\
$$\
\
$$\
(2 ^ {- j - 2}, 2 ^ {- j + 2}) \_ {x} \\times (2 ^ {- j} (k + (- 4, 4) ^ {n \_ {Y}})) \_ {y} \\times (k ^ {\\prime} + (- 4, 4) ^ {n \_ {Z}}) \_ {z},\
$$\
\
where 2 ≤ 𝑗 ∈ ℕ, 𝑘 ∈ ℤ\
If one requires edge operators with\
(2−𝑗−2, 2−𝑗+2)𝑥×(𝑘+(−4, 4)𝑛𝑌\
𝜌(𝑗,𝑘,𝑘′),𝑧𝑚 = 1, 𝜌(𝑗,𝑘,𝑘′),𝑦ℓ = 2\
\
𝑛𝑌, 𝑘′ ∈\
)𝑦×(𝑘′−𝑗.\
\
ℤ𝑛𝑍, and all scalings are equal to 1.\
_b-regular_ coefficients, one instead takes\
+(−4, 4)𝑛𝑍)𝑧 andthescalings 𝜌(𝑗,𝑘,𝑘′),𝑥=\
\
$$\
2\\leq j\\in\\mathbb{N},k\\in\\mathbb{Z}^{n\_Y},k'\\in\\mathbb{Z}^{n\_Z}\
$$\
\
$$\
(2 ^ {- j - 2}, 2 ^ {- j + 2}) \_ {x} \\times (k + (- 4, 4) ^ {n \_ {Y}}) \_ {y} \\times \\left(k ^ {\\prime} + (- 4, 4) ^ {n \_ {Z}}\\right) \_ {z}\
$$\
\
$$\
\\rho\_ {(j, k, k ^ {\\prime})}, x =\
\\rho\_{(j,k,k'),z^m}=1,\\rho\_{(j,k,k'),y^\\ell}=2^{-j}\
$$\
\
(5) 𝜙-(or _fibered cusp_) _algebra_ onmanifoldswith fiberedboundary \[MM99\]. As\
𝑌\
inthecaseoftheedgealgebra,thelocalmodelis 𝑀̄ = \[0, 1)𝑥 × ℝ𝑦𝑛 × ℝ𝑛𝑧𝑍,but\
thebasic 𝜙-vectorfieldsare 𝑥2𝜕𝑥, 𝑥𝜕𝑦ℓ, 𝜕𝑧𝑚. For 𝜙-regularcoefficients,onecan\
thustakeasunitcells\
\
$$\
\\bar{M}=\[0,1)\_x\\times\\mathbb{R}\_y^{n\_Y}\\times\\mathbb{R}\_z^{n\_Z}\
$$\
\
$$\
x^{2}\\partial\_{x},x\\partial\_{y^{\\ell}},\\partial\_{z^{m}}\
$$\
\
$$\
\\left(\\frac {1}{j - 2}, \\frac {1}{j + 2}\\right) \_ {x} \\times \\left(j ^ {- 1} (k + (- 4, 4) ^ {n \_ {Y}})\\right) \_ {y} \\times \\left(k ^ {\\prime} + (- 4, 4) ^ {n \_ {Z}}\\right) \_ {z},\
$$\
\
where 3 ≤ 𝑗 ∈ ℕ, 𝑘 ∈ ℤ𝑛𝑌, 𝑘′ ∈ ℤ𝑛𝑍\
b-regular coefficients, one instead takes (2\
(𝑘′ \+ (−4, 4)𝑛𝑍)𝑧 andthescalings 𝜌(𝑗,𝑘,𝑘′\
\
, and all scalings are equal to 1. For\
−𝑗−2, 2−𝑗+2)𝑥 × (𝑘 \+ (−4, 4)𝑛𝑌)𝑦 ×\
= 𝜌(𝑗,𝑘,𝑘′),𝑦ℓ = 2−𝑗, 𝜌(𝑗,𝑘,𝑘′),𝑧𝑚 = 1.\
\
$$\
3\\leq j\\in\\mathbb{N},k\\in\\mathbb{Z}^{n\_Y},k'\\in\\mathbb{Z}^{n\_Z}\
$$\
\
$$\
\\left(k ^ {\\prime} + (- 4, 4) ^ {n z}\\right) \_ {z}\
$$\
\
$$\
(2^{-j-2},2^{-j+2}) _{x}\\times(k+(-4,4)^{n_{Y}}) _{y}\\times_\
_\\rho_{(j,k,k^{\\prime}),x}=\\rho\_{(j,k,k^{\\prime}),y^{\\ell}}=2^{-j},\\rho\_{(j,k,k^{\\prime}),z^{m}}=1.\
$$\
\
),𝑥\
(6) _1_-Cuspalgebra,introducedforinverseproblemsforgeodesicX-raytransforms\
on asymptotically conic spaces \[VZ22\]. On 𝑀̄ = \[0, 1)𝑥 × ℝ𝑦𝑛−1, 1-cusp vector fields are spanned by 𝑥3𝜕𝑥, 𝑥𝜕𝑦ℓ, with conormal coefficients. This correspondstousingthesets 𝑈𝑗,𝑘 from(1.19)andthescalings 𝜌(𝑗,𝑘),𝑥 = (2−𝑗)2 and\
𝜌(𝑗,𝑘),𝑦ℓ = 2−𝑗. Principal symbols of weighted 1-cusp ps.d.o.s in 𝑥−ℓΨ𝒱𝑚 are\
thus elements \[𝑎\] ∈ 𝑥−𝑙𝑆𝑚/𝑥−𝑙+1𝑆𝑚−1 (cf. \[VZ22, Proposition 1.5\]), where\
𝑎 ∈ 𝑆𝑚 meansthat 𝑎 = 𝑎(𝑥, 𝑦, 𝜉1c, 𝜂1c),withcovectorswrittenas 𝜉1c 𝑥d𝑥3 +𝜂1cd𝑦,\
𝑥\
isasymboloforder 𝑚 in (𝜉1c, 𝜂1c) withconormalregularityin (𝑥, 𝑦). —The\
_semiclassicalfoliation1_-cuspalgebraisaparameterizedversionofthis,withthe\
1\
scalingforthevalue ℎ ∈ (0, 1\] givenby 𝜌ℎ,(𝑗,𝑘),𝑥= ℎ(2−𝑗)2, 𝜌ℎ,(𝑗,𝑘),𝑦ℓ = ℎ22−𝑗;\
\
$$\
\\bar {M} = \[ 0, 1) \_ {x} \\times \\mathbb {R} \_ {y} ^ {n - 1}\
$$\
\
$$\
x^{3}\\partial\_{x},x\\partial\_{y^{\\ell}}\
$$\
\
$$\
\\rho\_ {(j, k), x} = \\left(2 ^ {- j}\\right) ^ {2}\
$$\
\
$$\
U \_ {j, k}\
$$\
\
$$\
\\rho\_{(j,k),y^{\\ell}}=2^{-j}\
$$\
\
$$\
x^{-\\ell}\\Psi\_{\\mathcal{V}}^{m}\
$$\
\
$$\
\[a\]\\in x^{-l}S^m/x^{-l+1}S^{m-1}\
$$\
\
$$\
a \\in S ^ {m}\
$$\
\
$$\
a = a \\left(x, y, \\xi\_ {1 \\mathrm {c}}, \\eta\_ {1 \\mathrm {c}}\\right)\
$$\
\
$$\
\\xi\_ {1 \\mathrm {c}} \\frac {\\mathrm {d} x}{x ^ {3}} + \\eta\_ {1 \\mathrm {c}} \\frac {\\mathrm {d} y}{x}\
$$\
\
$$\
(\\xi\_{1\\mathrm{c}},\\eta\_{1\\mathrm{c}})\
$$\
\
$$\
h \\in (0, 1 \]\
$$\
\
$$\
\\rho\_{h,(j,k),x}=h(2^{-j})^{2},\\rho\_{h,(j,k),y^{\\ell}}=h^{\\frac{1}{2}}2^{-j};\
$$ theprincipalsymbolnowcapturesleadingorderbehavioralsomodulo 𝒪(ℎ21)\
as ℎ ↘ 0.\
\
$$\
\\mathcal {O} \\left(h ^ {\\frac {1}{2}}\\right)\
$$\
\
$$\
h \\searrow 0.\
$$\
\
(7) Scattering-b-transition algebra, which first appeared under the name Ψ𝑘 in\
\[GH08\] with a full calculus, and which under the name Ψsc-b was used as a\
tool in \[Hin\], in both cases for the purpose of uniform analysis of resolvents\
onasymptoticallyEuclideanorconicspacesnearzeroenergy. Workingnear\
spatialinfinity,thelocalmodelis \[0, 1)𝜌 × ℝ𝑛−1𝜔 (where 𝜌 isaninverseradius),\
andthe(spectral)parameteris 𝜎 ∈ \[0, 1\];theb.g.structureis,independentlyof\
𝜎,theb-structure 𝑈𝑗,𝑘 = (2−𝑗−2, 2−𝑗+2)𝜌 × (𝑘 \+ (−4, 4)𝑛−1)𝜔 where ℕ ∋ 𝑗 ≥ 2,\
𝑘 ∈ ℤ𝑛−1,andthescalingswhichgiverisetothedesiredscattering-b-transition\
𝜌 𝜌 2−𝑗𝜌\
vectorfields 𝜍+𝜌𝜌𝜕𝜌, 𝜍+𝜌 𝜕𝜔𝑚 are 𝜌𝜍,(𝑗,𝑘),𝑖=−𝑗∼ 𝜍+𝜌. Theprincipalsym𝜍+2\
𝜌\
bolthuscapturesoperatorsalsotoleadingorderas ↘ 0,cf.\[GH08,Propo𝜍+𝜌\
sition2.13\]and\[Hin23b,§2.4\].\
\
$$\
\\Psi\_{k}\
$$\
\
$$\
\\Psi\_ {\\mathrm {s c - b}}\
$$\
\
$$\
\\left\[0,1\\right) _{\\rho}\\times\\mathbb{R}_{\\omega}^{n-1}\
$$\
\
$$\
\\rho\
$$\
\
$$\
\\sigma \\in \[ 0, 1 \]\
$$\
\
$$\
U\_{j,k}=(2^{-j-2},2^{-j+2}) _{\\rho}\\times(k+(-4,4)^{n-1})_{\\omega}\
$$\
\
$$\
k \\in \\mathbb {Z} ^ {n - 1}\
$$\
\
$$\
\\mathbb{N}\\ni j\\geq2\
$$\
\
$$\
\\frac {\\rho}{\\sigma + \\rho} \\rho \\partial\_ {\\rho}, \\frac {\\rho}{\\sigma + \\rho} \\partial\_ {\\omega m}\
$$\
\
$$\
\\rho\_{\\sigma,(j,k),i}=\\frac{2^{-j}}{\\sigma+2^{-j}}\\sim\\frac{\\rho}{\\sigma+\\rho}\
$$\
\
$$\
\\frac {\\rho}{\\sigma + \\rho} \\searrow 0\
$$\
\
(8) _Semiclassical foliation algebra,_ utilized for the inversion of ray transforms\
\[Vas20\]. Thelocalmodelis 𝑀 = ℝ𝑛 = ℝ𝑥 × ℝ𝑦𝑛−1 withparameterspace 𝑃 =\
(0, 1\]ℎ,unitcells(correspondingtouniformsmoothness) 𝑈ℎ,𝑗 ≔ 𝑗 \+ (−4, 4)𝑛,\
1\
𝑗 ∈ ℤ𝑛,andscalings 𝜌ℎ,𝑗,𝑥 = ℎ, 𝜌ℎ,𝑗,𝑦ℓ = ℎ2. TheoperatorLiealgebraisthus\
1\
spannedoverthespaceofuniformlysmoothfunctionsby ℎ𝜕𝑥, ℎ2𝜕𝑦ℓ. Theprincipal symbol now also captures the leading order behavior modulo 𝒪(ℎ21) as\
ℎ ↘ 0,recoveringtheresultsin\[Vas20,§2\]. —The _semiclassicalscatteringfoliationalgebra_ \[Vas20\]isanamalgamationofthiswiththescatteringalgebra,\
sotheunitcellsare(1.19)foreach ℎ,butthescalingsare 𝜌ℎ,(𝑗,𝑘),𝑥= ℎ2−𝑗 and\
1\
𝜌ℎ,(𝑗,𝑘),𝑦ℓ = ℎ22−𝑗.\
\
$$\
M = \\mathbb {R} ^ {n} = \\mathbb {R} \_ {x} \\times \\mathbb {R} \_ {y} ^ {n - 1}\
$$\
\
$$\
P=\
\\left(0,1\\right\]\_{h}\
$$\
\
$$\
U \_ {h, j} := j + (- 4, 4) ^ {n}\
$$\
\
$$\
j\\in\\mathbb{Z}^n\
$$\
\
$$\
\\rho\_ {h, j, x} = h, \\rho\_ {h, j, y ^ {\\ell}} = h ^ {\\frac {1}{2}}\
$$\
\
$$\
h\\partial\_{x},h^{\\frac{1}{2}}\\partial\_{y^{\\ell}}\
$$\
\
$$\
h \\searrow 0,\
$$\
\
$$\
\\mathcal {O} \\left(h ^ {\\frac {1}{2}}\\right)\
$$\
\
$$\
\\rho\_ {h, (j, k), x} = h 2 ^ {- j}\
$$\
\
$$\
\\rho\_ {h, (j, k), y ^ {\\epsilon}} = h ^ {\\frac {1}{2}} 2 ^ {- j}\
$$\
\
(9) _00_-Algebra,forsharplylocalizedgluing\[Hin24b, Maz\]following\[CD03, Del12\],\
with0-regularcoefficients. On 𝑀̄ = \[0, 1)𝑥 × ℝ𝑦𝑛−1,wetake\
\
$$\
\\bar {M} = \[ 0, 1) \_ {x} \\times \\mathbb {R} \_ {y} ^ {n - 1}\
$$\
\
$$\
U\_{j,k}=(2^{-j-2},2^{-j+2})\_x\\times{\|y-2^{-jk}\|<2^{-j+2}}\
$$\
\
for ℕ ∋ 𝑗 ≥ 2 and 𝑘 ∈ ℤ𝑛−1 (which is the b.g. structure for 0-vector fields\
𝑥𝜕𝑥, 𝑥𝜕𝑦ℓ)andthescalings 𝜌(𝑗,𝑘),𝑖 = 2−𝑗 forall 𝑖. TheoperatorLiealgebrais\
thusspannedby 𝑥2𝜕𝑥, 𝑥2𝜕𝑦ℓ overthespaceoffunctions 𝑎(𝑥, 𝑦) whichareuniformlyboundedtogetherwithallderivativesalong 𝑥𝜕𝑥, 𝑥𝜕𝑦ℓ. (Thereference\
onlyconsiders00-operatorswithsmoothcoefficientson 𝑀̄ explicitly;however,\
the proof of \[Hin24b, Proposition 2.7\] does use localizers to 0-unit cells.) In\
addition to the standard principal symbol, there is now also a commutative\
_boundary principal symbol_ capturing leading order behavior as 𝑥 ↘ 0. Both\
arecapturedsimultaneouslyby(1.13).\
\
$$\
\\mathbb {N} \\ni j \\geq 2\
$$\
\
$$\
k\\in\\mathbb{Z}^{n-1}\
$$\
\
$$\
x\\partial\_{x},x\\partial\_{y^{\\ell}})\
$$\
\
$$\
\\rho\_ {(j, k), i} = 2 ^ {- j}\
$$\
\
$$\
x ^ {2} \\partial\_ {x}, x ^ {2} \\partial\_ {y ^ {\\ell}}\
$$\
\
$$\
a(x,y)\
$$\
\
$$\
x \\partial\_ {x}, x \\partial\_ {y ^ {\\ell}}\
$$\
\
$$\
x\\searrow0\
$$\
\
(10) _Double-edge scattering (desc) algebra,_ introduced for the detailed microlocal\
andasymptoticanalysisofmassivewavesonasymptoticallyMinkowskispacetimes\[Sus23\],with\[LM01\]asapartialprecursor. Thelocalmodelneartheintersectionofspacelikeandnullinfinityis 𝑀̄ = \[0, 1)𝜌 × \[0, 1)𝑥 × ℝ𝑛−2𝜔 where\
0 𝐼\
𝑛 isthespacetimedimension,anddesc-vectorfieldsarespannedby 𝜌20𝑥𝐼𝜕𝜌0,\
𝜌0𝑥𝐼2𝜕𝑥𝐼, 𝜌0𝑥𝐼2𝜕𝜔ℓ. If we choose to work with b-regular coefficients, the unit\
cellsare\
\
$$\
\\bar {M} = \[ 0, 1) \_ {\\rho\_ {0}} \\times \[ 0, 1) \_ {x \_ {I}} \\times \\mathbb {R} \_ {\\omega} ^ {n - 2}\
$$\
\
$$\
\\rho\_{0}^{2}x\_{I}\\partial\_{\\rho\_{0}}\
$$\
\
$$\
\\rho\_{0}x\_{I}^{2}\\partial\_{x\_{I}},\\rho\_{0}x\_{I}^{2}\\partial\_{\\omega^{\\ell}}\
$$\
\
$$\
U \_ {j, k, l} = \\left(2 ^ {- j - 2}, 2 ^ {- j + 2}\\right) \_ {\\rho\_ {0}} \\times \\left(2 ^ {- k - 2}, 2 ^ {- k + 2}\\right) \_ {x \_ {I}} \\times \\left(l + (- 4, 4) ^ {n - 2}\\right),\
$$ where ℕ ∋ 𝑗, 𝑘 ≥ 2 and 𝑙 ∈ ℤ𝑛−2,withscalings 𝜌(𝑗,𝑘,𝑙),𝜌= 𝜌(𝑗,𝑘,𝑙),𝑥= 2−𝑗2−𝑘\
0 𝐼\
and 𝜌(𝑗,𝑘,𝑙),𝜔𝑚 = 2−𝑗2−2𝑘. Thisgivesafullysymbolicalgebra,withtheprincipalsymbolcapturingleadingorderbehavioralsoat 𝜌0 = 0 and 𝑥𝐼 = 0\. (Edgeb-regular coefficients would suffice for this purpose.) — The _edge-b-algebra,_\
utilizedfortheanalysisofmasslesswavesin\[HV23\],canberecoveredusingthe\
sameunitcellsbutwithscalings 𝜌(𝑗,𝑘,𝑙),𝜌= 𝜌(𝑗,𝑘,𝑙),𝑥= 1, 𝜌(𝑗,𝑘,𝑙),𝜔𝑚 = 2−𝑘. In\
0 𝐼\
thatpaper,regularitywithrespecttob-vectorfields(whichinthissetupcomprisethecoefficientLiealgebra 𝒲)iscapturedrelativetomicrolocaledge-bregularity(cf.thediscussionofmixedfunctionspacesin§1.4.3).\
\
$$\
l\\in\\mathbb{Z}^{n-2}\
$$\
\
$$\
\\rho\_ {(j, k, l), \\rho\_ {0}} = \\rho\_ {(j, k, l), x \_ {I}} = 2 ^ {- j} 2 ^ {- k}\
$$\
\
$$\
\\rho\_ {(j, k, l), \\omega^ {m}} = 2 ^ {- j} 2 ^ {- 2 k}\
$$\
\
$$\
\\rho\_ {0} = 0\
$$\
\
$$\
x \_ {I} = 0.\
$$\
\
$$\
\\rho\_{(j,k,l),\\rho\_{0}}=\\rho\_{(j,k,l),x\_{I}}=1,\\rho\_{(j,k,l),\\omega^{m}}=2^{-k}\
$$\
\
(11) _3b_-Algebra,definedin\[Hin23b\]andusedin\[Hin23a\]inthestudyofwaveson\
asymptotically stationary and asymptotically flat spacetimes. We only focus\
ontheset 1 ≤ 𝑟 ≲ 𝑡 (whichinthenotationof\[Hin23b,Definition3.1\]isthe\
intersectionof ℝ𝑛 withaneighborhoodofthecornerof 𝒯 ∩ 𝒟)inthemanifold\
(1, ∞)𝑡×(1, ∞)𝑟×𝕊𝑛−2;thevectorfieldsare 𝑟𝜕𝑡, 𝑟𝜕𝑟, 𝜕𝜔𝑚 (vectorfieldson 𝕊𝑛−2),\
andwerequireb-regularity(onthe3b-singlespace)forthecoefficients,which\
meansregularityunder 𝑡𝜕𝑡, 𝑟𝜕𝑟, 𝜕𝜔𝑚. Asunitcells,wethustake\
\
$$\
1 \\leq r \\lesssim t\
$$\
\
$$\
\\mathbb {R} ^ {n}\
$$\
\
$$\
\\mathcal {T} \\cap \\mathcal {D})\
$$\
\
$$\
(1, \\infty) \_ {t} \\times (1, \\infty) \_ {r} \\times \\mathbb {S} ^ {n - 2}\
$$\
\
$$\
r \\partial\_ {t}, r \\partial\_ {r}, \\partial\_ {\\omega m}\
$$\
\
$$\
\\mathbb {S} ^ {n - 2})\
$$\
\
$$\
t \\partial\_ {t}, r \\partial\_ {r}, \\partial\_ {\\omega^ {m}}\
$$\
\
(1.21)\
\
$$\
U \_ {j, k, l} = \\left(2 ^ {j - 2}, 2 ^ {j + 2}\\right) \_ {t} \\times \\left(2 ^ {k - 2}, 2 ^ {k + 2}\\right) \_ {r} \\times \\left(l + (- 4, 4) ^ {n - 2}\\right) \_ {\\omega},\
$$\
\
where 𝑗, 𝑘 ∈ ℕ, 1 ≤ 𝑘 ≤ 𝑗, and 𝑙 ∈ ℤ𝑛−2; and the scalings are 𝜌(𝑗,𝑘,𝑙),𝑡=\
2−𝑗+𝑘, 𝜌(𝑗,𝑘,𝑙),𝑟= 𝜌(𝑗,𝑘,𝑙),𝜔𝑚 = 1\. Mixedspacescapturingb-regularityrelative\
tomicrolocal3b-regularityareusedin\[Hin23a,§§2.2.2and5\].\
\
$$\
j, k \\in \\mathbb {N}, 1 \\leq k \\leq j\
$$\
\
$$\
\\rho\_{(j,k,l),t}=\
l\\in\\mathbb{Z}^{n-2};\
$$\
\
$$\
2^{-j+k},\\rho\_{(j,k,l),r}=\\rho\_{(j,k,l),\\omega^m}=1\
$$\
\
(12) _Semiclassicalconealgebra,definedin_ [Hin22](https://www.ams.org/journals/cams/2026-06-03/S2692-3688-2026-00058-6/includingalargecalculus) and\
usedasatoolin\[Hin24c\]tostudythesemiclassicalpropagationofsingularities\
throughconicsingularitiesofgeometricoranalytic(e.g.,inversesquaresingularities)character. Thelocalmodelis \[0, 1)𝑟 × ℝ𝑛−1𝜔,withparameter ℎ ∈ (0, 1\],\
ℎ ℎ\
andthebasicsemiclassicalconevectorfieldsare ℎ+𝑟 𝑟𝜕𝑟, ℎ+𝑟 𝜕𝜔𝑚. Wetakethe\
coefficientstobeuniformlyconormal(i.e.,regularitywithrespectto 𝑟𝜕𝑟, 𝜕𝜔𝑚),\
andcorrespondinglytheunitcellsare 𝑈𝑗,𝑘 = (2−𝑗−2, 2−𝑗+2)𝑟×(𝑘+(−4, 4)𝑛−1)𝜔\
for ℕ ∋ 𝑗 ≥ 2, 𝑘 ∈ ℤ𝑛−1 as in (1.19), independently of ℎ; the scalings are\
ℎ ℎ ℎ ℎ\
𝜌ℎ,(𝑗,𝑘),𝑖=−𝑗∼ (or equivalently 1 when 2−𝑗 ∼ 𝑟 ≤ ℎ, and−𝑗∼\
ℎ+2 ℎ+𝑟 2 𝑟\
otherwise). Theprincipalsymbolinthisalgebracapturesoperatorstoleading\
ℎ\
orderalsoas ↘ 0;thisrecoversthecorrespondingresultin\[Hin24c,§3.2\]\
ℎ+𝑟\
(whengeneralizedtovariableordersettings,cf.§4.2).\
\
$$\
\[ 0, 1) \_ {r} \\times \\mathbb {R} \_ {\\omega} ^ {n - 1}\
$$\
\
$$\
h \\in (0, 1 \]\
$$\
\
$$\
\\frac{h}{h+r}r\\partial\_r,\\frac{h}{h+r}\\partial\_{\\omega^m}\
$$\
\
$$\
r \\partial\_ {r}, \\partial\_ {\\omega^ {m}})\
$$\
\
$$\
U\_{j,k}=(2^{-j-2},2^{-j+2}) _r\\times(k+(-4,4)^{n-1})_\\omega\
$$\
\
$$\
\\mathbb {N} \\ni j \\geq 2, k \\in \\mathbb {Z} ^ {n - 1}\
$$\
\
$$\
\\rho\_{h,(j,k),i}=\\frac{h}{h+2^{-j}}\\sim\\frac{h}{h+r}\
$$\
\
$$\
2^{-j}\\sim r\\leq h\
$$\
\
$$\
\\frac {h}{2 ^ {- j}} \\sim \\frac {h}{r}\
$$\
\
$$\
\\frac {h}{h + r} \\searrow 0;\
$$\
\
Thislistisnotexhaustive:otheralgebraswhichTheorem 1.5 coversare,forinstance,\
the 𝐚-algebra introduced in \[GH09a, GH14\] for spectral theory on manifolds whose\
boundaries are total spaces of iterated fibrations (this generalizes examples (2), (5),\
and (6) above); the _q_-and _Q-algebras_ introduced in \[HX22, Hin24b, Hin\] for certain\
singulargluingproblems,andthecloselyrelated _surgeryalgebra_ \[McD90, MM95\];the\
3-bodyscattering(and,moregenerally, 𝑁-bodyscattering)algebrasintroducedbyVasy\
\[Vas00, Vas01\];andtheleC-algebradefinedbySussman\[Sus22\]tostudyscatteringby\
attractiveCoulomb-typepotentialsatsmallnonnegativeenergies.\
\
_Remark_ 1.12 (Relationships of norms). In settings which, in the above descriptions,\
arise from Lie algebras on manifolds with corners, it often happens that the associated Sobolev norms localize to neighborhoods of suitable boundary hypersurfaces to\
be equivalent to ‘simpler’ Sobolev norms. For example, the scattering-b-transition\
Sobolev norm (see (7)) of a function with support in 𝜌 ≳ 𝜎 is uniformly (as 𝜎 ↘ 0)\
\
$$\
\\rho \\gtrsim \\sigma\
$$\
\
$$\
\\sigma \\searrow 0)\
$$ equivalenttoitsb-Sobolevnorm. Thisisthecontentof\[Hin23b,Proposition2.21(2)\];\
and it also follows directly from the bounded geometry perspective since in such regions, the scattering-b-transition unit cells are the same as the b-unit cells and their\
scalingsareessentially 1.Inthesamefashion,werecover\[Hin23b,Proposition2.21(1)\],\
[Hin24c,Corollary3.7](https://www.ams.org/journals/cams/2026-06-03/S2692-3688-2026-00058-6/inthesemiclassicalconesetting "12"),andfurthersimilarresults.\
\
Thereareseveralimportantps.d.o.algebraswhich _cannot_ bedefinedusingscaled\
b.g.structures. Theseincludecertainsecondmicrolocalalgebraswhosesymbolsdonot\
lieinthe 𝑆𝜌,𝛿 symbolclassesofHörmander\[Hör71,Definition1.1.1\]with 𝜌 = 1−𝛿 and\
𝛿 ∈ \[0, 21),forexamplethesemiclassicalsecondmicrolocalcalculusdefinedin\[SZ99\]\
for the study of resonances for scattering by convex obstacles, and the refinement of\
thecuspcalculusdefinedbyJia\[Jia22\]toreduceregularitylossesatnormallyhyperbolictrapping. Wealsodonotrecovertheparaboliccalculususedin\[GRGH22\]forthe\
Fredholmanalysisofthetime-dependentSchrödingerequation(seealso\[Las77\]),or\
calculi on certain Lie groups\[BFKG12\]. Exceptin this final example, one mayhoweverentertaintheideaofdevelopingmodifiednotionsofscalingwhichguaranteethat\
coordinatetransformationsacrossunitcellspreservetherelevantlocalstructures(e.g.,\
the parabolic scaling in the fibers of the cotangent bundle). Another setting which\
ourconstructiondoesnotaddressinasatisfactorywayisthatofperiodicoperatorson\
Euclideanspace,e.g., Δ + 𝑉 where 𝑉 isaperiodicpotential;theirtreatmentrequires\
ratherdifferentanalytictools.\
\
$$\
S \_ {\\rho , \\delta}\
$$\
\
$$\
\\rho = 1 - \\delta\
$$\
\
$$\
\\delta \\in \[ 0, \\frac {1}{2})\
$$\
\
$$\
\\Delta + V\
$$\
\
1.5. **RelationwithLiealgebrasonmanifoldswithcorners.** Almostallexamples\
givenin§1.4.4 wereoriginallyintroducedfromageometricsingularanalysispointof\
view: thestartingpointisaLiealgebra 𝒱 ofvectorfieldsonamanifoldwithcorners 𝑀̄\
whichonewishestomicrolocalize.8 FollowingMelrose,spacesof 𝒱-pseudodifferential\
operatorsweredefinedviaadescriptionoftheirSchwartzkernelsasdistributionsona\
suitableresolution(iteratedblow-up\[Mel96\]) 𝑀̄𝒱2 (the 𝒱-doublespace)of 𝑀̄2 = 𝑀 ×̄ 𝑀̄\
which are conormal to the lift diag𝒱 ⊂ 𝑀̄𝒱2 of the diagonal diag ⊂ 𝑀̄2. To show\
𝑀̄\
thatthespaceofsuchoperatorsdefinesanalgebra,oneconstructsa 𝒱- _triplespace_ 𝑀̄𝒱3\
withthepropertythatthethreenaturalprojectionmapsdownto 𝑀̄𝒱2 are _b-fibrations;_\
the composition formula then follows from pullback and pushforward theorems for\
conormaldistributions\[Mel92\].\
\
$$\
\\bar{M}\_{\\mathcal{V}}^{2}\
$$\
\
$$\
\\bar {M} ^ {2} = \\bar {M} \\times \\bar {M}\
$$\
\
$$\
\\operatorname {d i a g} \_ {\\mathcal {V}} \\subset \\bar {M} \_ {\\mathcal {V}} ^ {2}\
$$\
\
$$\
g\_{\\bar{M}}\\subset\\bar{M}^2\
$$\
\
$$\
\\bar{M}\_{\\mathcal{V}}^{3}\
$$\
\
$$\
\\bar {M} \_ {\\mathcal {V}} ^ {2}\
$$\
\
Thusfar,thereisnogeneralpurposemethodwhich,givenaLiealgebra 𝒱,produces\
thecorrectdouble(letalonetriple)spaces;seehowever\[KR23, Mel23\]. Inthosecases\
whereadoublespacehasbeenwrittendown,theps.d.o.algebra Ψ𝒱 (𝑀) givenbyTheorem 1.5, _inthecasethatallscalingsareequalto_ 1 (orboundedawayfrom 0),canbe\
characterized(exceptforadifferenceinthenotionsofregularityofthecoefficientsof\
operators)toconsistofthoseoperatorswhoseSchwartzkernelshavesupportinacollar\
neighborhoodof diag𝒱;thisissometimescalledthe verysmall 𝒱-calculus/algebra.\
\
$$\
\\Psi\_{\\mathcal{V}}(M)\
$$\
\
When 𝒱 isa _Liestructureatinfinity_ \[ALN04\]onacompactmanifoldwithcorners\
𝑀̄, i.e., a Lie subalgebra 𝒱 ⊂ 𝒱b(𝑀)̄ whose elements span every tangent space over\
\
$$\
\\mathcal {V} \\subset \\mathcal {V} \_ {\\mathrm {b}} (\\bar {M})\
$$\
\
8Thus,whileacentralaimofthepresentpaperistoprovidegeneral-purposetoolsforanalysisonsingular\
spacesinthecontextofMelrose’sprogram\[Mel90\]ongeometricmicrolocalanalysis,ourimplementationis\
decidedlynongeometric,asitsidestepsmanifoldswithcornersandgeometriccompactificationsaltogether.\
\
* * *\
\
theinterior 𝑀 = 𝑀̄∘,thenbyaresultofBui\[Bui22\],theinjectivityradiusofeveryRiemannian 𝒱-metricispositive,andthus 𝒱 inducesaboundedgeometrystructureon 𝑀.\
Inturn,thisstructuregivesrisetoanassociatedalgebra Ψ𝒱,uni(𝑀) ofuniformps.d.o.s\
\[Shu92\]. Furthermore, Ammann–Lauter–Nistor \[ALN07\] construct a very small 𝒱calculus by quantizing symbols which are _smooth_ down to 𝜕𝑀̄; let us denote their\
ps.d.o.algebraby Ψ𝒱,ALN(𝑀)̄ here.9 Thus,itissolelytheregularityofthecoefficients\
oftheps.d.o.s(i.e.,theregularityoftheunderlyingsymbolsinthebasevariables)down\
to 𝜕𝑀̄ whichdistinguishestheps.d.o.algebra Ψ𝒱,ALN(𝑀)̄ (whichworkswithsmooth\
coefficientson 𝑀̄)fromtheuniformps.d.o.algebra Ψ𝒱,uni(𝑀) (whichuses 𝒱-regular\
coefficients on 𝑀 = 𝑀̄∘) constructed in \[Shu92\] (or in the present paper when all\
scalingsequal 1). Whilethecompositionoftwops.d.o.sin Ψ𝒱,ALN(𝑀)̄ producesauniformps.d.o.(simplybecause Ψ𝒱,uni(𝑀) ⊃ Ψ𝒱,ALN(𝑀)̄ isanalgebra),itisnotclearthat\
the composition should have smooth coefficients down to 𝜕𝑀̄; this is the advance of\
\[ALN07\].\
\
$$\
M = \\bar {M} ^ {\\circ}\
$$\
\
$$\
\\Psi\_{\\mathcal{V},\\mathrm{uni}}(M)\
$$\
\
$$\
\\Psi\_ {\\mathcal {V}, \\mathrm {A L N}} (\\bar {M})\
$$\
\
$$\
\\Psi\_ {\\mathcal {V}, \\mathrm {A L N}} (\\bar {M})\
$$\
\
$$\
\\Psi\_{\\mathcal{V},\\mathrm{uni}}(M)\
$$\
\
$$\
M;=;\\bar{M}^{\\circ})\
$$\
\
$$\
\\Psi\_ {\\mathcal {V}, \\mathrm {A L N}} (\\bar {M})\
$$\
\
$$\
\\Psi\_{v,\\mathrm{uni}}(M)\\supset\\Psi\_{v,\\mathrm{ALN}}(\\bar{M})\
$$\
\
$$\
\\partial \\bar {M}\
$$\
\
Insettings(suchastheoneconsideredin§1.4.1)wheretheoperatorLiealgebrais\
equal to the Lie structure at infinity10 𝒱 but the coefficient Lie algebra 𝒲 is strictly\
smaller,i.e., 𝒲 ⊊ 𝒱—whichhappensifandonlyif inf𝛼 min𝑖=1,. . .,𝑛𝜌𝛼,𝑖 = 0,i.e.,the\
scalingisnontrivial—ourps.d.o.algebra Ψ𝒱 (𝑀) stillcontains Ψ𝒱,ALN(𝑀)̄,buttherelationshipismorecomplex. Firstly,thecoefficientsofelementsof Ψ𝒱 (𝑀) have,atbest,\
conormalregularitydownto 𝜕𝑀̄,but Ψ𝒱 (𝑀) doesnottrack _smoothness_ downto 𝜕𝑀̄.11\
Secondly,theSchwartzkernelsofelementsof Ψ𝒱,ALN(𝑀) arelocalizedwithinafinite\
distanceofthediagonalasmeasuredby 𝒱,whereasthoseof Ψ𝒱 (𝑀) (ignoringresidual\
operators,whoseSchwartzkernelsmayhavefullsupport)arelocalizedwithinafinite\
distance of the diagonal _as measured by_ 𝒲; the latter localization becomes infinitely\
weakernearsequencesofpoints (𝑝, 𝑝) ∈ 𝑀 × 𝑀 whenthesmallestscalingat 𝑝 tends\
to 0. (Inparticular, Ψ𝒱 (𝑀) isnota‘verysmall’algebra.) Infullysymbolicsettings,the\
flexibilityaffordedbysuchaweakerlocalizationiscrucial,asitpermits Ψ𝒱 (𝑀) (without residual operators) to contain Fredholm parametrices. (As a concrete example,\
consider 𝐿 = Δℝ𝑛 +1. AFredholmparametrix 𝑄 of 𝐿,i.e., 𝑄𝐿−𝐼, 𝐿𝑄 −𝐼 arecompacton\
𝐿2(ℝ𝑛),cannothaveSchwartzkernelsupportedinaneighborhood \|𝑥−𝑥′\| ≲ 1 ofthediagonalin ℝ𝑥𝑛×ℝ𝑥𝑛′;however,aFredholmparametrixsupportedin \|𝑥−𝑥′\| ≲ \|𝑥\|+\|𝑥′\|+1\
does exist,andindeeditexistsin Ψ𝒱−2(ℝ𝑛) inthenotationof§1.4.1. Itis,infact,given\
by(1.22)with 𝑎(𝑥, 𝜉) = (\|𝜉\|2 \+ 1)−1. SeeTheorem 3.53 forthegeneralresult.)\
\
$$\
\\inf\_{\\alpha}\
$$\
\
$$\
\\mathcal{W}\\subsetneq\\mathcal{V}\
$$\
\
$$\
\\min \_ {i = 1, \\dots , n} \\rho\_ {\\alpha , i} = 0, \\mathrm {i . e}\
$$\
\
$$\
\\Psi\_ {\\mathcal {V}} (M)\
$$\
\
$$\
\\Psi\_ {\\mathcal {V}, \\mathrm {A L N}} (\\bar {M})\
$$\
\
$$\
\\Psi\_{\\mathcal{V}}(M)\
$$\
\
$$\
\\Psi\_{\\mathcal{V}}(M)\
$$\
\
$$\
\\Psi\_ {\\mathcal {V}, \\mathrm {A L N}} (M)\
$$\
\
$$\
\\Psi\_{\\mathcal{V}}(M)\
$$\
\
$$\
\\mathcal{W};\
$$\
\
$$\
(p,p)\\in M\\times M\
$$\
\
$$\
\\Psi\_{\\mathcal{V}}(M)\
$$\
\
$$\
\\Psi\_{\\mathcal{V}}(M)\
$$\
\
$$\
L = \\Delta\_ {\\mathbb {R} ^ {n}} + 1\
$$\
\
$$\
L ^ {2} \\left(\\mathbb {R} ^ {n}\\right)\
$$\
\
$$\
\\left\|x-x^{\\prime}\\right\|\\lesssim1\
$$\
\
$$\
\\mathbb {R} \_ {x} ^ {n} \\times \\mathbb {R} \_ {x ^ {\\prime}} ^ {n}\
$$\
\
$$\
\| x - x ^ {\\prime} \| \\lesssim \| x \| + \| x ^ {\\prime} \| + 1\
$$\
\
$$\
\\Psi\_ {\\mathcal {V}} ^ {- 2} \\left(\\mathbb {R} ^ {n}\\right)\
$$\
\
$$\
a (x, \\xi) = \\left(\| \\xi \| ^ {2} + 1\\right) ^ {- 1}\
$$\
\
Returningtosettingswhere 𝒱-doublespacesareavailable,letusnowconsiderthe\
fully symbolic case 𝜌𝛼̄ → 0\. Then the weak localization of elements in our algebra\
\
$$\
\\bar{\\rho}\_{\\alpha}\\rightarrow0\
$$\
\
9Theconstructionof\[ALN07\]doesnotrelyontheexistenceofa 𝒱-doublespace. Insomesense,though,\
thegroupoidconstructionsin\[Deb01, CF03\]usedin\[Bui22\]doconstructaneighborhoodofthe 𝒱-diagonal\
ofaputative 𝒱-doublespace.\
\
10Moreprecisely: equalto 𝒱 tensoredover 𝒞∞(𝑀)̄ withthespaceof 𝒲-regularfunctions;weshallnot\
makethisexplicitinthesubsequentdiscussion.\
\
$$\
\\mathcal {C} ^ {\\infty} (\\bar {M})\
$$\
\
11While, inviewof\[ALN07\], itwouldbeinterestingtodetermineifonecanconstructasubalgebraof\
Ψ𝒱 (𝑀) withsmoothcoefficientsdownto 𝜕𝑀̄, weshallnotattemptthishere. Animportantreasonisthat\
thesmoothnessofcoefficientsat 𝜕𝑀̄ istoostrongarequirementinapplications. Forexample,innonlinear\
geometricproblems, theregularityof, say, themetricon 𝑀 onetriestofindasthesolutionofanonlinear\
PDEisoften,atbest,conormalonsomecompactification 𝑀̄;correspondinglythe(non)linearoperatorsone\
must study only have conormal coefficients. A concrete example is the analysis in \[HV16, HV18\], which\
utilizes the b-algebra with (finite regularity) conormal coefficients on \[0, 1)𝜏× 𝑋 where 𝑋 is a (compact)\
spatialmanifoldand 𝜏 = 𝑒−𝑡∗vanishesatinfinitetimes(𝑡 = ∞).\
∗\
\
$$\
\\Psi\_ {\\mathcal {V}} (M)\
$$\
\
$$\
\\left\[0,1\\right)\_{\\tau}\\times X\
$$\
\
$$\
\\left(t\_{\*}=\\infty\\right)\
$$\
\
$$\
\\tau = e ^ {- t \_ {\*}}\
$$\
\
* * *\
\
Ψ𝒱 (𝑀) near diag𝒱 iscrucialforallowingfortheexistenceoftherefinedprincipalsymbol(1.13). Forexample, inthescatteringsetting(1.15a)–(1.15b), Schwartzkernelsof\
elementsof Ψ𝒱𝑚(ℝ𝑛) (againignoringresidualoperators)areoftheform\
\
$$\
\\Psi\_{\\mathcal{V}}(M)\
$$\
\
$$\
g\_{\\mathcal{V}}\
$$\
\
$$\
\\Psi\_{\\mathcal{V}}^{m}(\\mathbb{R}^{n})\
$$\
\
(1.22)\
\
$$\
K \_ {A} \\left(x, x ^ {\\prime}\\right) = (2 \\pi) ^ {- n} \\int e ^ {i \\left(x - x ^ {\\prime}\\right) \\cdot \\xi} \\chi \\left(\\frac {\\left\| x - x ^ {\\prime} \\right\|}{\\left\| x \\right\| + \\left\| x ^ {\\prime} \\right\| + 1}\\right) a (x, \\xi) \\mathrm {d} \\xi \| \\mathrm {d} x ^ {\\prime} \|,\
$$\
\
where 𝜒 ∈ 𝒞c∞(ℝ) equals 1 near 0;thus,theyarelocalizedtoanasymptoticallyconic\
neighborhoodof {𝑥 = 𝑥′} ratherthantoaneighborhood \|𝑥 − 𝑥′\|≤𝐶. Fromtheperspective of the scattering double space \[Mel94, §21\] of ℝ𝑛, the cutoff 𝜒 is equal to 1\
not only near the scattering diagonal but also in a full neighborhood of the scattering front face. Operators of the form (1.22) thus lie in what one might call the _fairly_\
_small_ (but not very small) scattering calculus. (The adjective ‘fairly small’12 reflects\
the vanishing of 𝐾𝐴(𝑥, 𝑥′) when 𝑥 → ∞ while 𝑥′ remains fixed, as enforced by the\
cutoff 𝜒. Forexample, (Δ + 1)−1 isascatteringps.d.o.butitsSchwartzkernelhasfull\
support and is thus not of the form (1.22); it _is,_ however, the sum of an operator of\
theform(1.22)andaresidualoperator,whichheremeansanoperatorwithSchwartz\
kernelin 𝒮(ℝ𝑛 × ℝ𝑛).) WealsorecallthattheFouriertransformofSchwartzkernels\
alongthe(vectorspace)fibersofthescatteringfrontfacegivesrise, geometrically, to\
theboundaryprincipalsymbolofthescatteringcalculus;thus,itisnecessarytolocalize\
onlyweakly,asin(1.22),inordertocapturethisboundaryprincipalsymbol: sharper\
localizationusingcutoffsin 𝑥 − 𝑥′ wouldaltertherestrictionsofSchwartzkernelsto\
the scattering front face. — The semiclassical setting on ℝ𝑛 is similar: semiclassical\
ps.d.o.swithuniformlysmoothcoefficientshaveSchwartzkernels\
′\
\
$$\
\\chi \\in \\mathcal {C} \_ {\\mathrm {c}} ^ {\\infty} (\\mathbb {R})\
$$\
\
$$\
0;\
$$\
\
$$\
{x = x ^ {\\prime} }\
$$\
\
$$\
\| x - x ^ {\\prime} \| \\leq C.\
$$\
\
$$\
\\overline{\\mathbb{R}^n}\
$$\
\
$$\
\\chi\
$$\
\
$$\
K \_ {A} \\left(x, x ^ {\\prime}\\right)\
$$\
\
$$\
x\\to\\infty\
$$\
\
$$\
x^{\\prime}\
$$\
\
$$\
(\\Delta + 1) ^ {- 1}\
$$\
\
$$\
\\chi.\
$$\
\
$$\
\\mathcal {S} \\left(\\mathbb {R} ^ {n} \\times \\mathbb {R} ^ {n}\\right).)\
$$\
\
$$\
x - x ^ {\\prime}\
$$\
\
$$\
\\mathbb{R}^n\
$$\
\
$$\
(2 \\pi) ^ {- n} \\int e ^ {i (x - x ^ {\\prime}) \\cdot \\xi / h} \\chi (\| x - x ^ {\\prime} \|) a (h, x, \\xi) d \\xi \\frac {\\left\| \\mathrm {d} x ^ {\\prime} \\right\|}{h ^ {n}}\
$$\
\
andtheFouriertransformoftheirrestrictiontothesemiclassicalfrontface—whichisa\
𝑥−𝑥′\
bundleofvectorspaces,withcoordinate,overthediagonal diagℝ𝑛(see\[BGIM22,\
ℎ\
§4\])—givesthesemiclassicalprincipalsymbol(i.e., 𝑎(0, 𝑥, 𝜉)). (Bycontrast,bounded\
\|𝑥−𝑥′\|\
geometryps.d.o.swouldfeaturealocalizationby 𝜒() whichdestroysthisprinciℎ\
palsymbol.)\
\
$$\
\\frac {x - x ^ {\\prime}}{h}\
$$\
\
$$\
\\mathrm {a g} \_ {\\mathbb {R} ^ {n}}\
$$\
\
$$\
(i. e., a (0, x, \\xi))\
$$\
\
$$\
\\chi(\\frac{\|x-x'\|}{h})\
$$\
\
1.6. **Furtherremarksonapplicabilityandlimitations.** Weendtheintroduction\
bypointingoutthemaindisadvantagesofthe(scaled)boundedgeometryperspective\
espousedinthepresentpaper.\
\
(1) Generalizedinversesofelliptic 𝒱-operatorstypicallydonotexistin Ψ𝒱 (except\
infullysymbolicsettings).\
\
$$\
\\Psi\_{\\mathcal{V}}\
$$\
\
(2) We do not have access to noncommutative normal operators, i.e., restriction\
mapsfrom Ψ𝒱 to _noncommutative13_ algebrasofoperatorsonboundaryhypersurfaces, whenmicrolocalizingLiealgebras 𝒱 onmanifoldswithcorners 𝑀̄.\
Thereasonisthatweareonlyabletokeeptrackofconormal(butnotsmooth)\
regularityof coefficients/symbols down tothe boundary hypersurfaces of 𝑀̄,\
\
$$\
\\Psi\_{\\mathcal{V}}\
$$\
\
12Wecannotusetheadjective‘small’heresincethisalreadyhasameaninginthecontextoftheb-calculus\
\[Mel93, Chapter 4\]: it refers to the rapid vanishing of Schwartz kernels of b-ps.d.o.s at the left and right\
boundaryhypersurfacesoftheb-doublespace.\
\
13Normal operators valued in _commutative_ algebras arise for example in the scattering calculus as\
the boundary principal symbol, i.e., the equivalence class 𝑆𝑚(𝒱𝑇∗ℝ𝑛)/⟨𝑥⟩−1𝑆𝑚(𝒱𝑇∗ℝ𝑛) in the notation\
of§1.4.1. Therefinedprincipalsymbol(1.13) _does_ capturethese.\
\
$$\
S^{m}(^{v}T^{ _}\\mathbb{R}^{n})/\\langle x\\rangle^{-1}S^{m}(^{v}T^{_}\\mathbb{R}^{n})\
$$ whereas normal operators are obtained by restricting (‘freezing’) coefficients\
at a boundary hypersurface. Typically, a ps.d.o. algebra Ψ𝒱 (𝑀)̄ on a smooth\
manifold with corners 𝑀̄ that is built from a Lie algebra at infinity 𝒱 comes\
equipped with noncommutative normal operators at those boundary hypersurfaces 𝐻 ⊂ 𝜕𝑀̄ for which it is not the case that \[𝒱, 𝒱\] ⊂ 𝜌𝐻𝒱 for a defin-\
∞\
ing function 𝜌𝐻 ∈ 𝒞 (𝑀)̄ of 𝐻. (Contrast this with Remark 1.6.) A standardexampleisthenormaloperatorofab-ps.d.o.,calledindicialoperatorin\
\[Mel93,§4.15\].\
\
$$\
\\Psi\_{\\mathcal{V}}(\\bar{M})\
$$\
\
$$\
H\\subset\\partial\\bar{M}\
$$\
\
$$\
\[\\mathcal{V},\\mathcal{V}\]\\subset\\rho\_{H}\\mathcal{V}\
$$\
\
$$\
\\rho\_ {H} \\in \\mathcal {C} ^ {\\infty} (\\bar {M})\
$$\
\
Itappearsthatthefullpowerofthegeometricmicrolocalapproachisrequiredwhen\
oneneedseitherofthese,asthedefinitionofa _large_ 𝒱-calculus(whoseSchwartzkernels may have nontrivial behavior also on those boundary hypersurfaces of the 𝒱doublespacewhichdonotintersectthe 𝒱-diagonal,orwhich,moregenerally,arenot\
atafinitedistancefromitasmeasuredby 𝒲)isunavoidable. Recentexamplesinclude\
\[GH08, GH09b, GHS13, GS14, AGR17, GTV20, FGS23, Nüt24\].\
\
Wefurtherpointoutthatif 𝒱 isnotfullysymbolic,i.e., 𝜌̄ doesnottendto 0 atinfinity,\
thenthestudyofaPDE 𝑃𝑢 = 𝑓 where 𝑃 isa 𝒱-(pseudo)differentialoperator _onlyusing_\
Ψ𝒱 cannot,ingeneral,yieldFredholm(letaloneinvertibility)propertiesof 𝑃.14 (The\
bestonecantypicallygetisaprecise 𝒱-regularitytheory.) Thereasonforthisisthat\
usageofsymbolicpropertiesof 𝒱-ps.d.o.sonlyenablesonetocontrol 𝑢 ina 𝒱-Sobolev\
space 𝐻𝒱𝑠 intermsof 𝑃𝑢 insomeother 𝒱-Sobolevspace plus anerrortermthatisofthe\
form ‖𝑢‖𝜌−𝑁̄= ‖𝜌𝑁̄𝑢‖𝐻−𝑁, i.e., weaker in terms of regularity and 𝜌-weight than̄\
𝐻−𝑁𝒱 𝒱\
‖𝑢‖𝐻𝒱𝑠. (Cf.(1.8)where 𝜌̄ = 1.) Asaconcreteexample, themostpreciseparametrix\
onecanconstructforanelliptic 𝒱-operator 𝑃 ∈ Ψ𝒱𝑚 usingthesymbolcalculusofthe\
∞ −∞\
𝒱-algebra is an operator 𝑄 ∈ Ψ𝒱−𝑚 such that 𝑅 = 𝑄𝑃 − 𝐼 ∈ 𝜌̄Ψ𝒱; therefore 𝑢 =\
𝑄𝑃𝑢 \+ 𝑅𝑢, and taking 𝐻𝒱𝑠-norms yields ‖𝑢‖𝐻𝒱𝑠 ≲ ‖𝑃𝑢‖𝐻𝒱𝑠−𝑚 \+ ‖𝑢‖𝜌−𝑁 𝐻−𝑁. But the\
̄𝒱\
inclusion 𝜌−𝑁̄ 𝐻𝒱−𝑁 ↪ 𝐻𝒱𝑠 isnotcompactwhen 𝜌̄ 6→ 0 atinfinity(seethediscussion\
afterthestatementofTheorem 3.21). Theupshotisthattheanalysisof 𝑃 innotfully\
symbolicsettingsmust,ingeneral,involvethestudyofappropriatemodeloperatorsof\
𝑃 ‘atinfinity’,whichour Ψ𝒱 doesnotprovideaccessto.\
\
$$\
\\bar{\\rho}\
$$\
\
$$\
P u=f\
$$\
\
$$\
\\mathcal{V}-\
$$\
\
$$\
\\Psi\_{\\mathcal{V}}\
$$\
\
$$\
P.^{14}\
$$\
\
$$\
H\_{\\mathcal{V}}^{s}\
$$\
\
$$\
\\left\|u\\right\| _{\\bar{\\rho}^{-N}H\_v^{-N}}=\\left\|\\bar{\\rho}^N u\\right\|_{H\_v^{-N}}\
$$\
\
$$\
\\bar {\\rho} - \\mathrm {w e i g h}\
$$\
\
$$\
\|u\| _{H^s_{\\mathcal{V}}}\
$$\
\
$$\
\\bar {\\rho} = 1.)\
$$\
\
$$\
P \\in \\Psi\_ {\\mathcal {V}} ^ {m}\
$$\
\
$$\
u=\
Q\\in\\Psi\_{\\mathcal{V}}^{-m}\
$$\
\
$$\
R=Q P-I\\in\\bar{\\rho}^{\\infty}\\Psi\_{V}^{-\\infty}\
$$\
\
$$\
Q P u + R u,\
$$\
\
$$\
H\_{V}^{s}-n\\alpha\\mathrm{rms}\
$$\
\
$$\
\\left\|u\\right\| _{H_{v}^{s}}\\lesssim\\left\|P u\\right\| _{H_{v}^{s-m}}+\\left\|u\\right\| _{\\bar{\\rho}^{-N}H_{v}^{-N}}\
$$\
\
$$\
\\bar {\\rho} ^ {- N} H \_ {\\mathcal {V}} ^ {- N} \\hookrightarrow H \_ {\\mathcal {V}} ^ {s}\
$$\
\
$$\
\\bar {\\rho} 6 \\rightarrow 0\
$$\
\
$$\
\\Psi\_{\\mathcal{V}}\
$$\
\
On the other hand, in many applications of the calculi in §1.4.4 both to elliptic\
andnonellipticproblems,notonlythefirstbutalsotheseconddisadvantageisirrelevant:differentialoperatorsofinterest(whichonestudiesusingmicrolocal tools)which\
havesufficientlyregularcoefficientsonsuitablemanifoldswithcorners _do_ havewelldefinednormaloperators(givenbyrestrictingtheircoefficients,suitablyinterpreted,\
toappropriateboundaryhypersurfaces)—whichinturncanoftenbestudiedusing(parameterized)scaledb.g.ps.d.o.sontherespectiveboundaryhypersurfacesafterpassing\
toaMellinorFouriertransforminadefiningfunctionforthatboundaryhypersurface.\
The key analytic input here is a precise relationship between operators and function\
spaceson 𝑀 = ℝ𝑡 × 𝑋 andparameterizedoperatorsandfunctionspaceson 𝑋 (where,\
forpresentdiscussion, oneshouldthinkof 𝑒−𝑡 asadefiningfunctionforaboundary\
hypersurface 𝑋 ofinterest)whichisdescribedinPropositions 4.16 and 4.19.\
\
$$\
M = \\mathbb {R} \_ {t} \\times X\
$$\
\
$$\
e^{-t}\
$$\
\
14Thereareimportantexceptionsofnotfullysymbolicsettingswhentheprincipalsymbol _does_ control\
themappingpropertiesofa _family_ ofoperatorsincertainparameterranges. Themostimportantexampleis\
thesemiclassicalsetting,inwhichonestartswithascaledb.g.structure {(𝑈𝛼, 𝜙𝛼, 𝜌𝛼)},usestheparameter\
space 𝑃 = (0, 1)ℎ,anddefinesaparameterizedscaledb.g.structurevia 𝑈ℎ,𝛼= 𝑈𝛼, 𝜙ℎ,𝛼= 𝜙𝛼, 𝜌ℎ,𝛼= ℎ𝜌𝛼.\
Thenresidualoperatorshave _small_ operatornormson 𝐿2,say,when ℎ issmall,andthereforeellipticitydoes\
implyinvertibilityforsmall ℎ. SeeRemark 3.61.\
\
$$\
\\left{\\left(U \_ {\\alpha}, \\phi\_ {\\alpha}, \\rho\_ {\\alpha}\\right) \\right}\
$$\
\
$$\
P = (0, 1) \_ {h}\
$$\
\
$$\
U \_ {h, \\alpha} = U \_ {\\alpha}, \\phi\_ {h, \\alpha} = \\phi\_ {\\alpha}, \\rho\_ {h, \\alpha} = h \\rho\_ {\\alpha}\
$$\
\
$$\
L^{2}\
$$\
\
* * *\
\
## 2\. Aspectsofboundedgeometrystructures\
\
Weconsideraboundedgeometrystructure 𝔅 = {(𝑈𝛼, 𝜙𝛼) ∶ 𝛼 ∈ 𝒜} onthemanifold\
𝑀.\
\
$$\
\\mathfrak {B} = \\left{\\left(U \_ {\\alpha}, \\phi\_ {\\alpha}\\right): \\alpha \\in \\mathcal {A} \\right}\
$$\
\
(1) In§2.1,weexplaininwhatsensespacesofuniformlysmoothfunctionsorvectorfieldsdetermine 𝔅 (seeProposition 2.3);\
\
(2) in§2.2,wediscussmetricson (𝑀, 𝔅);\
\
(3) in§2.3,weproveresultsregardingpartitionsandrefinementsof (𝑀, 𝔅);\
\
(4) in§2.4 finally,wediscussanalyticnotionsrelatedtothe _uniformcompactification_ 𝔲𝑀 of 𝑀,asmotivatedinRemark 1.9.\
\
∞\
2.1. Compatibility and uniqueness. The space 𝒞uni,𝔅(𝑀; 𝑇𝑀) of uniformly\
∞\
bounded vector fields is a module over 𝒞uni,𝔅(𝑀). It is also a Lie algebra since for\
two vector fields on (−2, 2)𝑛, the 𝒞𝑘-norms of the coefficients of their commutator\
are bounded by the product of their 𝒞𝑘+1-norms. We shall explain in which sense\
∞ ∞\
𝒞uni,𝔅(𝑀) and 𝒞uni,𝔅(𝑀; 𝑇𝑀) (individually)determine 𝔅.\
\
$$\
\\mathcal{C}\_{\\mathrm{uni},\\mathfrak{B}}^{\\infty}(M;T M)\
$$\
\
$$\
\\mathcal{C}\_{\\mathrm{uni},\\mathfrak{B}}^{\\infty}(M)\
$$\
\
$$\
(\- 2, 2) ^ {n}\
$$\
\
$$\
\\mathcal{C}^{k}.\
$$\
\
$$\
\\mathcal {C} ^ {k + 1}\
$$\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M)\
$$\
\
$$\
\\mathcal{C}\_{\\mathrm{uni},\\mathfrak{B}}^{\\infty}(M;T M)\
$$\
\
**Definition 2.1** (Compatibility of b.g. structures).\
{(𝑈𝛼, 𝜙𝛼) ∶ 𝛼 ∈ 𝒜} and 𝔅̃ = {(𝑈̃, 𝜙𝛼̃) ∶ ̃𝛼 ∈ 𝒜}̃. Set 𝑈\
𝛼̃ ̃\
−1̃̃\
𝜙𝛼 ((− 3/2, 23)𝑛).\
\
Consider two b.g. structures 𝔅 =\
′ ̃\
𝛼′ ≔ 𝜙−1𝛼 ((− 23, 3/2)𝑛) and 𝑈̃𝛼 ≔\
\
$$\
\\mathfrak {B} =\
{(U \_ {\\alpha}, \\phi\_ {\\alpha}): \\alpha \\in \\mathcal {A} }\
$$\
\
$$\
\\tilde{\\mathfrak{B}}={(\\tilde{U} _{\\tilde{\\alpha}},\\tilde{\\phi}_{\\tilde{\\alpha}}):\\tilde{\\alpha}\\in\\tilde{\\mathcal{A}}}\
$$\
\
$$\
U \_ {\\alpha} ^ {\\prime} := \\phi\_ {\\alpha} ^ {- 1} \\left(\\left(- \\frac {3}{2}, \\frac {3}{2}\\right) ^ {n}\\right)\
$$\
\
$$\
\\tilde {U} \_ {\\bar {\\alpha}} ^ {\\prime} :=\
\\tilde {\\phi} \_ {\\bar {\\alpha}} ^ {- 1} \\left(\\left(- \\frac {3}{2}, \\frac {3}{2}\\right) ^ {n}\\right)\
$$\
\
(1) 𝔅 is _coarser_ than 𝔅̃ (denoted 𝔅 ≥ 𝔅̃)ifthemaps\
\
$$\
\\tilde{\\mathfrak{B}}\
$$\
\
$$\
\\mathfrak {B} \\geq \\tilde {\\mathfrak {B}})\
$$\
\
(2.1)\
\
$$\
\\phi\_{\\alpha}\\circ\\tilde{\\phi} _{\\tilde{\\alpha}}^{-1}:\\tilde{\\phi}_{\\tilde{\\alpha}}(U\_{\\alpha}^{\\prime}\\cap\\tilde{U} _{\\tilde{\\alpha}}^{\\prime})\\rightarrow\\phi_{\\alpha}(U\_{\\alpha}^{\\prime}\\cap\\tilde{U}\_{\\tilde{\\alpha}}^{\\prime})\
$$\
\
areuniformly(in 𝛼 ∈ 𝒜, ̃𝛼 ∈ 𝒜)boundedwithallderivatives.̃\
\
$$\
\\alpha\\in\\mathcal{A},\\tilde{\\alpha}\\in\\tilde{\\mathcal{A}})\
$$\
\
(2) 𝔅 and 𝔅̃ are _compatible_ if 𝔅 ≥ 𝔅̃ and 𝔅 ≥ 𝔅̃.\
\
$$\
\\tilde{\\mathfrak{B}}\
$$\
\
$$\
\\mathfrak {B} \\geq \\tilde {\\mathfrak {B}}\
$$\
\
$$\
\\tilde {\\mathfrak {B}} \\geq \\mathfrak {B}.\
$$\
\
′ ̃\
(3) 𝔅 is strongly coarser than 𝔅̃ if the maps (2.1) with 𝑈𝛼, 𝑈̃𝛼̃in place of 𝑈𝛼′, 𝑈̃𝛼\
areuniformlyboundedwithallderivatives. Similarly, 𝔅 is _stronglycompatible_\
with 𝔅̃ if 𝔅 isstronglycoarserthan 𝔅̃ andviceversa.\
\
$$\
\\tilde{\\mathfrak{B}}\
$$\
\
$$\
U \_ {\\alpha}, \\tilde {U} \_ {\\tilde {\\alpha}}\
$$\
\
$$\
U\_{\\alpha}^{\\prime},\\tilde{U}\_{\\tilde{\\alpha}}^{\\prime}\
$$\
\
∞ ∞\
Thus, 𝔅 ≥ 𝔅̃ implies 𝒞uni,𝔅(𝑀) ⊂ 𝒞uni, (𝑀). Roughlyspeaking, 𝔅 ≥ 𝔅̃ meansthat\
𝔅̃\
theunitcellsof 𝔅 arelargerthanthoseof 𝔅̃.\
\
$$\
\\mathfrak {B} \\geq \\tilde {\\mathfrak {B}}\
$$\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M) \\subset \\mathcal {C} \_ {\\mathrm {u n i}, \\tilde {\\mathfrak {B}}} ^ {\\infty} (M)\
$$\
\
$$\
\\mathfrak {B} \\geq \\tilde {\\mathfrak {B}}\
$$\
\
_Remark_ 2.2(Equivalenceclasses). Towardsananalogywithsmoothstructuresonmanifolds, wenotethefollowing. Giventwob.g.structures 𝔅 and 𝔅̃ asinDefinition 2.1,\
letuscall 𝔅 and 𝔅̃ _equivalent_ if 𝔅 ∪ 𝔅̃ isab.g.structureaswell. Thisisequivalentto\
𝔅 and 𝔅̃ beingstronglycompatible,asparts (1) and (2) ofDefinition 1.2 areautomatic\
for 𝔅 ∪ 𝔅̃,whilepart (3) isthecontentofDefinition 2.1(3). Itwouldthenbenaturalto\
call 𝔅 (or 𝔅̃)ab.g.atlas,andtoreservetheterminology‘b.g.structure’foranequivalenceclassofb.g.atlases. However, fortechnicalreasons, e.g., intheproofofProposition 2.3 below,theweakernotionofcompatibilityintroducedinDefinition 2.1(2) is\
slightlymoreconvenienttoworkwith(andleadstoslightlystrongerstatements,e.g.,\
asregardstheindependenceofclassesoffunctionsandoperatorsonthechoiceofb.g.\
structures modulo mere _compatibility)._ Hence, we do not adopt this terminology in\
thispaper.\
\
$$\
\\tilde{\\mathfrak{B}}\
$$\
\
$$\
\\tilde{\\mathfrak{B}}\
$$\
\
The shrinkage to (−23, 3/2)𝑛 is inconsequential in the following sense. Fix a diffeomorphism Ψ ∶ (− 23, 3/2)𝑛 → (−2, 2)𝑛 whichistheidentityon \[−1, 1\]𝑛. Then:\
\
$$\
\\left(- \\frac {3}{2}, \\frac {3}{2}\\right) ^ {n}\
$$\
\
$$\
\\Psi:\\left(-\\frac{3}{2},\\frac{3}{2}\\right)^n\\xrightarrow{-2}(-2,2)^n\
$$\
\
$$\
\\left\[-1,1\\right\]^n\
$$\
\
* * *\
\
(1) Define 𝜙′𝛼 ≔ Ψ ∘ 𝜙𝛼\|𝑈𝛼′; then 𝔅′ ≔ {(𝑈𝛼′, 𝜙′𝛼)} and 𝔅 arestronglycompatible\
(and thus give rise to the same notions of uniformly bounded smooth functions,etc.).\
\
$$\
\\phi\_ {\\alpha} ^ {\\prime} := \\Psi \\circ \\phi\_ {\\alpha} \| \_ {U \_ {\\alpha} ^ {\\prime}}\
$$\
\
$$\
\\mathfrak {B} ^ {\\prime} := \\left{\\left(U \_ {\\alpha} ^ {\\prime}, \\phi\_ {\\alpha} ^ {\\prime}\\right) \\right}\
$$\
\
̃′ ̃̃\
(2) Suppose 𝔅, 𝔅̃ arecompatible. Define 𝜙′𝛼̃similarlyto 𝜙′𝛼 andset 𝔅̃′ ≔ {(𝑈̃𝛼, 𝜙′𝛼̃)}.\
Thentheb.g.structures 𝔅′ and 𝔅̃′ arestronglycompatible.\
\
$$\
\\mathfrak{B}^{\\prime}\
$$\
\
$$\
\\tilde{\\phi}'\_{\\tilde{\\alpha}}\
$$\
\
$$\
\\phi\_ {\\alpha} ^ {\\prime}\
$$\
\
$$\
\\tilde{\\mathfrak{B}}'\
$$\
\
$$\
\\tilde{\\mathfrak{B}}^{\\prime}:={(\\tilde{U} _{\\tilde{\\alpha}}^{\\prime},\\tilde{\\phi}_{\\tilde{\\alpha}}^{\\prime})}\
$$\
\
**Proposition2.3** (Uniquenessofb.g.structures). _Let_ 𝔅 _and_ 𝔅̃ _betwob.g.structureson_\
𝑀. _Then_ 𝔅 _and_ 𝔅̃ _arecompatibleifandonlyifeitherofthefollowingconditionsholds:_\
∞ ∞\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M) = \\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M);\
$$\
\
uni,𝔅\
∞\
(2) 𝒞uni,𝔅(𝑀; 𝑇𝑀) = 𝒞\
\
uni,\
𝔅̃\
∞\
uni, (𝑀; 𝑇𝑀).\
𝔅̃\
\
$$\
\\mathcal{C} _{\\mathrm{uni},\\tilde{\\mathfrak{g}}}^{\\infty}(M;T M)=\\mathcal{C}_{\\mathrm{uni},\\tilde{\\mathfrak{g}}}^{\\infty}(M;T M).\
$$\
\
∞\
Proof. Fix 𝜒 ∈ 𝒞 ((− 23, 3/2)𝑛) tobeequalto 1 on \[−1, 1\]𝑛. Sinceasmoothfunction 𝑓,\
∞ ∞\
resp.vectorfield 𝑊 on 𝑀 liesin 𝒞uni,𝔅(𝑀),resp. 𝒞uni,𝔅(𝑀; 𝑇𝑀) ifandonlyif 𝜒⋅(𝜙𝛼)∗𝑓,\
resp. 𝜒 ⋅ (𝜙𝛼)∗𝑊 is uniformly bounded, resp. has uniformly bounded coefficients in\
∞\
𝒞 ((−2, 2)𝑛),thecompatibilityof 𝔅 and 𝔅̃ impliesboth (1) and (2).\
\
$$\
\\chi \\in \\mathcal {C} ^ {\\infty} \\left(\\left(- \\frac {3}{2}, \\frac {3}{2}\\right) ^ {n}\\right)\
$$\
\
$$\
\\left\[-1,1\\right\]^n\
$$\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M)\
$$\
\
$$\
f,\
$$\
\
$$\
\\mathcal{C}\_{\\mathrm{uni},\\mathfrak{B}}^{\\infty}(M;T M)\
$$\
\
$$\
\\chi \\cdot \\left(\\phi\_ {\\alpha}\\right) \_ {\*} f,\
$$\
\
$$\
\\chi\\cdot(\\phi\_{\\alpha})\
$$\
\
$$\
\\mathcal {C} ^ {\\infty} \\left((- 2, 2) ^ {n}\\right)\
$$\
\
Wefirstprovethatcondition (1) impliesthecompatibilityof 𝔅 and 𝔅̃. Weneedto\
∞ −1̃̃\
prove uniform 𝒞-bounds on (− 3/2, 3/2)𝑛 ∋ 𝑝 ↦ (𝜙𝛼 ∘ 𝜙𝛼)𝑖(𝑝) for all 𝑖, 𝛼, ̃𝛼. Now, if\
∞\
𝜒 ∈ 𝒞 ((−2, 2)𝑛) equals 1 on \[− 23, 3/2\]𝑛, thenthefamilyoffunctions 𝑓𝛼,𝑖 ≔ 𝜙∗𝛼(𝜒𝑥𝑖),\
∞ ∞\
where 𝛼 ∈ 𝒜 and 𝑖 = 1,..., 𝑛,isaboundedsubsetof 𝒞uni,𝔅(𝑀). Since 𝒞uni,𝔅(𝑀) and\
∞ ∞ ∞\
𝒞uni, (𝑀) areFréchetspaces,theidentitymap 𝒞uni,𝔅(𝑀) → 𝒞uni, (𝑀) iscontinuous\
𝔅̃ 𝔅̃\
∞\
bytheclosedgraphtheorem;therefore, {𝑓𝛼,𝑖} isuniformlyboundedin 𝒞uni, (𝑀). This\
𝔅̃\
∞ −1̃̃−1̃̃\
nowimpliestheuniformboundednessin 𝒞 of (𝜙𝛼)∗𝑓𝛼,𝑖 = (𝜙𝛼 ∘ 𝜙𝛼)∗(𝜒𝑥𝑖) andthus\
−1̃̃ ̃\
ofthefunction (𝜙𝛼∘𝜙𝛼)𝑖 restrictedto 𝜙𝛼̃(𝜙−1𝛼 ((− 23, 3/2)𝑛)∩𝑈̃𝛼̃) since 𝜒 = 1 ontheimage\
−1̃̃\
ofthissetunder 𝜙𝛼 ∘ 𝜙𝛼. Thisimpliestheuniformboundednessofthemaps(2.1),so\
𝔅 ≥ 𝔅̃. Theotherdirection 𝔅 ≥ 𝔅̃ isprovedbyreversingtherolesof 𝔅 and 𝔅̃.\
\
$$\
\\mathcal{C}^{\\infty}\
$$\
\
$$\
(-\\frac{3}{2},\\frac{3}{2})^{n}\\ni p\\mapsto(\\phi\_{\\alpha}\\circ\\tilde{\\phi}\_{\\tilde{\\alpha}}^{-1})^{i}(p)\
$$\
\
$$\
i, \\alpha , \\tilde {\\alpha}.\
$$\
\
$$\
\\chi \\in \\mathcal {C} ^ {\\infty} ((- 2, 2) ^ {n})\
$$\
\
$$\
\[ \- \\frac {3}{2}, \\frac {3}{2} \] ^ {n}\
$$\
\
$$\
f\_{\\alpha,i}:=\\phi\_{\\alpha}^{\*}(\\chi x^{i})\
$$\
\
$$\
\\alpha \\in \\mathcal {A}\
$$\
\
$$\
i = 1, \\dots , n\
$$\
\
$$\
\\mathcal{C}\_{\\mathrm{uni},\\mathfrak{B}}^{\\infty}(M)\
$$\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M)\
$$\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M) \\rightarrow \\mathcal {C} \_ {\\mathrm {u n i}, \\bar {\\mathfrak {B}}} ^ {\\infty} (M)\
$$\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}, \\tilde {\\mathfrak {B}}} ^ {\\infty} (M)\
$$\
\
$$\
{f \_ {\\alpha , i} }\
$$\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}, \\tilde {\\mathfrak {B}}} ^ {\\infty} (M)\
$$\
\
$$\
\\mathcal{C}^{\\infty}\
$$\
\
$$\
\\left(\\tilde {\\phi} \_ {\\bar {\\alpha}} ^ {- 1}\\right) ^ { _} f \_ {\\alpha , i} = \\left(\\phi\_ {\\alpha} \\circ \\tilde {\\phi} \_ {\\bar {\\alpha}} ^ {- 1}\\right) ^ {_} \\left(\\chi x ^ {i}\\right)\
$$\
\
$$\
\\left(\\phi\_ {\\alpha} \\circ \\tilde {\\phi} \_ {\\bar {\\alpha}} ^ {- 1}\\right) ^ {i}\
$$\
\
$$\
\\tilde {\\phi} \_ {\\tilde {\\alpha}} \\left(\\phi\_ {\\alpha} ^ {- 1} \\left(\\left(- \\frac {3}{2}, \\frac {3}{2}\\right) ^ {n}\\right) \\cap \\tilde {U} \_ {\\tilde {\\alpha}}\\right)\
$$\
\
$$\
\\chi = 1\
$$\
\
$$\
\\phi\_ {\\alpha} \\circ \\tilde {\\phi} \_ {\\bar {\\alpha}} ^ {- 1}\
$$\
\
$$\
\\mathfrak {B} \\geq \\tilde {\\mathfrak {B}}\
$$\
\
$$\
\\tilde {\\mathfrak {B}} \\geq \\mathfrak {B}\
$$\
\
Thatcondition (2) impliesthecompatibilityof 𝔅 and 𝔅̃ canbeprovedinasimilar\
manner,nowconsideringtheuniformlyboundedfamilyofvectorfields 𝜙∗𝛼(𝜒𝜕𝑖). Alternatively, one can first show that (2) implies (1) and thus reduce to a case already\
treated. Tothisend,weclaimthat\
\
$$\
\\phi\_{\\alpha}^{\*}(\\chi\\partial\_{i})\
$$\
\
(2.2)\
\
$$\
{u\\in\\mathcal{C}^{\\infty}(M):u V\\in\\mathcal{C} _{\\mathbf{uni},\\mathfrak{B}}^{\\infty}(M;T M)\\forall V\\in\\mathcal{C}_{\\mathbf{uni},\\mathfrak{B}}^{\\infty}(M;T M)}=\\mathcal{C}\_{\\mathbf{uni},\\mathfrak{B}}^{\\infty}(M).\
$$\
\
∞ ∞\
(Thisallowsonetorecover 𝒞uni,𝔅(𝑀) from 𝒞uni,𝔅(𝑀; 𝑇𝑀) andthesmoothstructureon\
𝑀.) Theinclusion‘⊇’in(2.2)isclear. Fortheconverse,supposewearegivenasmooth\
∞\
function 𝑢 ∉ 𝒞uni,𝔅(𝑀). Then there exists a sequence 𝛼𝑖 in 𝒜 such that (𝜙−1𝛼)∗𝑢 is\
𝑖\
∞\
unboundedin 𝒞 ((− 3/2, 3/2)𝑛) andthusin 𝒞𝑘 forsome 𝑘. Ifoneelementof 𝒜 appears\
infinitelyoften,passtothecorrespondingconstantsubsequenceof {𝛼𝑖};otherwise,by\
Definition 1.2(1), we may pass to a subsequence such that the sets 𝑈𝛼 are pairwise\
𝑖\
disjoint. Upon passing to a further subsequence, there exist a multiindex 𝛽 ∈ ℕ0𝑛,\
\|𝛽\| ≤ 𝑘,andasequenceofpoints 𝑥𝑖 ∈ (− 23, 3/2)𝑛 convergingtosomelimit ̄𝑥 ∈ \[− 23, 3/2\]𝑛\
suchthat \|(𝜕𝛽(𝜙−1𝛼)∗𝑢)(𝑥𝑖)\| → ∞. Fixnow 𝜒 ∈ 𝒞c∞((−2, 2)𝑛) tobeequalto 1 near ̄𝑥.\
𝑖\
If 𝛼𝑖 = 𝛼 is constant, set 𝑉 = 𝜙∗𝛼(𝜒𝜕1), and otherwise set 𝑉 = ∑𝑖 𝜙∗𝛼𝑖(𝜒𝜕1); in both\
∞\
cases, 𝑉 ∈ 𝒞uni,𝔅(𝑀; 𝑇𝑀). Theninthecharts 𝜙𝛼𝑖, thefirstcomponentofthevector\
∞\
field 𝑢𝑉 has 𝜕𝛽-derivativeat 𝑥𝑖 tendingtoinfinity;so 𝑢𝑉 ∉ 𝒞uni,𝔅(𝑀; 𝑇𝑀),finishing\
theproof. □\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M)\
$$\
\
$$\
\\supset^ {\\prime}\
$$\
\
$$\
\\notin \\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M)\
$$\
\
$$\
\\alpha\_{i}\
$$\
\
$$\
\\left(\\phi\_ {\\alpha\_ {i}} ^ {- 1}\\right) ^ {\*} u\
$$\
\
$$\
\\mathcal{C}^{\\infty}\\left(\\left(-\\frac{3}{2},\\frac{3}{2}\\right)^n\\right)\
$$\
\
$$\
\\mathcal {C} ^ {k}\
$$\
\
$$\
{\\alpha\_{i}}\
$$\
\
$$\
U\_{\\alpha\_{i}}\
$$\
\
$$\
x\_{i}\\in(-\\frac{3}{2},\\frac{3}{2})^{n}\
$$\
\
$$\
\\beta\\in\\mathbb{N}\_0^n\
$$\
\
$$\
\|\\beta\|\\leq k\
$$\
\
$$\
\\bar {x} \\in \[ - \\frac {3}{2}, \\frac {3}{2} \] ^ {n}\
$$\
\
$$\
\| \\left(\\partial^ {\\beta} \\left(\\phi\_ {\\alpha\_ {i}} ^ {- 1}\\right) ^ {\*} u\\right) \\left(x \_ {i}\\right)\| \\rightarrow \\infty\
$$\
\
$$\
\\chi \\in \\mathcal {C} \_ {\\mathrm {c}} ^ {\\infty} ((- 2, 2) ^ {n})\
$$\
\
$$\
\\alpha\_ {i} = \\alpha\
$$\
\
$$\
V=\\phi\_{\\alpha}^{\*}(\\chi\\partial\_{1})\
$$\
\
$$\
V = \\sum\_ {i} \\phi\_ {\\alpha\_ {i}} ^ {\*} (\\chi \\partial\_ {1});\
$$\
\
$$\
V \\in \\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M; T M)\
$$\
\
$$\
\\phi\_ {\\alpha\_ {i}}\
$$\
\
$$\
\\partial^{\\beta}\
$$\
\
$$\
x\_{i}\
$$\
\
$$\
\\iota V \\notin \\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M; T M)\
$$\
\
2.2. **Compatiblemetrics.** Whileonecandefinedistancefunctionson 𝑀 compatible\
withtheboundedgeometrystructure 𝔅 bytakingtheRiemanniandistancefunction foraRiemannianmetricasinRemark 1.3,wefollowhereamorepedestrianroute(in\
linewithourinsistencethatRiemannianstructuresshouldnotberegardedascentral\
objectsforourpresentpurelyanalyticpurposes)toprovethefollowingresult:\
\
**Proposition2.4** (Compatiblemetrics). _Thereexistsametric𝑑_ ∶ 𝑀 ×𝑀 → \[0, ∞) _which_\
_is_ compatible _with_ 𝔅 _inthefollowingsense: thereexistconstants_ 𝛿0 ∈ (0, 1) _and_ 𝐶≥1\
_suchthat_\
\
$$\
M \\times M \\rightarrow \[ 0, \\infty)\
$$\
\
$$\
\\delta\_{0}\\in(0,1)\
$$\
\
$$\
C\\geq1\
$$\
\
(1) forall 𝛼 ∈ 𝒜 and 𝑝, 𝑞 ∈ 𝑈𝛼′ ≔ 𝜙−1𝛼 ((− 3/2, 3/2)𝑛),wehave\
\
$$\
\\alpha\\in\\mathcal{A}\
$$\
\
(2.3)\
\
$$\
p, q \\in U \_ {\\alpha} ^ {\\prime}: = \\phi\_ {\\alpha} ^ {- 1} \\left(\\left(- \\frac {3}{2}, \\frac {3}{2}\\right) ^ {n}\\right)\
$$\
\
$$\
C^{-1}d(p,q)\\leq\|\\phi\_{\\alpha}(p)-\\phi\_{\\alpha}(q)\|\\leq C d(p,q);\
$$\
\
(2) _for_ 𝑝, 𝑞 ∈ _𝑀,let_ 𝐷(𝑝, 𝑞) _denotethesmallestnumber_ 𝐷 ∈ ℕ0 _forwhichthereexist_\
elements 𝛼0, 𝛼1,..., 𝛼𝐷 ∈ 𝒜 with 𝑝 ∈ 𝑈𝛼0,further 𝑈𝛼 ∩ 𝑈𝛼 ≠ ∅ for 𝑖 = 0,...,\
𝑖 𝑖+1\
𝐷 − 1,andfinally 𝑞 ∈ 𝑈𝛼𝐷;then\
\
$$\
p, q \\in M, \\text {l e t} D (p, q)\
$$\
\
$$\
D \\in \\mathbb {N} \_ {0}\
$$\
\
$$\
\\alpha\_ {0}, \\alpha\_ {1}, \\dots , \\alpha\_ {D} \\in \\mathcal {A}\
$$\
\
$$\
p \\in U \_ {\\alpha\_ {0}}\
$$\
\
$$\
U \_ {\\alpha\_ {i}} \\cap U \_ {\\alpha\_ {i + 1}} \\neq \\emptyset f o r i = 0, \\dots ,\
$$\
\
$$\
q \\in U \_ {\\alpha\_ {D}},\
$$\
\
$$\
D - 1\
$$\
\
(2.4)\
\
$$\
\\delta\_{0}D(p,q)\\leq d(p,q)\\leq\\delta\_{0}^{-1}(D(p,q)+1).\
$$\
\
_Thesameremainstrue,foradifferentconstant_ 𝛿0 \> _0,ifweusethesmallersets_\
𝑈𝛼′ inthedefinitionof 𝐷(𝑝, 𝑞).\
\
$$\
\\delta\_ {0} > 0,\
$$\
\
$$\
U \_ {\\alpha} ^ {\\prime}\
$$\
\
$$\
D(p,q)\
$$\
\
Thesamemetric𝑑 isalsocompatiblewithanyotherb.g.structure𝔅′ thatisstronglycom-\
_patiblewith_ 𝔅.\
\
$$\
\\mathfrak{B}^{\\prime}\
$$\
\
Proof. For 𝑝, 𝑞 ∈ 𝑀,definetheset 𝒞𝑝,𝑞 ofalltriples (𝛾, 𝑇, 𝐼) ofpiecewisesmoothcurves\
𝛾 ∶ \[0, 1\] → 𝑀 with 𝛾(0) = 𝑝, 𝛾(1) = 𝑞,andtuples 𝑇 = (𝑡0, . . . , 𝑡𝑘), 𝐼 = (𝛼0, . . . , 𝛼𝑘−1)\
where 0 = 𝑡0 < 𝑡1 < . . . < 𝑡𝑘 = 1, and 𝛾\|\[𝑡,𝑡\]is smooth for 𝑖 = 0, ..., 𝑘 − 1 and\
𝑖 𝑖+1\
containedin 𝑈𝛼𝑖. Wethenset\
\
$$\
p,q\\in M\
$$\
\
$$\
\\mathcal{C}\_{p,q}\
$$\
\
$$\
(\\gamma,T,I)\
$$\
\
$$\
\\gamma : \[ 0, 1 \] \\rightarrow\
$$\
\
$$\
\\gamma (0) = p, \\gamma (1) = q\
$$\
\
$$\
T=(t\_0,\\ldots,t\_k),I=(\\alpha\_0,\\ldots,\\alpha\_{k-1})\
$$\
\
$$\
0 = t \_ {0} < t \_ {1} < \\dots < t \_ {k} = 1\
$$\
\
$$\
\\gamma \| \_ {\[ t \_ {i}, t \_ {i + 1} \]}\
$$\
\
$$\
i = 0, \\dots , k - 1\
$$\
\
$$\
U\_{\\alpha\_{i}}\
$$\
\
(2.5)\
\
$$\
L(\\gamma,T,I):=\\sum\_{i=0}^{k-1}L(\\phi\_{\\alpha\_{i}}\\circ\\gamma\| _{\[t_{i},t\_{i+1}\]}),\\qquad d(p,q):=\\operatorname\*{i n f} _{(\\gamma,T,I)\\in\\mathcal{C}_{p,q}}L(\\gamma,T,I);\
$$\
\
here,foracurve 𝛽 ∶ \[𝑎, 𝑏\] → (−2, 2)\
length. Theset 𝒞𝑝,𝑞\
\
𝑛,wewrite 𝐿(𝛽) = ∫\
isnonemptysincethesets 𝑈𝛼\
\
𝑎𝑏 \|𝛽′\
cover 𝑀.\
\
(𝑡)\| d𝑡 foritsEuclidean\
\
$$\
\\beta : \[ a, b \] \\rightarrow (- 2, 2) ^ {n}\
$$\
\
$$\
L(\\beta)=\\int\_{a}^{b}\|\\beta'(t)\|\
$$\
\
$$\
U\_{\\alpha}\
$$\
\
$$\
\\mathcal{C}\_{p,q}\
$$\
\
Inthesubsequentarguments, 𝑐, 𝑐′ and 𝐶 denoteconstantswhichmayvaryfromline\
tolinebutwhichareuniformforallpoints 𝑝, 𝑞 andallcharts. Thelowerboundin(2.3)\
follows(for 𝐶 = 1)bytaking 𝜙𝛼 ∘ 𝛾 tobetheaffinelinearcurvefrom 𝜙𝛼(𝑝) to 𝜙𝛼(𝑞).\
For the upper bound, consider any (𝛾, 𝑇, 𝐼) ∈ 𝒞𝑝,𝑞. Suppose that 𝛾(\[0, 1\]) ⊂ 𝑈𝛼. In\
viewoftheuniformboundsonthe 𝒞1-normsofthetransitionfunctionsbetween 𝑈𝛼\
and 𝑈𝛽 with 𝑈𝛼 ∩ 𝑈𝛽 ≠ ∅,wehave 𝐿(𝛾, 𝑇, 𝐼) ≥ 𝑐\|𝜙𝛼(𝑝) − 𝜙𝛼(𝑞)\|. Ontheotherhand,\
if 𝛾(\[0, 1\]) isnotcontainedin 𝑈𝛼,thereexists 𝑡0 ∈ (0, 1) with 𝛾(𝑡0) ∈ 𝜙−1𝛼 (𝜕(\[− 47, 47\]𝑛))\
and 𝛾(\[0, 𝑡0)) ⊂ 𝜙−1𝛼 ((− 47, 47)𝑛). Since 𝜙𝛼(𝑝) ∈ (− 3/2, 3/2)𝑛, the length of 𝜙𝛼 ∘ 𝛾\|\[0,𝑡\]\
0\
exceedssomeuniversalconstant 𝑐 > 0,whichislargerthanaconstanttimes \|𝜙𝛼(𝑝) −\
𝜙𝛼(𝑞)\| (since \|𝜙𝛼(𝑝) − 𝜙𝛼(𝑞)\| ≤ \|𝜙𝛼(𝑝)\| \+ \|𝜙𝛼(𝑞)\| < 4√𝑛). Thisestablishes(2.3).\
\
$$\
c, c ^ {\\prime}\
$$\
\
$$\
C = 1)\
$$\
\
$$\
\\phi\_ {\\alpha} (p)\
$$\
\
$$\
\\phi\_ {\\alpha} \\circ \\gamma\
$$\
\
$$\
\\phi\_ {\\alpha} (q)\
$$\
\
$$\
\\left(\\gamma,T,I\\right)\\in\\mathcal{C}\_{p,q}\
$$\
\
$$\
\\gamma(\[0,1\])\\subset U\_{\\alpha}\
$$\
\
$$\
\\mathcal{C}^{1}\
$$\
\
$$\
U\_{\\alpha}\
$$\
\
$$\
U\_{\\beta}\
$$\
\
$$\
U \_ {\\alpha} \\cap U \_ {\\beta} \\neq \\emptyset\
$$\
\
$$\
L (\\gamma , T, I) \\geq c \| \\phi\_ {\\alpha} (p) - \\phi\_ {\\alpha} (q)\
$$\
\
$$\
\\gamma(t\_0)\\in\\phi\_{\\alpha}^{-1}(\\partial(\[-\\frac{7}{4},\\frac{7}{4}\]^n))\
$$\
\
$$\
t \_ {0} \\in (0, 1)\
$$\
\
$$\
\\mathrm {f} \\gamma (\[ 0, 1 \])\
$$\
\
$$\
U\_{\\alpha}\
$$\
\
$$\
\\gamma (\[ 0, t \_ {0})) \\subset \\phi\_ {\\alpha} ^ {- 1} ((- \\frac {7}{4}, \\frac {7}{4}) ^ {n})\
$$\
\
$$\
\\phi\_ {\\alpha} (p) \\in \\left(- \\frac {3}{2}, \\frac {3}{2}\\right) ^ {n}\
$$\
\
$$\
\\phi\_ {\\alpha} \\circ \\gamma \| \_ {\[ 0, t \_ {0} \]}\
$$\
\
$$\
\\phi\_ {\\alpha} (q)\
$$\
\
$$\
c > 0\
$$\
\
$$\
\|\\phi\_{\\alpha}(p)-\\phi\_{\\alpha}(q)\|\\leq\|\\phi\_{\\alpha}(p)\|+\|\\phi\_{\\alpha}(q)\|<4\\sqrt{n}\
$$\
\
$$\
\\phi\_{\\alpha}(p)-\
$$\
\
Turningto(2.4),weobservethattheupperboundfollowsbyconcatenating 𝐷(𝑝, 𝑞)+\
1 many curves, the 𝑖-th of which is linear in 𝑈𝛼𝑖−1. To prove the lower bound, select\
(𝛾, 𝑇, 𝐼) ∈ 𝒞𝑝,𝑞 with 𝐿(𝛾, 𝑇, 𝐼) ≤ 2𝑑(𝑝, 𝑞). Since 𝑀 iscoveredbythesets 𝜙−1𝛼 ((−1, 1)𝑛),\
wemaymodify 𝑇 and 𝐼 suchthat 𝛾(𝑡𝑖) ∈ 𝜙−1𝛼 (\[−1, 1\]𝑛) and 𝛾\|\[𝑡,𝑡\]∈ 𝜙−1𝛼 (\[−3/2, 3/2\]𝑛)\
𝑖 𝑖 𝑖+1 𝑖\
forall 𝑖;inviewoftheuniform 𝒞1 boundsonthe 𝜏𝛽𝛼,wehave\
\
$$\
\\left(\\gamma,T,I\\right)\\in\\mathcal{C}\_{p,q}\
$$\
\
$$\
U \_ {\\alpha\_ {i - 1}}\
$$\
\
$$\
D(p,q)+\
L (\\gamma , T, I) \\leq 2 d (p, q)\
$$\
\
$$\
\\phi\_ {\\alpha} ^ {- 1} \\left((- 1, 1) ^ {n}\\right)\
$$\
\
$$\
\\gamma \\left(t \_ {i}\\right) \\in \\phi\_ {\\alpha\_ {i}} ^ {- 1} \\left(\[ - 1, 1 \] ^ {n}\\right)\
$$\
\
$$\
\\gamma\| _{\[t_{i},t\_{i+1}\]}\\in\\phi\_{\\alpha\_{i}}^{-1}(\[-\\frac{3}{2},\\frac{3}{2}\]^{n})\
$$\
\
$$\
\\tau\_ {\\beta \\alpha}\
$$\
\
$$\
\\mathcal{C}^{1}\
$$\
\
(2.6)\
\
$$\
L (\\gamma , T, I) = \\sum\_ {i = 0} ^ {k - 1} L \_ {i} \\leq C d (p, q), \\quad L \_ {i} := L \\left(\\phi\_ {\\alpha\_ {i}} \\circ \\gamma \| \_ {\[ t \_ {i}, t \_ {i + 1} \]}\\right),\
$$ after this modification. For a small constant 𝑐 > 0, to be determined below, we furthermore subdivide each segment 𝛾\|\[𝑡,𝑡\]into a finite number of segments each of\
𝑖 𝑖+1\
which has length ≤ 𝑐; this modification does not change the value of 𝐿(𝛾, 𝑇, 𝐼). We\
nowgroupthetermsinthesumin(2.6): weset 𝑖0 = 0 anddefine 𝑖𝑙 for 𝑙 ≥ 1 inductivelyasfollows,aslongas 𝑖𝑙−1 ≤ 𝑘: welet 𝑖𝑙 ≥ 𝑖𝑙−1 \+ 1 tobethelargestinteger ≤ 𝑘\
𝑖 −1\
suchthat ∑ 𝑙 𝐿𝑖 < 𝑐. (Theexistenceofsuchanindex 𝑖𝑙 usesthat 𝐿𝑖 < 𝑐 forall 𝑖.)\
𝑖=𝑖𝑙−1\
Since 𝛾(𝑡𝑖𝑙−1) ∈ 𝜙−1𝛼 (\[−1, 1\]𝑛),weconclude,forsufficientlysmall 𝑐,that\
𝑖𝑙−1\
\
$$\
c > 0\
$$\
\
$$\
\\gamma \\mid\_ {\[ t \_ {i}, t \_ {i + 1} \]}\
$$\
\
$$\
\\leq c;\
$$\
\
$$\
L(\\gamma,T,I)\
$$\
\
$$\
i\_{l}\
$$\
\
$$\
i \_ {0} = 0\
$$\
\
$$\
l \\geq 1\
$$\
\
$$\
i \_ {l - 1} \\leq k:\
$$\
\
$$\
i \_ {l} \\geq i \_ {l - 1} + 1\
$$\
\
$$\
\\leq k\
$$\
\
$$\
\\sum\_ {i = i \_ {l - 1}} ^ {i \_ {l} - 1} L \_ {i} < c\
$$\
\
$$\
i\_{l}\
$$\
\
$$\
L \_ {i} < c\
$$\
\
$$\
\\gamma(t\_{i\_{l-1}})\\in\\dot{\\phi} _{\\alpha_{i\_{l-1}}}^{-1}(\[-1,1\]^n)\
$$\
\
(2.7)\
\
$$\
\\gamma \| \_ {\[ t \_ {i \_ {l - 1}}, t \_ {i \_ {l}} \]} \\subset \\phi\_ {\\alpha\_ {i \_ {l - 1}}} ^ {- 1} ((- 2, 2) ^ {n}).\
$$\
\
Let ℓ ̄ ∈ ℕ0 be the index with 𝑖ℓ+1̄= 𝑘. In the case ℓ ̄ = 0, the curve 𝛾 is entirely\
containedin 𝑈𝛼,so 𝐷(𝑝, 𝑞) = 0 and(2.4)istriviallysatisfied. Otherwise,notethatfor\
𝑖0\
𝑖 −1\
𝑙 ≤ ℓ − 1̄ wehave ∑ 𝑙+2 𝐿𝑖 ≥ 𝑐 bymaximalityof 𝑖𝑙,andtherefore\
𝑖=𝑖𝑙\
\
$$\
\\bar {\\ell} \\in \\mathbb {N} \_ {0}\
$$\
\
$$\
i \_ {\\bar {\\ell} + 1} = k\
$$\
\
$$\
\\bar{\\ell}=0\
$$\
\
$$\
\\gamma\
$$\
\
$$\
U\_{\\alpha\_{i\_0}}\
$$\
\
$$\
D (p, q) = 0\
$$\
\
$$\
l \\leq \\bar {\\ell} - 1\
$$\
\
$$\
\\sum\_ {i = i \_ {l}} ^ {i \_ {l + 2} - 1} L \_ {i} \\geq c\
$$\
\
$$\
i\_{l},\
$$\
\
$$\
\\frac{\\bar{\\ell}c}{2}\\leq\\frac{1}{2}\\sum\_{l=0}^{\\bar{\\ell}-1}\\sum\_{i=i\_l}^{i\_{l+2}-1}L\_i\\leq\\sum\_{i=0}^{k-1}L\_i\\leq Cd(p,q).\
$$\
\
This gives ℓ ̄ ≤ 2𝐶 𝑑(𝑝, 𝑞). But by (2.7), we have 𝐷(𝑝, 𝑞) ≤ ℓ, and we have thereforē\
𝑐\
𝑐\
proved (2.4) for 𝛿0 = 2𝐶. The argument for the sets 𝑈𝛼′ in place of 𝑈𝛼 is analogous,\
exceptonereplaces \[− 3/2, 3/2\]𝑛 abovebythesmallerset \[−45, 45\]𝑛.\
\
$$\
\\bar{\\ell}\\leq\\frac{2C}{c}d(p,q)\
$$\
\
$$\
D (p, q) \\leq \\bar {\\ell},\
$$\
\
$$\
\\dot{\\delta}\_{0}=\\frac{c}{2C}\
$$\
\
$$\
U \_ {\\alpha} ^ {\\prime}\
$$\
\
$$\
U\_{\\alpha}\
$$\
\
$$\
\[ \- \\frac {3}{2}, \\frac {3}{2} \] ^ {n}\
$$\
\
$$\
\[-\\frac{5}{4},\\frac{5}{4}\]^n\
$$\
\
$$\
\\tilde{\\mathfrak{B}}\
$$\
\
Toprovethefinalclaim,considertheunion 𝔅̃ oftheb.g.structures 𝔅 and 𝔅′,which\
isitselfab.g.structure;definingametric 𝑑̃ foritasabove,onethenfindsthat 𝐶−1𝑑 ≤̃\
𝑑 ≤ 𝐶𝑑̃ for some constant 𝐶. The same holds for the metric 𝑑′, and thus 𝐶−2𝑑′ ≤\
𝑑 ≤ 𝐶2𝑑′, from which one obtains (2.3) and (2.4) for 𝑑′ in place of 𝑑, with different\
constants. □\
\
$$\
\\mathfrak{B}^{\\prime}\
$$\
\
$$\
\\tilde{d}\
$$\
\
$$\
d\\leq C\\tilde{d}\
$$\
\
$$\
C ^ {- 1} \\tilde {d} \\leq\
$$\
\
$$\
d'\
$$\
\
$$\
C ^ {- 2} d ^ {\\prime} \\leq\
$$\
\
$$\
d \\leq C ^ {2} d ^ {\\prime}\
$$\
\
$$\
d'\
$$\
\
$$\
d,\
$$\
\
## Corollary2.5\
\
_thatfor𝑝_ ∈ 𝜙\
_(andthus_ \|𝜙\
\
(Shortdistances)\
−1𝛼 (\[−1, 1\]𝑛)and\
𝛼(𝑝) − 𝜙𝛼(𝑞)\| < 𝐶𝑑(𝑝, 𝑞)\
\
**.** _Let_ 𝑑 _beasinProposition_ 2.4. _Thereexists_ 𝛿1 \> 0 _such_\
𝑞 ∈ 𝑀 with𝑑(𝑝, 𝑞) < 𝛿1,wehave𝑞 ∈ 𝑈𝛼 = 𝜙−1𝛼 ((−2, 2)𝑛)\
_)._\
\
$$\
\\delta\_{1}>0\
$$\
\
$$\
p\\in\\phi\_{\\alpha}^{-1}(\[-1,1\]^n)\
$$\
\
$$\
q\\in M\
$$\
\
$$\
d (p, q) < \\delta\_ {1}\
$$\
\
$$\
q \\in U \_ {\\alpha} = \\phi\_ {\\alpha} ^ {- 1} ((- 2, 2) ^ {n})\
$$\
\
$$\
\\left\| \\phi\_ {\\alpha} (p) - \\phi\_ {\\alpha} (q) \\right\| < C d (p, q))\
$$\
\
Proof. Ifwetake 𝛿1 < 𝛿0,thenbyProposition 2.4(2),thereexists 𝑈𝛽 containingboth\
𝑝 and 𝑞,and \|𝜙𝛽(𝑝) − 𝜙𝛽(𝑞)\| < 𝐶𝛿1. Considerthecurve 𝛾(𝑠) = 𝜙−1𝛽 (𝜙𝛽(𝑝) \+ 𝑠\[𝜙𝛽(𝑞) −\
𝜙𝛽(𝑝)\]), 𝑠 ∈ \[0, 1\], in 𝑈𝛽; once we show that 𝛾 remains also in 𝑈𝛼, then \|𝜙𝛼(𝑝) −\
𝜙𝛼(𝑞)\| < 𝐶𝐶′𝛿1 < 1 (forsmall 𝛿1 \> 0)where 𝐶′ boundsthe 𝒞1-normofthetransition\
function 𝜏𝛼𝛽. Now 𝛾(0) = 𝑝 ∈ 𝑈𝛼,andthus 𝜙𝛼(𝛾(𝑠)) = 𝜏𝛼𝛽(𝜙𝛽(𝑝) \+ 𝑠\[𝜙𝛽(𝑞) − 𝜙𝛽(𝑝)\])\
iswell-definedforsmall 𝑠 andattainsavaluein \[−1, 1\]𝑛 for 𝑠 = 0. Let 𝐼 ⊂ \[0, 1\] denote\
thesetofall 𝑠0 ∈ \[0, 1\] suchthat 𝛾(𝑠) ∈ 𝜙−1𝛼 (\[−3/2, 3/2\]𝑛) for 𝑠 ∈ \[0, 𝑠0\]. Then 𝐼 isclosed;\
but for 𝑠0 ∈ 𝐼, we have 𝑑(𝜙𝛼(𝛾(𝑠0)), \[−1, 1\]𝑛) ≤ 𝐶𝐶′𝛿1 using the 𝒞1-bounds on 𝜏𝛼𝛽,\
andthus 𝛾(𝑠0) ∈ 𝜙−1𝛼 (\[− 45, 45\]𝑛) ifwefix 𝛿1 \> 0 sufficientlysmall. Therefore,asmall\
neighborhoodof 𝑠0 liesin 𝐼. Thisimpliesthat 𝐼 isopen. Since 𝐼 ∋ 0 isnonempty,we\
aredone. □\
\
$$\
\\delta\_ {1} < \\delta\_ {0}\
$$\
\
$$\
U\_{\\beta}\
$$\
\
$$\
q,\
$$\
\
$$\
\\left\| \\phi\_ {\\beta} (p) - \\phi\_ {\\beta} (q) \\right\| < C \\delta\_ {1}\
$$\
\
$$\
\\gamma (s) = \\phi\_ {\\beta} ^ {- 1} \\left(\\phi\_ {\\beta} (p) + s \\left\[ \\phi\_ {\\beta} (q) - \\right.\\right.\
U \_ {\\beta};\
$$\
\
$$\
\\phi\_ {\\beta} (p) \]), s \\in \[ 0, 1 \]\
$$\
\
$$\
\\gamma\
$$\
\
$$\
U\_{\\alpha},\
$$\
\
$$\
\\left\| \\phi\_ {\\alpha} (p) - \\right.\
\\phi\_ {\\alpha} (q) \| < C C ^ {\\prime} \\delta\_ {1} < 1\
$$\
\
$$\
\\delta\_{1}>0)\
$$\
\
$$\
\\mathcal{C}^{1}\
$$\
\
$$\
C'\
$$\
\
$$\
\\gamma(0)=p\\in U\_{\\alpha}\
$$\
\
$$\
\\tau\_{\\alpha\\beta}\
$$\
\
$$\
\\phi\_{\\alpha}(\\gamma(s))=\\tau\_{\\alpha\\beta}(\\phi\_{\\beta}(p)+s\[\\phi\_{\\beta}(q)-\\phi\_{\\beta}(p)\])\
$$\
\
$$\
s \_ {0} \\in \[ 0, 1 \]\
$$\
\
$$\
I \\subset \[ 0, 1 \]\
$$\
\
$$\
s = 0.\
$$\
\
$$\
s \_ {0} \\in I\
$$\
\
$$\
s \\in \[ 0, s \_ {0} \]\
$$\
\
$$\
\\gamma (s) \\in \\phi\_ {\\alpha} ^ {- 1} \\left(\\left\[ - \\frac {3}{2}, \\frac {3}{2} \\right\] ^ {n}\\right)\
$$\
\
$$\
d \\left(\\phi\_ {\\alpha} \\left(\\gamma \\left(s \_ {0}\\right)\\right), \[ - 1, 1 \] ^ {n}\\right) \\leq C C ^ {\\prime} \\delta\_ {1}\
$$\
\
$$\
\\mathcal{C}^{1}\
$$\
\
$$\
\\gamma \\left(s \_ {0}\\right) \\in \\phi\_ {\\alpha} ^ {- 1} \\left(\\left\[ - \\frac {5}{4}, \\frac {5}{4} \\right\] ^ {n}\\right)\
$$\
\
$$\
\\tau\_{\\alpha\\beta}\
$$\
\
$$\
\\delta\_ {1} > 0\
$$\
\
$$\
s\_{0}\
$$\
\
2.3. **Partitionsandrefinements.** Werecordtwotechnicalresultsrelatedtocovering\
propertiesoftheunitcells. Webeginwithapartitionof 𝑀 intofinitelymanyunions\
ofpairwisedisjointunitcells.\
\
* * *\
\
Lemma2.6 (Partitionofdistinguishedcharts). Letℓ < 2 andset𝑈𝛼(ℓ) ≔ 𝜙−1𝛼 ((−ℓ, ℓ)𝑛).\
𝐽\
Thereexist 𝐽 < ∞ andapartition 𝒜 = ⨆ 𝒜𝑗 of 𝒜 suchthatforeach 𝑗 = 1,..., 𝐽,any\
𝑗=1\
twosets 𝑈𝛼(ℓ), 𝑈𝛽(ℓ) with 𝛼, 𝛽 ∈ 𝒜𝑗 aredisjoint.\
\
$$\
U \_ {\\alpha} (\\ell) := \\phi\_ {\\alpha} ^ {- 1} ((- \\ell , \\ell) ^ {n})\
$$\
\
$$\
\\ell < 2\
$$\
\
$$\
\\mathcal{A}=\\bigsqcup\_{j=1}^{J}\\mathcal{A}\_{j}\
$$\
\
$$\
j = 1, \\dots , J,\
$$\
\
$$\
U \_ {\\alpha} (\\ell), U \_ {\\beta} (\\ell)\
$$\
\
$$\
\\alpha , \\beta \\in \\mathcal {A} \_ {j}\
$$\
\
_Proof._ Saythatasubset ℬ ⊂ 𝒜 satisfiesthe _disjointnessproperty_ ifforall 𝛼, 𝛽 ∈ ℬ one\
has 𝑈𝛼(ℓ) ∩ 𝑈𝛽(ℓ) = ∅. Pickany 𝛼1 ∈ 𝒜, andtake 𝒜1 ⊂ 𝒜 tobeamaximalsubset\
satisfyingthedisjointnessproperty. If 𝒜1 ≠ 𝒜,pick 𝛼2 ∈ 𝒜 andtake 𝒜2 ⊂ 𝒜 ⧵ 𝒜1 to\
beamaximalsubsetsatisfyingthedisjointnessproperty. Definesubsets 𝒜𝑗 for 𝑗 = 1,\
2,... inductivelyaslongas 𝒜1 ∪ ⋯ ∪ 𝒜𝑗 ≠ 𝒜. Let 𝐽 ∈ ℕ ∪ {∞} bethesupremumof 𝑗;\
weneedtoshowthat 𝐽 isfinite.\
\
$$\
\\mathcal {B} \\subset \\mathcal {A}\
$$\
\
$$\
\\alpha,\\beta\\in\\mathcal{B}\
$$\
\
$$\
U \_ {\\alpha} (\\ell) \\cap U \_ {\\beta} (\\ell) = \\emptyset\
$$\
\
$$\
\\alpha\_{1}\\in\\mathcal{A}\
$$\
\
$$\
\\mathcal {A} \_ {1} \\subset \\mathcal {A}\
$$\
\
$$\
\\mathcal{A}\_{1}\\neq\\mathcal{A}\
$$\
\
$$\
\\alpha\_ {2} \\in \\mathcal {A}\
$$\
\
$$\
\\mathcal {A} \_ {2} \\subset \\mathcal {A} \\backslash \\mathcal {A} \_ {1}\
$$\
\
$$\
\\mathcal {A} \_ {j}\
$$\
\
$$\
j = 1\
$$\
\
$$\
2,..\
$$\
\
$$\
\\mathcal {A} \_ {1} \\cup \\dots \\cup \\mathcal {A} \_ {j} \\neq \\mathcal {A}\
$$\
\
$$\
J \\in \\mathbb {N} \\cup {\\infty }\
$$\
\
Fix 𝜖 > 0 withthefollowingproperty: forall 𝛼, 𝛽, 𝛾 ∈ 𝒜, 𝑝 ∈ 𝑈𝛼(ℓ) ∩ 𝑈𝛽(ℓ),and\
𝑞 ∈ 𝑈𝛼(ℓ) ∩ 𝑈𝛾(ℓ) with \|𝜙𝛼(𝑝) − 𝜙𝛼(𝑞)\| < 𝜖, one has 𝑞 ∈ 𝑈𝛽 (and symmetrically\
𝑝 ∈ 𝑈𝛾); such an 𝜖 can be chosen to depend only on ℓ and on the 𝒞1-norms of the\
transitionfunctions 𝜏𝛽𝛼. Fixthen 𝐽0,onlydependingon 𝜖, 𝑛,andtheconstant 𝐴 ∈ ℕ\
from Definition 1.2(1), such that for all 𝐽0-tuples of points in (−ℓ, ℓ)𝑛 there exists a\
subsetof 𝐴 + 1 manypointswithpairwisedistanceslessthan 𝜖. Weclaimthat 𝐽 ≤ 𝐽0.\
𝐽0\
Supposethiswerefalse, andlet 𝛼 ∈ 𝒜 ⧵ ⋃ 𝒜𝑗. Bythemaximalityofthesets 𝒜𝑗,\
𝑗=1\
thereexists,foreach 𝑗 = 1,..., 𝐽0,apoint 𝑝𝑗 ∈ 𝑈𝛼(ℓ) ∩ 𝑈𝛼′ (ℓ) forsome 𝛼𝑗′ ∈ 𝒜𝑗. By\
𝑗\
relabelingthepoints,wemayassumethat \|𝜙𝛼(𝑝1) − 𝜙𝛼(𝑝𝑗)\| < 𝜖 forall 𝑗 = 1,..., 𝐴 + 1.\
𝐴+1\
Butthisimpliesthat 𝑝1 ∈ ⋂ 𝑈𝛼′,incontradictiontoDefinition 1.2(1). □\
𝑘=1𝑘\
\
$$\
\\epsilon > 0\
$$\
\
$$\
\\alpha,\\beta,\\gamma\\in\\mathcal{A},\\mathrm{p}\\in U\_{\\alpha}(\\ell)\\cap U\_{\\beta}(\\ell)\
$$\
\
$$\
q \\in U \_ {\\alpha} (\\ell) \\cap U \_ {\\gamma} (\\ell)\
$$\
\
$$\
\\left\| \\phi\_ {\\alpha} (p) - \\phi\_ {\\alpha} (q) \\right\| < \\epsilon ,\
$$\
\
$$\
q\\in U\_{\\beta}\
$$\
\
$$\
p\\in U\_{\\gamma})\
$$\
\
$$\
\\ell\
$$\
\
$$\
\\mathcal{C}^{1}\
$$\
\
$$\
\\tau\_ {\\beta \\alpha}\
$$\
\
$$\
J\_{0},\
$$\
\
$$\
A \\in \\mathbb {N}\
$$\
\
$$\
(\- \\ell , \\ell) ^ {n}\
$$\
\
$$\
J \_ {0} \\text{-tuples}\
$$\
\
$$\
J \\leq J \_ {0}\
$$\
\
$$\
\\alpha \\in \\mathcal {A} \\backslash \\bigcup\_ {j = 1} ^ {J \_ {0}} \\mathcal {A} \_ {j}\
$$\
\
$$\
\\mathcal {A} \_ {j}\
$$\
\
$$\
j=1,\\ldots,J\_0,\
$$\
\
$$\
p \_ {j} \\in U \_ {\\alpha} (\\ell) \\cap U \_ {\\alpha\_ {i} ^ {\\prime}} (\\ell)\
$$\
\
$$\
\\alpha\_ {j} ^ {\\prime} \\in \\mathcal {A} \_ {j}\
$$\
\
$$\
\\left\| \\phi\_ {\\alpha} \\left(p \_ {1}\\right) - \\phi\_ {\\alpha} \\left(p \_ {j}\\right) \\right\| < \\epsilon\
$$\
\
$$\
j=1,\\cdots,A+1\
$$\
\
$$\
p\_{1}\\in\\bigcap\_{k=1}^{A+1}U\_{\\alpha\_{k}^{\\prime}}\
$$\
\
Theproofalsoyieldsthefollowingusefulresult:\
\
Lemma2.7 (Overlapswithagivenchart). Let ℓ < 2 andset 𝑈𝛼(ℓ) ≔ 𝜙−1𝛼 ((−ℓ, ℓ)𝑛).\
_Thenthereexists_ 𝐽0 < ∞ _suchthatforeach_ 𝛼 ∈ _𝒜,thereareatmost_ 𝐽0 _pairwisedistinct_\
𝛽 ∈ 𝒜, 𝛽 ≠ 𝛼,suchthat 𝑈𝛼(ℓ) ∩ 𝑈𝛽(ℓ) ≠ ∅.\
\
$$\
\\ell < 2\
$$\
\
$$\
U \_ {\\alpha} (\\ell) := \\phi\_ {\\alpha} ^ {- 1} ((- \\ell , \\ell) ^ {n})\
$$\
\
$$\
J\_{0}<\\infty\
$$\
\
$$\
\\alpha \\in \\mathcal {A}\
$$\
\
$$\
J\_{0}\
$$\
\
$$\
\\beta\\in\\mathcal{A},\\beta\\neq\\alpha,\
$$\
\
$$\
U \_ {\\alpha} (\\ell) \\cap U \_ {\\beta} (\\ell) \\neq \\emptyset\
$$\
\
_Proof._ Let 𝜖 and 𝐽0 beasinthepreviousproof. Supposethereexist 𝛼 ∈ 𝒜 and 𝐽0 \+ 1\
manypairwisedistinct 𝛼1, ..., 𝛼𝐽 +1∈ 𝒜, 𝛼𝑗 ≠ 𝛼, suchthat 𝑈𝛼(ℓ) ∩ 𝑈𝛼𝑗 (ℓ) ≠ ∅ for\
0\
all 𝑗 = 1, ..., 𝐽0 \+ 1\. Pick 𝑝𝑗 ∈ 𝑈𝛼(ℓ) ∩ 𝑈𝛼𝑗 (ℓ); upon relabeling, we may assume\
𝐴+1\
that \|𝜙𝛼(𝑝1) − 𝜙𝛼(𝑝𝑗)\| < 𝜖 for all 𝑗 = 1, ..., 𝐴 + 1. This implies 𝑝1 ∈ ⋂ 𝑈𝛼𝑘;\
𝑘=1\
contradiction. □\
\
$$\
J\_{0}\
$$\
\
$$\
\\alpha \\in \\mathcal {A}\
$$\
\
$$\
J \_ {0} + 1\
$$\
\
$$\
\\alpha\_ {1}, \\dots , \\alpha\_ {J \_ {0} + 1} \\in \\mathcal {A}, \\alpha\_ {j} \\neq \\alpha ,\
$$\
\
$$\
U \_ {\\alpha} (\\ell) \\cap U \_ {\\alpha\_ {j}} (\\ell) \\neq \\emptyset\
$$\
\
$$\
j = 1, \\dots , J \_ {0} + 1\
$$\
\
$$\
p \_ {j} \\in U \_ {\\alpha} (\\ell) \\cap U \_ {\\alpha\_ {j}} (\\ell);\
$$\
\
$$\
\\left\| \\phi\_ {\\alpha} \\left(p \_ {1}\\right) - \\phi\_ {\\alpha} \\left(p \_ {j}\\right) \\right\| < \\epsilon\
$$\
\
$$\
j = 1, \\dots , A + 1\
$$\
\
$$\
p\_{1}\\in\\bigcap\_{k=1}^{A+1}U\_{\\underline{\\alpha\_{k}}};\
$$\
\
The following result provides a convenient modification of a given b.g. structure\
whichwillbeusefulforstudyingcompositionsofps.d.o.swhicharegivenviasumsof\
quantizationsinlocalcharts. (SeetheproofofTheorem 3.52.)\
\
**Lemma 2.8** (Refinement). _Let_ 1 < ℓ1 < ℓ2 < _2\. Then there exists a b.g. structure_\
𝔅′ = {(𝑈𝛼′′, 𝜙𝛼′′)} on𝑀 whichisstronglycompatiblewith𝔅suchthatif𝜙𝛼′−1′((−ℓ1, ℓ1)𝑛)∩\
𝜙′−1𝛽′((−ℓ1, ℓ1)𝑛) ≠ ∅,then 𝜙′−1𝛽′((−ℓ1, ℓ1)𝑛) ⊂ 𝜙𝛼′−1′((−ℓ2, ℓ2)𝑛).\
\
$$\
1 < \\ell\_ {1} < \\ell\_ {2} < 2\
$$\
\
$$\
\\mathfrak {B} ^ {\\prime} = \\left{\\left(U \_ {\\alpha^ {\\prime}} ^ {\\prime}, \\phi\_ {\\alpha^ {\\prime}} ^ {\\prime}\\right) \\right}\
$$\
\
$$\
i f \\phi\_ {\\alpha^ {\\prime}} ^ {\\prime - 1} \\left(\\left(- \\ell\_ {1}, \\ell\_ {1}\\right) ^ {n}\\right) \\cap\
$$\
\
$$\
\\phi\_ {\\beta^ {\\prime}} ^ {\\prime - 1} \\left(\\left(- \\ell\_ {1}, \\ell\_ {1}\\right) ^ {n}\\right) \\neq \\emptyset\
$$\
\
$$\
\\phi\_{\\beta^{\\prime}}^{\\prime-1}\\left(\\left(-\\ell\_{1},\\ell\_{1}\\right)^{n}\\right)\\subset\\phi\_{\\alpha^{\\prime}}^{\\prime-1}\\left(\\left(-\\ell\_{2},\\ell\_{2}\\right)^{n}\\right)\
$$\
\
$$\
S \\geq 3\
$$\
\
_Proof._ Fixaninteger 𝑆 ≥ 3. Wesubdivide\
\
$$\
\\phi\_{\\alpha}^{-1}\\Big(\\Big(-\\frac{3}{2},\\frac{3}{2}\\Big)^{n}\\Big)=\\bigcup\_{\\gamma\\in{\\frac{1}{8}2^{S},\\ldots,\\frac{7}{8}2^{S}-4}^{n}}V\_{\\alpha,\\gamma},\
$$\
\
$$\
V\_{\\alpha,\\gamma}:=\\phi\_{\\alpha}^{-1}(Q\_{\\gamma}),\\quad Q\_{\\gamma}=\\prod\_{j=1}^{n}\\bigl(-2+4\\cdot2^{-S}\\gamma\_{j},-2+4\\cdot(2^{-S}(\\gamma\_{j}+4))\\bigr).\
$$\
\
* * *\
\
Suppose 𝑝 ∈ 𝑉𝛼,𝛾∩𝑉 𝛽,𝛿 ≠ ∅,andsupposethat 𝑞 ∈ 𝑉 𝛽,𝛿 issuchthat \|𝜙𝛽(𝑞)−𝜙𝛽(𝑝)\|∞<\
16 ⋅ 2−𝑆 (thesidelengthof 𝑄𝛿). Inviewoftheuniform 𝒞1-boundson 𝜏𝛼𝛽,wethenalso\
have 𝑞 ∈ 𝑈𝛼 providedwechoose 𝑆 sufficientlylarge,andindeed\
1\
\
$$\
p \\in V \_ {\\alpha , \\gamma} \\cap V \_ {\\beta , \\delta} \\neq \\emptyset\
$$\
\
$$\
q\\in V\_{\\beta,\\delta}\
$$\
\
$$\
\\left\| \\phi\_ {\\beta} (q) - \\phi\_ {\\beta} (p) \\right\| \_ {\\infty} <\
$$\
\
$$\
1 6 \\cdot 2 ^ {- S}\
$$\
\
$$\
Q \_ {\\delta})\
$$\
\
$$\
\\mathcal{C}^{1}\
$$\
\
$$\
q \\in U \_ {\\alpha}\
$$\
\
$$\
\\tau\_{\\alpha\\beta}\
$$\
\
$$\
\|\\phi\_{\\alpha}(p)-\\phi\_{\\alpha}(q)\|\_{\\infty}<16C\\cdot2^{-S}<\\frac{1}{2}\
$$\
\
forsomeuniformconstant 𝐶 ≥ 1.\
\
$$\
C \\geq 1\
$$\
\
The idea is to make ℓ1-cubes very small (from the perspective of 𝔅) compared to\
ℓ2-cubes. Tothisend,fixadiffeomorphism 𝜂 ∶ ℝ → ℝ with 𝜂(−𝑥) = −𝜂(𝑥) suchthat\
𝜂(0) = 0, 𝜂(12 ⋅ 2−𝑆/2) = 1, 𝜂(16 ⋅ 2−𝑆/2) = ℓ1, 𝜂(16𝐶 ⋅ 2−𝑆/2) = ℓ2, and 𝜂(41) = 2.\
Take 𝑈𝛼,𝛾 tobethepreimageunder 𝜙𝛼 ofthecubewiththesamecenteras 𝑄𝛾 butwith\
≅\
side length 2 ⋅ 41, and let 𝜙𝛼,𝛾 ∶ 𝑈𝛼,𝛾 −→ (−2, 2)𝑛 be the composition of 𝜙𝛼 with the\
translation 𝑥 ↦ (𝑥𝑗 \+ 2 − 4 ⋅ 2−𝑆(𝛾𝑗 \+ 2))𝑗=1,. . .,𝑛(whichmaps 𝑄𝛾 to (−41, 41)𝑛)followed\
by 𝜂 × ⋯ × 𝜂. Itthenfollowsthat {(𝑈𝛼,𝛾, 𝜙𝛼,𝛾) ∶ 𝛼 ∈ 𝒜, 𝛾 ∈ {81 2−𝑆, . . . , 87 2𝑆 − 4}𝑛} isa\
b.g.structurewiththedesiredproperties. □\
\
$$\
\\ell\_ {1} \\mathrm {- c u b e s}\
$$\
\
$$\
\\eta(-x)=-\\eta(x)\
$$\
\
$$\
\\eta(0)=0,\\eta(12\\cdot2^{-S}/2)=1,\\eta(16\\cdot2^{-S}/2)=\\ell\_{1},\\eta(16C\\cdot2^{-S}/2)=\\ell\_{2},\
$$\
\
$$\
\\eta \\left(\\frac {1}{4}\\right) = 2\
$$\
\
$$\
U\_{\\alpha,\\gamma}\
$$\
\
$$\
\\phi\_ {\\alpha}\
$$\
\
$$\
Q\_{\\gamma}\
$$\
\
$$\
2 \\cdot \\frac {1}{4}\
$$\
\
$$\
\\phi\_ {\\alpha , \\gamma}: U \_ {\\alpha , \\gamma} \\xrightarrow {\\cong} (- 2, 2) ^ {n}\
$$\
\
$$\
\\phi\_ {\\alpha}\
$$\
\
$$\
x\\mapsto(x^{j}+2-4\\cdot2^{-S}(\\gamma\_{j}+2))\_{j=1,\\cdots,n}\
$$\
\
$$\
Q\_{\\gamma}\\mathrm{to}\\left(-\\frac{1}{4},\\frac{1}{4}\\right)^{n}\
$$\
\
$$\
\\eta\\times\\cdots\\times\\eta\
$$\
\
$$\
{(U\_{\\alpha,\\gamma},\\phi\_{\\alpha,\\gamma}):\\alpha\\in\\mathcal{A},\\gamma\\in{\\frac{1}{8}2^{-S},\\ldots,\\frac{7}{8}2^{S}-4}^{n}}\
$$\
\
2.4. **Compactificationandsupports.**\
∞\
notationandthuswrite 𝒞uni(𝑀) = 𝒞\
\
With 𝔅 fixedthroughout,wedropitfromthe\
∞\
uni,𝔅(𝑀),etc. Wemoreoverfixa bounded metric\
𝑑 ∶ 𝑀 × 𝑀 → \[0, 1\]\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}} ^ {\\infty} (M) = \\mathcal {C} \_ {\\mathrm {u n i}, \\mathfrak {B}} ^ {\\infty} (M)\
$$\
\
$$\
d: M \\times M \\rightarrow \[ 0, 1 \]\
$$\
\
on 𝑀 whichisweaklycompatiblewiththeboundedgeometrystructureinthesense\
thatthereexistconstants 𝛿0 < 1 and 𝐶 > 1 suchthat 𝑝 ∈ 𝜙−1𝛼 (\[−1, 1\]𝑛) and 𝑑(𝑝, 𝑞) <\
𝛿 ≤ 𝛿0 imply 𝑞 ∈ 𝜙−1𝛼 ((−2, 2)𝑛) and \|𝜙𝛼(𝑝) − 𝜙𝛼(𝑞)\| < 𝐶𝛿,andconverselyfor 𝑝, 𝑞 ∈\
𝜙−1𝛼 ((−2, 2)𝑛) with \|𝜙𝛼(𝑝) − 𝜙𝛼(𝑞)\| < 𝛿 onehas 𝑑(𝑝, 𝑞) < 𝐶𝛿. Suchafunction 𝑑 canbe\
definedby 𝑑(𝑝, 𝑞) = min (𝑑(𝑝, 𝑞), 1)̃ where 𝑑̃ isametricasinProposition 2.4.\
\
$$\
\\delta\_ {0} < 1\
$$\
\
$$\
C > 1\
$$\
\
$$\
p \\in \\phi\_ {\\alpha} ^ {- 1} (\[ - 1, 1 \] ^ {n})\
$$\
\
$$\
d (p, q) <\
$$\
\
$$\
\\delta \\leq \\delta\_ {0}\
$$\
\
$$\
q \\in \\phi\_ {\\alpha} ^ {- 1} ((- 2, 2) ^ {n})\
$$\
\
$$\
\\left\| \\phi\_ {\\alpha} (p) - \\phi\_ {\\alpha} (q) \\right\| < C \\delta\
$$\
\
$$\
p,q\\in\
$$\
\
$$\
\\phi\_ {\\alpha} ^ {- 1} \\left((- 2, 2) ^ {n}\\right)\
$$\
\
$$\
\\left\| \\phi\_ {\\alpha} (p) - \\phi\_ {\\alpha} (q) \\right\| < \\delta\
$$\
\
$$\
d (p, q) < C \\delta\
$$\
\
$$\
\\tilde{d}\
$$\
\
$$\
(\\tilde{d}(p,q),1)\
$$\
\
We denote by 𝒞0uni(𝑀) the subspace of the Banach algebra 𝒞0(𝑀) of continuous\
functions 𝑢 whichareuniformlycontinuous. Thismeansthatforall 𝜖 > 0 thereexists 𝛿 > 0 such that for all 𝛼 ∈ 𝒜 and 𝑥, 𝑦 ∈ (−2, 2)𝑛 with \|𝑥 − 𝑦\| < 𝛿 we have\
\|𝑢(𝜙−1𝛼 (𝑥)) − 𝑢(𝜙−1𝛼 (𝑦))\| < 𝜖; or equivalently (for a possibly different 𝛿), 𝑑(𝑝, 𝑞) < 𝛿\
implies \|𝑢(𝑝) − 𝑢(𝑞)\| < 𝜖; or equivalently (for yet another value of 𝛿), the family\
{(𝜙𝛼)∗𝑢 ∶ 𝛼 ∈ 𝒜} ⊂ 𝒞0((−2, 2)𝑛) is equicontinuous. Equipped with the supremum\
norm,thespace 𝒞0uni(𝑀) isagainaBanachalgebra.\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}} ^ {0} (M)\
$$\
\
$$\
\\mathcal {C} ^ {0} (M)\
$$\
\
$$\
\\epsilon > 0\
$$\
\
$$\
\\delta > 0\
$$\
\
$$\
\\alpha \\in \\mathcal {A}\
$$\
\
$$\
x,y\\in(-2,2)^n\
$$\
\
$$\
\| x - y \| < \\delta\
$$\
\
$$\
\\left\| u \\left(\\phi\_ {\\alpha} ^ {- 1} (x)\\right) - u \\left(\\phi\_ {\\alpha} ^ {- 1} (y)\\right) \\right\| < \\epsilon ;\
$$\
\
$$\
d (p, q) < \\delta\
$$\
\
$$\
\| u (p) - u (q) \| < \\epsilon ;\
$$\
\
$$\
{(\\phi\_{\\alpha})\_{\*}u:\\alpha\\in\\mathcal{A}}\\subset\\mathbb{C}^{0}((-2,2)^{n})\
$$\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}} ^ {0} (M)\
$$\
\
The following compactification was introduced (albeit in a different fashion) in\
\[Sam48\]. We follow, to some extent, the paper \[GW95\], but operate entirely in the\
concretesettingofinterestinthepresentpaper.\
\
**Definition 2.9** (Uniform compactification of 𝑀). The _uniform compactification_ 𝔲𝑀\
of (𝑀, 𝔅) istheGelfandspectrum 𝜎(𝒞0uni(𝑀)) of 𝒞0uni(𝑀) asaunital\*-algebra,i.e.,the\
set of all continuous15 \*-algebra homomorphisms 𝜙 ∶ 𝒞0uni(𝑀) → ℂ equipped with\
the Gelfand topology, which is the coarsest topology with respect to which the maps\
𝜙 ↦ 𝜙(𝑢) arecontinuousforall 𝑢 ∈ 𝒞0uni(𝑀). Ifweneedtospecifytheb.g.structure,\
wewrite 𝔲(𝑀, 𝔅) for 𝔲𝑀.\
\
$$\
\\sigma \\left(\\mathcal {C} \_ {\\mathrm {u n i}} ^ {0} (M)\\right)\
$$\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}} ^ {0} (M)\
$$\
\
$$\
\\phi : \\mathcal {C} \_ {\\mathrm {u n i}} ^ {0} (M) \\rightarrow \\mathbb {C}\
$$\
\
$$\
u \\in \\mathcal {C} \_ {\\mathrm {u n i}} ^ {0} (M)\
$$\
\
$$\
\\phi \\mapsto \\phi (u)\
$$\
\
Some authors use the terminology _Samuel compactification._ Since 𝔲𝑀 is a closed\
subsetoftheunitballof (𝒞0uni(𝑀))∗ intheweak-\*topology, 𝔲𝑀 isacompactHausdorff\
\
$$\
(\\mathcal{C}\_{\\mathrm{uni}}^0(M))^\*\
$$\
\
15Werecallthatcontinuityisautomatic: ker 𝜙 isamaximalidealandthusnecessarilyclosedsinceotherwiseitsclosurewouldcontaintheidentityelement;butthesetofinvertibleelementsinaBanachalgebra\
isopen.\
\
$$\
'\\phi\
$$ space.16 Of course, in practice one does not work with 𝔲𝑀, but rather with smaller\
compactifications;thisisdiscussedinandafterLemma 2.16.\
\
Proposition2.10 (Towardsanalternativeconstructionof 𝔲𝑀). Let 𝐶 = 𝒞0uni(𝑀; \[0, 1\])\
andconsider \[0, 1\]𝐶 equippedwiththeproducttopology.17 Write 𝜄 ∶ 𝑀 → \[0, 1\]𝐶 forthe\
map 𝜄(𝑝)ᵆ ≔ 𝑢(𝑝). Thenthemap\
\
$$\
C = \\mathcal {C} \_ {\\mathrm {u n i}} ^ {0} (M; \[ 0, 1 \])\
$$\
\
$$\
\\left\[0,1\\right\]^{C}\
$$\
\
$$\
:M\\rightarrow\\left\[0,1\\right\]^{C}f\_{}{o r}\
$$\
\
$$\
\\iota (p) \_ {u} := u (p)\
$$\
\
$$\
j \_ {0}: \\mathcal {C} \_ {\\mathrm {u n i}} ^ {0} (M; \[ 0, 1 \]) \\rightarrow \\mathcal {C} ^ {0} \\left(\\overline {{\\iota (M)}}; \[ 0, 1 \]\\right) \\quad j \_ {0} (u): \\left(\[ 0, 1 \] ^ {C} \\ni \\left(c \_ {v}\\right) \_ {v \\in C} \\mapsto c \_ {u} \\in \[ 0, 1 \]\\right)\
$$\
\
_extendsbylinearitytoan(isometric)_-algebraisomorphism\*\
\
𝑗 ∶ 𝒞0uni(𝑀) → 𝒞0(𝜄(𝑀)).\
\
Sinceall 𝑢 ∈ 𝐶 arecontinuous,themap 𝜄 isacontinuousinjection. Via 𝑗,wecan\
identify 𝔲𝑀 with 𝜎(𝒞0(𝜄(𝑀))),whichinturnisisomorphicto 𝜄(𝑀);thelatterisomorphismisgivenbyevaluations ev𝑝 atpoints 𝑝 ∈ 𝜄(𝑀). Thus,\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}} ^ {0} (M) \\rightarrow \\mathcal {C} ^ {0} (\\overline {{\\iota (M)}})\
$$\
\
$$\
u \\in C\
$$\
\
$$\
\\sigma \\left(\\mathcal {C} ^ {0} \\left(\\iota (M)\\right)\\right)\
$$\
\
$$\
\\iota (M)\
$$\
\
(2.8)\
\
$$\
\\mathrm{ev}\_{p}\
$$\
\
$$\
p \\in \\iota (M)\
$$\
\
$$\
\\overline{{u(M)}}\\cong\\mathbf{u}M,\\qquad p\\mapsto\\left(\\overline{{C\_{\\mathbf{uni}}^{0}(M)}}\\ni u\\mapsto j(u)(p)\\right).\
$$\
\
_ProofofProposition_ 2.10. Notethat 𝑗0(𝑢)(𝜄(𝑝)) = 𝑗0(𝑢)((𝑣(𝑝))𝑣∈𝐶) = 𝑢(𝑝). Therefore,\
themap 𝑗,definedbylinearextensionof 𝑗0,satisfies ‖𝑗(𝑢)‖𝒞0 = ‖𝑢‖𝒞0 bythedensity\
of 𝜄(𝑀) ⊂ 𝜄(𝑀);inparticular,itisinjective.\
\
$$\
j\_{0}(u)(\\iota(p))=j\_{0}(u)((v(p))\_{v\\in C})=u(p)\
$$\
\
$$\
j,\
$$\
\
$$\
j\_{0}\
$$\
\
$$\
\\iota (M) \\subset \\iota (M);\
$$\
\
$$\
\|j(u)\| _{\\mathcal{C}^0}=\|u\|_{\\mathcal{C}^0}\
$$\
\
We must show that 𝑗0 is surjective; that is, given ̃𝑢 ∈ 𝒞0(𝜄(𝑀); \[0, 1\]), we define\
𝑢(𝑝) ≔ ̃𝑢(𝜄(𝑝)) for 𝑝 ∈ 𝑀, and we need to show that 𝑢 ∈ 𝒞0uni(𝑀). Let 𝜖 > 0. For\
all ̃𝑝 ∈ 𝜄(𝑀), thecontinuityof ̃𝑢 at ̃𝑝 (intheproducttopologyon \[0, 1\]𝐶)impliesthe\
existenceof 𝜖𝑝̃̃\> 0, 𝑁𝑝̃∈ ℕ,and 𝑢𝑝,1̃,..., 𝑢𝑝,𝑁̃∈ 𝐶 ⊂ 𝒞0uni(𝑀) withthepropertythat\
𝑝̃\
𝜖\
\
$$\
j\_{0}\
$$\
\
$$\
\\tilde {u} \\in \\mathcal {C} ^ {0} (\\overline {{\\iota (M)}}; \[ 0, 1 \])\
$$\
\
$$\
u(p):=\\tilde{u}(\\iota(p))\
$$\
\
$$\
p \\in M\
$$\
\
$$\
u\\in\\mathcal{C}\_{\\mathrm{uni}}^0(M)\
$$\
\
$$\
\\epsilon > 0\
$$\
\
$$\
\\tilde {p} \\in \\iota (M)\
$$\
\
$$\
\\tilde{p}\
$$\
\
$$\
\\left\[0,1\\right\]^{C})\
$$\
\
$$\
\\tilde{\\epsilon} _{\\tilde{p}}>0,N_{\\tilde{p}}\\in\\mathbb{N}\
$$\
\
$$\
u \_ {\\tilde {p}, 1}, \\dots , u \_ {\\tilde {p}, N \_ {\\tilde {p}}} \\in C \\subset \\mathcal {C} \_ {\\mathrm {u n i}} ^ {0} (M)\
$$\
\
(2.9)\
\
$$\
\\tilde{q}\\in\\overline{{\\iota(M)}},\\quad\\max\_{1\\leq j\\leq N\_{\\tilde{p}}}\|u\_{\\tilde{p},j}(\\tilde{q})-u\_{\\tilde{p},j}(\\tilde{p})\|<\\tilde{\\epsilon}\_{\\tilde{p}}\\implies\|\\tilde{u}(\\tilde{q})-\\tilde{u}(\\tilde{p})\|<\\frac{\\epsilon}{2}.\
$$\
\
(Herewewrite 𝑢𝑝,𝑗̃(\
\
̃𝑞) = ᵆ̃𝑞 for\
𝑝,𝑗̃\
\
̃𝑞 ∈ \[0, 1\]𝐶\
\
.) Letnow\
\
$$\
u \_ {\\tilde {p}, j} (\\tilde {q}) = \\tilde {q} \_ {u \_ {\\tilde {p}, j}}\
$$\
\
$$\
\\tilde {q} \\in \[ 0, 1 \] ^ {C}.)\
$$\
\
$$\
\\mathcal {U} \_ {\\bar {p}} := \\left{\\tilde {q} \\in \\overline {{\\iota (M)}}: \\max \_ {1 \\leq j \\leq N \_ {\\bar {p}}} \| u \_ {\\bar {p}, j} (\\tilde {q}) - u \_ {\\bar {p}, j} (\\tilde {p}) \| < \\frac {\\bar {\\epsilon} \_ {\\bar {p}}}{2} \\right}.\
$$\
\
Then 𝜄(𝑀) = ⋃𝑝 𝒰𝑝̃, so by the compactness of 𝜄(𝑀) there exist finitely many points\
̃\
𝑁\
1̃𝑝 , ..., 𝑁̃𝑝 ∈ 𝜄(𝑀) suchthat 𝜄(𝑀) = ⋃ 𝒰𝑝𝑖̃. Let 𝜖 ̃ ≔ min1≤𝑖≤𝑁𝜖𝑖̃. Fix 𝛿 > 0 such\
𝑖=1\
𝜖̃\
thatwhenever 𝑝, 𝑞 ∈ 𝑀 aresuchthat 𝑑(𝑞, 𝑝) < 𝛿,then \|𝑢𝑝̃ ,𝑗(𝑝) − 𝑢𝑝̃ ,𝑗(𝑞)\| < forall\
𝑖 𝑖 2\
1 ≤ 𝑖 ≤ 𝑁 and 1 ≤ 𝑗 ≤ 𝑁𝑝𝑖̃;thisispossiblesincethe 𝑢𝑝̃ ,𝑗areuniformlycontinuous.\
𝑖\
\
$$\
\\overline{u(M)}=\\bigcup\_{\\tilde{p}}\\mathcal{U}\_{\\tilde{p}}\
$$\
\
$$\
\\overline {{\\iota (M)}}\
$$\
\
$$\
\\tilde {p} \_ {1}, \\dots , \\tilde {p} \_ {N} \\in \\iota (M)\
$$\
\
$$\
\\overline{u(M)}=\\bigcup\_{i=1}^{N}\\mathcal{U}\_{\\tilde{p}\_i}\
$$\
\
$$\
\\tilde {\\epsilon} := \\min \_ {1 < i < N} \\tilde {\\epsilon} \_ {i}\
$$\
\
$$\
\\delta>0\
$$\
\
$$\
p, q \\in M\
$$\
\
$$\
d (q, p) < \\delta\
$$\
\
$$\
\\left\| u \_ {\\tilde {p} \_ {i}, j} (p) - u \_ {\\tilde {p} \_ {i}, j} (q) \\right\| < \\frac {\\epsilon}{2}\
$$\
\
$$\
1 \\leq i \\leq N\
$$\
\
$$\
1 \\leq j \\leq N \_ {\\tilde {p} \_ {i}}\
$$\
\
$$\
u \_ {\\tilde {p} \_ {i}, j}\
$$\
\
Let now 𝑝, 𝑞 ∈\
\|𝑢𝑝̃ ,𝑗(𝜄(𝑝)) − 𝑢𝑝̃ ,𝑗( ̃𝑝𝑖\
𝑖 𝑖\
butalso(using 𝑢𝑝̃ ,𝑗\
𝑖\
\
𝑀, 𝑑(𝑝, 𝑞) < 𝛿. Take 𝑖\
𝜖̃\
)\| < forall 𝑗 = 1,..., 𝑁\
2\
(𝑝) = 𝑢𝑝̃ ,𝑗(𝜄(𝑝)) for 𝑝 ∈ 𝑀)\
𝑖\
\
∈ {1, . . . , 𝑁} such that 𝜄(𝑝)\
𝑝̃andthus \| ̃𝑢(𝜄(𝑝)) − ̃𝑢(\
𝑖\
\
∈ 𝒰𝑝𝑖̃, then\
𝜖\
̃𝑝𝑖)\| < by(2.9);\
2\
𝜖̃ 𝜖̃\
\
$$\
(p,q);<;\\delta\
$$\
\
$$\
i \\in {1, \\dots , N }\
$$\
\
$$\
p, q \\in M\
$$\
\
$$\
\\iota (p) \\in \\mathcal {U} \_ {\\tilde {p} \_ {i}}\
$$\
\
$$\
\\left\| u \_ {\\tilde {p} \_ {i}, j} \\left(\\iota (p)\\right) - u \_ {\\tilde {p} \_ {i}, j} \\left(\\tilde {p} \_ {i}\\right) \\right\| < \\frac {\\epsilon}{2}\
$$\
\
$$\
j = 1, \\dots , N \_ {\\tilde {p} \_ {i}}\
$$\
\
$$\
\| \\tilde {u} (\\iota (p)) - \\tilde {u} \\left(\\tilde {p} \_ {i}\\right) \| < \\frac {\\epsilon}{2} \\text {b y} (2. 9)\
$$\
\
$$\
u \_ {\\tilde {p} \_ {i}, j} (p) = u \_ {\\tilde {p} \_ {i}, j} (\\iota (p))\
$$\
\
$$\
p \\in M)\
$$\
\
$$\
\\left\| u \_ {\\tilde {p} \_ {i}, j} \\left(\\iota (q)\\right) - u \_ {\\tilde {p} \_ {i}, j} \\left(\\tilde {p} \_ {i}\\right) \\right\| \\leq \\left\| u \_ {\\tilde {p} \_ {i}, j} (q) - u \_ {\\tilde {p} \_ {i}, j} (p) \\right\| + \\left\| u \_ {\\tilde {p} \_ {i}, j} \\left(\\iota (p)\\right) - u \_ {\\tilde {p} \_ {i}, j} \\left(\\tilde {p} \_ {i}\\right) \\right\| < \\frac {\\tilde {\\epsilon}}{2} + \\frac {\\tilde {\\epsilon}}{2} = \\tilde {\\epsilon},\
$$\
\
andthereforealso \|\
\
𝜖\
̃𝑢(𝜄(𝑞)) − ̃𝑢( ̃𝑝𝑖)\| < by(2.9);thisimpliesthat\
2\
𝜖\
\
$$\
\| \\tilde {u} (\\iota (q)) - \\tilde {u} (\\tilde {p} \_ {i}) \| < \\frac {\\epsilon}{2}\
$$\
\
$$\
\|u(p)-u(q)\|=\|\\tilde{u}(\\iota(p))-\\tilde{u}(\\iota(q))\|<\\frac{\\epsilon}{2}+\\frac{\\epsilon}{2}=\\epsilon,\
$$\
\
finishingtheproof.\
\
16The more well-known Stone–Čech compactification 𝛽𝑀 is the spectrum of the algebra of bounded\
continuousfunctions. Muchlike 𝛽𝑀,thespace 𝔲𝑀 isverylarge,see\[GW95,Theorem4.9(b)\];forexample,\
0\
for 𝑀 = ℝ, restricting an element of 𝒞uni(ℝ) to the integer points gives a surjective \*-homomorphism to\
ℓ∞(ℤ) (boundedcontinuousfunctionson ℤ),andthusanembedding 𝛽ℤ ↪ 𝔲ℝ.\
\
$$\
\\beta M,\
$$\
\
$$\
M=\\mathbb{R}\
$$\
\
$$\
\\mathcal {C} \_ {\\mathrm {u n i}} ^ {0} (\\mathbb {R})\
$$\
\
$$\
\\ell^ {\\infty} (\\mathbb {Z})\
$$\
\
$$\
\\mathbb{Z})\_{\\circ}\
$$\
\
$$\
\\beta \\mathbb {Z} \\hookrightarrow\
$$\
\
17ThisisthusacompactHausdorffspacebyTychonoff’stheorem.\
\
* * *\
\
We shall henceforth typically drop the identification 𝑗 from the notation, and we\
alsoidentify 𝔲𝑀 = 𝜄(𝑀).\
\
$$\
\\mathfrak {u} M = \\iota (M)\
$$\
\
**Lemma2.11** (𝑀 and 𝔲𝑀). _Themap𝜄_ ∶ 𝑀 → 𝔲𝑀 _isopen,andthus18 ahomeomorphism_\
_ontoitsimage. Inparticular,_ 𝜄(𝑀) _isanopensubsetof 𝔲𝑀,and_ 𝜕(𝔲𝑀) = 𝔲𝑀 ⧵ 𝜄(𝑀) _is_\
_compact._\
\
$$\
M \\rightarrow \\mathfrak {u} M\
$$\
\
$$\
\\partial (\\mathfrak {u} M) = \\mathfrak {u} M \\backslash \\iota (M)\
$$\
\
Proof. Let 𝑉 ⊂ 𝑀 be open and nonempty. Let 𝑝 ∈ 𝑉. Pick 𝑢 ∈ 𝒞0uni(𝑀) such that\
𝑢(𝑝) = 0 and 𝑢\|𝑀⧵𝑉≥ 1. Then 𝜄(𝑉 ) containstheopensubset { ̃𝑞 ∈ 𝜄(𝑀) ∶ \| ᵆ̃𝑞 \| < 21} of\
𝜄(𝑀). □\
\
$$\
V \\subset M\
$$\
\
$$\
p\\in V.\
$$\
\
$$\
u\\in\\mathcal{C}\_{\\mathrm{uni}}^0(M)\
$$\
\
$$\
u (p) = 0\
$$\
\
$$\
u(V)\
$$\
\
$$\
u\|\_{M\\setminus V}\\geq1\
$$\
\
$$\
{\\tilde {q} \\in \\iota (M): \| \\tilde {q} \_ {u} \| < \\frac {1}{2} }\
$$\
\
Wemaythusalsodrop 𝜄 fromthenotationandregard 𝑀 ⊂ 𝔲𝑀 asthedenseinterior\
ofthecompactspace 𝔲𝑀.\
\
$$\
M \\subset \\mathfrak {u} M\
$$\
\
Remark 2.12(Vanishingattheboundary). Let 𝑢 ∈ 𝒞0uni(𝑀). Then 𝑢\|𝜕(𝔲𝑀)= 0 ifand\
onlyif 𝑢 vanishesatinfinity,i.e.,forall 𝜖 > 0 thereexistsacompactset 𝐾 ⊂ 𝑀 such\
that \|𝑢\| < 𝜖 on 𝑀 ⧵ 𝐾. Thedirection‘⟹’followsfromthecontinuityof 𝑢 ∈ 𝒞0(𝔲𝑀),\
which yields an open neighborhood 𝑈 ⊂ 𝔲𝑀 of 𝜕(𝔲𝑀) such that \|𝑢\| < 𝜖 on 𝑈, and\
thus 𝐾 ≔ 𝔲𝑀 ⧵ 𝑈 ⊂ 𝑀 isacompactsetwiththedesiredproperty. Thedirection‘⟸’\
followsfrom 𝐾 ∩ 𝜕(𝔲𝑀) = ∅ for 𝐾 ⊂ 𝑀,so \|𝑢\|𝜕(𝔲𝑀)\| < 𝜖 forall 𝜖 > 0.\
\
$$\
u \\in \\mathcal {C} \_ {\\mathrm {u n i}} ^ {0} (M)\
$$\
\
$$\
u \| \_ {\\partial (\\mathrm {u} M)} = 0\
$$\
\
$$\
\\epsilon > 0\
$$\
\
$$\
K\\subset M\
$$\
\
$$\
\|u\|<\\epsilon;\\mathrm{on};M\\setminus K\
$$\
\
$$\
\\Rightarrow^ {\\prime}\
$$\
\
$$\
u \\in \\mathcal {C} ^ {0} (\\mathfrak {u} M)\
$$\
\
$$\
U \\subset \\mathfrak {u} M\
$$\
\
$$\
\\partial (\\mathfrak {u} M)\
$$\
\
$$\
\| u \| < \\epsilon \\text {o n} U\
$$\
\
$$\
K := \\mathfrak {u} M \\backslash U \\subset M\
$$\
\
$$\
K\\cap\\partial(\\mathfrak{u}M)=\\emptyset\
$$\
\
$$\
\| u \| \_ {\\partial (\\mathrm {u} M)} \| < \\epsilon\
$$\
\
$$\
K \\subset M,\
$$\
\
$$\
\\Rightarrow ,\
$$\
\
$$\
\\epsilon > 0\
$$\
\
Thefollowingresultisstatedin\[GW95,Theorem1.1\];wegiveaself-containedproof\
forcompleteness. Wewrite cl𝔲𝑀(𝐴) fortheclosureof 𝐴 in 𝔲𝑀.\
\
$$\
\\operatorname {c l} \_ {\\mathfrak {u} M} (A)\
$$\
\
Lemma2.13 (Intersectionsin 𝔲𝑀). Let 𝐴, 𝐵 ⊂ 𝑀. Then cl𝔲𝑀(𝐴) ∩ cl𝔲𝑀(𝐵) ≠ ∅ ifand\
_onlyif_ 𝑑(𝐴, 𝐵) = _0._\
\
$$\
\\operatorname {c l} \_ {\\mathrm {u} M} (A) \\cap \\operatorname {c l} \_ {\\mathrm {u} M} (B) \\neq \\emptyset\
$$\
\
$$\
i f d (A, B) = 0.\
$$\
\
$$\
A, B \\subset M\
$$\
\
Proof. By Urysohn’s lemma, cl𝔲𝑀(𝐴) ∩ cl𝔲𝑀(𝐵) = ∅ is equivalent to the existence of\
𝑢 ∈ 𝒞0(𝔲𝑀) with 𝑢\|𝐴 = 1, 𝑢\|𝐵 = 0\. Given such a 𝑢, the uniform continuity of 𝑢\
implies that there exists 𝛿 > 0 such that for all 𝑝, 𝑞 ∈ 𝑀 with 𝑑(𝑝, 𝑞) < 𝛿 one has\
\|𝑢(𝑝) − 𝑢(𝑞)\| < 21, andthus 𝑑(𝐴, 𝐵) ≥ 𝛿. Conversely, supposethat 𝑑(𝐴, 𝐵) ≥ 𝛿 > 0,\
thenwecanconstructaseparatingfunction 𝑢 asfollows:inviewof \|𝑑(𝐴, 𝑝)−𝑑(𝐴, 𝑞)\| ≤\
𝑑(𝑝, 𝑞),wehave 𝑑(𝐴, ⋅) ∈ 𝒞0uni(𝑀). Pickacontinuousfunction 𝑓 ∶ ℝ → \[0, 1\] which\
equals 1 on \[0, 𝛿3\] and 0 on \[2𝛿, ∞),then 𝑢 ≔ 𝑓 ∘ 𝑑(𝐴, ⋅) ∈ 𝒞0uni(𝑀) equals 1 on 𝐴 and\
3\
0 on 𝐵,asrequired. □\
\
$$\
\\mathrm{cl} _{\\mathfrak{u}M}(A)\\cap\\mathrm{cl}_{\\mathfrak{u}M}(B)=\\varnothing\
$$\
\
$$\
u\\in\\mathcal{C}^0(\\mathfrak{u}M)\
$$\
\
$$\
u \| \_ {A} = 1, u \| \_ {B} = 0\
$$\
\
$$\
p,q\\in M\
$$\
\
$$\
d(A,B)\\geq\\delta>0,\
$$\
\
To illustrate how one can work with 𝔲𝑀, we now study the support of uniformly\
continuousfunctions. Anotherexampleillustratingtheutilityof 𝔲𝑀 isgivenin(2.13).\
\
**Definition2.14** (𝔲𝑀-support).\
supp 𝑗(𝑢) ⊂ 𝔲𝑀.\
\
Let 𝑢 ∈ 𝒞0uni(𝑀). Thenits 𝔲𝑀-support is supp𝔲𝑀 𝑢 ≔\
\
$$\
j(u)\\subset\\mathfrak{u}M\
$$\
\
Wehavetheusualproperties\
\
$$\
u,v\\in\\mathcal{C}\_{\\mathrm{uni}}^{0}(M)\
$$\
\
for 𝑢, 𝑣 ∈ 𝒞0uni(𝑀). Furthermore,oneeasilyshows\
\
$$\
\\mathrm{supp} _{\\mathfrak{u}M}u\\subset M\\quad(\\mathrm{i.e.,s u p p}_{\\mathfrak{u}M}u\\cap\\partial(\\mathfrak{u}M)=\\emptyset)\\iff u\\in\\mathcal{C}\_{\\mathfrak{C}}^{0}(M).\
$$\
\
18Wearguedabovethat 𝜄 iscontinuous.\
\
* * *\
\
Moreover, supp𝔲𝑀 𝑢 isequaltotheclosureofitsinterior {𝑢 ≠ 0}; andinparticularit\
doesnothaveisolatedpoints. Finally,notethat supp 𝑢 = 𝑀 ∩ supp𝔲𝑀 𝑢 ⊂ 𝑀 recovers\
thestandardnotionofthesupportof 𝑢 on 𝑀. Conversely,wehave\
\
(2.10)\
\
where cl𝔲𝑀 denotestheclosurein 𝔲𝑀. Indeed,theinclusion‘⊇’isclear,andtoprove\
‘⊆,’wenotethatif 𝑝 ∈ supp𝔲𝑀 𝑢,then(bythedensityof 𝑀 ⊂ 𝔲𝑀)allopenneighborhoods 𝑉 ⊂ 𝔲𝑀 of 𝑝 containapoint 𝑝𝑉 ∈ 𝑉 ∩ 𝑀 with 𝑢(𝑝𝑉) ≠ 0 andthus 𝑝𝑉 ∈ supp 𝑢;\
so 𝑝 isanaccumulationpointof {𝑝𝑉} ⊂ supp 𝑢,andtherefore 𝑝 ∈ cl𝔲𝑀(supp 𝑢).\
\
$$\
\\text{"}\\supseteq\\text{"}\
$$\
\
$$\
\\text{"}\\subseteq\\text{"}\
$$\
\
$$\
p\\in\\mathrm{cl}\_{\\mathfrak{u}M}(\\mathrm{supp}u)\
$$\
\
Wealsonotethefollowingtestingdefinitionof supp𝔲𝑀 𝑢: apoint 𝑝 ∈ 𝔲𝑀 does not\
liein supp𝔲𝑀 𝑢 ifandonlyifthereexists 𝜒 ∈ 𝒞0uni(𝑀) with 𝜒(𝑝) ≠ 0 suchthat 𝜒𝑢 = 0.\
Forlaterpurposes,wepointoutthatonecanuseuniformly _smooth_ witnesses 𝜒 forthe\
absenceofsupport:\
\
$$\
\\chi u=0\
$$\
\
$$\
\\chi\
$$\
\
Lemma 2.15 (Smooth witnesses). Let 𝑢 ∈ 𝒞0uni(𝑀). Then 𝑝 ∈ 𝔲𝑀 does not lie in\
∞\
supp𝔲𝑀 𝑢 ifandonlyifthereexists 𝜒 ∈ 𝒞uni(𝑀) with 𝜒(𝑝) ≠ 0 and 𝜒𝑢 = 0.\
\
$$\
u\\in\\mathcal{C}\_{\\mathrm{uni}}^0(M)\
$$\
\
$$\
\\chi u=0\
$$\
\
_Proof._ We use a smoothing procedure; the case 𝑝 ∈ 𝑀 is clear, and thus we only\
consider the case 𝑝 ∈ 𝜕(𝔲𝑀), 𝑝 ∉ supp𝔲𝑀 𝑢. Let 𝜒 ∈ 𝒞0uni(𝑀) with 𝜒(𝑝) ≠ 0 and\
𝜒𝑢 = 0\. Let 𝜂 ∈ 𝒞0uni(𝑀) = 𝒞0(𝔲𝑀) beafunctionwhichequals 1 at 𝑝 andwhose 𝔲𝑀support is disjoint from 𝜒−1(0); thus 𝑑(supp 𝜂, 𝜒−1(0)) > 0 by Lemma 2.13. We can\
write 𝜂 = ∑𝛼(𝜙𝛼)∗𝜂𝛼 where 𝜂𝛼 ∈ 𝒞c0((−2, 2)𝑛), with supp 𝜂𝛼 ⊂ \[−1, 1\]𝑛 forall 𝛼, is\
anequicontinuousfamily;andthentaking 𝜓𝜖(𝑥) = 𝜖−𝑛𝜓1(𝑥/𝜖) tobeastandardmollifier, with 𝜓1 ∈ 𝒞c∞((−1, 1)𝑛) and ∫ 𝜓1(𝑥) d𝑥 = 1, we let 𝜂𝜖 ≔ ∑𝛼(𝜙𝛼)∗(𝜓𝜖 ∗ 𝜂𝛼).\
∞\
Then 𝜂𝜖 ∈ 𝒞uni(𝑀) converges to 𝜂 in 𝒞0uni(𝑀) as 𝜖 ↘ 0, and thus 𝜂𝜖(𝑝) ≠ 0 for\
sufficiently small 𝜖 > 0 (since 𝑗(𝜂𝜖) → 𝑗(𝜂) in 𝒞0(𝔲𝑀)). Since 𝑑(supp 𝜂𝜖, 𝜒−1(0)) ≥\
𝑑(supp 𝜂, 𝜒−1(0)) − 𝐶𝜖 is positive for all sufficiently small 𝜖 > 0, this implies that\
𝜂𝜖𝜂𝜖\
𝜂𝜖𝑢 = ⋅ 𝜒𝑢 = 0 since ∈ 𝒞0uni(𝑀). □\
𝜒 𝜒\
\
$$\
\\chi\\in\\mathcal{C}\_{\\mathrm{uni}}^0(M)\
$$\
\
$$\
\\chi u=0\
$$\
\
$$\
\\alpha,\
$$\
\
$$\
\\eta\_{\\epsilon}:=\\sum\_{\\alpha}(\\phi\_{\\alpha})^{ _}(\\psi\_{\\epsilon}_\\eta\_{\\alpha}).\
$$\
\
$$\
\\eta\_{\\epsilon}\\in\\mathcal{C}\_{\\mathrm{uni}}^{\\infty}(M)\
$$\
\
$$\
\\epsilon\\searrow0\
$$\
\
$$\
\\mathcal{C}^{0}(\\mathfrak{u}M))\
$$\
\
$$\
\\eta\_{\\epsilon},\\chi^{-1}(0))\\geq\
$$\
\
$$\
\\frac{\\eta\_{c}}{\\chi}\\in\\mathcal{C}\_{\\mathrm{uni}}^{0}(M)\
$$\
\
Wenextdescribehow 𝔲𝑀 relatestomorepractical(foranalyticpurposes)compactificationsof 𝑀. Wefirstrecordthefollowinguniversalpropertyof 𝔲𝑀:\
\
**Lemma 2.16** (Smaller compactifications). _Suppose_ 𝑀̄ _is a compact Hausdorff space_ _suchthat_ 𝑀 _ishomeomorphicallyembeddedinto_ 𝑀̄ _astheinterior 𝑀̄∘;andsupposethat_\
restriction to 𝑀 induces a continuous map 𝑟 ∶ 𝒞0(𝑀)̄ → 𝒞0uni(𝑀). Then there exists a\
_uniquesurjectivecontinuousmap_ β ∶ 𝔲𝑀 → 𝑀̄ _whichistheidentityover_ 𝑀 _andhasthe_\
_property_\
𝑟(𝒞0(𝑀)) = {𝑢 ∈ 𝒞̄0 (𝑀) ∶ 𝑢 isconstantonthefibersof β}.\
\
$$\
\\bar{M}^{\\circ},\
$$\
\
$$\
\\beta\
$$\
\
$$\
M\\rightarrow\\bar{M}\
$$\
\
Proof. Themap 𝑟 inducesacontinuousmapofGelfandspectra β ∶ 𝔲𝑀 = 𝜎(𝒞0uni(𝑀)) →\
𝜎(𝒞0(𝑀)) ≅̄ 𝑀̄ bymapping 𝜙 ∶ 𝒞0uni(𝑀) → ℂ tothemap 𝑟∗𝜙 ∶ 𝒞0(𝑀) ∋ 𝑢 ↦ 𝜙(𝑟(𝑢))̄;\
thatis, β = 𝑟∗. Since β(𝔲𝑀) ⊂ 𝑀̄ iscompact,beingthecontinuousimageofacompact\
set,andsince β(𝑀) = 𝑀 isdense,wemusthave β(𝔲𝑀) = 𝑀̄,i.e., β issurjective. We\
claim that this map β satisfies the desired conclusions. The uniqueness of β follows\
fromtherequiredcontinuityof β andthedensityof 𝑀 in 𝔲𝑀.\
\
$$\
\\beta\
$$\
\
$$\
\\sigma(\\mathcal{C}^{0}(\\bar{M}))\\cong\\bar{M}\
$$\
\
$$\
\\beta=r^{\*}\
$$\
\
$$\
\\beta\
$$\
\
$$\
\\beta\
$$\
\
$$\
\\beta\
$$\
\
$$\
\\beta\
$$\
\
Weclaimthat 𝑀̄ carriesthequotienttopologyof 𝔲𝑀/ ∼ where 𝑝 ∼ 𝑞 ifandonly\
if β(𝑝) = β(𝑞). Since {(𝑝, 𝑞) ∈ 𝔲𝑀 × 𝔲𝑀 ∶ β(𝑝) = β(𝑞)} (the graph of ∼) is closed,\
𝔲𝑀/ ∼ isacompactHausdorffspace\[Bou98,§10,no.4,Proposition8(a),(d)\]. Butthe\
continuousmap β ∶ 𝔲𝑀 → 𝑀̄ factorsthroughacontinuousmap 𝔲𝑀/∼ → 𝑀̄,which\
\
$$\
{(p,q)\\in\\mathfrak{u}M\\times\\mathfrak{u}M:\\beta(p)=\\beta(q)}\
$$\
\
$$\
\\mathfrak{u}M/\\sim\
$$\
\
$$\
\\beta\
$$ isacontinuousbijectionofcompactHausdorffspacesandthusahomeomorphism,as\
desired.\
\
Regarding 𝒞0(𝑀)̄ ⊂ 𝒞0(𝔲𝑀) viatheisometry 𝑟,acontinuousmap 𝑢 ∶ 𝔲𝑀 → ℂ is\
constant on the fibers of β ∶ 𝔲𝑀 → 𝑀̄ if and only if it factors through a continuous\
map 𝑢′ ∶ 𝑀̄ → ℂ,i.e., 𝑢 = 𝑢′ ∘ β;butfor 𝑝 ∈ 𝑀,thismeans 𝑢(𝑝) = 𝑢′(𝑝),sothisisin\
turnequivalentto 𝑢 ∈ 𝒞0(𝑀)̄. □\
\
$$\
p\\in M\
$$\
\
For 𝑢 ∈ 𝒞0uni(𝑀),wecanthenconsideritssupportasasubsetof 𝑀̄,\
\
$$\
\\bar{M}\
$$\
\
(2.11)\
\
Equivalently,if 𝑝 ∈ 𝑀̄,then\
\
(2.12)\
\
Indeed,suchafunction 𝜒 restrictsto 𝑀 asanelementof 𝒞0uni(𝑀) whichdoesnotvanish\
anywhere on β−1(𝑝), so supp𝔲𝑀 𝑢 ∩ β−1(𝑝) = ∅ or equivalently 𝑝 ∉ β(supp𝔲𝑀 𝑢).\
Conversely,if 𝑝 doesnotlieinthecompactset β(supp𝔲𝑀 𝑢),thenthereexistsanopen\
neighborhood 𝑈 ⊂ 𝑀̄ of 𝑝 disjoint from β(supp𝔲𝑀 𝑢), and thus for any 𝜒 ∈ 𝒞0(𝑀)̄\
withsupportin 𝑈 wehave 𝜒𝑢 = 0; choosing 𝜒 tobenonzeroat 𝑝 finishestheproof\
of (2.12). Asaconsequence,thedefinition(2.11)of supp 𝑢 coincidesfor 𝑢 ∈ 𝒞0(𝑀)̄\
𝑀̄\
withthestandardnotionofsupport.\
\
$$\
\\mathrm{supp}\_{\\mathfrak{u}M}u\\cap\\beta^{-1}(p)=\\emptyset\
$$\
\
$$\
U\\subset\\bar{M}\
$$\
\
$$\
\\chi\
$$\
\
Inthecasethat 𝑀̄ isasmoothmanifoldwithcorners—thatis,eachpoint 𝑝 ∈ 𝑀̄ has\
aneighborhooddiffeomorphicto \[0, ∞)𝑘 × ℝ𝑛−𝑘 where 𝑘 dependson 𝑝—onecanuse\
𝜒 ∈ 𝒞∞ (𝑀)̄ in (2.12). (For manifolds with corners, one often requires the boundary\
hypersurfacesof 𝑀 tobeembedded\[Mel96\],butthisisnotneededhere.)\
\
$$\
\[0,\\infty)^k\\times\\mathbb{R}^{n-k}\
$$\
\
Example2.17 (Supports on compactifications of ℝ𝑛). We consider the bounded geometry structure (1.5) on ℝ2. We write points in ℝ2 as (𝑥, 𝑦). Consider a function\
𝑢(𝑥, 𝑦) = 𝜙(𝑥)𝜒(𝑦 − 𝑦0) where 𝜙 ∈ 𝒞∞ (ℝ) equals 1 on \[0, ∞) and 0 on (−∞, −1\],and\
𝜒 ∈ 𝒞c∞(ℝ) hasnonemptysupport 𝐾 ≔ supp 𝜒 ≠ ∅; weareinterestedinitssupport\
properties‘atinfinity.’ Weconsiderthreecompactificationsof ℝ2 tosmoothmanifolds\
(withorwithoutboundaryorcorners).\
\
$$\
\\mathbb{R}^n)\
$$\
\
$$\
\\mathbb{R}^2\
$$\
\
$$\
\\mathbb{R}^2\
$$\
\
$$\
\\mathbb{R}^2\
$$\
\
(1) Intheone-pointcompactification 𝑀̄1 = ℝ2⊔{∞} = 𝕊2 of ℝ2,wehave supp 𝑢\
𝑀̄1\
= suppℝ2𝑢 ∪ {∞}.\
\
$$\
\\bar{M}\_{1}=\\mathbb{R}^{2}\\sqcup{\\infty}=\\mathbb{S}^{2}\\cup\\mathbb{R}^{2}\
$$\
\
(2) Intheradialcompactification 𝑀̄2 = (ℝ2 ⊔ (\[0, ∞)\
(𝑟−1, 𝜔) (whichisamanifoldwithboundary 𝜕𝑀̄2\
{𝐸} where 𝐸 ∈ 𝜕𝑀̄2 isthepointwith 𝜌 = 0, 𝜔 = (1, 0) ∈ 𝕊1\
\
𝜌 × 𝕊1𝜔))/ ∼, 0 ≠ 𝑥 = 𝑟𝜔 ∼\
= 𝕊1), supp 𝑢 = suppℝ2𝑢∪\
𝑀̄2\
.\
\
$$\
\\bar{M} _{2}=\\left(\\mathbb{R}^{2}\\sqcup\\left(\\left\[0,\\infty\\right)_{\\rho}\\times\\mathbb{S}\_{\\omega}^{1}\\right)\\right)/\\sim,0\\neq x=r\\omega\\sim\
$$\
\
$$\
\\partial\\bar{M}\_{2}=\\mathbb{S}^{1})\
$$\
\
(3) In the product compactification 𝑀̄3 = ℝ×ℝ where ℝ\
supp 𝑢 = suppℝ2𝑢 ∪ ({+∞} × 𝐾).\
𝑀̄3\
\
= ℝ ∪ {−∞, +∞},\
\
$$\
\\mathrm{supp}\_{\\tilde{M} _3}u=\\mathrm{supp}_{\\mathbb{R}^2}u\\cup({+\\infty}\\times K).\
$$\
\
Theconceptualbenefitofworkingwith 𝔲ℝ2 isthatitincludesthesecases(andinfinitelymanyothers)asspecialcasesinthesenseof (2.11).\
\
Weendthissectionbypointingoutthatanadvantageofcompactspacesisthatthe\
validity of a local property near every point implies its global uniform validity. For\
example,letusdefinefor 𝑢 ∈ 𝒞0uni,𝔅(𝑀) its 𝒞uni,𝔅𝑘 (𝑀)-singularsupport byitscomplement\
\
$$\
u\\in\\mathcal{C}\_{\\mathrm{uni},\\mathfrak{B}}^0(M)\
$$\
\
(2.13)\
𝔲𝑀 ⧵ sing supp\
\
* * *\
\
Then sing supp𝒞𝑘 (𝑀) 𝑢 = ∅ if and only if 𝑢 ∈ 𝒞uni,𝔅𝑘 (𝑀). (By contrast, merely asuni,𝔅\
∞\
suming sing supp𝒞𝑘𝑢 = ∅,i.e.,forall 𝑝 ∈ 𝑀 thereexists 𝜒 ∈ 𝒞 (𝑀), 𝜒(𝑝) ≠ 0,with\
𝜒𝑢 ∈ 𝒞𝑘,does not imply 𝑢 ∈ 𝒞uni,𝔅𝑘 (𝑀) when 𝑘 ≥ 1,duetoalackofuniformcontrol\
onderivativesof 𝑢.)\
\
$$\
u\\in\\mathcal{C}\_{\\mathrm{uni},\\mathfrak{B}}^k(M)\
$$\
\
$$\
\\mathrm{pp}\_{\\mathcal{C}^k}u=\\emptyset,\\mathrm{i.e.}\
$$\
\
$$\
u\\in\\mathcal{C}\_{\\mathrm{uni},\\mathfrak{B}}^k(M)\
$$\
\
## 3\. Scaledboundedgeometrystructures\
\
Wenowdevelopthetheoryof(parameterized)scaledb.g.structures(Definitions 1.4\
and 1.10)andoftheassociatedclassesof(pseudo)differentialoperatorsandweighted\
functionspacesindetail. Themainresultsinthissectionareasfollows.\
\
• §3.1: we show that the operator Lie algebra 𝒱 of a scaled b.g. structure 𝔅×\
essentiallydetermines 𝔅×;seeProposition 3.2.\
\
$$\
\\mathfrak{B}\_{\\times}\
$$\
\
$$\
\\mathfrak{B}\_{\\times};\
$$\
\
• §3.2: wedescribeasecondaryboundedgeometrystructure(correspondingto\
thenotionofregularityinducedbytheoperatorLiealgebra)inProposition 3.3.\
\
• §3.3: westudy 𝒱-differentialoperatorsandtheirprincipalsymbols;seeinparticularTheorem 3.10.\
\
• §3.4: weintroduceweighted 𝒱-Sobolevspaces,andversionsthereofwithadditional 𝒲-regularity. Differential operators act boundedly between these\
spaces.\
\
• §3.5: theheartofthepaper;wedefine 𝒱-pseudodifferentialoperatorsinDefinition 3.44,provetheirmappingproperties(Theorem 3.45),anddeveloptheir\
principalsymbolcalculus(Theorem 3.52).\
\
• §3.6: we define Sobolev wave front sets adapted to the scaled b.g. structure\
usingthe 𝒱-calculus.\
\
• §3.7: wediscussgeneralizationsofthesenotionsto _parameterized_ scaledb.g.\
structures.\
\
3.1. **Compatibilityanduniqueness.**\
inition 1.4,andrecall 𝜏𝛼𝛽\
similarlytothatof 𝒲 = 𝒞\
subtle. Weremarkthatfor 𝜒 ∈ 𝒞\
𝑖 = 1,..., 𝑛;indeed,\
\
Weusethenotation 𝔅×, 𝔅, 𝒲 , 𝒱 , 𝒱’fromDef-\
= 𝜙𝛼 ∘𝜙−1𝛽. TheLiealgebrapropertyofthespace 𝒱′ isproved\
∞\
uni,𝔅(𝑀; 𝑇𝑀) (see§2.1). Thepropertiesof 𝒱 areslightlymore\
c∞((−2, 2)𝑛),wehave 𝜙∗𝛼(𝜒 𝜌𝛼,𝑖𝜕𝑖) ∈ 𝒱 forall 𝛼 ∈ 𝒜,\
\
$$\
\\mathfrak{B}\_{\\times}\
$$\
\
$$\
\\mathcal{V}'\
$$\
\
$$\
\\phi\_{\\alpha}^{\*}(\\chi\\rho\_{\\alpha,i}\\partial\_{i})\\in\\mathcal{V}\
$$\
\
andthesmoothnessof 𝜏𝛼𝛽∗ 𝜒 togetherwiththecondition(1.11)givestherequireduni-\
∞\
form 𝒞 bounds of 𝑉𝛽𝑗. For the proof that 𝒱 is a Lie algebra, let 𝑋, 𝑌 ∈ 𝒱 and 𝜒 ∈\
𝑛 𝑛\
𝒞c∞((−2, 2)𝑛);then,writing (𝜙𝛼)∗𝑋=∑ 𝑋𝑖 𝜌𝛼,𝑖𝜕𝑖 and (𝜙𝛼)∗𝑌=∑ 𝑌𝑗 𝜌𝛼,𝑗𝜕𝑗,we\
𝑖=1 𝑗=1\
have\
\
$$\
\\mathcal{C}^{\\infty}\
$$\
\
$$\
X,Y\\in\\mathcal{V}\
$$\
\
$$\
(\\phi\_{\\alpha}) _{\*}X=\\sum_{i=1}^{n}X^{i}\\rho\_{\\alpha,i}\\partial\_{i}\
$$\
\
$$\
(\\phi\_{\\alpha}) _{\*}Y=\\sum_{j=1}^{n}Y^{j}\\rho\_{\\alpha,j}\\partial\_{j}\
$$\
\
notethenthattheexpressioninparenthesesisuniformlyboundedin 𝒞∞.\
\
$$\
\\mathcal{C}^{\\infty}\
$$\
\
Weshallnowexplaininwhatsense 𝒱 determinestheunderlyingscaledb.g.structure.\
\
* * *\
\
Definition3.1 (Compatibilityofscaledb.g.structures). Let 𝔅×= {(𝑈𝛼, 𝜙𝛼, 𝜌𝛼)} and\
𝔅̃ = {(𝑈̃, 𝜙𝛼̃, 𝜌𝛼̃)} denote two scaled b.g. structures. We say they are compatible if\
× 𝛼̃ ̃ ̃\
theb.g.structures {(𝑈𝛼, 𝜙𝛼)} and {(𝑈̃, 𝜙𝛼̃)} arecompatibleandif,moreover,thereexist\
𝛼̃ ̃\
−1̃̃ ̃\
constants 𝐶𝛾 < ∞ suchthatthetransitionfunctions 𝜏𝛼𝛼̃≔ 𝜙𝛼 ∘ 𝜙𝛼 and 𝜏𝛼𝛼̃≔ 𝜙𝛼̃∘𝜙−1𝛼\
satisfy\
\
$$\
\\tau\_{\\tilde{\\alpha}\\alpha}:=\\tilde{\\phi} _{\\tilde{\\alpha}}\\circ\\phi_{\\alpha}^{-1}\
$$\
\
(3.1)\
\
$$\
\\big\|\\partial^{\\gamma}\\tilde{\\rho} _{\\tilde{\\alpha},i}\\partial_{i}\\tau\_{\\alpha\\tilde{\\alpha}}^{j}\\big\|\\leq C\_{\\gamma}\\rho\_{\\alpha,j},\\quad\\big\|\\partial^{\\gamma}\\rho\_{\\alpha,i}\\partial\_{i}\\tau\_{\\tilde{\\alpha}\\alpha}^{j}\\big\|\\leq C\_{\\gamma}\\tilde{\\rho} _{\\tilde{\\alpha},j}\\qquad\\forall i,j=1,\\dots,n,\\quad\\gamma\\in\\mathbb{N}_{0}^{n},\
$$\
\
̃′ ̃ ′ ̃\
on 𝜙𝛼̃(𝑈𝛼′ ∩ 𝑈̃𝛼) and 𝜙𝛼(𝑈𝛼′ ∩ 𝑈̃𝛼) inthenotationofDefinition 2.1 forall 𝛼, ̃𝛼.\
\
$$\
\\alpha,\\tilde{\\alpha}.\
$$\
\
Astrongernotionofstrongcompatibility(orequivalence)isslightlylessconvenient\
toworkwithandthuswedonotintroduceithere;seealsoRemark 2.2.\
\
**Proposition3.2** (Uniquenessofscaledb.g.structures). _Let_ 𝔅× _and_ 𝔅̃× _be two scaled_\
_b.g.structureson_ 𝑀. _ThentheoperatorLiealgebras_ 𝒱 _and_ 𝒱̃ _of_ 𝔅× _and_ 𝔅̃× _areequalif_\
_andonlyif_ 𝔅× _and_ 𝔅̃× _arecompatible. Inparticular,_ 𝒱=𝒱̃ _impliestheequalityalsoof_\
_thecoefficientLiealgebrasandlargeoperatorLiealgebrasof_ 𝔅× _and_ 𝔅̃× _._\
\
$$\
\\mathfrak{B}\_{\\times}\
$$\
\
$$\
\\tilde{\\mathfrak{B}}\_{\\times}\
$$\
\
$$\
\\tilde{\\mathcal{V}}\
$$\
\
$$\
:\\mathfrak{B}\_{\\times}\
$$\
\
$$\
\\tilde{\\mathfrak{B}}\_{\\times}\
$$\
\
$$\
\\mathfrak{B}\_{\\times}\
$$\
\
$$\
\\tilde{\\mathfrak{B}}\_{\\times}\
$$\
\
$$\
\\mathfrak{B}\_{\\times}\
$$\
\
$$\
\\tilde{\\mathfrak{B}}\_{\\times}\
$$\
\
_Proof._ Weonlyproveonedirection, namelythat 𝒱 = 𝒱̃ impliesthecompatibilityof\
𝔅×and 𝔅̃×. Write 𝔅 and 𝔅̃ for the b.g. structures underlying 𝔅×and 𝔅̃×. Following\
theargumentsafter(2.2),oneshows,nowusing 𝑉 = 𝜙∗𝛼(𝜒 ⋅ 𝜌𝛼,1𝜕1) or 𝑉 = ∑𝑖 𝜙∗𝛼𝑖(𝜒 ⋅\
𝜌𝛼,1𝜕1) inthefinalstepoftheargumentbycontradiction,that\
𝑖\
\
$$\
\\tilde{\\mathfrak{B}}\_{\\times}\
$$\
\
$$\
\\mathfrak{B}\_{\\times}\
$$\
\
$$\
\\tilde{\\mathfrak{B}}\
$$\
\
$$\
\\mathfrak{B}\_{\\times}\
$$\
\
$$\
\\tilde{\\mathfrak{B}}\_{\\times}\
$$\
\
$$\
V=\\sum\_{i}\\phi\_{\\alpha\_{i}}^{\*}(\\chi\\cdot\
\\mathcal{C}\_{\\mathrm{uni},\\mathfrak{A}}^{\\infty}(M)={u\\in\\mathcal{C}^{\\infty}(M):u V\\in\\mathcal{V}\\forall V\\in\\mathcal{V}}.\
$$\
\
Since the space on the right is unchanged when replacing 𝒱 by 𝒱̃, in which case it\
∞ ∞ ∞\
equals 𝒞uni, (𝑀),wededuce 𝒞uni,𝔅(𝑀) = 𝒞uni, (𝑀) andthusthecompatibilityof 𝔅\
𝔅̃ 𝔅̃\
and 𝔅̃ byProposition 2.3(1).\
\
$$\
\\tilde{\\mathcal{V}},\
$$\
\
Inordertoestablish(3.1),let 𝜒 ∈ 𝒞c∞((−2, 2)𝑛) beequalto 1 on \[−23, 3/2\]𝑛,andconsider 𝑉𝛼,𝑖 ≔ 𝜙∗𝛼(𝜒 ⋅ 𝜌𝛼,𝑖𝜕𝑖);thisisaboundedfamilyofelementsof 𝒱,whereweequip\
𝒱 withtheFréchetspacestructuregivenbythe 𝒞𝑘-seminormsofthecoefficients 𝑉𝑖 in\
𝑛\
thelocalcoordinatedescription 𝜒 ⋅ (𝜙𝛼)∗𝑉=∑ 𝑉𝑖 𝜌𝛼,𝑖𝜕𝑖. AsintheproofofProposi𝑖=1\
tion 2.3,theclosedgraphtheoremimpliestheboundednessof 𝑉𝛼,𝑖 in 𝒱̃,whichmeans\
inthenotationofDefinition 3.1 that\
𝑛\
\
$$\
\\mathcal{V}\
$$\
\
$$\
\\mathcal{C}^{k}\
$$\
\
$$\
V^{i}\
$$\
\
$$\
\\tilde{\\mathcal{V}}\
$$\
\
$$\
(\\tilde{\\phi} _{\\tilde{\\alpha}})_{ _}V\_{\\alpha,i}=(\\tau\_{\\tilde{\\alpha}\\alpha})\_{_}(\\chi\\cdot\\rho\_{\\alpha,i}\\partial\_{i})=\\sum\_{j=1}^{n}V\_{\\tilde{\\alpha},\\alpha,i}^{j}\\tilde{\\rho} _{\\tilde{\\alpha},j}\\partial_{j},\
$$\
\
∞\
where the 𝑉𝛼,𝛼,𝑖̃𝑗 are uniformly bounded in 𝒞. In particular, this implies that there\
exists 𝐶 < ∞ suchthaton \[−23, 23\]𝑛 wehave\
\
$$\
\\mathcal{C}^{\\infty}\
$$\
\
$$\
C<\\infty\
$$\
\
$$\
\|\\rho\_{\\alpha,i}\\partial\_{i}\\tau\_{\\tilde{\\alpha}\\alpha}^{j}\|=\|V\_{\\tilde{\\alpha},\\alpha,i}^{j}\\tilde{\\rho} _{\\tilde{\\alpha},j}\|\\leq C\\tilde{\\rho}_{\\tilde{\\alpha},j}\
$$\
\
forall 𝛼, ̃𝛼, 𝑖, 𝑗,provingthesecondinequalityin(3.1)for 𝛾 = (0, . . . , 0);andtheuniform\
∞\
boundednessin 𝒞 of 𝑉𝛼,𝛼,𝑖̃𝑗 infactgivesthesecondestimatein(3.1)forall 𝛾. Thefirst\
estimatefollowsbyexchangingtherolesof 𝔅×and 𝔅̃×. □\
\
$$\
\\mathcal{C}^{\\infty}\
$$\
\
$$\
\\mathfrak{B}\_{\\times}\
$$\
\
$$\
\\gamma.\
$$\
\
$$\
\\tilde{\\mathfrak{B}}\_{\\times}\
$$\
\
3.2. **Secondary bounded geometry structures.** We briefly address the change of\
perspective explained prior to Definition 1.4. Let 𝔅×= {(𝑈𝛼, 𝜙𝛼, 𝜌𝛼) ∶ 𝛼 ∈ 𝒜} be a\
scaledb.g.structure. Definethefollowingobjects:\
\
• 𝐷𝛼,𝑖 ∈ ℕ,thelargestintegerwith 𝜌𝛼,𝑖𝐷𝛼,𝑖 ≤ 1,or 𝐷𝛼,𝑖 = 4,whicheverislarger\
(thus, 𝐷𝛼,𝑖 ∼ 𝜌𝛼,𝑖−1);\
\
* * *\
\
• for each 𝑛-tuple 𝑘 = (𝑘1\
𝑘𝑖\
(− 23 +, − 3/2 +\
𝐷𝛼,𝑖\
lineardiffeomorphism,andset\
\
, . . . , 𝑘𝑛) of integers 0 ≤ 𝑘𝑖 ≤ 3𝐷𝛼,𝑖 − 4, set 𝐼𝛼,𝑘,𝑖 =\
𝑘 +4𝑖\
),denoteby Ψ𝛼,𝑘,𝑖 ∶ 𝐼𝛼,𝑘,𝑖 → (−2, 2) themonotoneaffine\
𝐷𝛼,𝑖\
\
$$\
U\_{\\alpha,k}:=\\phi\_{\\alpha}^{-1}\\Biggl(\\prod\_{i=1}^{n}I\_{\\alpha,k,i}\\Biggr),\\qquad\\phi\_{\\alpha,k}:=\\Biggl(\\prod\_{i=1}^{n}\\Psi\_{\\alpha,k,i}\\Biggr)\\circ\\phi\_{\\alpha}\\colon U\_{\\alpha,k}\\to(-2,2)^{n};\
$$\
\
WereferbacktotherighthandsideofFigure 1.3 foranillustrationof 𝜌𝔅.\
\
**Proposition3.3** (Secondaryb.g.structure). _Intheabovenotation,_\
If 𝒱,resp. 𝒱′ denotestheoperator,resp.largeoperatorLiealgebraof\
\
𝜌𝔅 _isab.g.structure._\
𝔅× _,then_\
\
$$\
\\rho\\mathfrak{B}\
$$\
\
$$\
\\mathcal{V}'\
$$\
\
(3.2)\
\
$$\
\\mathfrak{B}\_{\\times},\
$$\
\
𝐼\
Proof. Suppose (𝛼𝑖, 𝑘𝑖), 𝑖 = 1,..., 𝐼,arepairwisedistinctandsuchthat ⋂ 𝑈𝛼,𝑘≠ ∅.\
𝑖=1 𝑖 𝑖\
Uponrelabeling,wefind 1 ≤ 𝑖1 < 𝑖2 < . . . < 𝑖𝐿+1 = 𝐼+1 suchthat 𝛼𝑖ℓ = ⋯ = 𝛼𝑖ℓ+1−1=\
𝛼(ℓ) for ℓ = 1, ..., 𝐿 where the 𝛼(1), ..., 𝛼(𝐿) ∈ 𝒜 are pairwise distinct. But then\
𝑖 −𝑖ℓ−1\
⋂ ℓ+1 𝑈𝛼,𝑘≠ ∅, which by the definition of the sets 𝑈𝛼,𝑘 (more specifically,\
𝑗=0 (ℓ) 𝑖ℓ+𝑗\
thegeometryofthecuboids 𝐼𝛼,𝑘,𝑖)impliesauniformupperbound 𝑖ℓ+1 − 𝑖ℓ − 1 ≤ 𝑆 ∈ ℕ\
(which one can, in principle, determine by inspection of the definition of the 𝐼𝛼,𝑘,𝑖).\
𝐿\
Moreover, ⋂ 𝑈𝛼 ≠ ∅, so 𝐿 ≤ 𝐴 where 𝐴 is the covering constant of Definiℓ=1 (ℓ)\
tion 1.2(1). Therefore, 𝐼 ≤ 𝑆 ⋅ 𝐴,andhence 𝑆 ⋅ 𝐴 isacoveringconstantfor 𝜌𝔅.\
\
$$\
\\bigcap\_{i=1}^{I}U\_{\\alpha\_{i},k\_{i}}\\neq\\varnothing.\
$$\
\
$$\
\\alpha\_{(\\ell)}\
$$\
\
$$\
\\ell=1,\\ldots,L\
$$\
\
$$\
\\bigcap\_{j=0}^{i\_{\\ell+1}-i\_{\\ell}-1}U\_{\\alpha\_{(\\ell)},k\_{i\_{\\ell}+j}}\\neq\\emptyset\
$$\
\
$$\
\\bigcap\_{\\ell=1}^{L}U\_{\\alpha\_{(\\ell)}};\\neq;\\emptyset\
$$\
\
$$\
\\rho\\mathfrak{B}\
$$\
\
Theuniformboundednessin 𝒞∞ ofthetransitionfunctionsfor 𝜌𝔅 follows _afortiori_\
𝑥𝑖\
fromthebounds(1.11)forgeneral 𝛾,asintherescaledcoordinates ̃𝑥𝑖 = and ̃𝑥′𝑗 =\
𝜌𝛼,𝑖\
𝑥′ 𝑗\
thebounds(1.11)areequivalenttouniformboundsonthe ̃𝑥′𝑗-componentsof\
𝜌𝛽,𝑗\
𝜕 (𝜙 ∘ 𝜙−1)\
\
$$\
\\mathcal{C}^{\\infty}\
$$\
\
$$\
\\rho\\mathfrak{B}\
$$\
\
$$\
\\gamma,\
$$\
\
$$\
\\tilde{x}'^{j}.\
$$\
\
(3.3)\
\
togetherwithallderivativesalong 𝜌𝛼,𝑖−1𝜕𝑥̃𝑖.\
\
Finally, using the same rescaling, one sees that a smooth function 𝑢, resp. vector\
∞ ∞\
field 𝑉 lies in 𝒞uni,𝜌𝔅(𝑀), resp. 𝒞uni,𝜌𝔅(𝑀; 𝑇𝑀) if and only if its pushforward along\
𝑛\
𝜙𝛼 is of the form 𝑢𝛼, resp. ∑ 𝑉𝛼𝑖 𝜌𝛼,𝑖𝜕𝑖, where 𝑢𝛼, resp. 𝑉𝛼𝑖 obeys uniform bounds\
𝑖=1\
\|(𝜌𝛼𝜕𝑥)𝛾𝑢𝛼\|≤𝐶𝛾 forall 𝛼 ∈ 𝒜 and 𝛾 ∈ ℕ0𝑛,resp. \|(𝜌𝛼𝜕𝑥)𝛾𝑉𝛼𝑖\|≤𝐶𝛾 forall 𝛼, 𝑖, 𝛾;here\
wewrite\
𝑛\
\
$$\
u,\
$$\
\
$$\
\\mathcal{C}\_{\\mathrm{uni},\\rho\\mathfrak{B}}^{\\infty}(M;T M)\
$$\
\
$$\
\\phi\_{\\alpha}\
$$\
\
$$\
u\_{\\alpha}\
$$\
\
$$\
V\_{\\alpha}^{i}\
$$\
\
$$\
\|(\\rho\_{\\alpha}\\partial\_{x})^{\\gamma}u\_{\\alpha}\|\\leq C\_{\\gamma}\
$$\
\
$$\
\|(\\rho\_{\\alpha}\\partial\_{x})^{\\gamma}V\_{\\alpha}^{i}\|\\leq C\_{\\gamma}\
$$\
\
$$\
(\\rho\_{\\alpha}\\partial\_{x})^{\\gamma}=\\prod\_{i=1}^{n}(\\rho\_{\\alpha,i}\\partial\_{x^{i}})^{\\gamma\_{i}}.\
$$\
\
(3.4)\
\
Thisimpliesbothequalitiesin(3.2)andfinishestheproof.\
\
3.3. **Weights, symbols, differentialoperators.** From now on, we fix a scaled b.g.\
structure 𝔅×= {(𝑈𝛼, 𝜙𝛼, 𝜌𝛼) ∶ 𝛼 ∈ 𝒜} on 𝑀, with underlying b.g. structure 𝔅, co-\
∞\
efficient Lie algebra 𝒲 = 𝒞uni,𝔅(𝑀; 𝑇𝑀), and operator Lie algebra 𝒱. We begin by\
capturingtheclassofweightsthatwecanallowinouroperatorandfunctionspaces.\
\
Definition3.4 (Weightson (𝑀, 𝔅)). Let 𝑈𝛼′ ≔ 𝜙−1𝛼 ((− 3/2, 3/2)𝑛). A weight on (𝑀, 𝔅) isa\
∞ 𝑊 𝑤 ∞\
smoothfunction 0 < 𝑤 ∈ 𝒞 (𝑀) suchthat ∈ 𝒞uni,𝔅(𝑀) forall 𝑊 ∈ 𝒲. A weight\
𝑤\
family is a collection {𝑤𝛼 ∶ 𝛼 ∈ 𝒜} of positive real numbers for which there exists\
\
$$\
\\frac{W w}{w}\\in\\mathcal{C}\_{\\mathrm{uni},\\mathfrak{B}}^{\\infty}(M)\
$$\
\
$$\
{w\_{\\alpha}:\\alpha\\in\\mathcal{A}}\
$$\
\
* * *\
\
𝐶 < ∞ suchthatforall 𝛼, 𝛽 ∈ 𝒜 with 𝑈𝛼′\
weights 𝑤, 𝑤′, resp. weight families {𝑤𝛼\
𝑤 𝑤′\
𝛼\
resp. 𝛼′, ≤ 𝐶 (forsomeuniformconstant 𝐶).\
𝑤𝛼𝑤𝛼\
\
∩ 𝑈𝛽′ ≠ ∅,wehave 𝐶\
}, {𝑤′𝛼} are\
\
−1𝑤𝛽 ≤ 𝑤𝛼 ≤ 𝐶𝑤𝛽. Two\
𝑤 𝑤′\
∞\
equivalent if ′, ∈ 𝒞uni,𝔅(𝑀),\
𝑤 𝑤\
\
$$\
C<\\infty\
$$\
\
$$\
\\alpha,\\beta\\in\\mathcal{A}\
$$\
\
$$\
{w\_{\\alpha}},{w\_{\\alpha}^{\\prime}}\
$$\
\
Givenaweight 𝑤,onecanthendefinethespace\
\
(3.5)\
\
$$\
w\\mathcal{C} _{\\mathrm{uni},\\mathfrak{B}}^{\\infty}(M):={w u:u\\in\\mathcal{C}_{\\mathrm{uni},\\mathfrak{B}}^{\\infty}(M)}\
$$\
\
ofweighteduniformlysmoothfunctions;thisspaceisunchangedwhenpassingfrom\
𝑤 toanequivalentweight,andtheseminormsareunchangeduptoequivalence.\
\
**Lemma3.5** (Weightsandweightfamilies)\
whichisstrictlypositiveon \[−1, 1\]𝑛.\
\
**.** _Fixanonnegativefunction_\
\
𝜒 ∈ 𝒞c∞((−2, 2)𝑛)\
\
$$\
\\left\[-1,1\\right\]^n\
$$\
\
(1) If 𝑤 isaweight,then 𝔴̄ ≔ {sup𝑈′\
𝛼\
_weightfamilies._\
\
𝑤 ∶ 𝛼 ∈ 𝒜} _and_ 𝔴 = {inf\
\
𝑈′ 𝑤 ∶ 𝛼 ∈ 𝒜} are\
𝛼\
\
$$\
\\bar{\\mathfrak{w}}:=\\left{\\sup\_{U\_{\\alpha}^{\\prime}}w:\\alpha\\in\\mathcal{A}\\right}\
$$\
\
(2) If 𝔴 = {𝑤𝛼 ∶ 𝛼 ∈ 𝒜} is a weight family, then 𝑊 (𝔴) ≔ ∑ (𝜙∗𝛼𝜒)𝑤𝛼 is a\
𝛼∈𝒜\
_weight._\
\
$$\
W(\\mathfrak{m}):=\\sum\_{\\alpha\\in\\mathcal{A}}(\\phi\_{\\alpha}^{\*}\\chi)w\_{\\alpha}\
$$\
\
(3) _The weights_ 𝑤 _and_ 𝑊 (𝔴)̄, 𝑊 (𝔴) _are equivalent; and if_ 𝑤 = 𝑊 (𝔴), _then the_\
_weightfamilies_ 𝔴 _and_ 𝔴̄, 𝔴 _areequivalent._\
\
_Proof._ For the proof of part (1), let 𝐶 < ∞ denote the supremum over 𝛼 ∈ 𝒜 and\
𝜕 (𝜙𝑖 𝛼) 𝑤∗\
𝑖 = 1,..., 𝑛 ofthesupnormsof = 𝜕𝑖((𝜙𝛼)∗ log 𝑤) on (−3/2, 3/2)𝑛. If 𝑈𝛼′ ∩ 𝑈𝛽′ ≠ ∅,\
(𝜙𝛼) 𝑤∗\
let 𝑥𝛼, 𝑥𝛽 ∈ (− 3/2, 3/2)𝑛 besuchthat 𝑤(𝜙−1𝛼 (𝑥𝛼)) < 2 inf𝑈′ 𝑤 = 2𝔴𝛼 and 𝑤(𝜙−1𝛽 (𝑥𝛽)) >\
𝛼\
1\
sup𝑈′ 𝑤 = 2𝔴1 ̄ 𝛽;andlet 𝑝𝛼𝛽 ∈ 𝑈𝛼′ ∩ 𝑈𝛽′. Then\
2𝛽\
\
$$\
C<\\infty\
$$\
\
$$\
\\frac{\\partial\_{i}(\\phi\_{\\alpha}) _{\*}w}{(\\phi_{\\alpha}) _{\*}w}=\\partial_{i}((\\phi\_{\\alpha})\_{\*}\\log w)\\mathrm{on}(-\\frac{3}{2},\\frac{3}{2})^{n}\
$$\
\
$$\
w(\\phi\_{\\alpha}^{-1}(x\_{\\alpha}))<2\\inf\_{U\_{\\alpha}^{\\prime}}w=2\\underline{w}\_{\\alpha}\
$$\
\
$$\
w(\\phi\_{\\beta}^{-1}(x\_{\\beta}))>\
$$\
\
$$\
p\_{\\alpha\\beta}\\in U\_{\\alpha}^{\\prime}\\cap U\_{\\beta}^{\\prime}\
$$\
\
𝔴̄𝛽6𝐶√𝑛 𝔴̄𝛽𝔴̄𝛽𝔴𝛽𝔴̄𝛽\
Thisimplies ≤ 𝐶′ ≔ 4𝑒 andthusalso ≤ ≤ 𝐶′ and ≤ ≤ 𝐶′.\
𝔴𝛼𝔴̄𝛼𝔴𝛼𝔴𝛼𝔴𝛼\
\
Forpart (2),considerforanygiven 𝑝 ∈ 𝑀 all 𝛼 ∈ 𝒜 suchthat 𝑝 ∈ 𝑈𝛼. Themaximumamongthecorresponding 𝑤𝛼 canbeboundedfromabovebyauniformconstant\
∑ 𝑤 𝑊 (𝜙∗𝜒)\
𝛼 𝛼 𝛼 ∞\
(independentof 𝑝)timestheminimum. Thisimpliesthat∗∈ 𝒞uni,𝔅(𝑀)\
∑𝛼𝑤𝛼𝜙𝛼𝜒\
for all 𝑊 ∈ 𝒲. The proof of part (3) follows along similar lines and is left to the\
reader. □\
\
$$\
\\frac{\\underline{\\mathfrak{w}} _{\\beta}}{\\underline{\\mathfrak{w}}_{\\alpha}}\\leq\\frac{\\overline{\\mathfrak{w}} _{\\beta}}{\\underline{\\mathfrak{w}}_{\\alpha}}\\leq C'.\
$$\
\
$$\
p\\in M\
$$\
\
$$\
w\_{\\alpha}\
$$\
\
$$\
p)\
$$\
\
Thescaledb.g.structuregivesrisetoaparticularlyimportantweight:\
\
Definition 3.6 (Weight family from scaling). In terms of the scaling {𝜌𝛼} of 𝔅×, we\
define\
\
$$\
\\mathfrak{B}\_{\\times}\
$$\
\
$$\
\\bar{\\rho}:={\\bar{\\rho} _{\\alpha}:\\alpha\\in\\mathcal{A}},\\qquad\\bar{\\rho}_{\\alpha}:=\\max\_{1\\leq i\\leq n}\\rho\_{i,\\alpha}.\
$$\
\
Wefurthermoreabusenotation andwrite 𝜌̄ ∈ 𝒞∞ (𝑀) fora weightequivalenttothe\
weightfamily 𝜌̄ (suchas 𝑊 (𝜌)̄ inthenotationofLemma 3.5),andcallsuchafunction\
𝜌̄ a _scalingweight._\
\
$$\
\\bar{\\rho}\
$$\
\
$$\
\\bar{\\rho}\
$$\
\
* * *\
\
∞\
Sincethetransitionfunctions 𝜏𝛽𝛼 of 𝔅 areuniformlyboundedin 𝒞,thereexistsa\
uniformconstant 𝐶 suchthat 𝜌𝛽,𝑗 ≤ 𝐶𝜌𝛼,𝑖 forall 𝑗, 𝑖 when 𝑈𝛼 ∩ 𝑈𝛽 ≠ ∅;bytakingthe\
maximumover 𝑗, 𝑖 = 1,..., 𝑛,thisshowsthat 𝜌̄ isaweightfamily.\
\
$$\
\\tau\_{\\beta\\alpha}\
$$\
\
$$\
\\mathcal{C}^{\\infty}\
$$\
\
$$\
j,i=1,\\ldots,n,\
$$\
\
$$\
\\bar{\\rho}\
$$\
\
Symbolsof 𝒱-(pseudo)differentialoperatorswillbefunctionsonthecotangentbundle 𝑇∗𝑀;itisconvenient,however,toencodethescalingdirectlyinthetransitionfunctionsofabundle 𝒱𝑇∗𝑀 → 𝑀. Notethatthetransitionmaps 𝜏𝛽𝛼 inducemapsbetween\
thecotangentbundlesofopensubsetsof (−2, 2)𝑛 intheusualfashion;takingthescalingintoaccount,wewrite\
\
$$\
\\tau\_{\\beta\\alpha}\
$$\
\
(3.6)\
\
$$\
(\\tau\_{\\beta\\alpha}) _{\*}:\\sum_{i=1}^{n}\\xi\_{\\alpha,i}\\frac{\\mathrm{d}x\_{\\alpha}^{i}}{\\rho\_{\\alpha,i}}\\mapsto\\sum\_{j=1}^{n}\\xi\_{\\beta,j}\\frac{\\mathrm{d}x\_{\\beta}^{j}}{\\rho\_{\\beta,j}},\
$$\
\
where 𝑥𝛼𝑖 = 𝜙𝑖𝛼, 𝑥𝛽𝑗 = 𝜙𝑗𝛽\
since 𝜕𝑥𝑖𝛼 = ∑𝑗(𝜕𝑥𝑖𝛼𝑥𝛽𝑗)𝜕𝑥𝑗\
𝛽\
\
arethecoordinatefunctions,and 𝑥\
,wehave\
\
𝛽 = 𝜏𝛽𝛼(𝑥𝛼). Explicitly,\
\
$$\
x\_{\\beta}=\\tau\_{\\beta\\alpha}(x\_{\\alpha})\
$$\
\
(3.7)\
\
Definition 3.7 (𝒱-cotangent bundle). The 𝒱-cotangent bundle 𝒱𝑇∗𝑀 → 𝑀 is the\
bundlewithlocaltrivializations 𝑈𝛼 × ℝ𝑛 andtransitionfunctions (𝑈𝛼 ∩ 𝑈𝛽) × ℝ𝑛 ∋\
(𝑝, 𝜉𝛼) ↦ (𝑝, 𝜉𝛽) where 𝜉𝛼, 𝜉𝛽 arerelatedby(3.7). Itisidentifiedwith 𝑇∗𝑀 via 𝑈𝛼 ×\
d 𝑥𝑖\
𝑝 𝛼\
ℝ𝑛 ∋ (𝑝, 𝜉𝛼) ↦ ∑ 𝜉𝛼,𝑖 ∈ 𝑇𝑈∗𝛼𝑀.\
𝜌𝛼,𝑖\
\
$$\
{}^{\\mathcal{V}}T^{\*}M;\\rightarrow;M\
$$\
\
$$\
(p,\\xi\_{\\alpha})\\mapsto(p,\\xi\_{\\beta})\
$$\
\
$$\
\\mathbb{R}^{n}\\ni(p,\\xi\_{\\alpha})\\mapsto\\sum\\xi\_{\\alpha,i}\\frac{\\mathtt{d} _{p}x_{\\alpha}^{i}}{\\rho\_{\\alpha,i}}\\in T\_{U\_{\\alpha}}^{\*}M.\
$$\
\
∞\
Thetransitionfunctionsof 𝒱𝑇∗𝑀 areuniformlyboundedin 𝒞 by(3.7)and(1.11).\
Notethatthesmoothbundleisomorphism 𝒱𝑇∗𝑀 → 𝑇∗𝑀 isnotuniformlybounded(in\
𝑛\
thegiventrivializationsfor 𝒱𝑇∗𝑀 andthestandardtrivializations (𝑝, 𝜉) ↦ ∑ 𝜉𝑖 d𝑥𝑖\
𝑖=1\
for 𝑇∗𝑀) when inf𝛼,𝑖 𝜌𝛼,𝑖 = 0\. Thus, in this case, 𝒱𝑇∗𝑀 and 𝑇∗𝑀 are not (canonically)isomorphic _asvectorbundlesofboundedgeometry_ \[Shu92,§A.1.1\](seealsoRemark 3.13).\
\
$$\
\\mathcal{C}^{\\infty}\
$$\
\
$$\
^{v}T^{\*}M\
$$\
\
$$\
{}^{\\mathcal{V}}T^{ _}M\\rightarrow T^{_}M\
$$\
\
$$\
^{v}T^{\*}\
$$\
\
Forafunction 𝑝𝛼 = 𝑝𝛼\
\
(𝑥𝛼, 𝜉𝛼) where 𝑥𝛼 ∈ (−2, 2)\
\
𝑛 and 𝜉𝛼 ∈ ℝ𝑛,weshallwrite\
\
$$\
x\_{\\alpha}\\in(-2,2)^{n}\
$$\
\
$$\
((\\tau\_{\\beta\\alpha}) _{\*}p_{\\alpha})(x\_{\\beta},\\xi\_{\\beta})=p\_{\\alpha}(x\_{\\alpha},\\xi\_{\\alpha})\
$$\
\
forthesamefunctionon 𝒱𝑇\
→ ℂ,wewrite (𝜙𝛼)∗𝑝 ∶ (𝑥𝛼\
ization.\
\
∗𝑀 expressedinthechart 𝑈\
𝑛 d𝑥𝑖\
, 𝜉𝛼) ↦ 𝑝(∑ 𝜉𝛼,𝑖 𝜌 𝛼𝑖=1𝛼,𝑖\
\
𝛽. Furthermore,for 𝑝 ∶ 𝒱𝑇∗𝑀\
) for 𝑝 expressedinthelocaltrivial-\
\
$$\
^{v}T^{\*}M\
$$\
\
$$\
U\_{\\beta}\
$$\
\
$$\
(\\phi\_{\\alpha}) _{\*}p:(x_{\\alpha},\\xi\_{\\alpha})\\mapsto p(\\sum\_{i=1}^{n}\\xi\_{\\alpha,i}\\frac{\\mathrm{d}x\_{\\alpha}^{i}}{\\rho\_{\\alpha,i}})\
$$\
\
Definition 3.8 (𝒱-symbols). Let 𝑚 ∈ ℝ. Then 𝑆𝑚(𝒱𝑇∗𝑀) consists of all functions\
𝑎 ∶ 𝒱𝑇∗𝑀 → ℂ forwhichthereexistconstants 𝐶𝛽𝛾 forall 𝛽, 𝛾 ∈ ℕ0𝑛 suchthatinallof\
theabovelocaltrivializationsof 𝒱𝑇∗𝑀 onehas\
\
$$\
m\\in\\mathbb{R}\
$$\
\
$$\
a\\colon^{\\mathcal{V}}T^{\*}M\\to\\mathbb{C}\
$$\
\
$$\
\|\\partial\_{x}^{\\beta}\\partial\_{\\xi}^{\\gamma}((\\phi\_{\\alpha}) _{\*}a)(x,\\xi)\|\\leq C_{\\beta\\gamma}\\langle\\xi\\rangle^{m-\|\\gamma\|}\\quad\\forall\\alpha\\in\\mathcal{A},x\\in(-2,2)^{n},\\xi\\in\\mathbb{R}^{n}.\
$$\
\
Foraweight 𝑤 on (𝑀, 𝔅),wemoreoverdefinethespaceofweightedsymbols\
\
$$\
w S^{m}(^{\\mathcal{V}}T^{ _}M):={w a:;a\\in S^{m}(^{\\mathcal{V}}T^{_}M)}.\
$$\
\
By 𝑃𝑚(𝒱𝑇∗𝑀) and 𝑤𝑃𝑚(𝒱𝑇∗𝑀),wedenotethesubspaceoffiberwisepolynomials.\
\
* * *\
\
Thespace 𝑆\
\
𝑚(𝒱𝑇∗𝑀) isaFréchetspaceifweequipitwiththeseminorms\
\
$$\
\|a\| _{S^{m};k}:=\\operatorname\*{s u p}_{\\alpha\\in\\mathcal{A}}\\operatorname\*{m a x} _{\|\\beta\|+\|\\gamma\|\\leq k}\\operatorname\*{s u p}_{(x,\\xi)\\in(-2,2)^{n}\\times\\mathbb{R}^{n}}\\langle\\xi\\rangle^{-m+\|\\gamma\|}\|\\partial\_{x}^{\\beta}\\partial\_{\\xi}^{\\gamma}((\\phi\_{\\alpha}) _{\*}a)(x,\\xi)\|,\\quad k\\in\\mathbb{N}_{0}.\
$$\
\
**Definition3.9**\
\
(𝒱-differentialoperators).\
\
Wewrite\
\
forthespace 𝒱-differentialoperators. Furthermore,foraweight 𝑤 weset\
\
$$\
w\\operatorname{\\bf Diff} _{\\mathcal{V}}^{m}(M):={wP_{0}:;P\_{0}\\in\\operatorname{\\bf Diff}\_{\\mathcal{V}}^{m}(M)}.\
$$\
\
ItfollowsfromDefinition 3.9 thatthespace Diff𝑚𝒱 (𝑀) isunchangedwhenpassing\
to a compatible scaled b.g. structure; in view of Proposition 3.2, the notation ‘Diff𝒱’\
is therefore justified. We also remark that an 𝑚-th order differential operator 𝑃 ∈\
Diff𝑚(𝑀) isanelementof Diff𝑚𝒱 (𝑀) ifandonlyifforall 𝛼 ∈ 𝒜,wehave\
\
$$\
\`\`Diff\_{\\mathcal{V}}''\
$$\
\
(3.8)\
\
wherethe 𝑝𝛼𝛾\
quiresthat 𝑤−1𝛼\
\
areuniformlyboundedin 𝒞\
𝑝𝛼𝛾 beuniformlyboundedin 𝒞\
equivalentto 𝑤;orequivalently ((𝜙𝛼)∗𝑤−1\
\
∞\
((−2, 2)𝑛). For 𝑃 ∈ 𝑤 Diff\
∞\
((−2, 2)𝑛) where 𝑤\
)𝑝𝛼𝛾 isuniformlybounded.\
\
𝑚𝒱 (𝑀), onere-\
𝛼 isaweightfamily\
\
$$\
P\\in w\\operatorname{Diff}\_{\\mathcal{V}}^{m}(M)\
$$\
\
$$\
w\_{\\alpha}\
$$\
\
$$\
((\\phi\_{\\alpha}) _{\*}w^{-1})p_{\\alpha\\gamma}\
$$\
\
## Theorem 3.10\
\
_Define a function_\
∑ 𝑝𝛼𝛾(𝑥)(𝜌\
\|𝛾\|≤𝑚\
\
(Principal symbols of 𝒱-differential operators).\
∞\
𝑝 ∈ 𝒞 (𝒱𝑇∗𝑀) as follows. For 𝛼 ∈\
𝛼𝐷)𝛾. Set\
\
Let 𝑃 ∈ Diff𝑚𝒱 (𝑀).\
𝒜, write (𝜙𝛼)∗𝑃 =\
\
$$\
P\\in\\mathrm{Diff}\_{\\mathcal{V}}^{m}(M)\
$$\
\
$$\
p\_{\\alpha}(x,\\xi)=\\sum\_{\|\\gamma\|\\leq m}p\_{\\alpha\\gamma}(x)\\xi^{\\gamma},\\quad x\\in U\_{\\alpha},\\xi\\in\\mathbb{R}^{n},\
$$\
\
andput 𝑝 = ∑𝛼 𝜒𝛼𝜙∗𝛼𝑝𝛼 where,forfixed 𝜒 ∈ 𝒞c∞((−2, 2)𝑛)equalto1on \[−1, 1\]𝑛,weset\
𝜙∗𝜒\
𝛼\
𝜒𝛼 ≔∗ 𝜒. Then,usingthescalingweight 𝜌̄ fromDefinition 3.6,theequivalenceclass\
∑𝛽𝜙𝛽\
σ𝑚(𝑃) ≔ \[𝑝\] ∈ 𝑃𝑚(𝒱𝑇∗𝑀)/𝜌𝑃̄𝑚−1(𝒱𝑇∗𝑀)\
\
$$\
\\chi\\in\\mathcal{C}\_{\\mathfrak{c}}^{\\infty}((-2,2)^{n})\
$$\
\
(3.9)\
\
$$\
\\sigma\_{\\mathcal{V}}^{m}(P):=\[p\]\\in P^{m}(^{\\mathcal{V}}T^{ _}M)/\\bar{\\rho}P^{m-1}(^{\\mathcal{V}}T^{_}M)\
$$\
\
_(calledthe_ 𝒱-principalsymbolof _𝑃)iswell-defined, inthesensethat_ (1) _itdoesnotdependonthechoiceof_ 𝜒, _and_ (2) _itdoesnotchangewhencomputingitwithrespecttoa_\
_compatiblescaledb.g.structure. Itfitsintotheshortexactsequence_\
\
(3.10)\
\
$$\
0\\to\\bar{\\rho}\\operatorname{Diff} _{\\mathcal{V}}^{m-1}(M)\\hookrightarrow\\operatorname{Diff}_{\\mathcal{V}}^{m}(M)\\xrightarrow{\\sigma\_{\\mathcal{V}}^{m}}P^{m}({}^{\\mathcal{V}}T^{ _}M)/\\bar{\\rho}P^{m-1}({}^{\\mathcal{V}}T^{_}M)\\to0.\
$$\
\
Furthermore,forweightedoperators 𝑃 ∈ 𝑤 Diff𝑚𝒱 (𝑀),theprincipalsymbol\
\
_iswell-defined(inthatitdoesnotchangewhenusinganequivalentweightinsteadof 𝑤),_\
𝑚\
andfitsintoananalogousshortexactsequence. Finally,for 𝑃𝑗 ∈ 𝑤𝑗 Diff𝒱𝑗 (𝑀),wehave\
1+𝑚1+𝑚2,𝑤1𝑤\
𝑃1 ∘ 𝑃2 ∈ 𝑤1𝑤2 Diff𝑚𝒱2(𝑀), with principal symbol given by σ𝒱𝑚2(𝑃1 ∘ 𝑃2) =\
1,𝑤2,𝑤1+𝑚2\
σ𝒱𝑚1(𝑃1) ⋅ σ𝒱𝑚2(𝑃2),andmoreover 𝑖\[𝑃1, 𝑃2\] ∈ 𝑤1𝑤2𝜌 Diff̄𝑚𝒱−1(𝑀),withprincipal\
_symbolgivenbythePoissonbracket_\
\
$$\
i\\left\[P\_{1},P\_{2}\\right\]\\in w\_{1}w\_{2}\\bar{\\rho}\\mathrm{Diff} _{\\gamma}^{m_{1}+m\_{2}-1}(M)\
$$\
\
(3.11)\
\
$$\
\\sigma\_{\\mathcal{V}}^{m\_{1}+m\_{2}-1,w\_{1}w\_{2}\\bar{\\rho}}(i\[P\_{1},P\_{2}\])={\\sigma\_{\\mathcal{V}}^{m\_{1}}(P\_{1}),\\sigma\_{\\mathcal{V}}^{m\_{2}}(P\_{2})}.\
$$\
\
* * *\
\
Intheformula(3.11),thePoissonbracketoftwosymbols 𝑝1\
𝑈𝛼 withcoordinates 𝑥 ∈ (−2, 2)𝑛 and 𝜉 ∈ ℝ𝑛 onthefibersof\
\
, 𝑝2 is,inalocalchart\
𝒱𝑇∗𝑀,givenby\
\
$$\
U\_{\\alpha}\
$$\
\
$$\
\\xi\\in\\mathbb{R}^n\
$$\
\
$$\
^{v}T^{\*}M\
$$\
\
(3.12)\
\
(Thisisequalto 𝜕\
𝜉\
𝜉𝑖̃ = 𝛼,𝑖.)\
𝜌𝛼,𝑖\
\
𝑝1⋅ 𝜕𝑥𝑝2− 𝜕𝑥𝑝1⋅ 𝜕\
𝜉 ̃\
\
𝑝2 whenusingthestandardmomentumvariables\
𝜉 ̃\
\
$$\
\\tilde{\\xi} _{i}=\\frac{\\xi_{\\alpha,i}}{\\rho\_{\\alpha,i}}.)\
$$\
\
Thefamily {𝜒𝛼} isauniformpartitionofunitysubordinateto {𝑈𝛼} whichisuniformly\
∞\
boundedin 𝒞uni,𝔅(𝑀). Wewillusesuchpartitionsfrequentlyintheremainderofthe\
paper.\
\
$$\
\\left{U\_{\\alpha}\\right}\
$$\
\
Only in the case that 𝜌̄ is equivalent to 1 (which happens if and only if inf𝛼 𝜌𝛼 >\
0)canoneidentify \[𝑝\] withitsfiberwisehomogeneousdegree 𝑚 part;otherwise,the\
principal symbol (3.9) is more precise. For the proof of Theorem 3.10 and its later\
pseudodifferentialgeneralization,wenote:\
\
$$\
\\bar{\\rho}\
$$\
\
Lemma3.11 (Equivalenceclassofsymbols). Let 𝑆𝑚̃ bethespaceoffamilies {𝑝𝛼 ∶ 𝛼 ∈\
𝒜} where 𝑝𝛼 ∶ (−2, 2)𝑛 × ℝ𝑛 → ℂ is a symbol of order 𝑚, and (𝜏𝛽𝛼)∗𝑝𝛼 = 𝑝𝛽 \+ 𝑟𝛽𝛼\
where (𝜌𝛽̄ )−1𝑟𝛽𝛼 is uniformly bounded in the space of symbols of order 𝑚 − 1. Define\
anequivalencerelationon 𝑆𝑚̃ asfollows: {𝑝𝛼} ∼ {𝑝𝛼′} ifandonlyif (𝜌𝛼̄)−1(𝑝𝛼 − 𝑝𝛼′) is\
uniformlyboundedinthespaceofsymbolsoforder 𝑚 − 1;write 𝑆𝑚̃ /𝜌𝑆̄𝑚−1̃ forthespace\
_ofequivalenceclasses. Thenthemap_\
\
$$\
\\tilde{S}^{m}\
$$\
\
$$\
\\mathcal{A}}\
$$\
\
$$\
p\_{\\alpha}:(-2,2)^n\\times\\mathbb{R}^n\\to\\mathbb{C}\
$$\
\
$$\
\\tilde{S}^{m}\
$$\
\
$$\
f(\\bar{\\rho} _{\\alpha})^{-1}(p_{\\alpha}-p\_{\\alpha}')\
$$\
\
$$\
\\tilde{S}^{m}/\\bar{\\rho}\\tilde{S}^{m-1}\
$$\
\
$$\
S^{m}(^{\\mathcal{V}}T^{ _}M)/\\bar{\\rho}S^{m-1}(^{\\mathcal{V}}T^{_}M)\\ni\[p\]\\mapsto{(\\phi\_{\\alpha})\_{\*}p:\\alpha\\in\\mathcal{A}}\\in\\bar{S}^{m}/\\bar{\\rho}\\bar{S}^{m-1}\
$$\
\
isalinearisomorphism. Itsinverseis \[{𝑝𝛼}\] ↦ ∑𝛼 𝜒𝛼 _titionofunity._\
\
𝜙∗𝛼𝑝𝛼 where 𝜒\
\
𝛼 isauniformpar-\
\
_Proof._ Weonlychecktheformulafortheinverse: wehave\
\
$$\
\\begin{align\*}(\\phi\_{\\beta}) _{\*}\\biggl(\\sum_{\\alpha}\\chi\_{\\alpha}\\phi\_{\\alpha}^{ _}p\_{\\alpha}\\biggr)&=\\sum\_{\\alpha}((\\phi\_{\\beta})\_{_}\\chi\_{\\alpha})(\\tau\_{\\beta\\alpha}) _{\*}p_{\\alpha}\\&=\\sum\_{\\alpha}((\\phi\_{\\beta}) _{\*}\\chi_{\\alpha})(p\_{\\beta}+r\_{\\beta\\alpha})=p\_{\\beta}+\\sum\_{\\alpha}((\\phi\_{\\beta}) _{\*}\\chi_{\\alpha})r\_{\\beta\\alpha},\\end{align\*}\
$$\
\
with (𝜌𝛽̄ )−1 timesthesecondsummanduniformlyboundedinsymbolsoforder 𝑚 −\
\
1. □\
\
_ProofofTheorem_ 3.10. Ifwewrite 𝑥\
\
𝛽 = 𝜏𝛽𝛼(𝑥𝛼),then\
\
$$\
\\rho\_{\\alpha,i}\\partial\_{x\_{\\alpha}^{i}}=\\sum\_{j=1}^{n}\\psi\_{i}^{j}\\rho\_{\\beta,j}\\partial\_{x\_{\\beta}^{j}},\\quad\\psi\_{i}^{j}:=\\frac{\\rho\_{\\alpha,i}\\partial\_{x\_{\\alpha}^{i}}x\_{\\beta}^{j}}{\\rho\_{\\beta,j}};\
$$\
\
therefore,\
\
$$\
(\\rho\_{\\alpha}\\partial\_{x\_{\\alpha}})^{\\gamma}=\\prod\_{i=1}^{n}\\biggl(\\sum\_{j=1}^{n}\\psi\_{i}^{j}\\rho\_{\\beta,j}\\partial\_{x\_{\\beta}^{j}}\\biggr)^{\\gamma\_{i}}=\\prod\_{i=1}^{n}\\bigg(\\sum\_{\|\\delta\|=\\gamma\_{i}}\\prod\_{j=1}^{n}(\\psi\_{i}^{j})^{\\delta\_{j}}(\\rho\_{\\beta,j}\\partial\_{x\_{\\beta}^{j}})^{\\delta\_{j}}+R\_{i}\\bigg),\
$$\
\
wherethe (\|𝛾\|−1)-thorderoperator 𝑅𝑖 isaproductofcoordinatederivativesof 𝜌𝛽,𝑗𝜕𝑥𝑗 𝜓𝑙𝑖\
𝛽\
andcompositionsof 𝜌𝛽,𝑙𝜕𝑥𝑙 (forvarying 𝑙 = 1,..., 𝑛);inviewoftheuniformbounds\
𝛽\
(1.11), the coefficients of (𝜌𝛽̄ )−1𝑅𝑖 expressed in terms of 𝜌𝛽𝜕𝑥 are thus uniformly\
𝛽\
\
$$\
R\_{i}\
$$ bounded when 𝛼, 𝛽 vary. Since the symbol 𝜉𝛼𝛾 of (𝜌𝛼𝜕𝑥𝛼)𝛾 pushes forwardunder 𝜏𝛽𝛼\
to the symbol of ∏𝑖 ∑𝛿 ∏𝑗(𝜓𝑗𝑖)𝛿𝑗 (𝜌𝛽,𝑗𝜕𝑥)𝛿𝑗(cf. (3.6)), we conclude that 𝑝𝛼 pushes\
𝑗\
𝛽\
forwardunder 𝜏𝛽𝛼 to 𝑝𝛽 plusatermwhich,whenmultipliedby (𝜌𝛽̄ )−1,isuniformly\
boundedinthespaceofsymbolsoforder 𝑚 − 1. Thiscompletestheproofofthewelldefinednessoftheprincipalsymbol.\
\
$$\
\\alpha,\\beta\
$$\
\
$$\
\\xi\_{\\alpha}^{\\gamma}\
$$\
\
$$\
(\\rho\_{\\alpha}\\partial\_{x\_{\\alpha}})^{\\gamma}\
$$\
\
$$\
p\_{\\alpha}\
$$\
\
$$\
\\tau\_{\\beta\\alpha}\
$$\
\
Regarding the short exact sequence (3.10), only the surjectivity requires an argument. Butgivenafamily {𝑝𝛼} ofsymbolsasinLemma 3.11,wemaysimplyset\
\
$$\
\\left{p\_{\\alpha}\\right}\
$$\
\
$$\
P:=\\sum\_{\\alpha}\\chi\_{\\alpha}\\phi\_{\\alpha}^{\*}P\_{\\alpha},\\qquad P\_{\\alpha}=p\_{\\alpha}(x,\\rho\_{\\alpha}D),\
$$\
\
whereforafunction 𝑝𝛼(𝑥, 𝜉) = ∑\
\|𝛾\|≤𝑚\
\
𝑝𝛼𝛾(𝑥)𝜉𝛾\
\
wewrite\
\
$$\
p\_{\\alpha}(x,\\rho\_{\\alpha}D):=\\sum\_{\|\\gamma\|\\leq m}p\_{\\alpha\\gamma}(x)(\\rho\_{\\alpha}D)^{\\gamma}.\
$$\
\
Theproofof(3.11)followsfromashortcalculationindistinguishedcharts,withthe\
weight 𝜌̄ comingfromtheweights 𝜌𝛼,𝑖 in(3.12). □\
\
$$\
\\bar{\\rho}\
$$\
\
Example3.12 (Laplacianforcertainmetricson ℝ𝑛). Wefixthescaledb.g.structure\
on ℝ𝑛 from§1.4.1;thus 𝒱 isthespaceoflinearcombinationsofthecoordinatevector\
fields 𝜕𝑥𝑖 withcoefficientswhichareuniformlyboundedtogetherwithallderivatives\
𝑛\
along ⟨𝑥⟩𝜕𝑥. Moreover, 𝜌 = ⟨𝑥⟩̄−1 isascalingweight. Let 𝑔 = ∑ 𝑔𝑖𝑗d𝑥𝑖 ⊗d𝑥𝑗 where\
𝑖,𝑗=1\
(𝑔𝑖𝑗)1≤𝑖,𝑗≤𝑛is uniformly positive definite and satisfies uniform bounds \|𝜕𝑥𝛽𝑔𝑖𝑗(𝑥)\| ≤\
−\|𝛽\|\
𝐶𝛽⟨𝑥⟩ forall 𝛽 ∈ ℕ0𝑛. Set 𝐿𝑧 = Δ𝑔 − 𝑧. Then σ2𝒱(𝐿𝑧) = \|𝜉\|2𝑔−1− 𝑧 (moreprecisely,its\
equivalenceclassin 𝑃𝒱2(𝑇∗ℝ𝑛)/⟨𝑥⟩−1𝑃𝒱1(𝑇∗ℝ𝑛)). Thisiselliptic(hasaninversemodulo\
𝑆−1 in 𝑆−2(𝒱𝑇∗ℝ𝑛))ifandonlyif 𝑧 ∉ \[0, ∞).\
\
$$\
\\mathbb{R}^n\
$$\
\
$$\
(g\_{ij})\_{1\\leq i,j\\leq n}\
$$\
\
$$\
\\beta\\in\\mathbb{N}\_0^n\
$$\
\
_Remark_ 3.13(Operatorsonvectorbundles). Thevectorbundlesofinterestare _vector_\
_bundlesofboundedgeometry_ 𝐸 → 𝑀 \[Shu92,§A.1.1\],whichmeansthatforeach 𝛼 ∈ 𝒜\
a trivialization 𝐸\|𝑈𝛼 ≅ 𝑈𝛼 × ℂ𝑘 is chosen such that the transition functions (which\
∞\
are 𝐺𝐿(ℂ, 𝑘)-valuedsmoothfunctionson 𝑈𝛼 ∩ 𝑈𝛽)areuniformlyboundedin 𝒞. If\
𝐸, 𝐹 → 𝑀 arevectorbundlesofboundedgeometry,then\
\
$$\
\\alpha\\in\\mathcal{A}\
$$\
\
$$\
GL(\\mathbb{C},k)\
$$\
\
$$\
\\mathcal{C}^{\\infty}\
$$\
\
$$\
\\mathrm{Diff}\_{V}^{m}(M;E,F)\\subset\\mathrm{Diff}^{m}(M;E,F)\
$$\
\
ischaracterizedasthesubspaceofoperatorswhich,inthecharts 𝑈𝛼 andinsuchtrivializationsof 𝐸\|𝑈𝛼 and 𝐹\|𝑈𝛼,arematricesofoperatorsoftheform(3.8),withcoefficients\
∞\
whichareuniformlyboundedin 𝒞. Wethenhaveaprincipalsymbolmap\
\
$$\
\\mathcal{C}^{\\infty}\
$$\
\
where 𝜋 ∶ 𝒱𝑇∗𝑀 → 𝑀 isthebaseprojection. (Thespaceontherightconsistsofequivalence classes of 𝜋∗ Hom (𝐸, 𝐹)-valued symbols.) There is an analogue for weighted\
operators;andwehaveaprincipalsymbolshortexactsequenceanalogousto(3.10).\
\
3.4. Weighted 𝒱-Sobolevspaces. For 𝑠 ∈ ℝ,theSobolevspace 𝐻𝑠\
tempereddistributions 𝑢 ∈ 𝒮′(ℝ𝑛) whoseFouriertransform ̂𝑢(𝜉) = ∫\
definesanelementof ⟨𝜉⟩−𝑠𝐿2(ℝ𝑛);andwefixthenorm\
\
(ℝ𝑛) consistsofall\
−𝑖𝑥⋅𝜉\
ℝ𝑛𝑒 𝑢(𝑥) d𝑥\
\
$$\
H^{s}(\\mathbb{R}^{n})\
$$\
\
* * *\
\
**Definition 3.14** (Weighted 𝒱-Sobolev spaces). Let 𝑠 ∈ ℝ, and let 𝑤 ∈ 𝒞∞ (𝑀) be a\
weighton (𝑀, 𝔅) equivalenttoaweightfamily {𝑤𝛼 ∶ 𝛼 ∈ 𝒜}. Fix 𝜒 ∈ 𝒞c∞((−2, 2)𝑛)\
with 𝜒 = 1 on \[−1, 1\]𝑛;let 𝜒𝛼 = 𝜙∗𝛼𝜒 anddefinethemap19\
\
$$\
{w\_{\\alpha}\\colon\\alpha\\in\\mathcal{A}}\
$$\
\
$$\
\\chi\_{\\alpha}=\\phi\_{\\alpha}^{\*}\\chi\
$$\
\
(3.13)\
\
$$\
S\_{\\alpha}:(-2,2)^{n}\\ni x\_{\\alpha}\\mapsto\\tilde{x} _{\\alpha}:=\\Big(\\frac{x_{\\alpha}^{1}}{\\rho\_{\\alpha,1}},\\ldots,\\frac{x\_{\\alpha}^{n}}{\\rho\_{\\alpha,n}}\\Big).\
$$\
\
Thenthespace 𝑤𝐻𝒱𝑠 (𝑀) consistsofalldistributions 𝑢 ∈ 𝒟′(𝑀) suchthat (𝜙𝛼)∗(𝜒𝛼𝑢) ∈\
𝐻𝑠(ℝ𝑛) forall 𝛼 ∈ 𝒜 and\
\
$$\
(\\phi\_{\\alpha}) _{\*}(\\chi_{\\alpha}u)\\in\
$$\
\
(3.14)\
\
$$\
\|u\| _{w H_{\\mathcal{V}}^{s}(M)}^{2}:=\\sum\_{\\alpha}\|w\_{\\alpha}^{-1}(S\_{\\alpha}) _{\*}(\\phi_{\\alpha}) _{\*}(\\chi_{\\alpha}u)\|\_{H^{s}(\\mathbb{R}^{n})}^{2}.\
$$\
\
Remark 3.15(UniformSobolevspaces). Inthecasethat 𝜌𝛼,𝑖 = 1 forall 𝛼, 𝑖,themaps\
𝑆𝛼 aretheidentitymaps, andiffurther 𝑤𝛼 = 1 forall 𝛼, thenthespace 𝐻𝒱𝑠 (𝑀) thus\
definedistheusualuniformSobolevspacefortheb.g.structure 𝔅 (denoted 𝑊2𝑠(𝑀) in\
\[Shu92,Appendix1\]).\
\
$$\
w\_{\\alpha}=1\
$$\
\
$$\
H\_{\\mathcal{V}}^{s}(M)\
$$\
\
As an illustration for general scalings 𝜌𝛼, consider the special case 𝑠 ∈ ℕ and set\
𝑢𝛼 ≔ (𝜙𝛼)∗(𝜒𝛼𝑢);then,usingthenotation(3.4), ‖(𝑆𝛼)∗𝑢𝛼‖2𝐻𝑠 𝑛isequivalentto(i.e.,\
(ℝ)\
boundedaboveandbelowbyan 𝛼-independentconstantby)\
\
$$\
\\rho\_{\\alpha}\
$$\
\
(3.15)\
\
wherewewrite ̃𝑢𝛼( ̃𝑥) = 𝑢𝛼(𝑥) (i.e., ̃𝑢𝛼 = (𝑆𝛼)∗𝑢𝛼).\
\
$$\
\\tilde{u} _{\\alpha}(\\tilde{x})=u_{\\alpha}(x)\\left(\\mathrm{i.e.},\\tilde{u} _{\\alpha}=(S_{\\alpha}) _{\*}u_{\\alpha}\\right).\
$$\
\
Returningtothecaseofgeneral 𝑠 ∈ ℝ,wenotethefollowingclassicalnormequivalence,whoseproofweincludeforcompleteness.\
\
Lemma3.16. With𝜒asinDefinition 3.14,wehave ‖𝑢‖2𝐻𝑠 𝑛∼ ∑𝑛‖𝜒(⋅)𝑢(⋅−𝑗)‖2𝐻𝑠.\
(ℝ) 𝑗∈ℤ\
\
$$\
\\left\|u\\right\| _{H^s(\\mathbb{R}^n)}^2\\sim\\sum_{j\\in\\mathbb{Z}^n}\\left\|\\chi(\\cdot)u(\\cdot-j)\\right\|\_{H^s}^2\
$$\
\
Therighthandsidehereisessentiallythesameas(andinanycaseequivalentto)\
thenorm(3.14)for 𝑤 = 1 fortheboundedgeometrystructure(1.5)on ℝ𝑛.\
\
$$\
\\mathbb{R}^n\
$$\
\
_ProofofLemma_ 3.16. Weclaimthattheoperators\
\
$$\
\\begin{align\*}\\Phi\_{s}&\\colon H^{s}(\\mathbb{R}^{n})\\quad&\\ni u\\quad&\\mapsto\\big(\\chi(\\cdot)u(\\cdot+j)\\big) _{j\\in\\mathbb{Z}^{n}}\\in\\ell^{2}\\big(\\mathbb{Z}^{n};H^{s}(\\mathbb{R}^{n})\\big),\\\Psi_{s}&\\colon\\ell^{2}\\big(\\mathbb{Z}^{n};H^{s}(\\mathbb{R}^{n})\\big)\\ni(u\_{j}) _{j\\in\\mathbb{Z}^{n}}\\mapsto\\sum_{j\\in\\mathbb{Z}^{n}}(\\chi u\_{j})(\\cdot-j)\\quad&\\in H^{s}(\\mathbb{R}^{n})\\end{align\*}\
$$\
\
arewell-definedandbounded. Notethat Ψ−𝑠 = Φ\
sufficestoprovetheboundednessof Φ𝑠 and Ψ𝑠\
\
𝑠∗. Bycomplexinterpolation,itthus\
for 𝑠 ∈ ℕ0. For 𝑠 = 0,wehave\
\
19Thus (𝑆) (𝜌 𝜕) = 𝜕.\
𝛼 ∗𝛼,𝑖 𝑥𝛼𝑖𝑥̃𝛼𝑖 thisprovestheboundednessof Φ0\
tively: theboundednessof Φ𝑠 followsfrom\
\
andthusof Ψ0 = Φ0∗. For 𝑠 ∈ ℕ,weargueinduc-\
\
$$\
\\Phi\_{0}\
$$\
\
$$\
s\\in\\mathbb{N}\
$$\
\
$$\
\\Phi\_{s}\
$$\
\
$$\
\\begin{align\*}\|\\Phi\_s(u)\| _{\\ell^2(\\mathbb{Z}^n;H^s(\\mathbb{R}^n))}^2&\\sim\\sum_{j\\in\\mathbb{Z}^n}\|\\partial\_x^{\\leq1}(\\chi(\\cdot)u(\\cdot+j))\| _{H^{s-1}}^2\\&\\lesssim\\sum_{j\\in\\mathbb{Z}^n}\|\\chi(\\cdot)\\partial\_x^{\\leq1}u(\\cdot+j)\| _{H^{s-1}}^2+\|\[\\partial\_x,\\chi\]u(\\cdot+j)\|_{H^{s-1}}^2\\&\\lesssim\|\\partial\_x^{\\leq1}u\| _{H^{s-1}}^2+\|u\|_{H^{s-1}}^2\\&\\lesssim\|u\|\_{H^s}^2,\\end{align\*}\
$$\
\
whereinthesecondinequalityweusedthat \[𝜕𝑥, 𝜒\] = ̃𝜒\[𝜕𝑥, 𝜒\] where ̃𝜒 ∈ 𝒞c∞((−2, 2)𝑛)\
equals 1 on supp 𝜒 togetherwiththeinductivehypothesis(appliedwith ̃𝜒 inplaceof\
𝜒). For Ψ𝑠,weestimate\
\
$$\
\\left\[\\partial\_{x},\\chi\\right\]=\\tilde{\\chi}\\left\[\\partial\_{x},\\chi\\right\]\
$$\
\
$$\
\\chi\
$$\
\
$$\
\\tilde{\\chi}\
$$\
\
$$\
\\chi)\
$$\
\
$$\
\\Psi\_{s}\
$$\
\
We can now complete the proof. Let 𝑋 = ∑𝑛𝜒(⋅ − 𝑗)2; then 1 ≤ 𝑋 ≤ 𝐶 ≔\
𝑗∈ℤ\
sup 𝑋 < ∞, andallderivativesof 𝑋 areuniformlybounded. Theboundednessof Φ𝑠\
gives ‖Φ𝑠𝑢‖ℓ2𝐻𝑠 ≲ ‖𝑢‖𝐻𝑠. Ontheotherhand, 𝑋1 Ψ𝑠Φ𝑠𝑢 = 𝑢 forall 𝑢 ∈ 𝐻𝑠;sincemulti-\
1\
plicationby isboundedoneverySobolevspace,thisimplies ‖𝑢‖𝐻𝑠 ≲ ‖Ψ𝑠Φ𝑠𝑢‖𝐻𝑠 ≲\
𝑋\
‖Φ𝑠𝑢‖ℓ2𝐻𝑠. □\
\
$$\
1\\leq X\\leq C:=\
\\Phi\_{s}\
$$\
\
$$\
u\\in H^{s}\
$$\
\
$$\
\\frac{1}{X}\
$$\
\
$$\
\\left\|\\Phi\_{s}u\\right\|\_{\\ell^{2}H^{s}}\
$$\
\
Lemma 3.16 implies,inviewofthesecondexpressionin(3.15),that 𝐻𝒱𝑠 (𝑀) isthe\
uniform Sobolev space for the secondary b.g. structure 𝜌𝔅; thus, recalling the large\
operatorLiealgebra 𝒱′ fromDefinition 1.4,wehave\
\
$$\
H\_{\\mathcal{V}}^{s}(M)\
$$\
\
$$\
\\mathcal{V}'\
$$\
\
Westicktothenotation 𝐻𝒱𝑠 (𝑀) however,asitiscleanernotationally;and,moresubtly,\
only through working with 𝒱 and the _scaled_ b.g. structure 𝔅×is it possible to define\
spaceswithvariabledecayorderwhen inf𝛼 𝜌𝛼̄ = 0,cf.§4.2.\
\
$$\
H\_{\\mathcal{V}}^{s}(M)\
$$\
\
$$\
\\mathfrak{B}\_{\\times}\
$$\
\
Itiseasytosee(usingtheinvarianceofSobolevspacesundercompactlysupported\
coordinate changes) that 𝐻𝒱𝑠 (𝑀), and thus also 𝑤𝐻𝒱𝑠 (𝑀), as a Hilbert space, is unchanged (up to equivalence of norms) when defined with respect to a b.g. structure\
compatiblewith 𝜌𝔅;correspondingly,thesespacesareunchangedwhendefinedwith\
respect to a scaled b.g. structure compatible with 𝔅×. Similarly, these spaces are unchanged when different cutoffs 𝜒 are used, or indeed when a family 𝜒𝛼 ∈ 𝒞c∞(𝑈𝛼),\
𝛼 ∈ 𝒜,ofcutoffsisusedsubjectonlytotheconditionsthat (𝜙𝛼)∗𝜒𝛼 ∈ 𝒞c∞((−2, 2)𝑛) is\
uniformlybounded,all 𝜒𝛼 arenonnegative,and inf𝑀 ∑𝛼 𝜒𝛼 \> 0\. Onecantheneasily\
showthatevery 𝑉 ∈ 𝒱 definesaboundedlinearmap\
\
$$\
H\_{\\mathcal{V}}^{s}(M)\
$$\
\
$$\
\\mathfrak{B}\_{\\times}\
$$\
\
$$\
\\chi\_{\\alpha}\\in\\mathcal{C} _{\\mathrm{c}}^{\\infty}(U_{\\alpha})\
$$\
\
$$\
\\chi\
$$\
\
* * *\
\
Indeed, using the norm (3.14), this follows from the fact that 𝑉𝛼̃ ≔ (𝑆𝛼)∗(𝜙𝛼)∗𝑉 =\
𝑛 ∞\
∑ 𝑉𝛼̃𝑖𝜕 𝑖,wherethe 𝑉𝛼̃𝑖 haveuniformlybounded 𝒞-seminormson 𝑆𝛼((−2, 2)𝑛) ⊂\
𝑖=1 𝑥̃\
ℝ𝑛; and moreover the commutators \[𝑉 , 𝜒𝛼\] = 𝑉 (𝜒𝛼) are supported in 𝑈𝛼 and have\
∞\
uniformlybounded(in 𝒞)pushforwardsalong 𝑆𝛼 ∘ 𝜙𝛼 (infact,alreadytheirpushforwardsalong 𝜙𝛼 areuniformlybounded).\
\
$$\
\\sum\_{i=1}^{n}\\tilde{V} _{\\alpha}^{i}\\partial_{\\tilde{x}^{i}}\
$$\
\
$$\
\\mathcal{C}^{\\infty}\
$$\
\
$$\
\\tilde{V}\_{\\alpha}^{i}\
$$\
\
$$\
S\_{\\alpha}((-2,2)^n)\\subset\
$$\
\
$$\
\\mathbb{R}^n;\
$$\
\
$$\
\\left\[V,\\chi\_{\\alpha}\\right\]=V\\left(\\chi\_{\\alpha}\\right)\
$$\
\
$$\
\\mathcal{C}^{\\infty})\
$$\
\
$$\
S\_{\\alpha}\\circ\\phi\_{\\alpha}\
$$\
\
Mixed 𝒱-𝒲-function spaces, which capture additional integer degrees of 𝒲regularity,featurefrequentlyinapplicationswheresolutionsofa 𝒱-equationturnout\
tohave 𝒲-regularity;seeRemark 1.8. Theyarealsotherightspacesforcharacterizing\
themappingpropertiesofresidualoperators(Definition 3.34).\
\
$$\
\\mathcal{W}.\
$$\
\
$$\
\\mathcal{V}.\
$$\
\
**Definition3.17** (Weighted 𝒱-Sobolevspaceswithadditional 𝒲-regularity). Let 𝑠 ∈\
ℝ, 𝑘 ∈ ℕ0,andlet 𝑤 ∈ 𝒞∞ (𝑀) beaweighton (𝑀, 𝔅). Then 𝑤𝐻𝒱;𝒲 (𝑀) isdefinedas(𝑠;𝑘)\
thespaceofall 𝑢 ∈ 𝑤𝐻𝒱𝑠 (𝑀) suchthat 𝑊1 ⋯ 𝑊 𝑗𝑢 ∈ 𝑤𝐻𝒱𝑠 (𝑀) forall 𝑗 ≤ 𝑘 and 𝑊1,...,\
𝑊 𝑗 ∈ 𝒲.\
\
$$\
s\\in\
$$\
\
$$\
\\mathbb{R},k\\in\\mathbb{N}\_0\
$$\
\
## Lemma 3.18\
\
∞\
over 𝒞uni,𝔅(𝑀)\
\
(Towards a norm). _There exists a finite subset_ 𝒲⊂𝒲 _which spans_ 𝒲\
_._\
\
Proof. Fix 𝜒 ∈ 𝒞c∞((−2, 2)𝑛) with 𝜒 = 1 on \[−1, 1\]𝑛 and consider the vector fields\
𝑊𝛼,𝑖 ≔ 𝜙∗𝛼(𝜒𝜕𝑥𝑖). Theseareuniformlyboundedin 𝒲. InthenotationofLemma 2.6,\
wenowset,for 𝑗 = 1,..., 𝐽 and 𝑖 = 1,..., 𝑛,\
\
$$\
\\boldsymbol{W} _{j,i}:=\\sum_{\\alpha\\in\\mathcal{A} _{j}}W_{\\alpha,i}\\in\\mathcal{W}.\
$$\
\
We claim that 𝒲 = {𝑊\
𝑛\
(𝜙𝛼)∗𝑍 = ∑ 𝑍𝛼𝑖 𝜕𝑥𝑖. Set\
𝑖=1\
\
𝑗,𝑖} spans 𝒲 over 𝒞\
\
∞\
uni,𝔅(𝑀). Indeed, given 𝑍 ∈ 𝒲, write\
\
$$\
Z\\in\\mathcal{W}\
$$\
\
(Weuseherethat 𝜙∗𝛼(𝜒𝑍𝑖\
thevectorfield 𝑍(1)\
𝜒2)𝑍𝛼𝑖 𝜕𝑥𝑖; therefore, 𝑍(1)\
moreoverensuresthat supp\
𝑍(1) and 𝒜2,thusproducing 𝑓\
𝑀-supportcontainedinthatof 𝑍\
vanishesin ⋃ 𝜙−1𝛼\
𝛼∈𝒜2\
\
𝛼)𝑊 𝛽,𝑖 = 0 when 𝛼, 𝛽 ∈ 𝒜1 aredistinct.) Thenfor 𝛼 ∈ 𝒜1,\
𝑛 𝑛\
pushesforwardalong 𝜙𝛼 to (𝜙𝛼)∗𝑍 − ∑ 𝜒𝑍𝛼𝑖 𝜒𝜕𝑥𝑖 = ∑ (1 −\
𝑖=1 𝑖=1\
vanishes on ⋃ 𝜙−1𝛼 (\[−1, 1\]𝑛). The construction of 𝑍(1)\
𝛼∈𝒜1\
𝑀 𝑍(1) ⊂ supp𝑀 𝑍. Wenowapplythesameprocedureto\
∞ 𝑛\
(2)𝑖 ∈ 𝒞uni,𝔅(𝑀) suchthat 𝑍(2) ≔ 𝑍(1) − ∑ 𝑓(2)𝑖 𝑊2,𝑖 has\
𝑖=1\
(1) (thusvanishingon ⋃ 𝜙−1𝛼 (\[−1, 1\]𝑛) still)and\
𝛼∈𝒜1\
(\[−1, 1\]𝑛). After 𝐽 steps,weobtain\
\
$$\
\\alpha,\\beta\\in\\mathcal{A}\_{1}\
$$\
\
$$\
Z\_{(1)}\
$$\
\
$$\
\\phi\_{\\alpha}\
$$\
\
$$\
(\\phi\_{\\alpha}) _{\*}Z-\\sum_{i=1}^{n}\\chi Z\_{\\alpha}^{i}\\chi\\partial\_{x^{i}}=\\sum\_{i=1}^{n}(1-\
$$\
\
$$\
Z\_{(1)}\
$$\
\
$$\
\\mathcal{A}\_{2}\
$$\
\
$$\
Z\_{(1)}\
$$\
\
∞\
for suitable 𝑓(𝑗)𝑖 ∈ 𝒞uni,𝔅\
𝑗 = 1,..., 𝐽;thus, 𝑍(𝐽+1)\
\
(𝑀), with 𝑍(𝐽+1) vanishing on ⋃\
𝛼∈𝒜\
= 0,andtheproofiscomplete.\
\
𝜙−1𝛼 (\[−1, 1\]𝑛) for all\
𝑗\
□\
\
$$\
Z\_{(J+1)}=0\
$$\
\
* * *\
\
(𝑠;𝑘)\
Wecannowdefineanormon 𝑤𝐻𝒱;𝒲 (𝑀) bysetting\
\
$$\
\|u\| _{w H_{\\mathcal{V};\\mathcal{W}}^{(s;k)}}^{2}:=\\sum\_{j=0}^{k}\\sum\_{W\_{1},\\ldots,W\_{j}\\in\\mathcal{W}}\|W\_{1}\\cdots W\_{j}u\| _{w H_{\\mathcal{V}}^{s}}^{2}.\
$$\
\
∞\
Sincemultiplicationbyafunctionin 𝒞uni,𝔅(𝑀) definesaboundedlinearmaponevery\
weighted 𝒱-Sobolevspace,thisnormisindependent(uptoequivalence)ofthechosen\
spanningset 𝒲. Furthermore,inthenotationof(3.14),wehavethenormequivalence\
\
$$\
\\mathcal{C}\_{\\mathrm{uni},\\mathfrak{B}}^{\\infty}(M)\
$$\
\
**Proposition 3.19** (Boundedness of 𝒱-differential operators).\
_weightson_ (𝑀, 𝔅); _let_ 𝑠 ∈ _ℝ,_ 𝑚 ∈ ℕ0. _Thenevery_ 𝑃 ∈ 𝑤 Diff\
_linearmap_\
𝑃 ∶ 𝑤′𝐻𝒱𝑠 (𝑀) → 𝑤𝑤′𝐻𝒱𝑠−𝑚(𝑀).\
\
∞\
Let 𝑤, 𝑤′ ∈ 𝒞 (𝑀) be\
𝑚𝒱 (𝑀) definesabounded\
\
$$\
s\\in\\mathbb{R},m\\in\\mathbb{N}\_0\
$$\
\
$$\
P:w^{\\prime}H\_{v}^{s}(M)\\rightarrow ww^{\\prime}H\_{v}^{s-m}(M).\
$$\
\
(𝑠;𝑘)\
Moregenerally,for 𝑘 ∈ ℕ0,wehave 𝑃 ∶ 𝑤′𝐻𝒱;𝒲 (𝑀) → 𝑤𝑤′𝐻𝒱;𝒲(𝑠−𝑚;𝑘)(𝑀).\
\
$$\
k\\in\\mathbb{N}\_{0},\
$$\
\
$$\
P:w^{\\prime}H\_{\\mathcal{V};\\mathcal{W}}^{(s;k)}(M)\\rightarrow w w^{\\prime}H\_{\\mathcal{V};\\mathcal{W}}^{(s-m;k)}(M).\
$$\
\
Thestraightforwardproof(whichuses \[𝒲, 𝒱\] ⊂ 𝒲)islefttothereader.\
\
$$\
\\left\[\\mathcal{W},\\mathcal{V}\\right\]\\subset\\mathcal{W})\
$$\
\
Wemoreoverhaveausefuldensityresult;wefirstintroducefor 𝑠 ∈ ℝ, 𝑘 ∈ ℕ0,and\
𝜌 = (𝜌1, . . . , 𝜌𝑛) ∈ (0, 1\]𝑛 thespace 𝐻𝜌(𝑠;𝑘)(ℝ𝑛) ≔ 𝐻𝑠+𝑘(ℝ𝑛) withnorm\
\
$$\
\\rho=(\\rho\_{1},\\ldots,\\rho\_{n})\\in(0,1\]^{n}\
$$\
\
(3.16)\
\
$$\
\|u\| _{H_{\\rho}^{(s;k)}(\\mathbb{R}^{n})}^{2}:=\\sum\_{\|\\beta\|\\leq k}\|(\\rho^{-1}\\partial\_{\\tilde{x}})^{\\beta}u\| _{H^{s}(\\mathbb{R}^{n})}^{2},\\qquad(\\rho^{-1}\\partial_{\\tilde{x}})^{\\beta}:=\\prod\_{j=1}^{n}(\\rho\_{j}^{-1}\\partial\_{\\tilde{x}^{j}})^{\\beta\_{j}}.\
$$\
\
Herewewrite ̃𝑥 forthestandardcoordinatesin ℝ\
\
𝑛.\
\
$$\
\\mathbb{R}^n\
$$\
\
Lemma 3.20 (Density). The space 𝒞c∞(𝑀) is dense in 𝑤𝐻𝒱𝑠 (𝑀) for all weights 𝑤 ∈\
∞ (𝑠;𝑘)\
𝒞 (𝑀) _on_ (𝑀, 𝔅) _and_ 𝑠 ∈ _ℝ,andalsoin_ 𝑤𝐻𝒱;𝒲 (𝑀) _forall_ 𝑘 ∈ ℕ0.\
\
$$\
\\mathcal{C}^{\\infty}(M)\
$$\
\
$$\
\\mathcal{C}\_{\\mathfrak{c}}^{\\infty}(M)\
$$\
\
$$\
k\\in\\mathbb{N}\_0\
$$\
\
Proof. Fixing a nonnegative function 𝜒 ∈ 𝒞c∞((−2, 2)𝑛) with 𝜒 = 1 on \[−1, 1\]𝑛, set\
𝜙∗𝜒 (𝑠;𝑘) (𝑠;𝑘)\
𝛼\
𝜒𝛼 =∗ 𝜒. Let 𝑢 ∈ 𝑤𝐻𝒱;𝒲 (𝑀). Thentheseries ∑ 𝜒𝛼𝑢 convergesin 𝑤𝐻𝒱;𝒲 (𝑀)\
∑ 𝜙𝛼∈𝒜\
𝛽 𝛽\
to 𝑢,andthusthesubspaceconsistingoffunctionssupportedinfinitelymanydistinguished open sets is dense. It remains to smooth out the localizations 𝑢𝛼 ≔\
(𝑆𝛼)∗(𝜙𝛼)∗(𝜒𝛼𝑢) ∈ 𝐻𝜌(𝑠;𝑘)𝛼(ℝ𝑛). Let 𝜙𝜖( ̃𝑥) = 𝜖−𝑛𝜙( ̃𝑥/𝜖), 𝜙 ∈ 𝒞c∞(ℝ𝑛), ∫ 𝜙( ̃𝑥) d ̃𝑥 = 1.\
Weclaimthat 𝜙𝜖 ∗ 𝑢𝛼 → 𝑢𝛼 in 𝐻𝜌(𝑠;𝑘)𝛼(ℝ𝑛) as 𝜖 ↘ 0. For 𝑘 = 0,thisfollowsbytaking\
Fouriertransformsin ̃𝑥,i.e., 𝜙(𝜖𝜉)ˆ𝑢 ˆ 𝛼(𝜉) → ˆ𝑢𝛼(𝜉) in ⟨𝜉⟩𝑠𝐿2(ℝ𝑛𝜉). Thecaseofgeneral 𝑘\
reducestothecase 𝑘 = 0 inviewof (𝜌−1𝛼 𝜕𝑥̃)𝛽(𝜙𝜖 ∗ 𝑢𝛼) = 𝜙𝜖 ∗ (𝜌−1𝛼 𝜕𝑥̃)𝛽𝑢𝛼. □\
\
$$\
u\\in w H\_{\\mathcal{V};\\mathcal{W}}^{(s;k)}(M)\
$$\
\
$$\
\\sum\_{\\alpha\\in\\mathcal{A}}\\chi\_{\\alpha}u\
$$\
\
$$\
u,\
$$\
\
$$\
H\_{\\rho\_{\\alpha}}^{(s;k)}(\\mathbb{R}^{n})\
$$\
\
$$\
\\epsilon\\searrow0\
$$\
\
$$\
\\langle\\xi\\rangle^{s}L^{2}(\\mathbb{R}\_{\\xi}^{n})\
$$\
\
$$\
(\\rho\_{\\alpha}^{-1}\\partial\_{\\bar{x}})^{\\beta}(\\phi\_{\\epsilon} _u\_{\\alpha})=\\phi\_{\\epsilon}_(\\rho\_{\\alpha}^{-1}\\partial\_{\\bar{x}})^{\\beta}u\_{\\alpha}.\
$$\
\
Weendthissectionbyrecordingtwocrucialcompactnessanddualityresults.\
\
∞\
Theorem3.21 (Rellichcompactness). Let 𝑤, 𝑤′ ∈ 𝒞 (𝑀) beweights on (𝑀, 𝔅) with\
𝑤/𝑤′ → 0 atinfinity. Let 𝑠, 𝑠′ ∈ ℝ. Supposethat 𝑠 > 𝑠′. Thentheinclusionmap\
\
$$\
w/w^{\\prime}\\rightarrow0\
$$\
\
(3.17)\
\
is compact. More generally, if 𝑘, 𝑘′ ∈ ℕ0, and 𝑠 ≥ 𝑠′ and 𝑘 ≥ 𝑘′, with at least one\
_inequalitystrict,thentheinclusionmap_\
\
$$\
if k,k'\\in\\mathbb{N}\_0,\
$$\
\
$$\
s\\geq s'\
$$\
\
(3.18)\
\
_iscompact._\
\
* * *\
\
The compact inclusion of standard weighted Sobolev spaces ⟨𝑥⟩𝑙𝐻𝑠(ℝ𝑛) →\
′ ′\
⟨𝑥⟩𝑙 𝐻𝑠 (ℝ𝑛) (when 𝑠 > 𝑠′, 𝑙 \> 𝑙′) is a special case, as is the inclusion of b-Sobolev\
𝑠 ,𝑙′ ′\
spaces 𝐻b𝑠,𝑙(𝑀)̄ → 𝐻b (𝑀)̄ on compact manifolds 𝑀̄ with boundary. Theorem 3.21\
hasaconverse: if 𝑤 ≤ 𝐶𝑤′ and 𝑠 ≥ 𝑠′ aresuchthat(3.17)iscompact,then 𝑤/𝑤′ → 0\
atinfinityand 𝑠 > 𝑠′. Weleavetheprooftotheinterestedreader.\
\
$$\
s>s',l>l')\
$$\
\
$$\
w\\leq C w'\
$$\
\
$$\
w/w^{\\prime}\\rightarrow0\
$$\
\
_ProofofTheorem_ 3.21. For completeness, we give a proof (which is essentially standard). It suffices to consider the case 𝑤′ = 1, so 𝑤 → 0 at infinity. If {𝑤𝛼} is an\
equivalentweightfamily,thisimpliesthat 𝑤𝛼 → 0 when 𝛼 → ∞ in 𝒜 (withthediscretetopology,i.e.,forall 𝜖 > 0 thereexistsafinitesubset 𝒜(𝜖) ⊂ 𝒜 suchthat 𝑤𝛼 < 𝜖\
for 𝛼 ∈ 𝒜 ⧵ 𝒜(𝜖)). Let 𝜒 ∈ 𝒞c∞((−2, 2)𝑛) benonnegativewith 𝜒 = 1 on \[−1, 1\]𝑛,and\
𝜙∗𝜒\
𝛼\
set 𝜒𝛼 =∗ 𝜒.\
∑𝛽𝜙𝛽\
\
$$\
\\alpha\\to\\mathfrak{c}\
$$\
\
$$\
\\left\[-1,1\\right\]^n\
$$\
\
Wefirstconsider(3.17). Let {𝑢𝑗}𝑗∈ℕ⊂ 𝑤𝐻𝒱𝑠 (𝑀) beaboundedsequence. Foreach\
𝛼 ∈ 𝒜,also {𝑢𝑗,𝛼}𝑗∈ℕwith 𝑢𝑗,𝛼 = (𝑆𝛼)∗(𝜙𝛼)∗(𝜒𝛼𝑢) ∈ 𝐻𝑠(ℝ𝑛) isaboundedsequence,\
withnormboundedby 𝐶𝑤𝛼 where 𝐶 canbetakentobeaconstanttimes ‖𝑢𝑗‖𝑤𝐻𝒱(𝑀)𝑠,\
and with compact support supp 𝑢𝑗,𝛼 ⊂ 𝑆𝛼((−2, 2)𝑛). We may thus pass to a subse-\
′\
quence of 𝑢𝑗,𝛼 which converges in 𝐻𝑠 (ℝ𝑛) to some 𝑣𝛼 with support in 𝑆𝛼((−2, 2)𝑛).\
Passingtoadiagonalsubsequence,wemayassumethatwehaveconvergence 𝑢𝑗,𝛼 →\
′\
𝑣𝛼 ∈ 𝐻𝑠 (ℝ𝑛) forall 𝛼 ∈ 𝒜. Set\
\
$$\
u\_{j,\\alpha}=(S\_{\\alpha}) _{\*}(\\phi_{\\alpha}) _{\*}(\\chi_{\\alpha}u)\\in H^{s}(\\mathbb{R}^{n})\
$$\
\
$$\
u\_{j,\\alpha}\
$$\
\
$$\
H^{s'}(\\mathbb{R}^n)\
$$\
\
$$\
v\_{\\alpha}\\in H^{s^{\\prime}}(\\mathbb{R}^{n})\
$$\
\
$$\
v:=\\sum\_{\\alpha}\\phi\_{\\alpha}^{ _}S\_{\\alpha}^{_}v\_{\\alpha}.\
$$\
\
′\
Then 𝑣 ∈ 𝐻𝒱𝑠 since(byFatou’slemma)\
\
$$\
v\\in H\_{\\mathcal{V}}^{s'}\
$$\
\
Furthermore,foranyfixed 𝜖 > 0,wehave 𝜖𝑤−1𝛼\
\
≥ 1 for 𝛼 ∉ 𝒜(𝜖) andthus\
\
The first (finite) sum converges to 0 as 𝑗 → ∞. We can estimate the third sum by\
𝐶𝜖‖𝑢𝑗‖2 𝑠′≤ 𝐶′𝜖. The second sum is estimated similarly using Fatou’s lemma.\
𝑤𝐻𝒱 (𝑀)\
′\
Weconcludethat 𝑢𝑗 → 𝑣 in 𝐻𝒱𝑠 (𝑀),asclaimed.\
\
$$\
H\_{\\mathcal{V}}^{s'}(M)\
$$\
\
$$\
u\_{j}\\rightarrow v\
$$\
\
Next, consider (3.18) for 𝑠 > 𝑠′ and 𝑘 = 𝑘′. Then all derivatives (𝜌−1𝛼 𝜕𝑥̃)𝛾𝑢𝑗,𝛼 for\
𝛾 ∈ ℕ0𝑛, \|𝛾\| ≤ 𝑘,areuniformlyboundedin 𝐻𝑠 by 𝐶𝑤𝛼;passingtoasubsequence,we\
′\
have (𝜌−1𝛼 𝜕𝑥̃)𝛾𝑢𝑗,𝛼 → 𝑣(𝛾)𝛼 ∈ 𝐻𝑠 (ℝ𝑛),andinfact (𝜌−1𝛼 𝜕𝑥̃)𝛾𝑣𝛼 = 𝑣(𝛾)𝛼 (where 𝑣𝛼 = 𝑣(0)𝛼)\
sincedifferentiationcommuteswithdistributionallimits;thus 𝑢𝑗,𝛼 → 𝑣𝛼 in 𝐻𝜌(𝑠;𝑘)𝛼(ℝ𝑛).\
Theremainderoftheproofisthenthesame, _mutatismutandis._\
\
$$\
k=k'\
$$\
\
$$\
H^{s}\
$$\
\
$$\
(\\rho\_{\\alpha}^{-1}\\partial\_{\\bar{x}})^{\\gamma}u\_{j,\\alpha}\\to v\_{\\alpha}^{(\\gamma)}\\in H^{s^{\\prime}}(\\mathbb{R}^{n})\
$$\
\
$$\
v\_{\\alpha}=v\_{\\alpha}^{\\left(0\\right)})\
$$\
\
$$\
H\_{\\rho\_{\\alpha}}^{(s;k)}(\\mathbb{R}^{n})\
$$\
\
$$\
s=s'\
$$\
\
Finally, when 𝑠 = 𝑠′ but 𝑘 > 𝑘′\
composition\
\
(so 𝑘 − 1 ≥ 𝑘′), wewritetheinclusion(3.18)asa\
\
$$\
w H\_{\\mathcal{V};\\mathcal{W}}^{(s;k)}(M)\\hookrightarrow w H\_{\\mathcal{V};\\mathcal{W}}^{(s+1;k-1)}(M)\\hookrightarrow w^{\\prime}H\_{\\mathcal{V};\\mathcal{W}}^{(s;k-1)}(M)\\hookrightarrow w^{\\prime}H\_{\\mathcal{V};\\mathcal{W}}^{(s^{\\prime},k^{\\prime})}(M).\
$$\
\
Thefirstandthirdarrowsarecontinuousandthemiddlearrowiscompactbywhatwe\
haveshown. Thiscompletestheproof. □\
\
* * *\
\
**Proposition 3.22** (Duality).\
meanthat (𝜙𝛼)∗𝜇 = 𝜇𝛼(𝑥)\| 𝜌d𝑥\
and inf𝛼 inf(−2,2)𝑛 𝜇𝛼 \> 0\. Let\
_the_ 𝐿2(𝑀; 𝜇)- _pairing_\
anondegeneratepairing 𝑤𝐻𝒱𝑠\
\
_Fix a uniformly positive_\
1d𝑥𝑛\
𝛼\
⋯ 𝛼 \| where\
𝛼,1𝜌𝛼,𝑛\
∞\
𝑤 ∈ 𝒞 (𝑀)\
(𝑢, 𝑣) ↦ ⟨𝑢, 𝑣⟩ ≔ ∫𝑀 𝑢\
(𝑀) × 𝑤−1𝐻𝒱−𝑠\
\
𝒱- _density_ 𝜇 _on_ 𝑀, _by which we_\
∞\
𝜇𝛼 ∈ 𝒞 ((−2, 2)𝑛) isuniformlybounded\
_beaweighton_ (𝑀, _𝔅),andlet_ 𝑠 ∈ _ℝ. Then_\
̄𝑣 d𝜇 _extendsfrom_ 𝒞c∞(𝑀) × 𝒞c∞(𝑀) → ℂ _to_\
(𝑀) → _ℂ,andthus_\
\
$$\
\\mu\
$$\
\
(3.19)\
\
Proof. Let 𝜒 ∈ 𝒞c∞((− 3/2, 3/2)𝑛) benonnegativeandequalto 1 on \[−1, 1\]𝑛,andset 𝜒𝛼 =\
𝜙∗𝜒\
𝛼 ∞\
∗ 𝜒. Note now that for 𝑢, 𝑣 ∈ 𝒞c (𝑀), we can write ⟨𝑢, 𝑣⟩ = ∑𝛼,𝛽⟨𝜒𝛼𝑢, 𝜒𝛽𝑣⟩,\
∑𝛽𝜙𝛽\
whereforeach 𝛼 thereisauniformfiniteupperboundonthenumberof 𝛽 forwhich\
𝜒𝛼𝜒𝛽 ≠ 0; this uses Lemma 2.7 with ℓ = 3/2. Using the well-definedness of the 𝐿2-\
pairing 𝐻𝑠(ℝ𝑛) × 𝐻−𝑠(ℝ𝑛)→ℂ andthecoordinate-invarianceof 𝐻𝑠-spaces,thisimpliesthewell-definednessofthepairing(3.19).\
\
$$\
u,v\\in\\mathcal{C}\_{\\mathfrak{c}}^{\\infty}(M)\
$$\
\
$$\
\\frac{\\phi\_{\\alpha}^{ _}\\chi}{\\sum\_{\\beta}\\phi\_{\\beta}^{_}\\chi}\
$$\
\
$$\
\\beta\
$$\
\
$$\
\\ell=\\frac{3}{2}\
$$\
\
$$\
H^{s}(\\mathbb{R}^{n})\\times H^{-s}(\\mathbb{R}^{n})\\rightarrow\\mathbb{C}\
$$\
\
$$\
L^{2}.\
$$\
\
$$\
H^{s}.\
$$\
\
Next,let 𝜆 ∈ (𝑤𝐻𝒱𝑠 (𝑀))∗. Since 𝑢 ↦ ((𝑆𝛼)\
\
∗(𝜙𝛼)∗𝜒𝛼𝑢)𝛼∈𝒜\
\
definesacontinuousmap\
\
$$\
\\lambda\\in(wH\_{\\mathcal{V}}^s(M))^ _.\\mathrm{Since}u\\mapsto((S\_{\\alpha})\__(\\phi\_{\\alpha}) _\*\\chi_{\\alpha}u)\_{\\alpha\\in\\mathcal{A}}\
$$\
\
$$\
\\Phi:w H\_{V}^{s}(M)\\to\\ell^{2}(A;w\_{\\alpha}H^{s}(\\mathbb{R}^{n}))\
$$\
\
(where {𝑤𝛼} isequivalentto 𝑤)with ‖Φ(𝑢)‖ℓ2𝑤 𝐻𝑠 = ‖𝑢‖𝑤𝐻𝒱(𝑀)𝑠, wecanextendthe\
𝛼\
functional 𝜆′ ∶ Φ(𝑤𝐻𝒱𝑠 (𝑀)) → ℂ, 𝜆′(Φ(𝑢)) ≔ 𝜆(𝑢), toa continuous linear functional\
on ℓ2𝑤𝛼𝐻𝑠 whichisthusrealizedby (𝑣𝛼)𝛼∈𝒜∈ ℓ2𝑤−1𝛼 𝐻−𝑠. Thatis,\
\
$$\
\\lambda^{\\prime}:\\Phi(w H\_{\\mathcal{V}}^{s}(M))\\to\\mathbb{C},\\lambda^{\\prime}(\\Phi(u)):=\\lambda(u)\
$$\
\
$$\
\\lambda(u)=\\sum\_{\\alpha}\\langle(S\_{\\alpha}) _{\*}(\\phi_{\\alpha}) _{\*}\\chi_{\\alpha}u,v\_{\\alpha}\\rangle\_{L^{2}(\\mathbb{R}^{n};\|\\mathrm{d}\\tilde{x}\|)}.\
$$\
\
Let 𝑓𝛼 ∈ 𝒞\
\
∞\
((−2, 2)𝑛) bethe(uniformlybounded)familyoffunctionsforwhich\
\
$$\
(S\_{\\alpha}) _{\*}(f_{\\alpha}(\\phi\_{\\alpha})\_{\*}\\mu)=\|\\mathrm{d}\\tilde{x}\|.\
$$\
\
Wethenconcludethat 𝜆(𝑢) = ⟨𝑢, 𝑣⟩ where\
\
$$\
\\boldsymbol{v}=\\sum\_{\\alpha}\\chi\_{\\alpha}(\\phi\_{\\alpha})^{ _}f\_{\\alpha}S\_{\\alpha}^{_}\\boldsymbol{v} _{\\alpha}\\in w^{-1}H_{\\mathcal{V}}^{-s}(M).\
$$\
\
3.5. Pseudodifferentialoperators. Let ℬ×= {(𝑈𝛼, 𝜙𝛼, 𝜌𝛼) ∶ 𝛼 ∈ 𝒜} denoteascaled\
b.g. structure on 𝑀, and let 𝒱 be its operator Lie algebra. Since our aim is to define 𝒱-pseudodifferentialoperatorsastoolsformicrolocalanalysis,webeginbydefining the most general locus where microlocal analysis can take place in §3.5.1. 𝒱quantization maps and residual operators are defined in §3.5.2. In §3.5.3, we define\
𝒱-pseudodifferentialoperatorsandstudytheircompositionandsymbolicproperties.\
\
3.5.1. _Phasespaceb.g.structure; microlocalizationlocus._ Weshalldefineascaledb.g.\
structureon 𝒱𝑇∗𝑀 bycombining ℬ×withtheb.g.structureon ℝ𝑛 from§1.4.1. Symbols\
willthenbecertaintypesofweighteduniformlysmoothfunctions.\
\
$$\
\\mathcal{B}\_{\\times}\
$$\
\
**Definition3.23** (Phasespaceb.g.structure)\
weset\
𝑈 ≔ 𝑈 × (−4, 4)\
\
**.** Weusethenotation(1.15a). For 𝛼 ∈ 𝒜,\
𝑈 ≔ 𝑈 × 𝑈,\
\
(3.20)\
\
Set 𝒜∗ = {(𝛼, 0), (𝛼, 𝑗, 𝑘, ±) ∶ 𝛼 ∈ 𝒜, 𝑗 = 1, . . . , 𝑛, 𝑘 ∈ ℕ0\
structure on 𝒱𝑇∗𝑀,withrespecttothetrivializationsof\
Definition 3.7,is\
𝔅∗ = {(𝑈, 𝜙\
\
𝒱\
) ∶ 𝛼∗ ∈ 𝒜∗}.\
\
}. Thenthe _phasespaceb.g._\
𝑇∗𝑀 overeach 𝑈𝛼 givenby\
\
$$\
^{v}T^{\*}M\
$$\
\
$$\
^{v}T^{\*}M\
$$\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *\
\
* * *