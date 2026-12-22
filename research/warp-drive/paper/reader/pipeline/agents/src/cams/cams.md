# PSEUDODIFFERENTIAL OPERATORS ON MANIFOLDS WITH SCALED BOUNDED GEOMETRY

PETERHINTZ

Abstract. Weproveageneralblackboxresultwhichproducesalgebrasofpseudodifferential operators (ps.d.o.s) on noncompact manifolds, together with a precise principalsymbolcalculus. Ourconstruction(whichalsoappliesinparameter-dependent
settings,withphasespaceweightsandvariabledifferentialanddecayorders)recovers
(mild generalizations of) most of the ps.d.o. algebras which have been introduced in
recentyearsastoolsforthemicrolocalanalysisofnonellipticpartialdifferentialequations. This includes those used for provingresolvent bounds (b- and scattering algebrasandresolvedorsemiclassicalversionsthereof),studyingwavesonasymptotically
flatspacetimes(3b-, edge-b-, anddesc-algebras), invertinggeodesicX-raytransforms
(semiclassicalfoliationand1-cuspalgebras),andmanyothers.

Our main result rests on the novel notion of manifolds with scaled bounded geometry. A scaling encodes, in each distinguished chart of a manifold with bounded
geometry,theamountsin (0, 1] bywhichthecomponentsofauniformlyboundedvectorfieldarescaled. Thisdecouplestheregularityofthecoefficientsofelementsofthe
resulting Lie algebra 𝒱 of vector fields from the pointwise size of their coefficients.
Whenthescalingtendsto 0 atinfinity,theapproximateconstancyofcoefficientsofelementsof 𝒱 onincreasinglylarge(asmeasuredusing 𝒱)cubesgivesrisetoaprincipal
symbolwhichcaptures 𝒱-operatorsmodulooperatorsoflowerdifferentialorderand
moredecay.

## 1. Introduction

1.1. **Settingthestage.**
ofalloperators 𝐴 ∶ 𝒞<sup>∞</sup> (ℝ

Themostbasicclassofdifferentialoperatorson ℝ
∞
<sup>𝑛</sup>) → 𝒞 (ℝ<sup>𝑛</sup>) oftheform

<sup>𝑛</sup> consists

## ofalloperators 𝐴 ∶ 𝒞 ∞ (ℝ

$$
\mathbb{R}^n
$$

$$
A: \mathcal {C} ^ {\infty} (\mathbb {R} ^ {n}) \rightarrow \mathcal {C} ^ {\infty} (\mathbb {R} ^ {n})
$$

(1.1)

$$
A=\sum_{|\alpha|\leq m}a_{\alpha}(x)D^{\alpha},\quad\alpha\in\mathbb{N}_{0}^{n},\;|\alpha|=\sum_{i=1}^{n}\alpha_{i},D^{\alpha}=\prod_{i=1}^{n}D_{x^{i}}^{\alpha_{i}},D=\frac{1}{i}\partial,
$$

∞
where the coefficients 𝑎<sub>𝛼</sub> are of class 𝒞 (ℝ<sup>𝑛</sup>), i.e., they are infinitely differentiable;
here 𝑚 ∈ ℕ<sub>0</sub> isthe(differential)orderof 𝐴. AnexampleistheLaplaceoperator Δℝ𝑛 =
𝑛
∑ 𝐷<sup>2</sup><sub>𝑥</sub>𝑖(with 𝑚 = 2). This is an acceptable class for considerations regarding, say,
𝑖=1
the regularity properties of solutions of the partial differential equation (PDE) 𝐴𝑢 =
𝑓 in bounded subsets of ℝ<sup>𝑛</sup>. If one is interested in uniform properties of 𝑢, such as
membershipsof 𝑢 anditsderivativesin 𝐿<sup>2</sup>-spacesonunboundedsets(suchassectorsor
allof ℝ<sup>𝑛</sup>),thisclassisfartoolarge: thecoefficients 𝑎<sub>𝛼</sub> canbearbitrarilywildatinfinity
(e.g., grow or oscillate arbitrarily fast), which precludes any possibility of analyzing
solutionsof 𝐴𝑢 = 𝑓 uniformly.

(ℝ 𝑛 ), i.e., they are infinitely differentiable;

$$
a_{\alpha}
$$

$$
\mathcal{C}^{\infty}(\mathbb{R}^{n})
$$

$$
n \in \mathbb {N} _ {0}
$$

$$
\Delta_{\mathbb{R}^n}=
\sum_{i=1}^{n}D_{x^{i}}^{2}
$$

$$
m = 2)
$$

$$
A u =
\mathbb{R}^n
$$

$$
u,
$$

$$
L^{2}.
$$

$$
a_{\alpha}
$$

ReceivedbytheeditorsSeptember9,2024,and,inrevisedform,August27,2025.

2020 *MathematicsSubjectClassification.* Primary58J40;Secondary35S05,35A17.

AnearlyrevisionofthispaperwasmadewithsupportoftheSNSFConsolidatorGrantTMCG-2_223167.

©2026bytheauthor(s)underCreativeCommonsAttribution3.0License(CCBY3.0)

---

1.1.1. *Differentialoperatorsandtheircoefficients.* Inordertohaveanychanceatana-
∞
lyzingoperators(1.1)uniformly,oneneedstorestrictthecoefficientspace ℱ ⊊ 𝒞 (ℝ<sup>𝑛</sup>).
Letuswrite Diff<sup>𝑚</sup><sub>ℱ</sub> (ℝ<sup>𝑛</sup>) forthespaceofalloperatorsoftheform(1.1)with 𝑎<sub>𝛼</sub> ∈ ℱ. In
order for the space Diff<sub>ℱ</sub>(ℝ<sup>𝑛</sup>)≔⨁ Diff<sup>𝑚</sup><sub>ℱ</sub> (ℝ<sup>𝑛</sup>) to be an algebra (with multipli𝑚∈ℕ0
cation being given by the composition of differential operators), it is necessary and
sufficientthat ℱ beanalgebra(underpointwisemultiplication)andthat ℱ beclosed
underdifferentiationalongthecoordinatevectorfields 𝜕<sub>𝑥</sub>1,..., 𝜕<sub>𝑥</sub>𝑛 appearingin(1.1).
Onesuchcoefficientspaceisthespace

$$
\mathrm{Diff}_{\mathcal{F}}^{m}(\mathbb{R}^{n})
$$

$$
\mathcal {F} \subsetneq \mathcal {C} ^ {\infty} (\mathbb {R} ^ {n})
$$

$$
a _ {\alpha} \in \mathcal {F}
$$

$$
\mathrm{Diff}_{\mathcal{F}}(\mathbb{R}^n):=\bigoplus_{m\in\mathbb{N}_0}\mathrm{Diff}_{\mathcal{F}}^m(\mathbb{R}^n)
$$

$$
\mathcal{F}
$$

$$
\partial_ {x ^ {1}}, \dots , \partial_ {x ^ {n}}
$$

$$
\mathcal {F} _ {0} := \left\{u \in \mathcal {C} ^ {\infty} \left(\mathbb {R} ^ {n}\right): \sup _ {x \in \mathbb {R} ^ {n}} | \partial^ {\gamma} u (x) | < \infty \forall \gamma \in \mathbb {N} _ {0} \right\}
$$

ofsmoothfunctionsthatareuniformlyboundedtogetherwithalloftheircoordinate
derivatives. Onethencalls Diff<sub>ℱ</sub><sub>0</sub>(ℝ<sup>𝑛</sup>) thealgebraof uniformdifferentialoperatorson
ℝ<sup>𝑛</sup>. Examples include Δℝ𝑛 and periodic operators such as cos (𝛼𝑥<sup>1</sup>)𝐷<sub>𝑥</sub>2 (for 𝑛 ≥ 2)
where 𝛼 ∈ ℝ.

$$
\mathrm{Diff}_{\mathcal{F}_0}(\mathbb{R}^n)
$$

$$
\mathbb{R}^n
$$

$$
\Delta_ {\mathbb {R}} n
$$

$$
\cos \left(\alpha x ^ {1}\right) D _ {x ^ {2}}
$$

$$
n \geq 2)
$$

$$
\alpha\in\mathbb{R}
$$

(1.2)

Anotheroptionthatfrequentlyoccursinapplicationsisthespace

$$
\mathcal{F}_{1}:=\Big\{u\in\mathcal{C}^{\infty}(\mathbb{R}):\sup_{x\in\mathbb{R}^{n}}\langle x\rangle^{|\gamma|}|\partial^{\gamma}u(x)|<\infty\forall\gamma\in\mathbb{N}_{0}^{n}\Big\},\quad\langle x\rangle:=(1+|x|^{2})^{\frac{1}{2}},
$$

ofsmoothfunctionsthatgainapowerof 𝑥-decaywitheverycoordinatederivative. Ex𝑘
amplesoffunctionsin ℱ<sub>1</sub> include 1, ⟨𝑥⟩<sup>−𝜂</sup> (𝜂 ≥ 0),and ⟨𝑥⟩<sup>−𝜂</sup> log ⟨𝑥⟩ (𝜂 > 0, 𝑘 ∈ ℕ<sub>0</sub>),
and, more generally, smooth functions that admit Taylor-like expansions into (fractional)powersof |𝑥|<sup>−1</sup> (anditslogarithm)as |𝑥| → ∞. While Δℝ𝑛 ∈ Diff<sup>2</sup><sub>ℱ</sub><sub>1</sub>(ℝ<sup>𝑛</sup>) (and
similarlyforgeometricoperatorsarisinginthestudyof *asymptoticallyflatmanifolds),*
theoperator cos (𝛼𝑥<sup>1</sup>)𝐷<sub>𝑥</sub>2 is not ofclass Diff<sub>ℱ</sub><sub>1</sub>(ℝ<sup>𝑛</sup>) anymore.

$$
\mathcal{F}_{1}
$$

$$
1,\langle x\rangle^{-\eta}\left(\eta\geq0\right)
$$

$$
\langle x \rangle^ {- \eta} \log^ {k} \langle x \rangle (\eta > 0, k \in \mathbb {N} _ {0})
$$

$$
| x | ^ {- 1}
$$

$$
|x|\to\infty
$$

$$
\Delta_ {\mathbb {R} ^ {n}} \in \operatorname {D i f f} _ {\mathcal {F} _ {1}} ^ {2} (\mathbb {R} ^ {n})
$$

$$
(\alpha x^{1})D_{x^{2}}
$$

$$
\mathrm{Diff}_{\mathcal{F}_1}(\mathbb{R}^n)
$$

Noticethattheclasses Diff<sub>ℱ</sub>(ℝ<sup>𝑛</sup>) ofdifferentialoperatorsarebuiltfrom two pieces
ofdata:

$$
\mathrm{Diff}_{\mathcal{F}}(\mathbb{R}^n)
$$

(1) thebasicderivatives/vectorfields 𝜕<sub>𝑥</sub>1,..., 𝜕<sub>𝑥</sub>𝑛;

(2) thecoefficientspace ℱ.

$$
\partial_ {x ^ {1}}, \dots , \partial_ {x n};
$$

$$
\mathcal{F}
$$

Thechoice ℱ<sub>0</sub> tiesthecoefficientspacedirectlytothebasicderivatives,asitisboundednessunderrepeatedapplicationsofthebasicvectorfieldsthatcharacterizesmembership of a function on ℝ<sup>𝑛</sup> to ℱ<sub>0</sub>. In the case of Diff<sub>ℱ</sub> on the other hand, the two
1
piecesofdataare *decoupled:* membershipin ℱ<sub>1</sub> ischaracterizedbyboundednessunderrepeatedapplicationofthevectorfields ⟨𝑥⟩𝜕<sub>𝑥</sub>1, . . . , ⟨𝑥⟩𝜕<sub>𝑥</sub>𝑛;thebasicvectorfieldsare
⟨𝑥⟩<sup>−1</sup>-rescalingsofthose,i.e.,theyaremuchshorterwhen |𝑥| getslarge.

$$
\mathcal{F}_{0}
$$

$$
\mathbb{R}^n
$$

$$
\mathrm {D i f f} _ {\mathcal {F} _ {1}}
$$

$$
\mathcal{F}_{0}
$$

$$
\mathcal{F}_{1}
$$

$$
\langle x\rangle\partial_{x^1},\ldots,\langle x\rangle\partial_{x^n}
$$

$$
\langle x \rangle^ {- 1}
$$

Wecandefinemanycoefficientspacesbyspecifyingthe *coefficientvectorfields* that
determinetheunderlyingnotionofregularity,i.e.,for ℱ<sub>0</sub> and ℱ<sub>1</sub> wecantakeascoefficientvectorfields 𝜕<sub>𝑥</sub>𝑖 and ⟨𝑥⟩𝜕<sub>𝑥</sub>𝑖 (𝑖 = 1,..., 𝑛),respectively; otherexamplesinclude
(for 𝑛 = 2)

$$
\mathcal{F}_{0}
$$

$$
\langle x \rangle \partial_ {x ^ {i}} (i = 1, \dots , n)
$$

$$
\mathcal{F}_{1}
$$

$$
\partial_{x^{i}}
$$

(1.3)

$$
\mathcal{F}_{2}:\langle x^{1}\rangle\partial_{x^{1}},\langle x^{2}\rangle\partial_{x^{2}},\qquad\mathcal{F}_{3}:\langle x^{1}\rangle\partial_{x^{1}},\partial_{x^{2}}.
$$

Thus,unitsizevariationsofthecoefficientsofoperatorsin Diff<sub>ℱ</sub><sub>𝑗</sub> (ℝ<sup>𝑛</sup>) onlyhappenon
scaleswhicharelarger(possiblybydifferentamountsindifferentdirections)thanthe
unitscaledeterminedbythebasicvectorfieldsalongwhichdifferentialoperatorsdifferentiate. Thiscanbevisualizedasfollows: aroundapoint 𝑥 in ℝ<sup>𝑛</sup>,wedrawacuboid
withsidelengthinthe 𝑥<sup>𝑖</sup>-directiongivenby(afixedscalefactortimes)thecoefficientof
𝜕<sub>𝑥</sub>𝑖;thecorrespondingclassofcoefficientsthenconsistsofallfunctionswhichremain

$$
\mathrm{Diff}_{\mathcal{F}_j}(\mathbb{R}^n)
$$

$$
\mathbb{R}^n
$$

$$
x^{i}
$$

$$
\partial_{x^{i}}
$$

---

F<sub>0</sub> F<sub>1</sub>
F<sub>2</sub> F<sub>3</sub>

Figure1.1. Visualizationofsomeofthecuboidsdeterminedbythe
coefficient vector fields of ℱ<sub>𝑗</sub>, 𝑗 = 0, 1, 2, 3, drawn in red, and the
(Euclidean)unit cubes inside of them, drawn in blue (or not drawn
atallwhenthecontainingcuboidalreadyisaunitcube)

$$
\mathcal {F} _ {j}, j = 0, 1, 2, 3,
$$

uniformlyboundedinallcuboidsuponapplying,ineachcuboid,arbitrarilymanydirectional derivatives along the cuboid axes. By contrast, the basic vector fields have
length 1 ineachcoordinatedirection, so theirscalecan bevisualizedby subdividing
thecuboidsinto(Euclidean)unitcubes. SeeFigure 1.1.

Inthemainpartofthepaper,wewillregardthecuboidsasunitcubesinadifferent
(non-Euclidean)geometry,andthe(Euclidean)unitcubescontainedinthesearethen
littlecuboids;seeFigure 1.2.

1.1.2. *Howcommutativeisthecompositionofoperators?* Thealgebraofdifferentialoperators with constant coefficients is commutative: for 𝐴 = ∑ 𝑎<sub>𝛼</sub>𝐷<sup>𝛼</sup> and 𝐵 =
|𝛼|≤𝑚
∑ 𝑏<sub>𝛽</sub>𝐷<sup>𝛽</sup> with 𝑎<sub>𝛼</sub>, 𝑏<sub>𝛽</sub> ∈ ℂ,wehave 𝐴 ∘ 𝐵 = 𝐵 ∘ 𝐴. Forvariablecoefficients 𝑎<sub>𝛼</sub>, 𝑏<sub>𝛽</sub> ∈
|𝛽|≤𝑘
∞ d
𝒞 (ℝ<sup>𝑛</sup>), thisisnolongertrue, astandardexamplebeing 𝐴 = <sub>d𝑥</sub>, 𝐵 = 𝑥, for 𝑛 = 1.

$$
A = \sum_ {| \alpha | \leq m} a _ {\alpha} D ^ {\alpha}
$$

$$
B =
\sum_ {| \beta | \leq k} b _ {\beta} D ^ {\beta}
$$

$$
a_{\alpha},b_{\beta}\in\mathbb{C}
$$

$$
a _ {\alpha}, b _ {\beta} \in
$$

$$
\mathcal {C} ^ {\infty} \left(\mathbb {R} ^ {n}\right)
$$

$$
A=\frac{\mathrm{d}}{\mathrm{d}x}
$$

$$
n=1
$$

---

Figure1.2. Wecanmapthecuboidsattachedtothecoefficientvectorfieldsfor ℱ<sub>3</sub> into (−2, 2)<sup>𝑛</sup> (here 𝑛 = 2);theimagesof(Euclidean)
unitcubesarethenrescalingsof (−2, 2)<sup>𝑛</sup> alongthecoordinateaxes

$$
\mathcal {F} _ {3}
$$

$$
(-2,2)^{n}
$$

$$
n = 2)
$$

Nonetheless,commutativitydoesholdatthelevelofthe *principalsymbol,definedby*

$$
A = \sum_ {| \alpha | \leq m} a _ {\alpha} (x) D ^ {\alpha} \Longrightarrow \sigma^ {m} (A) (x, \xi) := \sum_ {| \alpha | = m} a _ {\alpha} (x) \xi^ {\alpha}.
$$

$$
B = \sum_ {| \beta | \leq k} b _ {\beta} (x) D ^ {\beta}
$$

Namely,for 𝐵 = ∑ 𝑏<sub>𝛽</sub>
|𝛽|≤𝑘

(𝑥)𝐷<sup>𝛽</sup>,consider

$$
(A\circ B)u=\sum_{|\alpha|\leq m\atop|\beta|\leq k}a_{\alpha}(x)D^{\alpha}(b_{\beta}(x)D^{\beta}u(x))
$$

(1.4)

andexpandthederivative 𝐷<sup>𝛼</sup> usingtheproductrule;theonlytimethatthisproduces
𝑚 + 𝑘 many derivatives falling on 𝑢 is when no derivative falls on 𝑏<sub>𝛽</sub>, and |𝛼| = 𝑚,
|𝛽| = 𝑘. Therefore,

$$
D^{\alpha}
$$

$$
m + k
$$

$$
b_{\beta}
$$

$$
|\alpha|=m
$$

$$
| \beta | = k
$$

$$
\sigma^{m+k}(A\circ B)(x,\xi)=\sum_{\substack{|\alpha|=m\\ |\beta|=k}}a_{\alpha}(x)b_{\beta}(x)\xi^{\alpha+\beta}=\sigma^{m}(A)(x,\xi)\cdot\sigma^{k}(B)(x,\xi).
$$

Sinceoperatorsofclass Diff<sub>ℱ</sub>(ℝ<sup>𝑛</sup>) inthecases ℱ = ℱ<sub>1</sub>, ℱ<sub>2</sub>, ℱ<sub>3</sub> (inthenotationof (1.2)
and(1.3))haveapproximatelyconstantcoefficientsonincreasinglylargesetsaround
points 𝑥 ∈ ℝ<sup>𝑛</sup> going off to infinity (in various directions), one naturally wonders
whetheronecaninterpolatebetweentheconstantandthevariablecoefficientresults,
i.e., whetheroperatorcompositionis‘more’commutativethaninthecaseofgeneral
variable coefficients. The following result answers this question in a simple special
case.

$$
\operatorname {D i f f} _ {\mathcal {F}} \left(\mathbb {R} ^ {n}\right)
$$

$$
\mathcal{F}=\mathcal{F}_{1},\mathcal{F}_{2},\mathcal{F}_{3}
$$

$$
x \in \mathbb {R} ^ {n}
$$

Theorem 1.1 (An example of a refined principal symbol). Let 𝜌̄ ≔ ⟨𝑥⟩<sup>−1</sup>. Define
𝜌<sup>−𝑙</sup>̄ 𝑃<sup>𝑚</sup> to be the space of all smooth functions 𝑎(𝑥, 𝜉) = 𝜌<sup>−𝑙</sup>̄ 𝑎<sub>0</sub>(𝑥, 𝜉) where 𝑎<sub>0</sub>(𝑥, 𝜉) =
∑ 𝑎<sub>0,𝛼</sub>(𝑥)𝜉<sup>𝛼</sup> with 𝑎<sub>0,𝛼</sub> ∈ ℱ<sub>1</sub> (see (1.2)). Define the refined principal symbol of
|𝛼|≤𝑚
𝐴 = ∑ 𝑎<sub>𝛼</sub>(𝑥)𝐷<sup>𝛼</sup> ∈ Diff<sup>𝑚</sup><sub>ℱ</sub><sub>1</sub>(ℝ<sup>𝑛</sup>) tobetheequivalenceclass
|𝛼|≤𝑚

$$
\bar {\rho} := \langle x \rangle^ {- 1}
$$

$$
\bar {\rho} ^ {- l} P ^ {m}
$$

$$
a (x, \xi) = \bar {\rho} ^ {- l} a _ {0} (x, \xi)
$$

$$
\sum_{|\alpha|\leq m}a_{0,\alpha}(x)\xi^{\alpha}
$$

$$
a_{0}(x,\xi)=
a_{0,\alpha}\in\mathcal{F}_1
$$

$$
A=\sum_{|\alpha|\leq m}a_{\alpha}(x)D^{\alpha}\in\mathrm{Diff}_{\mathcal{F}_1}^{m}(\mathbb{R}^n)
$$

$$
\sigma_ {\mathcal {F} _ {1}} ^ {m} (A) := [ a ] \in P ^ {m} / \bar {\rho} P ^ {m - 1}, \quad a (x, \xi) = \sum_ {| \alpha | \leq m} a _ {\alpha} (x) \xi^ {\alpha}.
$$

*Thentherefinedprincipalsymboliscommutativeunderoperatorcomposition,i.e.,*

$$
A\in\mathrm{Diff}_{\mathcal{F}_1}^m(\mathbb{R}^n),B\in\mathrm{Diff}_{\mathcal{F}_1}^k(\mathbb{R}^n)\implies\sigma_{\mathcal{F}_1}^{m+k}(A\circ B)=\sigma_{\mathcal{F}_1}^m(A)\sigma_{\mathcal{F}_1}^k(B).
$$

*(The right hand side is well-defined as the equivalence class of the pointwise product of
representativesoftherefinedprincipalsymbolsof* 𝐴 *and 𝐵.)*

Theorem 1.1 follows from the fact that every derivative falling on 𝑏<sub>𝛽</sub> in (1.4) produces a factor of 𝜌̄ = ⟨𝑥⟩<sup>−1</sup> (since 𝐷<sub>𝑥</sub>𝑏<sub>𝛽</sub> = ⟨𝑥⟩<sup>−1</sup> ⋅ ⟨𝑥⟩𝐷<sub>𝑥</sub>𝑏<sub>𝛽</sub> and ⟨𝑥⟩𝐷<sub>𝑥</sub>𝑏<sub>𝛽</sub> ∈ ℱ<sub>1</sub>). A

$$
b_{\beta}
$$

$$
\bar{\rho}=\langle x\rangle^{-1}
$$

$$
D_{x}b_{\beta}=\langle x\rangle^{-1}\cdot\langle x\rangle D_{x}b_{\beta}
$$

$$
\langle x\rangle D_x b_{\beta}\in\mathcal{F}_1)
$$ concreteexamplefor 𝑛 = 1, 𝑚 = 1, 𝑘 = 0 isgivenby

$$
n = 1, m = 1, k = 0
$$

$$
A = \partial_ {x}, B = \sin \log (1 + x ^ {2}) \Longrightarrow A B = B A + \partial_ {x} \sin \log (1 + x ^ {2}) = B A + \frac {2 x}{1 + x ^ {2}} \cos \log (1 + x ^ {2}),
$$

2𝑥
where2cos log (1 + 𝑥<sup>2</sup>) ∈ 𝜌 Diff̄<sup>0</sup><sub>ℱ</sub> getsmappedto 0 by σ<sup>1</sup><sub>ℱ</sub> indeed.
1+𝑥 1 1

$$
\frac {2 x}{1 + x ^ {2}} \cos \log \left(1 + x ^ {2}\right) \in \bar {\rho} \operatorname {D i f f} _ {\mathcal {F}} ^ {0}
$$

Onecanproveananalogousresultalsofor ℱ<sub>2</sub>: derivativesfallingon 𝑏<sub>𝛽</sub> producea
factorof 𝜌 ≔ max (⟨𝑥̄<sup>1</sup>⟩<sup>−1</sup>, ⟨𝑥<sup>2</sup>⟩<sup>−1</sup>) = min (⟨𝑥<sup>1</sup>⟩, ⟨𝑥<sup>2</sup>⟩)<sup>−1</sup>,andthusthereisarefinedprincipal symbol capturing an operator in Diff<sup>𝑚</sup><sub>ℱ</sub><sub>2</sub>(ℝ<sup>𝑛</sup>) modulo operators of class
Diff<sup>𝑚−1</sup><sub>ℱ</sub> (ℝ<sup>𝑛</sup>) whosecoefficientsareboundedby 𝜌. Inthecasē ℱ<sub>3</sub>,theredoesnotexist
2
arefinementofthestandardprincipalsymbol; thegeometricreasonisthatforevery
sequence of cuboids (in the bottom right panel of Figure 1.1) escaping to infinity, at
least one edge (namely, the vertical one) has uniformly bounded size. Analytically,
thistranslatesintothefactthatderivativesfallingon 𝑏<sub>𝛽</sub> ∈ ℱ<sub>3</sub> in(1.4)typicallyfailto
producedecay.

$$
\sigma_{\mathcal{F}}^{1}.
$$

$$
\mathcal{F}_{2};
$$

$$
b_{\beta}
$$

$$
\bar{\rho}:=\max(\langle x^1\rangle^{-1},\langle x^2\rangle^{-1})=\min(\langle x^1\rangle,\langle x^2\rangle)^{-1}
$$

$$
\mathrm{Diff}_{\mathcal{F}_2}^m(\mathbb{R}^n)
$$

$$
\operatorname {D i f f} _ {\mathcal {F} _ {2}} ^ {m - 1} \left(\mathbb {R} ^ {n}\right)
$$

$$
\mathcal{F}_{3}
$$

$$
\bar{\rho}.
$$

$$
b _ {\beta} \in \mathcal {F} _ {3}
$$

Themainpurposeoftherefinedprincipalsymbolforananalystisnotthatitelucidatesthestructureofthealgebra Diff<sub>ℱ</sub>(ℝ<sup>𝑛</sup>);rather,itallowsforarefinedsymbolic(i.e.,
onlybasedonconsiderationsinvolvingtherathersimpleobject σ<sup>𝑚</sup><sub>ℱ</sub>)analysisofpartial
differentialoperators 𝐴. Relegatingdetailstothebulkofthepaper, animportantexampleiswhen 𝐴 is elliptic,i.e.,thereexistsafunction 𝑏 ∈ 𝑆<sup>−𝑚</sup> (𝑥-regularityasfor 𝑃<sup>𝑚</sup>,
butpolynomialbehaviorin 𝜉 replacedbyboundsby ⟨𝜉⟩<sup>−𝑚−|𝛾|</sup> for 𝛾-fold 𝜉-derivatives)
suchthat 𝑎𝑏 − 1 ∈ 𝜌𝑆̄<sup>−1</sup>. (Anexampleis 𝐴 = Δ + 1 + 𝑉 ∈ Diff<sup>2</sup><sub>ℱ</sub><sub>1</sub>(ℝ<sup>𝑛</sup>), 𝑉 ∈ 𝒞c∞(ℝ<sup>𝑛</sup>)
or 𝑉 ∈ ⟨𝑥⟩<sup>−1</sup>ℱ<sub>1</sub>,whereonecantake 𝑏(𝑥, 𝜉) = (|𝜉|<sup>2</sup> + 1)<sup>−1</sup>.) Onecanthenconstructa
(pseudodifferential)operator 𝐵 = 𝑏(𝑥, 𝐷) ∈ Ψ<sup>−2</sup><sub>ℱ</sub><sub>1</sub>(ℝ<sup>𝑛</sup>) oforder −2 suchthat 𝐴𝐵 (which
hasprincipalsymbol σ<sup>0</sup><sub>ℱ</sub><sub>1</sub>(𝐴 ∘ 𝐵) = σ<sup>2</sup><sub>ℱ</sub><sub>1</sub>(𝐴) ⋅ σ<sup>−2</sup><sub>ℱ</sub><sub>1</sub>(𝐵) = [𝑎 ⋅ 𝑏] = [1])equalstheidentity
operatorplusanoperator 𝑅 oflower(thus,negative)differentialorderandwhosecoefficientsareboundedby 𝜌. Incertaincases(suchasfor̄ ℱ = ℱ<sub>1</sub>),thisimpliesthat 𝑅
isacompactmapon 𝐿<sup>2</sup>,andhence 𝐴 isaFredholmoperator;thisisthenverystrong
informationaboutitsmappingproperties.

$$
\mathrm{Diff}_{\mathcal{F}}(\mathbb{R}^n);
$$

$$
\sigma_ {\mathcal {F}} ^ {m})
$$

$$
b\in S^{-m}
$$

$$
P^{m}
$$

$$
\xi
$$

$$
\langle\xi\rangle^{-m-|\gamma|}
$$

$$
\xi
$$

$$
A=\Delta+1+V\in\mathrm{Diff}_{\mathcal{F}_1}^2(\mathbb{R}^n),V\in\mathcal{C}_c^\infty(\mathbb{R}^n)
$$

$$
- 1 \in \bar {\rho} S ^ {- 1}
$$

$$
V \in \langle x \rangle^ {- 1} \mathcal {F} _ {1}
$$

$$
b (x, \xi) = \left(| \xi | ^ {2} + 1\right) ^ {- 1}.)
$$

$$
B = b (x, D) \in \Psi_ {\mathcal {F} _ {1}} ^ {- 2} (\mathbb {R} ^ {n})
$$

$$
\sigma_{\mathcal{F}_{1}}^{0}(A\circ B)=\sigma_{\mathcal{F}_{1}}^{2}(A)\cdot\sigma_{\mathcal{F}_{1}}^{-2}(B)=[a\cdot b]=[1])
$$

$$
\mathcal{F}=\mathcal{F}_1)
$$

$$
\bar{\rho}.
$$

$$
L^{2}
$$

Theutilityofcoefficientclassessuchas ℱ<sub>3</sub>,whicharestrictlysmallerthan ℱ<sub>0</sub> but
forwhichtheredoesnotexistanontrivialrefinementoftheprincipalsymbol,ismore
subtle;seeRemark 1.8 and§1.4.3.

$$
\mathcal{F}_{3}
$$

$$
\mathcal{F}_{0}
$$

1.1.3. *Objective.* In this paper we generalize the idea of cubes (on which coefficients
areroughlyconstant)andlittlecuboidscontainedinthem(withsidelengthsgivenby
aclassofbasicvectorfields)forthedefinitionofclassesofdifferentialoperatorstogeneral smooth manifolds equipped with extra structure (namely, suitable collections of
unitcubesanddataconcerningtherelativesizesofthelittlecuboids). Moreover,we
generalizethisconstructionalsotoalgebrasof *pseudodifferential* operators(ps.d.o.s),
whicharethenpowerfultoolstostudy(uniform)regularityandboundednesspropertiesofsolutionstoPDEsofthecorrespondingclass. (Wewillnotmotivatetheuseof
pseudodifferentialoperatorsfortheimportantpurposeofmicrolocalizationinthispaper. Forthis,thereadershouldconsulttextbookssuchas[Zwo12, DZ19, Hin25].) We
willalsousemoreeasilygeneralizablenotation;insteadof Diff<sub>ℱ</sub>,weshallwrite Diff<sub>𝒱</sub>
𝑛
where 𝒱 isthespace(infact,Liealgebra)ofvectorfieldsoftheform ∑ 𝑎<sub>𝑖</sub>(𝑥)𝜕<sub>𝑖</sub> where
𝑖=1
𝑎<sub>𝑖</sub> ∈ ℱ.

$$
\mathrm {D i f f} _ {\mathcal {F}}
$$

$$
\sum_ {i = 1} ^ {n} a _ {i} (x) \partial_ {i}
$$

$$
a _ {i} \in \mathcal {F}
$$

---

1.2. **Pseudodifferentialoperatorsonnoncompactspaces.** Weproveablackbox
resultwhichproducesalgebrasofpseudodifferentialoperators(ps.d.o.s)onnoncompactmanifolds,togetherwithaprecise(principal)symbolcalculus,inalargevarietyof
settingsincludingthesemiclassicalcalculus,b-andscatteringcalculi,andmanyothers. Thisresultobviatestheneedtoconstruct,byhand,ps.d.o.algebrasassociatedwith
(structured)singularitiesorends,aslongasitisonlythe *local* and *symbolic* behavior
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

(1) Preciseapproximateinverses(parametrices),ortrueinverses,of *elliptic* (pseudo)differential operators can often be constructed within a calculus of pseudodifferential operators tailored to the partial differential operator (or, more
accurately,totheunderlyingLiealgebraofvectorfields)athand.

(2) One can use ps.d.o.s as *tools* to microlocalize the study of the PDE in phase
space. This is particularly convenient for applications to *nonelliptic* PDEs
(whoseparametricesaremorecomplicatedobjects,suchaspairedLagrangian
distributions[MU79]).

For PDEs on compact manifolds without boundary, the standard ps.d.o. calculus
[Hör07]servesbothpurposes. ForPDEsonnoncompact(andalsoonsingular)spaces
𝑀 however,ps.d.o.calculiappropriateforthefirstpurposeareingeneralsignificantly
moredelicatethanthoseforthesecond: Schwartzkernelsofinverses,orofparametricespreciseenoughtoimplyFredholmproperties,oftenhavenontrivialbehaviorfar
from the diagonal diag<sub>𝑀</sub> ⊂ 𝑀×𝑀, cf. the Schwartz kernel ℝ<sup>3</sup> × ℝ<sup>3</sup> ∋ (𝑥, 𝑥<sup>′</sup>) ↦
(4𝜋|𝑥 − 𝑥<sup>′</sup>|)<sup>−1</sup> of Δ<sup>−1</sup><sub>ℝ</sub>3which does not decay rapidly as |𝑥 − 𝑥<sup>′</sup>|→∞ (let alone have
compact support in 𝑥 − 𝑥<sup>′</sup>). A well-established method to encode the (off-diagonal)
behaviorofSchwartzkernels,originatinginMelrose’swork[Mel81, MM83, Mel93],is
todescribethemasdistributionsonappropriateresolutions(iteratedblow-ups)ofthe
doublespace 𝑀 ×̄ 𝑀̄ where 𝑀̄ isacompactificationof 𝑀 toamanifoldwithcorners.

$$
\mathrm {g} _ {M} \subset M \times M
$$

$$
\mathbb {R} ^ {3} \times \mathbb {R} ^ {3} \ni (x, x ^ {\prime}) \mapsto
$$

$$
(4 \pi | x - x ^ {\prime} |) ^ {- 1}
$$

$$
\Delta_{\mathbb{R}^3}^{-1}
$$

$$
| x - x ^ {\prime} | \rightarrow \infty
$$

$$
x - x ^ {\prime})
$$

When using ps.d.o.s as tools, only the behavior of their Schwartz kernelsnear the
diagonal diag<sub>𝑀</sub> ⊂ 𝑀 × 𝑀,includinginasuitableuniformsensenearinfinityin diag<sub>𝑀</sub>,

$$
\operatorname {d i a g} _ {M} \subset M \times M
$$ matters,andonecanattempttouseaboundedgeometryapproachtoencodeuniformity
nearinfinitywithoutintroducingcompactificationsandboundariesorcorners.

1.3. **The bounded geometry perspective and its shortcomings.** We define a
*bounded geometry structure,* which encodes a certain type of uniform structure of a
smoothmanifoldatinfinity,asfollows.

**Definition1.2** (Bounded geometry structure). (Cf. [Shu92].) Let 𝑀 be a smooth 𝑛dimensional manifold (without boundary). Then a *bounded geometry structure* (b.g.
structure) on 𝑀 is a set {(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>) ∶ 𝛼 ∈ 𝒜} where 𝒜 is a countable index set and for
each 𝛼 ∈ 𝒜, 𝑈<sub>𝛼</sub> isanopensubsetof 𝑀 and 𝜙<sub>𝛼</sub> ∶ 𝑈<sub>𝛼</sub> → (−2, 2)<sup>𝑛</sup> isadiffeomorphism;
and

$$
\{(U _ {\alpha}, \phi_ {\alpha}): \alpha \in \mathcal {A} \}
$$

$$
\alpha\in\mathcal{A},U_{\alpha}
$$

$$
\phi_ {\alpha}: U _ {\alpha} \rightarrow (- 2, 2) ^ {n}
$$

(1) thereexists 𝐴 ∈ ℕ suchthatforallpairwisedistinct 𝛼<sub>1</sub>
𝐴+1
⋂ 𝑈<sub>𝛼</sub> = ∅;
𝑎=1 𝑎

,..., 𝛼<sub>𝐴+1</sub> ∈ 𝒜,wehave

$$
A \in \mathbb {N}
$$

$$
\alpha_{1},\ldots,\alpha_{A+1}\in\mathcal{A}
$$

$$
\bigcap_{a=1}^{A+1}U_{\alpha_{a}}=\varnothing;
$$

$$
M=\bigcup_{\alpha\in\mathcal{A}}\phi_{\alpha}^{-1}((-1,1)^n);
$$

(2) 𝑀 = ⋃ 𝜙<sup>−1</sup><sub>𝛼</sub> ((−1, 1)
𝛼∈𝒜

<sup>𝑛</sup>);

(3) the transition functions 𝜏<sub>𝛽𝛼</sub> ≔ 𝜙<sub>𝛽</sub> ∘ 𝜙<sup>−1</sup><sub>𝛼</sub> ∶ 𝜙<sub>𝛼</sub>(𝑈<sub>𝛼</sub> ∩ 𝑈<sub>𝛽</sub>) → 𝜙<sub>𝛽</sub>(𝑈<sub>𝛼</sub> ∩ 𝑈<sub>𝛽</sub>) are
∞
uniformlybounded in 𝒞, i.e., for all 𝑘 ∈ ℕ<sub>0</sub> thereexists 𝐶<sub>𝑘</sub> < ∞ suchthat
‖𝜏<sub>𝛽𝛼</sub><sup>𝑗</sup> ‖<sub>𝒞</sub>𝑘(𝜙 (𝑈 ∩𝑈))≤ 𝐶<sub>𝑘</sub> for all 𝛼, 𝛽, where 𝜏<sub>𝛽𝛼</sub><sup>𝑗</sup> denotes the 𝑗-th component
𝛼 𝛼 𝛽
(𝑗 = 1,..., 𝑛)of 𝜏<sub>𝛽𝛼</sub>,and ‖ ⋅ ‖<sub>𝒞</sub>𝑘 isthemaximumofthesupremumnormsofa
functionanditsupto 𝑘-foldcoordinatederivatives.

$$
\tau_ {\beta \alpha} := \phi_ {\beta} \circ \phi_ {\alpha} ^ {- 1}: \phi_ {\alpha} \left(U _ {\alpha} \cap U _ {\beta}\right) \rightarrow \phi_ {\beta} \left(U _ {\alpha} \cap U _ {\beta}\right)
$$

$$
\mathcal {C} ^ {\infty}, \mathrm {i . e}.
$$

$$
k \in \mathbb {N} _ {0}
$$

$$
C _ {k} <
$$

$$
\|\tau_{\beta\alpha}^{j}\|_{\mathcal{C}^{k}(\phi_{\alpha}(U_{\alpha}\cap U_{\beta}))}\leq C_{k}
$$

$$
\alpha,\beta
$$

$$
\tau_{\beta\alpha}^{j}
$$

$$
(j = 1, \dots , n)
$$

$$
\tau_{\beta\alpha}
$$

$$
\| \cdot \| _ {\mathcal {C} ^ {k}}
$$

We shall frequently refer to the sets 𝑈<sub>𝛼</sub> (and the maps 𝜙<sub>𝛼</sub>) as unit cells or distin-
*guishedcharts.* Givenab.g.structure,atypicalprocedureistoconstructobjects(e.g.,
functions 𝑓<sub>𝛼</sub> ∈ 𝒞<sup>0</sup>((−2, 2)<sup>𝑛</sup>))ineachunitcell 𝑈<sub>𝛼</sub> with 𝛼-independentbounds(ontheir
supremumnorm)andtoaddthemupusingauniformpartitionofunity(thusobtaining 𝑓 ∈ 𝒞<sup>0</sup>(𝑀)). The finite multiplicity property (1) ensures appropriate bounds for
theresultingobject(theboundednessof 𝑓).

$$
U _ {\alpha}
$$

$$
\phi_ {\alpha})
$$

$$
f _ {\alpha} \in \mathcal {C} ^ {0} ((- 2, 2) ^ {n})
$$

$$
U_{\alpha}
$$

$$
f \in \mathcal {C} ^ {0} (M))
$$

*Remark* 1.3(Metrics). ThemorecommondefinitionofamanifoldwithboundedgeometryisthatofaRiemannianmanifold (𝑀, 𝑔) withpositiveinjectivityradiusforwhichthe
Riemann curvaturetensor and all of its covariantderivatives areuniformly bounded
[CGT82], [Shu92, Appendix 1]. That this gives rise to a b.g. structure is shown in
[Shu92,pp.63–66](usingballsinsteadofcubesinDefinition 1.2,whichiseasilyseen
to lead to an equivalent notion); see also [Eld24]. Conversely, given a b.g. structure,
a metric of bounded geometry can be constructed as 𝑔 ≔ ∑<sub>𝛼</sub> 𝜙<sup>∗𝛼</sup>(𝜒 d𝑥<sup>2</sup>) where 𝜒 ∈
𝒞c∞((−2, 2)<sup>𝑛</sup>) equals 1 on (−1, 1)<sup>𝑛</sup>,and d𝑥<sup>2</sup> denotestheEuclideanmetric. Forourpurposeshowever,Riemannianstructuresareirrelevant.

$$
g := \sum_ {\alpha} \phi_ {\alpha} ^ {*} (\chi \mathrm {d} x ^ {2})
$$

$$
\mathcal {C} _ {\mathrm {c}} ^ {\infty} \left((- 2, 2) ^ {n}\right)
$$

$$
(-1,1)^{n}
$$

$$
\chi \in
$$

$$
\mathrm {d} x ^ {2}
$$

$$
\mathfrak{B}=\left\{\left(U_{\alpha},\phi_{\alpha}\right)\right\}
$$

Givenab.g.structure 𝔅 = {(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>)},wedefinethespaces

$$
\mathcal{C}_{\mathrm{uni},\mathfrak{g}}^{\infty}(M)\quad\mathrm{resp.}\quad\mathcal{C}_{\mathrm{uni},\mathfrak{g}}^{\infty}(M;T M)
$$

of 𝔅-*uniform* (or 𝔅-*uniformlysmooth*) *functions* and 𝔅-*uniformvectorfields,meaning*
thatthey,resp.theircoefficients,haveuniformlybounded 𝒞<sup>∞</sup> seminormsinthecharts
𝑈<sub>𝛼</sub>. Uniform(orboundedgeometry)differentialoperatorsarethenfinitesumsofupto
∞
𝑚-foldcompositionsofelementsof 𝒞<sub>uni,𝔅</sub>(𝑀; 𝑇𝑀),witha 0-foldcompositiondefined
∞
to be multiplication with an element of 𝒞<sub>uni,𝔅</sub>(𝑀). Ps.d.o.s on 𝑀, which act bound-
∞
edlyon 𝒞<sub>uni,𝔅</sub>(𝑀),canbedefinedbypatchingtogetherstandardquantizationson ℝ<sup>𝑛</sup>
(see(1.6))inthecharts 𝑈<sub>𝛼</sub>.

$$
\mathcal{C}^{\infty}
$$

$$
U _ {\alpha}
$$

$$
\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^{\infty}(M;T M)
$$

$$
\mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M)
$$

$$
\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^{\infty}(M)
$$

$$
\mathbb{R}^n
$$

$$
U_{\alpha}
$$

---

However,theboundedgeometryperspectiveistooimpreciseandinflexibletocapturecrucialpropertiesofmanystandardalgebrasof(pseudo)differentialoperators. For
example,itcannotcapturethetypicalregularityatinfinityofcoefficientsofdifferential
operatorson ℝ<sup>𝑛</sup> (cf.(1.7)),norcan(aparameterizedversionof)itcapturetheprincipal
symbol in the semiclassical calculus (see §1.3.2). We proceed to explain these shortcomingsinsomedetailbygivingtwoexamples,whichwillalsoservetomotivateour
novelnotions.

$$
\mathbb{R}^n
$$

1.3.1. OperatorsonEuclideanspace. Abasicexampleis 𝑀 = ℝ<sup>𝑛</sup>,withboundedgeometrystructure 𝔅 = {(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>) ∶ 𝛼 ∈ 𝒜} where

$$
M = \mathbb {R} ^ {n}
$$

$$
\mathfrak {B} = \left\{\left(U _ {\alpha}, \phi_ {\alpha}\right): \alpha \in \mathcal {A} \right\}
$$

(1.5)

$$
\mathcal{A}=\Big(\frac{1}{2}\mathbb{Z}\Big)^{n},\quad U_{\alpha}=\alpha+(-2,2)^{n},\quad\phi_{\alpha}\colon U_{\alpha}\ni x\mapsto x-\alpha\in(-2,2)^{n}.
$$

∞
Then 𝒞<sub>uni,𝔅</sub>(ℝ<sup>𝑛</sup>) isthespaceofallsmoothfunctions 𝑢 on ℝ<sup>𝑛</sup> suchthat 𝜕<sub>𝑥</sub><sup>𝛼</sup>𝑢 isuniformly
boundedforall 𝛼 ∈ ℕ<sub>0</sub><sup>𝑛</sup>. OnecanalsoassociateascaleofSobolevspacesandalgebras
of(pseudo)differentialoperatorswithab.g.structure. Inthecaseof ℝ<sup>𝑛</sup>,thesearethe
standard Sobolev spaces 𝐻<sup>𝑠</sup>(ℝ<sup>𝑛</sup>) and, slightly imprecisely (as far as the off-diagonal
behaviorisconcerned),spacesof(uniform)ps.d.o.s Ψ<sup>𝑚</sup>(ℝ<sup>𝑛</sup>). Thelatteraredefinedas
quantizations<sup>1</sup>

$$
\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^{\infty}(\mathbb{R}^n)
$$

$$
\mathbb{R}^n
$$

$$
\partial_ {x} ^ {\alpha} u
$$

$$
\alpha \in \mathbb {N} _ {0} ^ {n}
$$

$$
\mathbb{R}^n
$$

$$
H^{s}(\mathbb{R}^{n})
$$

$$
\Psi^{m}(\mathbb{R}^{n})
$$

(1.6)

$$
\mathrm{Op}(a)(x,x'):=(2\pi)^{-n}\int_{\mathbb{R}^n}e^{i(x-x')\xi}a(x,\xi)\mathrm{d}\xi
$$

ofsymbols 𝑎 ∈ 𝑆<sup>𝑚</sup>(ℝ<sup>𝑛</sup>; ℝ

<sup>𝑛</sup>) satisfyingtheuniformbounds

$$
a\in S^{m}(\mathbb{R}^{n};\mathbb{R}^{n})
$$

$$
\left| \partial_ {x} ^ {\beta} \partial_ {\xi} ^ {\gamma} a (x, \xi) \right| \leq C _ {\beta \gamma} \langle \xi \rangle^ {m - | \gamma |} \quad \forall \beta , \gamma \in \mathbb {N} _ {0} ^ {n}, x \in \mathbb {R} ^ {n}, \xi \in \mathbb {R} ^ {n}, \langle \xi \rangle := (1 + | \xi | ^ {2}) ^ {\frac {1}{2}}.
$$

Onemayinadditionenforcethat |𝑥 − 𝑥<sup>′</sup>| isuniformlyboundedon supp Op (𝑎) byinsertingacutoff 𝜒(𝑥 −𝑥<sup>′</sup>) in(1.6),where 𝜒 ∈ 𝒞c∞(ℝ<sup>𝑛</sup>) equals 1 near 0. (Thespaceofuniformps.d.o.sassociatedwiththeb.g.structure 𝔅 isdefinedin[Shu92,Definition3.2]to
consistofalloperatorswhoseSchwartzkernelsareoftheform 𝜒(𝑥 − 𝑥<sup>′</sup>) Op (𝑎)(𝑥, 𝑥<sup>′</sup>).
Equivalently, uniform ps.d.o.s are sums of quantizations 𝜒(𝜙<sub>𝛼</sub>(𝑥))𝜒(𝜙<sub>𝛼</sub>(𝑥<sup>′</sup>)) Op (𝑎<sub>𝛼</sub>)
wherenow 𝜒 ∈ 𝒞c∞((−2, 2)<sup>𝑛</sup>) equals 1 on [−1, 1]<sup>𝑛</sup> and {𝑎<sub>𝛼</sub> ∶ 𝛼 ∈ 𝒜} isaboundedsubsetof 𝑆<sup>𝑚</sup>(ℝ<sup>𝑛</sup>; ℝ<sup>𝑛</sup>). Itisoftenconvenienttoalsoaddresidualoperatorswhicharethose
operators mapping 𝐻−𝑁 (ℝ<sup>𝑛</sup>)→𝐻𝑁 (ℝ<sup>𝑛</sup>) for all 𝑁, and this is indeed what we shall
do here as well, cf. Definition 3.34. The Schwartz kernels of such residual operators
aresmoothbutnotnecessarilyrapidlydecayingas |𝑥 − 𝑥<sup>′</sup>|→∞,hencethequalifier
‘slightlyimprecisely’above.)
𝑛

$$
\left| x - x ^ {\prime} \right|
$$

$$
\mathrm{Op}(a)
$$

$$
\chi \in \mathcal {C} _ {\mathrm {c}} ^ {\infty} (\mathbb {R} ^ {n})
$$

$$
\chi(x-x')
$$

$$
\chi \left(x - x ^ {\prime}\right) \operatorname {O p} (a) \left(x, x ^ {\prime}\right)
$$

$$
\chi \left(\phi_ {\alpha} (x)\right) \chi \left(\phi_ {\alpha} \left(x ^ {\prime}\right)\right) \operatorname {O p} \left(a _ {\alpha}\right)
$$

$$
\chi\in\mathcal{C}_{\mathfrak{c}}^{\infty}((-2,2)^{n})
$$

$$
[-1,1]^n
$$

$$
S ^ {m} \left(\mathbb {R} ^ {n}; \mathbb {R} ^ {n}\right)
$$

$$
\{a _ {\alpha}: \alpha \in \mathcal {A} \}
$$

$$
H ^ {- N} \left(\mathbb {R} ^ {n}\right)\rightarrow H ^ {N} \left(\mathbb {R} ^ {n}\right)
$$

$$
| x - x ^ {\prime} | \rightarrow \infty
$$

ConsidernowtheshiftedLaplacian 𝐿 ≔ Δℝ𝑛 +1 = ∑ 𝐷<sup>2</sup><sub>𝑥</sub><sub>𝑗</sub> +1. Thisisauniformly
𝑗=1
ellipticoperator,i.e.,itsprincipalsymbol ℝ<sup>𝑛</sup>×ℝ<sup>𝑛</sup> ∋ (𝑥, 𝜉) ↦ |𝜉|<sup>2</sup>,regardedasanequivalenceclassin 𝑆<sup>2</sup>(ℝ<sup>𝑛</sup>; ℝ<sup>𝑛</sup>)/𝑆<sup>1</sup>(ℝ<sup>𝑛</sup>; ℝ<sup>𝑛</sup>), isinvertible. Moregenerally, wecanconsider
𝑛
a variable coefficient version 𝐿 = ∑ 𝑔<sup>𝑖𝑗</sup>(𝑥)𝐷<sub>𝑥</sub>𝑖 𝐷<sub>𝑥</sub>𝑗 + 1 where (𝑔<sup>𝑖𝑗</sup>) is everywhere
𝑖,𝑗=1
positivedefiniteand,forsome 𝜂 > 0,

$$
L := \Delta_ {\mathbb {R}} ^ {n} + 1 = \sum_ {j = 1} ^ {n} D _ {x j} ^ {2} + 1
$$

$$
\mathbb {R} ^ {n} \times \mathbb {R} ^ {n} \ni (x, \xi) \mapsto | \xi | ^ {2}
$$

$$
S ^ {2} \left(\mathbb {R} ^ {n}; \mathbb {R} ^ {n}\right) / S ^ {1} \left(\mathbb {R} ^ {n}; \mathbb {R} ^ {n}\right)
$$

$$
L = \sum_ {i, j = 1} ^ {n} g ^ {i j} (x) D _ {x ^ {i}} D _ {x ^ {j}} + 1
$$

$$
\left(g ^ {i j}\right)
$$

(1.7)

$$
\eta > 0,
$$

$$
|\partial_{x}^{\beta}(g^{i j}(x)-\delta^{i j})|\leq C_{\beta}\langle x\rangle^{-\eta-|\beta|}\quad\forall\beta\in\mathbb{N}_{0}^{n}.
$$

(Onecanalsoallow 𝜂 = 0 ifoneadditionallyrequires 𝐶(0,. . .,0)< 1.) Usingthespaces
of functions and ps.d.o.s arising from the b.g. structure on ℝ<sup>𝑛</sup>, one can show elliptic

$$
\eta = 0
$$

$$
C_{(0,\ldots,0)}<1.)
$$

$$
\mathbb{R}^n
$$

<sup>1</sup>Throughoutthepaper,wetacitlyidentifyoperatorswiththeirSchwartzkernels.

---

estimates

(1.8)

$$
\|u\|_{H^s}\leq C_{s,N}\left(\|L u\|_{H^{s-2}}+\|u\|_{H^{-N}}\right).
$$

However, such an ellipticity consideration *within the class of uniform ps.d.o.s* (which
here amounts to using only the principal symbol in 𝑆<sup>2</sup>/𝑆<sup>1</sup>) is not precise enough to
establish the Fredholm property of 𝐿. (The failure of compactness of the inclusion
𝐻<sup>𝑠</sup> ↪ 𝐻−𝑁 isthereasonwhy(1.8)doesnotimplythefinite-dimensionalityof ker 𝐿.)
Whatismissingisarecordofthefactthatthecoefficientsof 𝐿,nearanysequenceof
points 𝑝<sub>𝑖</sub> → ∞,areessentiallyconstanton increasinglylargecubes ofsidelength <sub>2</sub><sup>1</sup> |𝑝<sub>𝑖</sub>|
(whicharethusunionsofanincreasinglylargenumberofunitcells)<sup>2</sup>;putdifferently,
theregularityofthecoefficientsof 𝐿 is *stronger* thanmereuniformboundedness,with
allderivatives,inthecharts (𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>). Thiscannotbeencodedonlyusingtheb.g.structure(1.5)<sup>3</sup>;weshall,however,beabletocapturethisusingournotionofscaledbounded
*geometrystructures.* Theconstantcoefficientmodelsthenappearintheguiseofamore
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
H ^ {s} \hookrightarrow H ^ {- N}
$$

$$
L.)
$$

$$
p_{i}\rightarrow\infty
$$

$$
\frac {1}{2} \left| p _ {i} \right|
$$

$$
\left(U_{\alpha},\phi_{\alpha}\right)
$$

$$
L = \Delta + 1
$$

$$
\Delta
$$

$$
\Delta - 1
$$

Intheconcretesettingof ℝ<sup>𝑛</sup>,onecanencodethisstrongerregularityofthecoefficients of 𝐿 directly in the symbol class; the resulting symbols are then called *scatteringsymbols* [Vas18],andtheirquantizationsare *scatteringpseudodifferentialoperators,*
firstintroducedunderthestrongestpossiblenotionofregularitynearinfinity(namely,
𝑥
smoothness in |𝑥|<sup>−1</sup>, for |𝑥| > 1) by Melrose[Mel94] and generalized in [MM99].
|𝑥|
Wegiveadetailedcomparisonwiththegeometricmicrolocalperspectivein§1.5.

$$
\mathbb{R}^n
$$

$$
| x | ^ {- 1}, \frac {x}{| x |}
$$

$$
| x | > 1)
$$

## 1.3.2. <em>Semiclassicaloperators.</em> Wenextconsidersemiclassicalps.d.o.s

(1.9)

$$
\operatorname {O p} _ {h} (a) \left(x, x ^ {\prime}\right) := \left(2 \pi h\right) ^ {- n} \int_ {\mathbb {R} ^ {n}} e ^ {i \left(x - x ^ {\prime}\right) \xi / h} a \left(h, x, \xi\right) \mathrm {d} \xi
$$

on ℝ<sup>𝑛</sup>,where ℎ ∈ (0, 1] isthesemiclassicalparameter. Theseareusedtostudysemiclassicaloperators,suchas 𝐿<sub>ℎ</sub> = ℎ<sup>2</sup>Δℝ𝑛 + 𝑉 where 𝑉 = 𝑉 (𝑥) isasmoothpotential,in
auniformfashionas ℎ → 0 [Zwo12].

$$
\mathbb{R}^n
$$

$$
h \in (0, 1 ]
$$

$$
L_{h}=h^{2}\Delta_{\mathbb{R}^{n}}+V
$$

$$
V = V (x)
$$

We first attempt to recover this class of operators using a bounded geometry perspective with parameter ℎ: for ℎ ∈ (0, 1] and 𝛼 ∈ (<sub>2</sub><sup>1</sup> ℤ)<sup>𝑛</sup>, we define the set 𝑈<sub>ℎ,𝛼</sub> =
ℎ(𝛼 + (−2, 2)<sup>𝑛</sup>) (of size ∼ ℎ in each coordinate direction) together with the chart

$$
h\in(0,1]
$$

$$
\alpha \in (\frac {1}{2} \mathbb {Z}) ^ {n}
$$

$$
U _ {h, \alpha} =
h \left(\alpha + (- 2, 2) ^ {n}\right)
$$

<sup>2</sup>Thisallowsforanapproximateinversionof 𝐿 nearinfinityviatheinversionofitsconstantcoefficient
models—herethesinglemodel Δℝ𝑛 + 1—bymeansofthe(inverse)Fouriertransform.

$$
\Delta_ {\mathbb {R}} n + 1
$$

<sup>3</sup>Forthe(uniform)ps.d.o.algebra Ψ(ℝ<sup>𝑛</sup>) = ⋃ Ψ<sup>𝑚</sup>(ℝ<sup>𝑛</sup>),itisnotpossibletodefineaprincipalsymbol
𝑚∈ℝ
∞ 𝑛
capturingaps.d.o.modulooperatorwithdecayingcoefficients:forany 𝜌 ∈ 𝒞<sub>uni,𝔅</sub>(ℝ) with lim<sub>|𝑥|→∞</sub>𝜌(𝑥) =
0,themap Ψ<sub>𝑚</sub>(ℝ<sub>𝑛</sub>) ∋ 𝐴 = Op (𝑎) ↦ [𝑎] ∈ 𝑆<sub>𝑚</sub>(ℝ<sub>𝑛</sub>; ℝ𝑛)/𝜌𝑆<sub>𝑚</sub>(ℝ<sub>𝑛</sub>; ℝ<sub>𝑛</sub>) failstogiverisetoahomomorphism.
(Take, e.g., 𝐴 = Op (𝜉) = 𝐷 and 𝐵 = Op (cos 𝑥) = cos 𝑥, then 𝐴𝐵 = cos (𝑥)𝐷 + 𝑖 sin (𝑥) = Op (cos (𝑥)𝜉 +
𝑖 sin (𝑥)), but 𝜉 cos (𝑥) and cos (𝑥)𝜉 + 𝑖 sin (𝑥) differ by 𝑖 sin (𝑥), which does not decay.) Thus, no notion of
principal symbol (valued in a quotient of 𝑆<sup>𝑚</sup>(ℝ<sup>𝑛</sup>; ℝ<sup>𝑛</sup>)) for elements of Ψ<sup>𝑚</sup>(ℝ<sup>𝑛</sup>) can distinguish Δ − 𝑧 for
differentvaluesof 𝑧,suchas 𝑧 = −1, 0, 1.

$$
\Psi \left(\mathbb {R} ^ {n}\right) = \bigcup_ {m \in \mathbb {R}} \Psi^ {m} \left(\mathbb {R} ^ {n}\right)
$$

$$
\rho \in \mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (\mathbb {R} ^ {n})
$$

$$
\lim _ {| x | \rightarrow \infty} \rho (x) =
\Psi^{m}(\mathbb{R}^{n})\ni A=\mathrm{Op}(a)\mapsto[a]\in S^{m}(\mathbb{R}^{n};\mathbb{R}^{n})/\rho S^{m}(\mathbb{R}^{n};\mathbb{R}^{n})
$$

$$
\mathrm{e}.\mathrm{g}.,A=\mathrm{Op}(\xi)=D
$$

$$
AB=\cos(x)D+i\sin(x)=\mathrm{Op}(\cos(x)\xi+
B = \operatorname {O p} (\cos x) = \cos x,
$$

$$
S^{m}(\mathbb{R}^{n};\mathbb{R}^{n}))
$$

$$
\Psi^ {m} \left(\mathbb {R} ^ {n}\right)
$$

---

𝜙<sub>ℎ,𝛼</sub>(𝑥) = ℎ<sup>−1</sup>

𝑥 − 𝛼. The corresponding class of uniform ps.d.o.s then contains operatorsdefinedasquantizations

$$
\phi_ {h, \alpha} (x) = h ^ {- 1} x - \alpha
$$

(1.10)

$$
(2\pi h)^{-n}\int e^{i\frac{x-x^{\prime}}{h}\xi}a(h,x,\xi)\chi\left(\frac{x-x^{\prime}}{h}\right)\mathrm{d}\xi,
$$

where 𝜒 ∈ 𝒞c∞((−2, 2)<sup>𝑛</sup>) equals 1 on [−1, 1]<sup>𝑛</sup>;thecutoff 𝜒 localizes 𝑥, 𝑥<sup>′</sup> toessentially
the same unit cell 𝑈<sub>ℎ,𝛼</sub>. (The space of uniform ps.d.o.s is the space of all operators
whicharethesumofsuchquantizations,pulledbackusingthecharts 𝜙<sub>ℎ,𝛼</sub>,ofsymbols
𝑎<sub>𝛼</sub> withuniformboundsin 𝛼,plusaresidualoperator. Inthepresentsetting,residual
operatorsarethosewhichareuniformly(in ℎ)boundedasmaps 𝐻<sub>ℎ</sub><sup>−𝑁</sup>(ℝ<sup>𝑛</sup>) → 𝐻<sub>ℎ</sub><sup>𝑁</sup>(ℝ<sup>𝑛</sup>)
forevery 𝑁; here ‖𝑢‖<sub>𝐻</sub>𝑠(ℝ𝑛)≔ ‖⟨ℎ𝐷⟩<sup>𝑠</sup>𝑢‖<sub>𝐿</sub>2(ℝ𝑛<sub>)</sub>.) Considerthesimplestcaseofmultiℎ
plication operators, so 𝑎 = 𝑎(ℎ, 𝑥): then the function 𝑎 on (0, 1]<sub>ℎ</sub> × ℝ<sub>𝑥</sub><sup>𝑛</sup> is uniformly
smoothwithrespecttothis *parameterized* boundedgeometrystructureifandonlyif
it is uniformly bounded upon applying any number of vector fields (𝜙<sub>ℎ,𝛼</sub>)<sup>∗</sup>𝜕<sub>𝑥</sub> ∼ ℎ𝜕<sub>𝑥</sub>;
thus, 𝑎 isallowedtooscillateonspatialscales ∼ ℎ.

$$
\chi\in\mathcal{C}_{\mathfrak{c}}^{\infty}((-2,2)^{n})
$$

$$
[ - 1, 1 ] ^ {n};
$$

$$
\chi
$$

$$
x, x ^ {\prime}
$$

$$
U _ {h, \alpha}
$$

$$
\phi_ {h, \alpha}
$$

$$
a_{\alpha}
$$

$$
H _ {h} ^ {- N} \left(\mathbb {R} ^ {n}\right)\rightarrow H _ {h} ^ {N} \left(\mathbb {R} ^ {n}\right)
$$

$$
\| u \| _ {H _ {h} ^ {S} \left(\mathbb {R} ^ {n}\right)} := \| \langle h D \rangle^ {s} u \| _ {L ^ {2} \left(\mathbb {R} ^ {n}\right)}.)
$$

$$
a = a (h, x)
$$

$$
(0, 1] _ {h} \times \mathbb {R} _ {x} ^ {n}
$$

$$
(\phi_{h,\alpha})^{*}\partial_{x}\sim h\partial_{x};
$$

Typicalsemiclassicaloperators(suchas 𝐿<sub>ℎ</sub> above)howeverhavecoefficientswhich
are smooth in 𝑥 uniformly as ℎ → 0. Put differently, the coefficients are essentially
constant on *increasingly large cubes,* i.e., unions of an increasingly large number ∼
ℎ<sup>−1</sup> × ⋯ × ℎ<sup>−1</sup> = ℎ<sup>−𝑛</sup> ofunitcells 𝑈<sub>ℎ,𝛼</sub>. Thisstrongerregularityisresponsibleforthe
crucialfactthatsemiclassicalps.d.o.sdefinedby(1.9)haveaprincipalsymbolwhich
iswell-definedmodulosymbols *withextradecay* as ℎ → 0 [Zwo12,§9.3.3].

$$
L_{h}
$$

$$
h\to0
$$

$$
h ^ {- 1} \times \dots \times h ^ {- 1} = h ^ {- n}
$$

$$
U _ {h, \alpha}
$$

1.4. **Scaledboundedgeometrystructures;mainresult.** Inthispaper,wewillrectifytheshortcomingsoftheboundedgeometryapproachviatheintroductionof *(parameterized)scaledboundedgeometrystructures.* Werecoverallthosepseudodifferentialalgebras<sup>4</sup> onmanifoldswithcorners(possiblyallowingforparameterdependence)
whicharecharacterizedviaSchwartzkernelsonresolveddoublespaces,includingthe
associatedsharpprincipalsymbolmaps. Moreprecisely,werecoverthe‘fairlysmall’
subalgebras consisting of operators whose Schwartz kernels are supported in appropriate (not necessarily collar) neighborhoods of the lifted diagonal, and which have
(atbest)conormalcoefficients<sup>5</sup> downtotheboundaryatinfinity. Inparticular,byusing our general construction, it becomes obsolete to define double and triple spaces
[Mel90, Mel96] for the purpose of constructing novel ps.d.o. algebras—provided one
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

<sup>4</sup>Atleastallthoseknowntotheauthor!

<sup>5</sup>By the regularity of ‘coefficients’ of a ps.d.o. on ℝ<sup>𝑛</sup>, we mean the 𝑥-regularity, as |𝑥| → ∞, of its full
symbol 𝑎(𝑥, 𝜉). See(1.6)andtheexamplearound(1.7).

$$
| x | \rightarrow \infty ,
$$

$$
a (x, \xi)
$$ thenarisesfromcoordinatevectorfieldswhosecomponents(intheunitcellsof 𝔅)are
rescaledbyamountsin (0, 1] (i.e.,shrunk)andthenmultipliedbycoefficientswhich
are 𝔅-uniformlysmooth.

Moreover,whileintheexamplesof§1.3 thecoefficientsofnaturallyarisingoperatorsareessentiallyconstantoncubeswhosesizeincreasesbythesameamountinall
directions(as |𝑥| → ∞ or ℎ → 0),itisimportanttoallowformoregeneralanisotropic
scalings(see§1.4.3 foranexample). Wethusarriveatthefollowingnotion.

$$
| x | \rightarrow \infty
$$

$$
h \rightarrow 0)
$$

**Definition 1.4** (Scaled bounded geometry structure). Let 𝑀 be a smooth 𝑛-dimensional manifold. Then a *scaled bounded geometry structure* (*scaled b.g. structure* for
short)on 𝑀 isaset 𝔅×= {(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>, 𝜌<sub>𝛼</sub>) ∶ 𝛼 ∈ 𝒜} suchthat 𝔅 = {(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>) ∶ 𝛼 ∈ 𝒜} isa
b.g.structureon 𝑀 (calledtheunderlyingb.g.structure)and 𝜌<sub>𝛼</sub> = (𝜌<sub>𝛼,𝑖</sub>)𝑖=1,. . .,𝑛∈ (0, 1]<sup>𝑛</sup>
foreach 𝛼 ∈ 𝒜,withthepropertythatthereexistconstants 𝐶<sub>𝛾</sub> < ∞ for 𝛾 ∈ ℕ<sub>0</sub><sup>𝑛</sup> such
thatforall 𝛼, 𝛽,

$$
\mathfrak {B} _ {\times} = \left\{\left(U _ {\alpha}, \phi_ {\alpha}, \rho_ {\alpha}\right): \alpha \in \mathcal {A} \right\}
$$

$$
\mathfrak {B} = \left\{\left(U _ {\alpha}, \phi_ {\alpha}\right): \alpha \in \mathcal {A} \right\}
$$

$$
\rho_ {\alpha} = \left(\rho_ {\alpha , i}\right) _ {i = 1, \dots , n} \in (0, 1 ] ^ {n}
$$

$$
\alpha \in \mathcal {A}
$$

$$
C _ {\gamma} <
$$

$$
\gamma \in \mathbb {N} _ {0} ^ {n}
$$

(1.11)

$$
\alpha,\beta,
$$

$$
|\partial^{\gamma}(\rho_{\alpha,i}\partial_{i}\tau_{\beta\alpha}^{j}(x))|\leq C_{\gamma}\rho_{\beta,j}\qquad\forall x\in\phi_{\alpha}(U_{\alpha}\cap U_{\beta}),\quad i,j=1,\dots,n,\quad\gamma\in\mathbb{N}_{0}^{n}.
$$

Herewerecall 𝜏<sub>𝛽𝛼</sub> = 𝜙<sub>𝛽</sub> ∘ 𝜙<sup>−1</sup><sub>𝛼</sub>

. (Wecall {𝜌<sub>𝛼</sub>} a scaling.) Given 𝔅×,wefurtherdefine<sup>6</sup>:

$$
\tau_{\beta\alpha}=\phi_{\beta}\circ\phi_{\alpha}^{-1}
$$

$$
\mathfrak{B}_{\times}
$$

$$
\{\rho_ {\alpha} \}
$$

(1) 𝜌<sub>𝛼</sub>̄ ≔ max1≤𝑖≤𝑛𝜌<sub>𝛼,𝑖</sub>;

$$
\bar {\rho} _ {\alpha} := \max _ {1 \leq i \leq n} \rho_ {\alpha , i};
$$

(2) the *coefficientLiealgebra*

∞
𝒲 ≔ 𝒞<sub>uni,𝔅</sub>(𝑀; 𝑇𝑀);

$$
\mathcal {W} := \mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M; T M)
$$

(3) *theoperatorLiealgebra*

𝒱 ⊂ 𝒲 consistingofall 𝑉 ∈ 𝒲 suchthat,uponwriting

$$
\mathcal {V} \subset \mathcal {W}
$$

$$
V \in \mathcal {W}
$$

(1.12)

$$
\left(\phi_ {\alpha}\right) _ {*} V = \sum_ {i = 1} ^ {n} V _ {\alpha} ^ {i} \rho_ {\alpha , i} \partial_ {i}, \quad V _ {\alpha} ^ {1}, \dots , V _ {\alpha} ^ {n} \in \mathcal {C} ^ {\infty} ((- 2, 2) ^ {n}),
$$

thefunctions 𝑉<sub>𝛼1</sub>,..., 𝑉<sub>𝛼𝑛</sub>

areuniformlyboundedwithallderivatives;

$$
V_{\alpha}^{1},\ldots,V_{\alpha}^{n}
$$

$$
\mathcal{V}'
$$

(4) the *largeoperatorLiealgebra*
suchthatthecomponents 𝑉
value,andsoarethederivatives (𝜌

𝒱<sup>′</sup> consistingofallsmoothvectorfields 𝑉 on 𝑀
<sub>𝛼𝑖</sub> in(1.12)areuniformly(in 𝛼)boundedinabsolute
<sub>𝛼,1</sub>𝜕<sub>1</sub>)<sup>𝛾</sup>1⋯ (𝜌<sub>𝛼,𝑛</sub>𝜕<sub>𝑛</sub>)<sup>𝛾</sup><sup>𝑛</sup>𝑉<sub>𝛼𝑖</sub> forevery 𝛾 ∈ ℕ<sub>0</sub><sup>𝑛</sup>.

$$
V_{\alpha}^{i}
$$

$$
(\rho_{\alpha,1}\partial_{1})^{\gamma_{1}}\cdots(\rho_{\alpha,n}\partial_{n})^{\gamma_{n}}V_{\alpha}^{i}
$$

$$
\gamma\in\mathbb{N}_0^n
$$

Boundedgeometrystructuresariseasthespecialcasewhenall 𝜌<sub>𝛼,𝑖</sub> areequalto 1
(or bounded away from 0): then 𝒱<sup>′</sup> =𝒱=𝒲. The crucial condition (1.11) means
that the vector fields 𝜌<sub>𝛼,𝑖</sub>𝜕<sub>𝑖</sub> push forward under 𝜏<sub>𝛽𝛼</sub> to linear combinations of 𝜌<sub>𝛽,𝑗</sub>𝜕<sub>𝑗</sub>
with uniformly bounded (with all derivatives) coefficients. Thus, (1.11) is precisely
the condition which ensures that (1.12) is compatible across distinguished charts. A
geometricinterpretationof (1.11)for 𝛾 = (0, . . . , 0) isthatthetransitionfunctions 𝜏<sub>𝛽𝛼</sub>
map 𝜌<sub>𝛼</sub>-cuboids(i.e.,cuboidswithsidelengths 𝜌<sub>𝛼,𝑖</sub> inthe 𝑥<sup>𝑖</sup>-direction)intosetswhich
contain a 𝐶<sup>−1</sup>𝜌<sub>𝛽</sub>-cuboid and are contained in a 𝐶𝜌<sub>𝛽</sub>-cuboid where 𝐶 = 𝐶(0,. . .,0)is
independentof 𝛼, 𝛽.

$$
\rho_ {\alpha , i}
$$

$$
\mathcal{V}'=\mathcal{V}=\mathcal{W}
$$

$$
\rho_ {\alpha , i} \partial_ {i}
$$

$$
\tau_ {\beta \alpha}
$$

$$
\rho_ {\beta , j} \partial_ {j}
$$

$$
\gamma = (0, \dots , 0)
$$

$$
\tau_{\beta\alpha}
$$

$$
\rho_ {\alpha}
$$

$$
\rho_{\alpha,i}
$$

$$
x^{i}.
$$

$$
C ^ {- 1} \rho_ {\beta}
$$

$$
C\;=\;C_{(0,\cdots,0)}
$$

$$
C \rho_ {\beta}
$$

$$
\alpha,\beta
$$

∞
Note that the space 𝒞<sub>uni,𝔅</sub>(𝑀) of 𝔅-uniformly smooth functions consists precisely
of those functions which remain uniformly bounded upon application of any finite
numberofelementsof 𝒲. Wemaythusalsocallsuchfunctions 𝒲-regular;theyvary
slowly in that they are approximately constant on the ‘large’ 𝔅-unit cells (which we
shall also refer to as unit cells for 𝒲). Concerning 𝒱<sup>′</sup>, we show in Proposition 3.3
that 𝔅 and the scaling give rise to a b.g. structure 𝜌𝔅 whose unit cells are obtained
𝑛
fromthe 𝔅-unitcells 𝑈<sub>𝛼</sub> viasubdivisioninto ∼ ∏ 𝜌<sub>𝛼,𝑖</sub><sup>−1</sup> many 𝜌<sub>𝛼</sub>-cuboids; werefer
𝑖=1
tothesesmallcuboidsasunitcellsfor 𝒱<sup>′</sup>. Notethatthespacesof 𝒱<sup>′</sup>-regularfunctions
and 𝒱-regularfunctionscoincide: afterall, in 𝔅-unitcells, elementsof 𝒱 and 𝒱<sup>′</sup> are

$$
\mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M)
$$

$$
\mathcal{V}'
$$

$$
\rho\mathfrak{B}
$$

$$
U_{\alpha}
$$

$$
\sim \prod_ {i = 1} ^ {n} \rho_ {\alpha , i} ^ {- 1}
$$

$$
\rho_ {\alpha}
$$

$$
\mathcal{V}'
$$

$$
\mathcal{V}'.
$$

$$
\mathcal{V}'
$$

<sup>6</sup>That 𝒲, 𝒱, 𝒱<sup>′</sup>areindeedLiealgebras,astheirnameindicates,isshownin§3.1.

$$
w, v, v ^ {\prime}
$$

---

ρ<sub>α,1</sub>
U<sub>α</sub>
ρ<sub>α,2</sub>
U<sub>β</sub>

Figure1.3. Ontheleft: theparts 𝜙<sup>−1</sup><sub>𝛽</sub> ((−1, 1)<sup>𝑛</sup>) offourunitcells 𝑈<sub>𝛽</sub>
for 𝒲 aredrawninred. Thesmallercuboidsofsidelengths 𝜌<sub>𝛼,𝑖</sub> are
1
drawninblue; inthisexample 𝜌<sub>𝛼,1</sub> = and 𝜌<sub>𝛼,2</sub> = <sub>2</sub><sup>1</sup>. Ontheright:
4
thetopleftunitcellfor 𝒲 fromtheleft,nowdrawnrescaledsothat
thelittlecuboids(i.e.,theunitcellsfor 𝒱<sup>′</sup>)appearasunitsquares.

$$
\phi_ {\beta} ^ {- 1} \left((- 1, 1) ^ {n}\right)
$$

$$
U_{\beta}
$$

$$
\rho_{\alpha,i}
$$

$$
\rho_ {\alpha , 1} = \frac {1}{4}
$$

$$
\rho_ {\alpha , 2} = \frac {1}{2}
$$

bothbuiltoutoftherescaledvectorfields 𝜌<sub>𝛼,𝑖</sub>𝜕<sub>𝑖</sub>. Thecrucialdifferencebetween 𝒱 and
𝒱<sup>′</sup> ⊃ 𝒱 isthattheconditionsonthecoefficients 𝑉<sub>𝛼𝑖</sub> in(1.12)capturethe 𝒲-regularity
ofthecoefficientsofavectorfieldin 𝒱 whenexpressedrelativetotherescaledcoordinatederivatives 𝜌<sub>𝛼,𝑖</sub>𝜕<sub>𝑖</sub>,ratherthanmerelythe 𝒱<sup>′</sup>-regularityrequiredinpart (4). See
Figure 1.3.

$$
\rho_ {\alpha , i} \partial_ {i}
$$

$$
\mathcal {V} ^ {\prime} \supset \mathcal {V}
$$

$$
V_{\alpha}^{i}
$$

$$
\rho_ {\alpha , i} \partial_ {i}
$$

$$
\mathcal{V}'.
$$

Wedenoteby

$$
\mathrm{Diff}_{\mathcal{V}}^{m}(M)
$$

the space of finite sums of up to 𝑚-fold compositions of elements of 𝒱; 0-fold com-
∞
positions are defined to be multiplication operators by elements of 𝒞<sub>uni,𝔅</sub>(𝑀). One
mayregard Diff<sub>𝒱</sub>(ℝ<sup>𝑛</sup>) = ⨁ Diff<sup>𝑚</sup><sub>𝒱</sub> (𝑀) asmakingrigorousthenotionofaspaceof
𝑚∈ℕ0
𝒱<sup>′</sup>-differential operators with 𝒲-regular coefficients; see for example the discussion
following(1.18).

$$
\mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M)
$$

$$
\operatorname {D i f f} _ {\nu} \left(\mathbb {R} ^ {n}\right) = \bigoplus_ {m \in \mathbb {N} _ {0}} \operatorname {D i f f} _ {\nu} ^ {m} (M)
$$

Moregenerally,wecandefinespacesofweightedoperators. Therelevantweights
will, in each unit cell for 𝒲, be powers of 𝜌<sub>𝛼</sub>̄. Intuitively, it is simpler to think of
powersofasinglescalingweight𝜌 ∈ 𝒞̄<sup>∞</sup> (𝑀) (definedupto 𝔅-uniformfactorswhichare
boundedawayfrom 0),with 𝜌 ∼̄ 𝜌<sub>𝛼</sub>̄ on 𝑈<sub>𝛼</sub>. (See§3.3 forprecisedefinitions.) Elements
of 𝜌<sup>−𝑙</sup>̄ Diff<sup>𝑚</sup><sub>𝒱</sub> (𝑀) arethenoftheform 𝜌<sup>−𝑙</sup>̄ 𝑃<sub>0</sub> where 𝑃<sub>0</sub> ∈ Diff<sup>𝑚</sup><sub>𝒱</sub> (𝑀). Theprecisedefinition
isasfollows:

$$
\bar {\rho} _ {\alpha}
$$

$$
\bar {\rho} \in \mathcal {C} ^ {\infty} (M)
$$

$$
\bar{\rho}\sim\bar{\rho}_{\alpha}
$$

$$
U_{\alpha}
$$

$$
\bar {\rho} ^ {- l} \operatorname {D i f f} _ {\mathcal {V}} ^ {m} (M)
$$

$$
\bar {\rho} ^ {- l} P _ {0}
$$

$$
P _ {0} \in \operatorname {D i f f} _ {\mathcal {V}} ^ {m} (M)
$$

$$
P \in \bar {\rho} ^ {- l} \operatorname {D i f f} _ {\nu} ^ {m} (M) \text {i f a n d o n l y i f} (\phi_ {\alpha}) _ {*} P = \sum_ {| \gamma | \leq m} p _ {\alpha \gamma} (x) \left(\rho_ {\alpha , 1} \partial x ^ {1}\right) ^ {\gamma_ {1}} \dots \left(\rho_ {\alpha , n} \partial x ^ {n}\right) ^ {\gamma_ {n}}
$$

∞
wheretheweightedcoefficients (𝜌<sub>𝛼</sub>̄)<sup>−𝑙</sup>𝑝<sub>𝛼𝛾</sub> areuniformlyboundedin 𝒞.

$$
\left(\bar {\rho} _ {\alpha}\right) ^ {- l} p _ {\alpha \gamma}
$$

$$
\mathcal{C}^{\infty}
$$

Todescribeprincipalsymbolsof 𝒱-operators,wedefine 𝜌<sup>−𝑙</sup>̄ 𝑆<sup>𝑚</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>𝑀) for 𝑙, 𝑚 ∈ ℝ
∞
toconsistofallsmoothfunctions 𝑝 ∈ 𝒞 (𝑇<sup>∗</sup>𝑀) withthefollowingproperty: forthe
localcoordinaterepresentations

$$
\bar{\rho}^{-l}S^{m}(^{v}T^{*}M)
$$

$$
l, m \in \mathbb {R}
$$

$$
p\in\mathcal{C}^{\infty}(T^*M)
$$

$$
p_{\alpha}:(-2,2)^{n}\times\mathbb{R}^{n}\ni(x,\xi)\mapsto p\left(x,\sum_{i=1}^{n}\xi_{i}\frac{\mathrm{d}x^{i}}{\rho_{\alpha,i}}\right),
$$

−𝑚+|𝛾|
thesymbolseminorms 𝜌<sup>𝑙𝛼</sup>̄sup<sub>𝑥,𝜉</sub>(⟨𝜉⟩ |𝜕<sub>𝑥</sub><sup>𝛽</sup>𝜕<sub>𝜉</sub><sup>𝛾</sup>𝑝<sub>𝛼</sub>|) are,foreach 𝛽, 𝛾 ∈ ℕ<sub>0</sub><sup>𝑛</sup>,uniformly
boundedin 𝛼. Wewrite 𝜌<sup>−𝑙</sup>̄ 𝑃<sup>𝑚</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>𝑀) ⊂ 𝜌<sup>−𝑙</sup>̄ 𝑆<sup>𝑚</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>𝑀) forthesubspaceofsymbols
whichoneachfiberof 𝑇<sup>∗</sup>𝑀 arepolynomialsofdegree 𝑚.

$$
\bar {\rho} _ {\alpha} ^ {l} \sup _ {x, \xi} \left(\langle \xi \rangle^ {- m + | \gamma |} \mid \partial_ {x} ^ {\beta} \partial_ {\xi} ^ {\gamma} p _ {\alpha} |\right)
$$

$$
\beta , \gamma \in \mathbb {N} _ {0} ^ {n}
$$

$$
\bar{\rho}^{-l}P^{m}\left(^{v}T^{*}M\right)\subset\bar{\rho}^{-l}S^{m}\left(^{v}T^{*}M\right)
$$

---

**Theorem 1.5** (Main result, rough and abridged version)
*surjectiveprincipalsymbolmap*

**.** *There exists a well-defined*

$$
\sigma_{\mathcal{V}}^{m}:\mathrm{Diff}_{\mathcal{V}}^{m}(M)\rightarrow P^{m}(^{\mathcal{V}}T^{*}M)/\bar{\rho}P^{m-1}(^{\mathcal{V}}T^{*}M),
$$

withkernel 𝜌 Diff̄<sup>𝑚−1</sup><sub>𝒱</sub> (𝑀),similarlyforweightedoperators. Thismapismultiplicativein
*thesensethat*

$$
\bar {\rho} \operatorname {D i f f} _ {\mathcal {V}} ^ {m - 1} (M)
$$

$$
\begin{array}{r l r}{\sigma_{\mathcal{V}}^{m_{1}+m_{2}}(A_{1}\circ A_{2})=\sigma_{\mathcal{V}}^{m_{1}}(A_{1})\cdot\sigma_{\mathcal{V}}^{m_{2}}(A_{2}),}&{{}}&{A_{j}\in\mathrm{Diff}_{\mathcal{V}}^{m_{j}}(M),\;j=1,2.}\end{array}
$$

*Moreover,thereexistsaspace*

$$
\Psi_ {\mathcal {V}} ^ {m} (M) \supset \operatorname {D i f f} _ {\mathcal {V}} ^ {m} (M)
$$

*ofpseudodifferentialoperators‘microlocalizing’
cipalsymbolmap*

Diff<sup>𝑚</sup><sub>𝒱</sub> (𝑀),togetherwithasurjectiveprin-

$$
\operatorname {D i f f} _ {\mathcal {V}} ^ {m} (M)
$$

(1.13)

$$
\sigma_{\mathcal{V}}^{m}:\Psi_{\mathcal{V}}^{m}(M)\rightarrow S^{m}(^{\mathcal{V}}T^{*}M)/\bar{\rho}S^{m-1}(^{\mathcal{V}}T^{*}M)
$$

withkernel 𝜌Ψ̄𝒱<sup>𝑚−1</sup>(𝑀),andaquantizationmap

$$
\bar{\rho}\Psi_{\mathcal{V}}^{m-1}(M)
$$

$$
\mathrm {O p} _ {\nu}: S ^ {m} \left(^ {\nu} T ^ {*} M\right)\rightarrow \Psi_ {\nu} ^ {m} (M)
$$

*whichmaps1totheidentityoperatorandwhichissurjectivemoduloaspace𝜌<sup>∞</sup>̄Ψ𝒱<sup>−∞</sup>* (𝑀)
*ofresidualoperators;similarlyforweightedoperatorsandsymbols. Thespace* Ψ𝒱 (𝑀) =
⋃ Ψ𝒱<sup>𝑚</sup>(𝑀) isagradedalgebraundercomposition, andtheprincipalsymbolmapis
𝑚∈ℝ
multiplicative; this generalizes also to ⋃ 𝜌<sup>−𝑙</sup>̄ Ψ𝒱<sup>𝑚</sup>(𝑀). The principal symbol of the
𝑚,𝑙∈ℝ
*commutatoroftwooperatorsisgivenbythePoissonbracketoftheirprincipalsymbols.*

$$
\bar {\rho} ^ {\infty} \Psi_ {\mathcal {V}} ^ {- \infty} (M)
$$

$$
\Psi_ {\mathcal {V}} (M) =
\bigcup_{m\in\mathbb{R}}\Psi_{\mathcal{V}}^m(M)
$$

$$
\bigcup_ {m, l \in \mathbb {R}} \bar {\rho} ^ {- l} \Psi_ {\mathcal {V}} ^ {m} (M)
$$

SeeTheorem 3.10 forthecaseofdifferentialoperators,andDefinition 3.44 (basedon
Definitions 3.31 and 3.34)forthedefinitionof Ψ𝒱<sup>𝑚</sup>(𝑀) (andweightedversions 𝑤Ψ𝒱<sup>𝑚</sup>(𝑀)
thereof) and the principal symbol map. The algebra and symbolic properties of
(weighted versions of) Ψ𝒱 (𝑀) are the content of Theorem 3.52. We define <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀 as
avectorbundle *withdistinguishedtrivializations* inDefinition 3.7; itisisomorphicto
𝑇<sup>∗</sup>𝑀 asasmoothvectorbundle(but,forgeneralscalings,notinthecategoryofvector
bundlesofboundedgeometry). Furthermore,

$$
\Psi_{\mathcal{V}}^{m}(M)
$$

$$
w \Psi_ {\mathcal {V}} ^ {m} (M)
$$

$$
\Psi_{\mathcal{V}}(M)
$$

$$
^ {\mathcal {V}} T ^ {*} M
$$

$$
T ^ {*} M
$$

(1) wedefineassociatedscalesof *weighted* 𝒱-*Sobolevspaces* (Definition 3.14)and
provetheboundednessof 𝒱-ps.d.o.sbetweenthem(Theorem 3.45);

$$
\mathcal {V} - \mathrm {p s}. \mathrm {d}. \mathrm {o}.
$$

(2) weprovetheFredholmpropertyofellipticoperatorswhen 𝒱 is *fullysymbolic,*
which means that 𝜌<sub>𝛼</sub>̄ tends to 0 as 𝛼 leaves every finite subset of 𝒜, i.e., as
𝑈<sub>𝛼</sub> leaves every compact subset of 𝑀 (see Definition 3.27). This implies that
the principal symbol controls the mapping properties of an elliptic 𝒱-ps.d.o.
modulocompacterrors(seeTheorem 3.21 fortherelevantRellichcompactness
theorem);

$$
\bar{\rho}_{\alpha}
$$

$$
\alpha
$$

$$
U _ {\alpha}
$$

(3) weintroducethe 𝒱-*wavefrontset* (Definition 3.55);

(4) foroperatorsactingonsectionsof(𝔅-*)uniformvectorbundles,seeRemarks* 3.13
and 3.47;

(5) wedefinealocallyconvextopologyon Ψ𝒱<sup>𝑚</sup>(𝑀) anditsweightedversionssuch
that Op<sub>𝒱</sub> iscontinuous,compositionof 𝒱-ps.d.o.sisacontinuousbilinearoperation, and operator norms on weighted Sobolev spaces are bounded by
Ψ𝒱<sup>𝑚</sup>(𝑀)-seminorms;seeRemark 3.48.

$$
\Psi_ {\mathcal {V}} ^ {m} (M)
$$

$$
\mathrm {O p} _ {\nu}
$$

$$
\Psi_ {\mathcal {V}} ^ {m} (M)
$$

---

*Remark* 1.6(Liealgebrapropertiesof 𝒱). Wehave

(1.14)

$$
\left[\mathcal{V},\mathcal{V}\right]\subseteq\bar{\rho}\mathcal{V},
$$

which is typically stronger than the Lie algebra property [𝒱, 𝒱] ⊆ 𝒱. Indeed, (1.14)
followsfromalocalcoordinatecomputationusing(1.12). Thus,Theorem 1.5 justifies,
inconsiderablegenerality,theheuristicthatimprovedcommutationpropertiesofthe
Liealgebra 𝒱 implytheexistenceofanimprovedprincipalsymbol(1.13)fortheassociatedpseudodifferentialcalculus. Noteherethatfor 𝑃 ∈ Ψ𝒱<sup>𝑚</sup>(𝑀),theimageof σ<sub>𝒱</sub><sup>𝑚</sup>(𝑃)
inthequotient
(𝑆<sup>𝑚</sup>/𝜌𝑆̄<sup>𝑚−1</sup>) / (𝑆<sup>𝑚−1</sup>/𝜌𝑆̄<sup>𝑚−1</sup>) = 𝑆<sup>𝑚</sup>/𝑆<sup>𝑚−1</sup>

$$
[ \mathcal {V}, \mathcal {V} ] \subseteq \mathcal {V}.
$$

$$
P \in \Psi_ {\mathcal {V}} ^ {m} (M)
$$

$$
\sigma_{\mathcal{V}}^{m}(P)
$$

$$
\left(S^{m}/\bar{\rho}S^{m-1}\right)/\left(S^{m-1}/\bar{\rho}S^{m-1}\right)=S^{m}/S^{m-1}
$$

isthe‘standard’principalsymbolof 𝑃 (whichistheonlyoneavailableinthebounded
geometrysetting);itcaptures 𝑃 modulo Ψ𝒱<sup>𝑚−1</sup>(𝑀),unliketherefinedprincipalsymbol
whichcaptures 𝑃 modulo 𝜌Ψ̄𝒱<sup>𝑚−1</sup>(𝑀).

$$
\Psi_ {\mathcal {V}} ^ {m - 1} (M)
$$

$$
\bar {\rho} \Psi_ {\mathcal {V}} ^ {m - 1} (M)
$$

Roughlyspeaking,elementsof Ψ𝒱<sup>𝑚</sup>(𝑀) aredefinedassumsover 𝛼 ∈ 𝒜 ofquantizationsinlocalchartswhichareoftheform Op<sub>𝛼</sub>(𝑎<sub>𝛼</sub>) = 𝑎<sub>𝛼</sub>(𝑥<sup>1</sup>, . . . , 𝑥<sup>𝑛</sup>, 𝜌<sub>𝛼,1</sub>𝐷<sub>1</sub>, . . . , 𝜌<sub>𝛼,𝑛</sub>𝐷<sub>𝑛</sub>)
forsymbols 𝑎<sub>𝛼</sub> = 𝑎<sub>𝛼</sub>(𝑥, 𝜉) whichareuniformlyboundedinstandardsymbolclasseson
ℝ<sup>𝑛</sup>;thatis,

$$
\Psi_ {\mathcal {V}} ^ {m} (M)
$$

$$
\alpha\in\mathcal{A}
$$

$$
\mathrm{Op}_{\alpha}(a_{\alpha})=a_{\alpha}(x^{1},\ldots,x^{n},\rho_{\alpha,1}D_{1},\ldots,\rho_{\alpha,n}D_{n})
$$

$$
a _ {\alpha} = a _ {\alpha} (x, \xi)
$$

$$
\mathbb{R}^n;
$$

$$
\left(\operatorname {O p} _ {\alpha} \left(a _ {\alpha}\right) u\right) (x) = (2 \pi) ^ {- n} \int_ {\mathbb {R} ^ {n} \times \mathbb {R} ^ {n}} \exp \left(i \sum_ {j = 1} ^ {n} \left(x ^ {j} - x ^ {\prime j}\right) \frac {\xi_ {j}}{\rho_ {\alpha , j}}\right) a _ {\alpha} (x, \xi) u \left(x ^ {\prime}\right) \mathrm {d} \xi \frac {\mathrm {d} x ^ {\prime 1}}{\rho_ {\alpha , 1}} \dots \frac {\mathrm {d} x ^ {\prime n}}{\rho_ {\alpha , n}}
$$

(omittingcutoffsin 𝑥 − 𝑥<sup>′</sup> forbrevityhere). Suitable residualoperators mustbeadded
tocapturetheoff-diagonalbehaviorof 𝒱-ps.d.o.s. Thedefinitionofaworkableclassof
residualoperatorsturnsouttobesomewhatsubtle:wecharacterizethemthroughtheir
mapping properties (𝒱-smoothing, weight-improving, but 𝒲-regularity-preserving)
ratherthanthroughtheirSchwartzkernels.

$$
x - x ^ {\prime}
$$

*Remark* 1.7(Boundedgeometryps.d.o.s). Thesimplestexampleofascaledb.g.structureisgivenbyab.g.structuretogetherwiththescalings 𝜌<sub>𝛼,𝑖</sub> = 1 forall 𝛼, 𝑖. Inthis
case,Theorem 1.5 recoverstheusualpropertiesofboundedgeometry(pseudo)differentialoperators[Shu92].

$$
\rho_ {\alpha , i} = 1
$$

*Remark* 1.8(Mixed 𝒱-𝒲-Sobolevspaces). ItmayhappenthatsolutionsofaPDE 𝑃𝑢 =
𝑓, where 𝑃 is a 𝒱-differential operator, have stronger regularity than what is immediately accessible using 𝒱-tools, namely regularity with respect to applications of elements of 𝒲 ⊋ 𝒱. Examples include the regularity at infinity of (Δ − 𝜆<sup>2</sup>)<sup>−1</sup>𝑓 on
asymptoticallyEuclideanspaces[Mel94, §12]oronasymptoticallyhyperbolicspaces
[GZ03, Zwo16](forcompactlysupported 𝑓,say),andtheregularityofwavesonasymptoticallydeSitter[Vas10],anti-deSitter[Vas12],andasymptoticallyflatandasymptoticallystationaryspacetimes[Hin23a]. Insuchinstances,itcanbeofinteresttobeable
towork 𝒱-microlocallybutonfunctionspaceswhichencodeadditionalintegerorder
𝒲-regularity. Suchmixedfunctionspaces 𝐻𝒱;𝒲 arediscussedinthepresentgeneral<sup>(𝑠;𝑘)</sup>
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
(\Delta - \lambda^ {2}) ^ {- 1} f
$$

$$
\mathcal {V} \supsetneq \mathcal {M}
$$

$$
H _ {\mathcal {V}; \mathcal {W}} ^ {(s; k)}
$$

---

*Remark* 1.9 (Microlocalization locus). Defining a suitable notion of elliptic sets and
(operator)wavefrontsets,andmoregenerallythelocus 𝔐 ofmicrolocalizationwhich
captures where the 𝒱-algebra is commutative to leading order, is rather delicate; for
example,ifin(1.13)theweight 𝜌̄ hasinfimumequalto 0,thenthe 𝒱-algebraiscommutativetoleadingorderat‘𝜌 = 0̄.’ Whileonecaneasilymakesenseofthisifacompactification of 𝑀 (or more precisely <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀) to a reasonable space, e.g., a manifold
withcorners, is specified(inwhich case {𝜌̄ = 0} maybeaboundary hypersurfaceor
a union of such), there typically exist many such compactifications. See §3.8. In ordertoavoidrequiringarbitrarychoices,wetakeanabstractapproachandworkwitha
universalcompactificationoftheuniformspace 𝑀 calledthe *uniform* or *Samuelcompactification* [Sam48],definedasthespectrumofthe*-algebraofuniformlycontinuous and bounded functions on 𝑀; this maps onto every other compactification (see
Lemma 2.16). Thenthe *compact* set 𝔐 consistsofpointsintheboundaryoftheuniform compactification of <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀 which lie at fiber infinity and/or where 𝜌̄ = 0; see
Definition 3.25. The compactness of 𝔐 is conceptually crucial, as local control of a
distributionneareachpointin 𝔐 automaticallygivesuniformcontrolmodulodistributionswithhigherregularityandmoredecay; see, e.g., Proposition 3.56(1). —The
pricetopayforworkingwithauniversalcompactificationisthat 𝔐 doesnothavean
explicitdescriptionandhasverylargecardinality. (Seealsothediscussionpreceding
Proposition 2.10.) We do not mean for 𝔐 to be used in any application; we only introduceitduetoitsuniversalandconvenienttopologicalproperties. Thereadermay
aswellthinkofaconcretecompactificationof <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀 toamanifoldwithboundaryor
cornersinsteadof 𝔐.

$$
\bar{\rho}
$$

$$
``\bar{\rho}=0.''
$$

$$
^{v}T^{*}M)
$$

$$
\{\bar {\rho} = 0 \}
$$

$$
^{v}T^{*}M
$$

$$
\bar {\rho} = 0;
$$

$$
^{v}T^{*}M
$$

Inordertocaptureparameter-dependentsettings,weintroduce:

**Definition 1.10** (Parameterized scaled bounded geometry structure). Let 𝑀 be a
smooth 𝑛-dimensional manifold, and let 𝑃 be a set. Then a *parameterized scaled
bounded geometry structure* on (𝑀, 𝑃) is a collection {𝔅<sub>𝑝,×</sub>} of scaled bounded geometrystructures 𝔅𝑝,×= {(𝑈<sub>𝛼</sub><sub>𝑝</sub>, 𝜙<sub>𝛼</sub><sub>𝑝</sub>, 𝜌<sub>𝛼</sub><sub>𝑝</sub>) ∶ 𝛼<sub>𝑝</sub> ∈ 𝒜<sub>𝑝</sub>} on 𝑀 foreach 𝑝 ∈ 𝑃 suchthatthe
∞
quantities 𝐴 andthe 𝒞 boundsontransitionfunctionsinDefinition 1.2 aswellasthe
constants 𝐶<sub>𝛾</sub> in (1.11) are uniform also in 𝑝 ∈ 𝑃. We define parameterized bounded
*geometrystructures* analogously.

$$
\{\mathfrak {B} _ {p, \times} \}
$$

$$
\mathfrak{A}_{p,x}=\left\{\left(U_{\alpha_{p}},\phi_{\alpha_{p}},\rho_{\alpha_{p}}\right):\alpha_{p}\in\mathcal{A}_{p}\right\}
$$

$$
p\in P
$$

$$
\mathcal{C}^{\infty}
$$

$$
C_{\gamma}
$$

$$
p \in P
$$

This includes scaled b.g. structures as the special case when 𝑃 is a singleton set.
Furthermore,itincludessemiclassicalboundedgeometrysettingswhen 𝑃 = (0, 1]<sub>ℎ</sub> if
all 𝔅ℎ,×feature the same b.g. structure {(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>)}, and the scalings are 𝜌<sub>𝛼</sub>,𝑖= ℎ for
ℎ
ℎ ∈ (0, 1].

$$
P = (0, 1 ] _ {h}
$$

$$
\left\{\left(U _ {\alpha}, \phi_ {\alpha}\right) \right\}
$$

$$
\mathfrak {B} _ {h, \times}
$$

$$
\rho_ {\alpha_ {h}, i} = h
$$

$$
h \in (0, 1 ]
$$

The generalization of Theorem 1.5 for parameterized scaled b.g. structures, discussedin§3.7,assertstheexistenceofanalgebra Ψ𝒱 (𝑀) of 𝒱-pseudodifferentialoperatorswiththeusualproperties(principalsymbolcalculus,boundednessonweighted
Sobolevspaces). Thekeypointisthatsuchoperatorsare *families*

$$
\Psi_{\mathcal{V}}(M)
$$

$$
\left(A _ {p}\right) _ {p \in P} \in \Psi_ {\mathcal {V}} (M)
$$

ofoperators 𝐴<sub>𝑝</sub> ∈ Ψ𝒱<sub>𝑝</sub>(𝑀) whicharequantizationsofsymbolson <sup>𝒱</sup><sup>𝑝</sup>𝑇<sup>∗</sup>𝑀 obeyinguniform (in the parameter 𝑝 ∈ 𝑃) bounds; here 𝒱<sub>𝑝</sub> is the operator Lie algebra associatedwith 𝔅<sub>𝑝,×</sub>. Similarly,therelevantSobolevspacesare 𝑝-dependentfunctionspaces
(corresponding to the scaled b.g. structure 𝔅<sub>𝑝,×</sub>), and the boundedness of ps.d.o.s is

$$
A _ {p} \in \Psi_ {\mathcal {V} _ {p}} (M)
$$

$$
v _ {p} T ^ {*} M
$$

$$
p\in P)
$$

$$
\mathcal{V}_{p}
$$

$$
\mathfrak {B} _ {p, \times}
$$

$$
\mathfrak {B} _ {p, \times})
$$ understood as *uniform* (in 𝑝) boundedness. In the semiclassical bounded geometry
setting,thisrecoverstoalargeextentthedefinitionofBahuaud–Guenther–Isenberg–
Mazzeo[BGIM22,§4]ofsemiclassicaloperatorsonmanifoldswithboundedgeometry;
themaindifferenceisthatouroperatorsdonotfeatureregularityintheparameter ℎ.

Thefollowingfurthertopicsareaddressedin§4:

(1) §4.1:operatorsandspacescorrespondingtocertainphasespaceweights,which
forexampleallowsustorecoverVasy’ssecondmicrolocalb-scatteringalgebra
[Vas21a];

(2) §4.2: variable regularity (and decay, when inf<sub>𝛼</sub> 𝜌<sub>𝛼</sub>̄ = 0) orders, with important applications in scattering theory on asymptotically conic spaces [Mel94,
Vas18];

$$
\inf _ {\alpha} \bar {\rho} _ {\alpha} = 0)
$$

(3) §4.3: theinteractionofcertaintranslation-invariantscaledb.g.structuresand
the Fourier transform, leading for instance to generalizations of the Mellin
transformonb-Sobolevspaces[Mel93],[Vas13,§3.1]ortheFouriertransform
on3b-Sobolevspaces[Hin23b,§4.4];

∞
(4) §4.4: whenthereexistsasubspaceof 𝒲 whichspans 𝒲 over 𝒞<sub>uni,𝔅</sub>(𝑀) and
which contains 𝒱 as an ideal, one can sharpen the class of 𝒱-ps.d.o.s
slightly. This improvement is important in some applications (see, e.g.,
[Hin24a,§2.5.4]).

$$
\mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M)
$$

1.4.1. *Operators on Euclidean space revisited.* We return to the setting of §1.3.1 and
𝑛
wishtorealizeoperatorssuchas 𝐿 = Δℝ𝑛 + 1 and 𝐿 = ∑ 𝑔<sup>𝑖𝑗</sup>(𝑥)𝐷<sub>𝑥</sub>𝑖 𝐷<sub>𝑥</sub>𝑗 + 1 (inthe
𝑖,𝑗=1
notation of (1.7)) as elements of Diff<sup>2</sup><sub>𝒱</sub>(ℝ<sup>𝑛</sup>) for a suitable scaled b.g. structure which
capturestheslowlyvaryingnatureofthecoefficientsof 𝐿 oneverlargercollectionsof
theunitcells(1.5). Thus,wewanttheelementsof 𝒱 tohaveuniformlyboundedlengths
whenexpressedintermsof 𝜕<sub>𝑥</sub>1,..., 𝜕<sub>𝑥</sub>𝑛,andcoefficientswhichareslowlyvaryingon
sphericalshells 𝑅 < |𝑥| < 2𝑅 for 𝑅 ≥ 1.<sup>7</sup> AsdiscussedpriortoDefinition 1.4,weshall
thusstartwithab.g.structureon ℝ<sup>𝑛</sup> forwhich,roughlyspeaking,unitcellscentered
at points with distance 𝑅 to the origin are cubes with side lengths 𝑅/2 (these being
diffeomorphic to (−2, 2)<sup>𝑛</sup>, unlike the shell {𝑅 < |𝑥| < 2𝑅}); and all scalings will be
equalto 1/𝑅.

$$
L = \Delta_ {\mathbb {R} ^ {n}} + 1
$$

$$
L = \sum_ {i, j = 1} ^ {n} g ^ {i j} (x) D _ {x ^ {i}} D _ {x ^ {j}} + 1
$$

$$
\operatorname {D i f f} _ {\mathcal {V}} ^ {2} \left(\mathbb {R} ^ {n}\right)
$$

$$
\partial_ {x ^ {1}}, \dots , \partial_ {x ^ {n}}
$$

$$
R < | x | < 2 R
$$

$$
R\geq1.^{7}
$$

$$
\mathbb{R}^n
$$

$$
(-2,2)^{n}
$$

$$
\left\{R<|x|<2R\right\}
$$

Thedetailsareasfollows. Wecover ℝ
and,for 𝑗 = 1,..., 𝑛 and 𝑘 ∈ ℕ<sub>0</sub>

<sup>𝑛</sup>
,

bytheset 𝑈<sub>0</sub>

≔ (−4, 4)<sup>𝑛</sup> with 𝜙<sub>0</sub>(𝑥) = 𝑥/2

$$
\mathbb{R}^n
$$

$$
U _ {0} := (- 4, 4) ^ {n}
$$

$$
\phi_ {0} (x) = x / 2
$$

$$
k\in\mathbb{N}_0
$$

$$
U _ {j, k, \pm} := \left\{x \in \mathbb {R} ^ {n}: \pm x ^ {j} \in (2 ^ {k - 2}, 2 ^ {k + 2}), \frac {x ^ {l}}{x ^ {j}} \in (- 4, 4) \forall l \neq j \right\},
$$

(1.15a)

$$
\phi_{j,k,\pm}(x):=\Bigl(\pm2^{-k}x^{j},\frac{x^{1}}{x^{j}},\ldots,\frac{x^{j}}{x^{j}},\ldots,\frac{x^{n}}{x^{j}}\Bigr)\in({\frac{1}{4}},4)_{X^{1}}\times(-4,4)_{(X^{2},\ldots,X^{n})}^{n-1};
$$

here the hat denotes the omission of a term. (The index set for this b.g. structure is
𝒜 = {0} ⊔ ({1, . . . , 𝑛} × ℕ<sub>0</sub> × {+, −}).) Ifwefurthermap (<sub>4</sub><sup>1</sup>, 4),resp. (−4, 4) to (−2, 2) via
𝑧 ↦ <sup>16𝑧−34</sup>,resp. 𝑧 ↦ 𝑧/2 (whichweshallnotdofornotationalsimplicity),weobtain
15
ab.g.structure 𝔅 = {(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>)} on ℝ<sup>𝑛</sup>,andwiththeweights

$$
\mathcal{A}=\{0\}\sqcup(\{1,\ldots,n\}\times\mathbb{N}_0\times\{+,-\}).
$$

$$
(\frac {1}{4}, 4)
$$

$$
z \mapsto \frac {1 6 z - 3 4}{1 5}
$$

$$
\mathfrak {B} = \left\{\left(U _ {\alpha}, \phi_ {\alpha}\right) \right\}
$$

(1.15b)

$$
\mathbb{R}^n
$$

$$
\rho_{0,i}=1,\quad\rho_{\left(j,k,\pm\right),i}=2^{-k}\quad\left(\forall i\right)
$$

(∀ 𝑖)

7 ∞ 𝑛 𝑛
For a smooth function 𝑢 ∈ 𝒞 (ℝ), we mean by this that for every 𝛼 ∈ ℕ<sup>0</sup>, there exists an
𝑅-independent constant 𝐶 < ∞ such that sup |(𝑅𝜕)<sub>𝛼</sub>𝑢| < 𝐶 for all 𝑅 ≥ 1; equivalently,
𝑅≤|𝑥|≤2𝑅 𝑥
sup |⟨𝑥⟩<sup>|𝛼|</sup>𝜕<sup>𝛼</sup>𝑢| < ∞. Notethat(1.7)issimplyaweightedversionofthis.
𝑥∈ℝ𝑛 𝑥

$$
u \in \mathcal {C} ^ {\infty} (\mathbb {R} ^ {n})
$$

$$
\alpha \in \mathbb {N} _ {0} ^ {n},
$$

$$
C < \infty
$$

$$
\sup _ {R \leq | x | \leq 2 R} | (R \partial_ {x}) ^ {\alpha} u | < C
$$

$$
R\ \geq\ 1;
$$

$$
\sup _ {x \in \mathbb {R} ^ {n}} | \langle x \rangle^ {| \alpha |} \partial_ {x} ^ {\alpha} u | < \infty
$$

---

U<sub>1,1,−</sub> U<sub>0</sub> U<sub>1,1,+</sub>

Figure 1.4. Illustration of some unit cells for the b.g. structure(1.15a)aredrawninred. (Nottoscale,anddrawnsoastoavoid
overlaps.) The cuboids of side lengths 𝜌<sub>𝛼,𝑖</sub> contained in them are
drawninblue. Allbluecuboidsarecomparableinsizetoastandard
unitsquare,correspondingtotheoperatorLiealgebrabeingspanned
bystandardcoordinatevectorfieldswith 𝒲-regularcoefficients.

$$
\rho_{\alpha,i}
$$

a scaled b.g. structure. (Note that since the scales 𝜌<sub>𝛼,𝑖</sub> are independent of 𝑖, condition (1.11) follows directly from Definition 1.2(3).) See Figure 1.4. Note that |𝑥<sup>𝑗</sup>| ∼
⟨𝑥⟩ ∼ 2<sup>𝑘</sup> on 𝑈𝑗,𝑘,±,andthus

$$
\rho_{\alpha,i}
$$

$$
\langle x \rangle \sim 2 ^ {k}
$$

$$
| x ^ {j} | \sim
$$

$$
U _ {j, k, \pm}
$$

(1.16)

$$
\phi_{j,k,\pm}^{*}(\partial_{X^{1}})=\pm2^{k}\Big(\partial_{x^{j}}+\sum_{l=2}^{n}X^{l}\partial_{x^{l}}\Big),\qquad\phi_{j,k,\pm}^{*}(\partial_{X^{l}})=x^{j}\partial_{x^{l}}\quad(l\geq2)
$$

areequivalentto ⟨𝑥⟩𝜕<sub>𝑥</sub>𝑖, 1 ≤ 𝑖 ≤ 𝑛,inthateithersetofvectorfieldscanbeexpressedas
alinearcombinationoftheotherwithuniformlyboundedsmooth(withrespectto 𝔅)
coefficients. Thus,thecoefficientLiealgebrais

$$
\langle x \rangle \partial_ {x ^ {i}}, 1 \leq i \leq n
$$

(1.17)

$$
\mathcal{W}=\left\{\sum_{i=1}^{n}a^{i}(x)\langle x\rangle\partial_{x^{i}}:\forall\beta,i\;\exists C_{\beta,i}\;\mathrm{s.t.}\;|\partial_{x}^{\beta}a^{i}|\leq C_{\beta,i}\langle x\rangle^{-|\beta|}\;\forall x\in\mathbb{R}^{n}\right\}.
$$

Rescalingthevectorfieldsin(1.16)by 2<sup>−𝑘</sup> givesthecoordinatevectorfieldson ℝ<sup>𝑛</sup> (up
toequivalenceasabove),andthustheoperatorLiealgebrais

$$
2 ^ {- k}
$$

$$
\mathbb{R}^n
$$

$$
\mathcal{V}=\left\{\sum_{i=1}^{n}a^{i}(x)\partial_{x^{i}}:\forall\beta,i\;\exists C_{\beta,i}\;\mathrm{s.t.}\;|\partial_{x}^{\beta}a^{i}|\leq C_{\beta,i}\langle x\rangle^{-|\beta|}\;\forall x\in\mathbb{R}^{n}\right\}.
$$

Weights, i.e., powers of 𝜌, are powers of̄ ⟨𝑥⟩
principalsymbolofanelementof Ψ𝒱<sup>𝑚</sup>(ℝ<sup>𝑛</sup>

<sup>−1</sup>. According to Theorem 1.5 then, the
) liesinthequotientspace

$$
\bar{\rho},
$$

$$
\langle x \rangle^ {- 1}
$$

$$
\Psi_{\mathcal{V}}^{m}(\mathbb{R}^{n})
$$

$$
S^{m}(^{v}T^{*}\mathbb{R}^{n})/\langle x\rangle^{-1}S^{m-1}(^{v}T^{*}\mathbb{R}^{n}).
$$

(ThedifferentialversionofthisisthecontentofTheorem 1.1.) FortheshiftedLaplacian 𝐿 = Δ + 1 ∈ Diff<sup>2</sup><sub>𝒱</sub>(ℝ<sup>𝑛</sup>),itisgivenby (𝑥, 𝜉) ↦ |𝜉|<sup>2</sup> + 1 (wherewewritecovectors
𝑛
as ∑ 𝜉<sub>𝑗</sub> d𝑥<sup>𝑗</sup>). Thisiselliptic(i.e.,invertible)inthisquotientspace. The 𝒱-principal
𝑗=1
symbols (𝑥, 𝜉) ↦ |𝜉|<sup>2</sup> of Δ or (𝑥, 𝜉) ↦ |𝜉|<sup>2</sup> − 1 of Δ − 1 ontheotherhandarenotelliptic.

$$
L = \Delta + 1 \in \operatorname {D i f f} _ {\nu} ^ {2} \left(\mathbb {R} ^ {n}\right)
$$

$$
(x, \xi) \mapsto | \xi | ^ {2} + 1
$$

$$
\sum_ {j = 1} ^ {n} \xi_ {j} \mathrm {d} x ^ {j})
$$

$$
(x, \xi) \mapsto | \xi | ^ {2}
$$

$$
\Delta
$$

$$
(x,\xi)\mapsto|\xi|^2-1
$$

$$
\Delta - 1
$$

Finally,thelargeoperatorLiealgebrais

(1.18)

$$
\mathcal {V} ^ {\prime} = \left\{\sum_ {i = 1} ^ {n} a ^ {i} (x) \partial_ {x ^ {i}}: \forall \beta , i \exists C _ {\beta , i} \mathrm {s . t .} | \partial_ {x} ^ {\beta} a ^ {i} | \leq C _ {\beta , i} \forall x \in \mathbb {R} ^ {n} \right\}.
$$

---

Figure 1.5. Some unit cells for the b.g. structure for semiclassical
operatorswithsmoothcoefficientsinred,andcubesofsidelengths ℎ
inblue. Ontheleft: ℎ = <sub>2</sub><sup>1</sup>. Ontheright: ℎ = <sub>8</sub><sup>1</sup>.

$$
h = \frac {1}{2}
$$

$$
h = \frac {1}{8}
$$

This is thus the Lie algebra of uniformly bounded vector fields on ℝ<sup>𝑛</sup> corresponding
to the b.g. structure (1.5). This explains the sense in which Diff<sub>𝒱</sub>(ℝ<sup>𝑛</sup>) comprises all
𝒱<sup>′</sup>-differentialoperatorswith 𝒲-regularcoefficients.

$$
\mathbb{R}^n
$$

$$
\operatorname {D i f f} _ {\mathcal {V}} \left(\mathbb {R} ^ {n}\right)
$$

$$
\mathcal{V}'
$$

*Remark* 1.11 (Other terminology). In the language of [Mel93, Mel94], 𝒲, resp. 𝒱 in
thisexampleisthespaceofb-,resp.scatteringvectorfieldsontheradialcompactification ℝ<sup>𝑛</sup> ≔ ℝ<sup>𝑛</sup> ⊔ ([0, ∞)<sub>𝜌</sub> × 𝕊<sup>𝑛−1</sup>)/ ∼, 0 ≠ 𝑥 = 𝑟𝜔 ∼ (𝑟<sup>−1</sup>, 𝜔),withconormalcoefficients.
Thatis, 𝒲 = 𝒱<sub>b</sub>(ℝ<sup>𝑛</sup>) ⊗<sub>𝒞</sub>∞ 𝑛𝒜(ℝ<sup>𝑛</sup>) and 𝒱 = 𝒱<sub>sc</sub>(ℝ<sup>𝑛</sup>) ⊗<sub>𝒞</sub>∞ 𝑛𝒜(ℝ<sup>𝑛</sup>),where 𝒜(ℝ<sup>𝑛</sup>)
(ℝ) (ℝ)
∞
isthespaceof 𝐿-conormalfunctions(inpresentterminology: 𝒲-regularfunctions).
Furthermore, Ψ𝒱<sup>𝑚</sup>(ℝ<sup>𝑛</sup>) isthespaceofscatteringps.d.o.soforder 𝑚 withconormalcoefficients. (Thiscoincideswiththedefinitionof Ψ<sup>𝑚,0</sup>(ℝ<sup>𝑛</sup>) in[Vas18];weuseherethefact
∞ −∞
thatthespace 𝜌̄Ψ𝒱 (ℝ<sup>𝑛</sup>) ofresidualps.d.o.sconsistsofalloperatorswhoseSchwartz
kernelsareSchwartz.)

$$
\mathcal{V}
$$

$$
\overline {{\mathbb {R} ^ {n}}} := \mathbb {R} ^ {n} \sqcup ([ 0, \infty) _ {\rho} \times \mathbb {S} ^ {n - 1}) / \sim , 0 \neq x = r \omega \sim (r ^ {- 1}, \omega)
$$

$$
\mathcal {W} = \mathcal {V} _ {\mathrm {b}} \left(\overline {{\mathbb {R} ^ {n}}}\right) \otimes_ {\mathcal {C} ^ {\infty} \left(\overline {{\mathbb {R} ^ {n}}}\right)} \mathcal {A} \left(\overline {{\mathbb {R} ^ {n}}}\right)
$$

$$
\mathcal {V} = \mathcal {V} _ {\mathrm {s c}} \left(\overline {{\mathbb {R} ^ {n}}}\right) \otimes_ {\mathcal {C} ^ {\infty} \left(\overline {{\mathbb {R} ^ {n}}}\right)} \mathcal {A} \left(\overline {{\mathbb {R} ^ {n}}}\right)
$$

$$
\mathcal {A} \left(\overline {{\mathbb {R} ^ {n}}}\right)
$$

$$
L^{\infty}
$$

$$
\mathcal{W}.
$$

$$
\Psi_{\mathcal{V}}^{m}(\mathbb{R}^{n})
$$

$$
\Psi^ {m, 0} \left(\mathbb {R} ^ {n}\right)
$$

$$
\bar {\rho} ^ {\infty} \Psi_ {\mathcal {V}} ^ {- \infty} \left(\mathbb {R} ^ {n}\right)
$$

1.4.2. *Semiclassicaloperatorsrevisited.* Consideragainthesettingin§1.3.2. Forsimplicity, weconsider 𝑀 = ℝ<sup>𝑛</sup>. Weset 𝑃 = (0, 1] fortheparameterspace. Wewishto
considersemiclassicaloperators(builtfrom ℎ𝜕<sub>𝑥</sub>)whosecoefficientsareslowlyvarying
on unit cubes in 𝑥 (i.e., uniformly bounded with all 𝑥-derivatives). Thus, for ℎ ∈ 𝑃,
wedefinethescaledboundedgeometrystructure 𝔅<sub>ℎ,×</sub>usingthe ℎ-independentcharts
𝑈<sub>𝑗</sub> = (−2, 2)<sup>𝑛</sup> + 𝑗, 𝑗 ∈ (<sub>2</sub><sup>1</sup> ℤ)<sup>𝑛</sup>, 𝜙<sub>𝑗</sub>(𝑥) = 𝑥 − 𝑗,and 𝑗-independentscalings 𝜌<sub>ℎ,1</sub> =⋯=
𝜌<sub>ℎ,𝑛</sub> = ℎ. SeeFigure 1.5. Then

$$
P = (0, 1 ]
$$

$$
M = \mathbb {R} ^ {n}
$$

$$
h \partial_ {x})
$$

$$
h \in P
$$

$$
\mathfrak {B} _ {h, \times}
$$

$$
U_{j}=(-2,2)^{n}+j,\;j\in(\frac{1}{2}\mathbb{Z})^{n},\;\phi_{j}(x)=x-j
$$

$$
\rho_ {h, 1} = \dots =
\rho_ {h, n} = h
$$

$$
\begin{array}{l} \mathcal {W} = \left\{\sum_ {i = 1} ^ {n} a ^ {i} (h, x) \partial_ {x ^ {i}}: \forall \beta , i \exists C _ {\beta , i} \mathrm {s . t .} | \partial_ {x} ^ {\beta} a ^ {i} (h, x) | \leq C _ {\beta , i} \forall h \in (0, 1 ], x \in \mathbb {R} ^ {n} \right\}, \\ \mathcal {V} = \left\{\sum_ {i = 1} ^ {n} a ^ {i} (h, x) h \partial_ {x ^ {i}}: \forall \beta , i \exists C _ {\beta , i} \mathrm {s . t .} | \partial_ {x} ^ {\beta} a ^ {i} (h, x) | \leq C _ {\beta , i} \forall h \in (0, 1 ], x \in \mathbb {R} ^ {n} \right\}. \\ \end{array}
$$

ThelargeoperatorLiealgebrais

$$
\mathcal {V} ^ {\prime} = \left\{\sum_ {i = 1} ^ {n} a ^ {i} (h, x) h \partial_ {x ^ {i}}: \forall \beta , i \exists C _ {\beta , i} \mathrm {s . t .} | \left(h \partial_ {x}\right) ^ {\beta} a ^ {i} (h, x) | \leq C _ {\beta , i} \forall h \in (0, 1 ], x \in \mathbb {R} ^ {n} \right\}.
$$

Thus, 𝒱-differentialoperatorscanberegardedas 𝒱<sup>′</sup>-differentialoperatorswhosecoefficientsareslowlyvaryingonunitcubesin 𝑥 (ratherthanmerelyoncubesin 𝑥 with
sidelengths ∼ ℎ).

$$
\mathcal{V}'
$$

$$
\sim h)
$$

Ascalingweightisgivenby 𝜌 = ℎ̄. Theprincipalsymbolmapon Ψ𝒱<sup>𝑚</sup>(ℝ<sup>𝑛</sup>) thustakes
valuesin 𝑆<sup>𝑚</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>ℝ<sup>𝑛</sup>)/ℎ𝑆<sup>𝑚−1</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>ℝ<sup>𝑛</sup>) wherewewrite 𝑆<sup>𝑚</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>ℝ<sup>𝑛</sup>) forthespaceofall

$$
\bar {\rho} = h
$$

$$
\Psi_ {\mathcal {V}} ^ {m} \left(\mathbb {R} ^ {n}\right)
$$

$$
S ^ {m} \left(^ {\mathcal {V}} T ^ {*} \mathbb {R} ^ {n}\right) / h S ^ {m - 1} \left(^ {\mathcal {V}} T ^ {*} \mathbb {R} ^ {n}\right)
$$

$$
S ^ {m} \left(\mathcal {V} T ^ {*} \mathbb {R} ^ {n}\right)
$$ functions 𝑎 = 𝑎(ℎ, 𝑥, 𝜉) obeyinguniformbounds

$$
a = a (h, x, \xi)
$$

$$
|\partial_{x}^{\alpha}\partial_{\xi}^{\beta}a(h,x,\xi)|\leq C_{\alpha\beta}\langle\xi\rangle^{m}\quad\forall h\in P,x\in\mathbb{R}^{n},\xi\in\mathbb{R}^{n},\quad\forall\alpha,\beta\in\mathbb{N}_{0}^{n}.
$$

Forexample,theprincipalsymbol |𝜉|<sup>2</sup> + 1 of ℎ<sup>2</sup>Δℝ𝑛 + 1 iselliptic,butthatof ℎ<sup>2</sup>Δℝ𝑛 − 1
isnot.

$$
|\xi|^{2}+1
$$

$$
h ^ {2} \Delta_ {\mathbb {R} ^ {n}} + 1
$$

$$
h ^ {2} \Delta_ {\mathbb {R} ^ {n}} - 1
$$

1.4.3. *Ananisotropicexample.* Weconsiderasymptoticallyhyperbolicspacesandwish
toencodetheconormalityoftheoutputoftheresolventon‘nice’inputs(cf.Remark 1.8).
Forsimplicity,letusworkontheupperhalfspace 𝑀 = (0, ∞)<sub>𝑥</sub> × ℝ<sub>𝑦</sub> (withfocusonthe
region 𝑥 < 1);thespectralfamilyofinterestis (𝑥𝐷<sub>𝑥</sub>)<sup>2</sup> + (𝑥𝐷<sub>𝑦</sub>)<sup>2</sup> − 𝜆 (orageneralization
thereof),andtheresolventisitsinverseonsuitablefunctionspaces(dependingonthe
valueof 𝜆 ∈ ℂ). Astheb.g.structure,wetake

$$
M = (0, \infty) _ {x} \times \mathbb {R} _ {v}
$$

$$
x < 1)
$$

$$
(x D _ {x}) ^ {2} + (x D _ {y}) ^ {2} - \lambda
$$

$$
\lambda \in \mathbb {C})
$$

$$
U _ {j, k} := \left(2 ^ {- j - 2}, 2 ^ {- j + 2}\right) _ {x} \times (k - 2, k + 2) _ {y}, \quad U _ {j, k} ^ {\prime}: = (j, j + 4) _ {x} \times (k - 2, k + 2) _ {y}
$$

for 𝑗 ∈ ℕ<sub>0</sub>, 𝑘 ∈ ℤ;wedefinethescaling

$$
j \in \mathbb {N} _ {0}, k \in \mathbb {Z}
$$

$$
\rho_ {(j, k), 1} = 1, \quad \rho_ {(j, k), 2} = 2 ^ {- j}, \quad \rho_ {(j, k), i} ^ {\prime} = 1 \quad (i = 1, 2).
$$

ThecoefficientLiealgebra 𝒲 (restrictedto 𝑥 < 1)thusconsistsofb-vectorfields(linear
combinationsof 𝑥𝜕<sub>𝑥</sub>, 𝜕<sub>𝑦</sub>)withconormalcoefficients(regularitywithrespecttob-vector
fields), while 𝒱 consists of 0-vector fields [MM87] (linear combinations of 𝑥𝜕<sub>𝑥</sub>, 𝑥𝜕<sub>𝑦</sub>)
withconormalcoefficients.

$$
x < 1)
$$

$$
x\partial_{x},\partial_{y})
$$

$$
x \partial_ {x}, x \partial_ {y})
$$

1.4.4. *Furtherexamples.* Wedemonstratetheversatilityof(parameterized)scaledb.g.
structuresbygivingalistofexamplescomplementingthosediscussedin§§1.4.1–1.4.3.
Intheseexamples,weshallbesomewhatimpreciseinthatweshallonlywritedownthe
distinguishedchartsandscalingsintheregionsofinterestintheinteriors 𝑀 = 𝑀̄<sup>∘</sup> of
variousmanifolds 𝑀̄ withboundariesorcorners,ratherthanprovidingfullb.g.structuresontheentiretyof 𝑀. Fornotationalclarity,weshalloccasionallywrite 𝜌<sub>𝛼,𝑥</sub> = 𝜌<sub>𝛼,𝑖</sub>
when 𝑥 isthesymbolforthe 𝑖-thlocalcoordinatefunction.

$$
M = \bar {M} ^ {\circ}
$$

$$
\rho_ {\alpha , x} = \rho_ {\alpha , i}
$$

(1) *b-Algebra on manifolds with boundary,* introduced in [Mel81, MM83, Mel93].
Here 𝑀̄ isamanifoldwithboundary;weonlyconsiderthelocalmodelneara
boundarypoint, so 𝑀̄ = [0, 1)<sub>𝑥</sub> × ℝ<sub>𝑦</sub><sup>𝑛−1</sup>. The b-vector fields are 𝑥𝜕<sub>𝑥</sub>, 𝜕<sub>𝑦</sub>ℓ, with
coefficientswhichwerequiretobeconormal. Thus,weset

$$
\bar {M} = [ 0, 1) _ {x} \times \mathbb {R} _ {y} ^ {n - 1}
$$

$$
x \partial_ {x}, \partial_ {y ^ {\ell}}
$$

(1.19)

$$
\boldsymbol{U}_{j,k}:=(2^{-j-2},2^{-j+2})_{x}\times(k+(-4,4)^{n-1})_{y},\qquad\mathbb{N}\ni j\geq2,\;k\in\mathbb{Z}^{n},
$$

andthescalingsareall 1. (Thisboundedgeometryperspectiveontheb-algebra
isofcoursenotnew;see,e.g.,[Maz91, ALN07].) Thisadmitsastraightforward
generalizationtomanifoldswithcorners, solocally 𝑀̄ = [0, 1)<sup>𝑞</sup> × ℝ<sup>𝑛−𝑞</sup> with
unitcells

$$
\bar {M} = [ 0, 1) ^ {q} \times \mathbb {R} ^ {n - q}
$$

(1.20)

$$
U_{j_{1},\cdots,j_{q},k}=(2^{-j_{1}-2},2^{-j_{1}+2})_{x^{1}}\times\cdots\times(2^{-j_{q}-2},2^{-j_{q}+2})_{x^{q}}\times(k+(-4,4)^{n-q})_{y},
$$

where (𝑗<sub>1</sub>, . . . , 𝑗<sub>𝑞</sub>) ∈ ℤ<sup>𝑞</sup>

and 𝑘 ∈ ℤ<sup>𝑛−𝑞</sup>.

$$
\left(j _ {1}, \dots , j _ {q}\right) \in \mathbb {Z} ^ {q}
$$

$$
k \in \mathbb {Z} ^ {n - q}
$$

(2) *Scatteringalgebraonmanifoldswithboundary,introducedin[Mel94]forgeo*-
metric scattering theory on (generalizations of) asymptotically conic manifolds. Here 𝑀̄ isamanifoldwithboundary;weonlyconsiderthelocalmodel
near a boundary point, so 𝑀̄ = [0, 1)<sub>𝑥</sub> × ℝ<sub>𝑦</sub><sup>𝑛−1</sup>. The vector fields are 𝑥<sup>2</sup>𝜕<sub>𝑥</sub>,
𝑥𝜕<sub>𝑦</sub>ℓ,withcoefficientswhichwerequiretobeconormal. Thus,weusetheunit

$$
\bar {M} = [ 0, 1) _ {x} \times \mathbb {R} _ {y} ^ {n - 1}
$$

$$
x ^ {2} \partial_ {x}
$$

$$
x\partial_{y^{\ell}}
$$ cells (1.19) with scalings 𝜌<sub>(𝑗,𝑘),𝑖</sub> = 2<sup>−𝑗</sup>. Applied to the radial compactification of ℝ<sup>𝑛</sup>, this generalizes the example in §1.4.1 (cf. Remark 1.11): writing
𝑧 = (𝑧<sup>1</sup>, . . . , 𝑧<sup>𝑛</sup>) forlinearcoordinateson ℝ<sup>𝑛</sup> andworkingintheregionwhere
12𝑧𝑛
𝑧<sup>1</sup> > max (|𝑧<sup>2</sup>|, . . . , |𝑧<sup>𝑛</sup>|),take 𝑥 =1and 𝑦 = (<sub>𝑧</sub><sup>𝑧</sup><sub>1</sub>, . . . , <sub>1</sub>). Thentheunitcells
𝑧 𝑧
in(1.15a)(with 𝑧 replacing 𝑥 there)areessentiallythesameas(1.19),andthe
scalingsagreeaswell.

$$
\rho_ {(j, k), i} = 2 ^ {- j}
$$

$$
z=(z^1,\ldots,z^n)
$$

$$
\mathbb{R}^n
$$

$$
(|z^{2}|,\ldots,|z^{n}|)
$$

$$
z ^ {1} >
$$

$$
x = \frac {1}{z ^ {1}}
$$

$$
y = \left(\frac {z ^ {2}}{z ^ {1}}, \dots , \frac {z ^ {n}}{z ^ {1}}\right)
$$

(3) Semiclassicalscatteringalgebraon ℝ<sup>𝑛</sup>,usedforhighenergyresolventestimates
inasymptoticallyEuclideanscattering[VZ00]. On ℝ<sup>𝑛</sup> withtheb.g.structure
(1.15a), we only modify the scaling (1.15b) to depend on the parameter ℎ ∈
(0, 1] via 𝜌<sub>ℎ,0,𝑖</sub> = ℎ and 𝜌ℎ,(𝑗,𝑘,±),𝑖= ℎ2<sup>−𝑘</sup>. Principal symbols of semiclassicalscatteringps.d.o.s(withcoefficientswhichareuniformlyboundedtogether
withallderivativesalong ⟨𝑥⟩𝜕<sub>𝑥</sub>)in Ψ𝒱<sup>𝑚</sup>(ℝ<sup>𝑛</sup>) arethusequivalenceclassesin

$$
\mathbb{R}^n
$$

$$
\mathbb{R}^n
$$

$$
h \in
$$

$$
\rho_{h,0,i}=h
$$

$$
\rho_ {h, (j, k, \pm), i} = h 2 ^ {- k}
$$

$$
\Psi_ {\mathcal {V}} ^ {m} \left(\mathbb {R} ^ {n}\right)
$$

$$
\langle x \rangle \partial_ {x})
$$

$$
S ^ {m} / h \langle x \rangle^ {- 1} S ^ {m - 1} \left(\mathcal {V} T ^ {*} \mathbb {R} ^ {n}\right),
$$

similarlyforweightedoperators. Thesemiclassicalversionofthealgebrain (2)
canbedefinedsimilarly.

(4) *Edge algebra* [Maz91], already briefly discussed from the bounded geometry
perspectiveintheproofof[Maz91,Corollary(3.23)]. Thelocalmodelis 𝑀̄ =
𝑌 𝑍
[0, 1)<sub>𝑥</sub> × ℝ<sub>𝑦</sub><sup>𝑛</sup> × ℝ<sup>𝑛</sup><sub>𝑧</sub> withthebasic edgevectorfields being 𝑥𝜕<sub>𝑥</sub>, 𝑥𝜕<sub>𝑦</sub>ℓ, 𝜕<sub>𝑧</sub>𝑚. Ifone
wishestoworkwithedge-regularcoefficients,onetakesasunitcells

$$
\bar {M} =
[ 0, 1) _ {x} \times \mathbb {R} _ {y} ^ {n _ {Y}} \times \mathbb {R} _ {z} ^ {n _ {Z}}
$$

$$
x\partial_{x},x\partial_{y^{\ell}},\partial_{z^{m}}
$$

$$
(2 ^ {- j - 2}, 2 ^ {- j + 2}) _ {x} \times (2 ^ {- j} (k + (- 4, 4) ^ {n _ {Y}})) _ {y} \times (k ^ {\prime} + (- 4, 4) ^ {n _ {Z}}) _ {z},
$$

where 2 ≤ 𝑗 ∈ ℕ, 𝑘 ∈ ℤ
If one requires edge operators with
(2<sup>−𝑗−2</sup>, 2<sup>−𝑗+2</sup>)<sub>𝑥</sub>×(𝑘+(−4, 4)<sup>𝑛</sup><sup>𝑌</sup>
𝜌<sub>(𝑗,𝑘,𝑘</sub>′),𝑧𝑚 = 1, 𝜌<sub>(𝑗,𝑘,𝑘</sub>′),𝑦ℓ = 2

<sup>𝑛</sup><sup>𝑌</sup>, 𝑘<sup>′</sup> ∈
)<sub>𝑦</sub>×(𝑘<sup>′</sup>
<sup>−𝑗</sup>.

ℤ<sup>𝑛</sup><sup>𝑍</sup>, and all scalings are equal to 1.
*b-regular* coefficients, one instead takes
+(−4, 4)<sup>𝑛</sup><sup>𝑍</sup>)<sub>𝑧</sub> andthescalings 𝜌<sub>(𝑗,𝑘,𝑘</sub>′),𝑥=

$$
2\leq j\in\mathbb{N},k\in\mathbb{Z}^{n_Y},k'\in\mathbb{Z}^{n_Z}
$$

$$
(2 ^ {- j - 2}, 2 ^ {- j + 2}) _ {x} \times (k + (- 4, 4) ^ {n _ {Y}}) _ {y} \times \left(k ^ {\prime} + (- 4, 4) ^ {n _ {Z}}\right) _ {z}
$$

$$
\rho_ {(j, k, k ^ {\prime})}, x =
\rho_{(j,k,k'),z^m}=1,\rho_{(j,k,k'),y^\ell}=2^{-j}
$$

(5) 𝜙-(or *fibered cusp*) *algebra* onmanifoldswith fiberedboundary [MM99]. As
𝑌
inthecaseoftheedgealgebra,thelocalmodelis 𝑀̄ = [0, 1)<sub>𝑥</sub> × ℝ<sub>𝑦</sub><sup>𝑛</sup> × ℝ<sup>𝑛</sup><sub>𝑧</sub><sup>𝑍</sup>,but
thebasic 𝜙-vectorfieldsare 𝑥<sup>2</sup>𝜕<sub>𝑥</sub>, 𝑥𝜕<sub>𝑦</sub>ℓ, 𝜕<sub>𝑧</sub>𝑚. For 𝜙-regularcoefficients,onecan
thustakeasunitcells

$$
\bar{M}=[0,1)_x\times\mathbb{R}_y^{n_Y}\times\mathbb{R}_z^{n_Z}
$$

$$
x^{2}\partial_{x},x\partial_{y^{\ell}},\partial_{z^{m}}
$$

$$
\left(\frac {1}{j - 2}, \frac {1}{j + 2}\right) _ {x} \times \left(j ^ {- 1} (k + (- 4, 4) ^ {n _ {Y}})\right) _ {y} \times \left(k ^ {\prime} + (- 4, 4) ^ {n _ {Z}}\right) _ {z},
$$

where 3 ≤ 𝑗 ∈ ℕ, 𝑘 ∈ ℤ<sup>𝑛</sup><sup>𝑌</sup>, 𝑘<sup>′</sup> ∈ ℤ<sup>𝑛</sup><sup>𝑍</sup>
b-regular coefficients, one instead takes (2
(𝑘<sup>′</sup> + (−4, 4)<sup>𝑛</sup><sup>𝑍</sup>)<sub>𝑧</sub> andthescalings 𝜌<sub>(𝑗,𝑘,𝑘</sub>′

, and all scalings are equal to 1. For
<sup>−𝑗−2</sup>, 2<sup>−𝑗+2</sup>)<sub>𝑥</sub> × (𝑘 + (−4, 4)<sup>𝑛</sup><sup>𝑌</sup>)<sub>𝑦</sub> ×
= 𝜌<sub>(𝑗,𝑘,𝑘</sub>′),𝑦ℓ = 2<sup>−𝑗</sup>, 𝜌<sub>(𝑗,𝑘,𝑘</sub>′),𝑧𝑚 = 1.

$$
3\leq j\in\mathbb{N},k\in\mathbb{Z}^{n_Y},k'\in\mathbb{Z}^{n_Z}
$$

$$
\left(k ^ {\prime} + (- 4, 4) ^ {n z}\right) _ {z}
$$

$$
(2^{-j-2},2^{-j+2})_{x}\times(k+(-4,4)^{n_{Y}})_{y}\times
\rho_{(j,k,k^{\prime}),x}=\rho_{(j,k,k^{\prime}),y^{\ell}}=2^{-j},\rho_{(j,k,k^{\prime}),z^{m}}=1.
$$

),𝑥
(6) *1*-Cuspalgebra,introducedforinverseproblemsforgeodesicX-raytransforms
on asymptotically conic spaces [VZ22]. On 𝑀̄ = [0, 1)<sub>𝑥</sub> × ℝ<sub>𝑦</sub><sup>𝑛−1</sup>, 1-cusp vector fields are spanned by 𝑥<sup>3</sup>𝜕<sub>𝑥</sub>, 𝑥𝜕<sub>𝑦</sub>ℓ, with conormal coefficients. This correspondstousingthesets 𝑈<sub>𝑗,𝑘</sub> from(1.19)andthescalings 𝜌<sub>(𝑗,𝑘),𝑥</sub> = (2<sup>−𝑗</sup>)<sup>2</sup> and
𝜌<sub>(𝑗,𝑘),𝑦</sub>ℓ = 2<sup>−𝑗</sup>. Principal symbols of weighted 1-cusp ps.d.o.s in 𝑥<sup>−ℓ</sup>Ψ𝒱<sup>𝑚</sup> are
thus elements [𝑎] ∈ 𝑥<sup>−𝑙</sup>𝑆<sup>𝑚</sup>/𝑥<sup>−𝑙+1</sup>𝑆<sup>𝑚−1</sup> (cf. [VZ22, Proposition 1.5]), where
𝑎 ∈ 𝑆<sup>𝑚</sup> meansthat 𝑎 = 𝑎(𝑥, 𝑦, 𝜉<sub>1c</sub>, 𝜂<sub>1c</sub>),withcovectorswrittenas 𝜉1c 𝑥<sup>d𝑥</sup><sub>3</sub> +𝜂<sub>1c</sub> <sup>d𝑦</sup>,
𝑥
isasymboloforder 𝑚 in (𝜉<sub>1c</sub>, 𝜂<sub>1c</sub>) withconormalregularityin (𝑥, 𝑦). —The
*semiclassicalfoliation1*-cuspalgebraisaparameterizedversionofthis,withthe
1
scalingforthevalue ℎ ∈ (0, 1] givenby 𝜌ℎ,(𝑗,𝑘),𝑥= ℎ(2<sup>−𝑗</sup>)<sup>2</sup>, 𝜌ℎ,(𝑗,𝑘),𝑦ℓ = ℎ<sup>2</sup>2<sup>−𝑗</sup>;

$$
\bar {M} = [ 0, 1) _ {x} \times \mathbb {R} _ {y} ^ {n - 1}
$$

$$
x^{3}\partial_{x},x\partial_{y^{\ell}}
$$

$$
\rho_ {(j, k), x} = \left(2 ^ {- j}\right) ^ {2}
$$

$$
U _ {j, k}
$$

$$
\rho_{(j,k),y^{\ell}}=2^{-j}
$$

$$
x^{-\ell}\Psi_{\mathcal{V}}^{m}
$$

$$
[a]\in x^{-l}S^m/x^{-l+1}S^{m-1}
$$

$$
a \in S ^ {m}
$$

$$
a = a \left(x, y, \xi_ {1 \mathrm {c}}, \eta_ {1 \mathrm {c}}\right)
$$

$$
\xi_ {1 \mathrm {c}} \frac {\mathrm {d} x}{x ^ {3}} + \eta_ {1 \mathrm {c}} \frac {\mathrm {d} y}{x}
$$

$$
(\xi_{1\mathrm{c}},\eta_{1\mathrm{c}})
$$

$$
h \in (0, 1 ]
$$

$$
\rho_{h,(j,k),x}=h(2^{-j})^{2},\rho_{h,(j,k),y^{\ell}}=h^{\frac{1}{2}}2^{-j};
$$ theprincipalsymbolnowcapturesleadingorderbehavioralsomodulo 𝒪(ℎ<sup>21</sup>)
as ℎ ↘ 0.

$$
\mathcal {O} \left(h ^ {\frac {1}{2}}\right)
$$

$$
h \searrow 0.
$$

(7) Scattering-b-transition algebra, which first appeared under the name Ψ<sub>𝑘</sub> in
[GH08] with a full calculus, and which under the name Ψ<sub>sc-b</sub> was used as a
tool in [Hin], in both cases for the purpose of uniform analysis of resolvents
onasymptoticallyEuclideanorconicspacesnearzeroenergy. Workingnear
spatialinfinity,thelocalmodelis [0, 1)<sub>𝜌</sub> × ℝ<sup>𝑛−1</sup><sub>𝜔</sub> (where 𝜌 isaninverseradius),
andthe(spectral)parameteris 𝜎 ∈ [0, 1];theb.g.structureis,independentlyof
𝜎,theb-structure 𝑈<sub>𝑗,𝑘</sub> = (2<sup>−𝑗−2</sup>, 2<sup>−𝑗+2</sup>)<sub>𝜌</sub> × (𝑘 + (−4, 4)<sup>𝑛−1</sup>)<sub>𝜔</sub> where ℕ ∋ 𝑗 ≥ 2,
𝑘 ∈ ℤ<sup>𝑛−1</sup>,andthescalingswhichgiverisetothedesiredscattering-b-transition
𝜌 𝜌 2−𝑗𝜌
vectorfields <sub>𝜍+𝜌</sub>𝜌𝜕<sub>𝜌</sub>, <sub>𝜍+𝜌</sub> 𝜕<sub>𝜔</sub>𝑚 are 𝜌𝜍,(𝑗,𝑘),𝑖=−𝑗∼ <sub>𝜍+𝜌</sub>. Theprincipalsym𝜍+2
𝜌
bolthuscapturesoperatorsalsotoleadingorderas ↘ 0,cf.[GH08,Propo𝜍+𝜌
sition2.13]and[Hin23b,§2.4].

$$
\Psi_{k}
$$

$$
\Psi_ {\mathrm {s c - b}}
$$

$$
\left[0,1\right)_{\rho}\times\mathbb{R}_{\omega}^{n-1}
$$

$$
\rho
$$

$$
\sigma \in [ 0, 1 ]
$$

$$
U_{j,k}=(2^{-j-2},2^{-j+2})_{\rho}\times(k+(-4,4)^{n-1})_{\omega}
$$

$$
k \in \mathbb {Z} ^ {n - 1}
$$

$$
\mathbb{N}\ni j\geq2
$$

$$
\frac {\rho}{\sigma + \rho} \rho \partial_ {\rho}, \frac {\rho}{\sigma + \rho} \partial_ {\omega m}
$$

$$
\rho_{\sigma,(j,k),i}=\frac{2^{-j}}{\sigma+2^{-j}}\sim\frac{\rho}{\sigma+\rho}
$$

$$
\frac {\rho}{\sigma + \rho} \searrow 0
$$

(8) *Semiclassical foliation algebra,* utilized for the inversion of ray transforms
[Vas20]. Thelocalmodelis 𝑀 = ℝ<sup>𝑛</sup> = ℝ<sub>𝑥</sub> × ℝ<sub>𝑦</sub><sup>𝑛−1</sup> withparameterspace 𝑃 =
(0, 1]<sub>ℎ</sub>,unitcells(correspondingtouniformsmoothness) 𝑈<sub>ℎ,𝑗</sub> ≔ 𝑗 + (−4, 4)<sup>𝑛</sup>,
1
𝑗 ∈ ℤ<sup>𝑛</sup>,andscalings 𝜌<sub>ℎ,𝑗,𝑥</sub> = ℎ, 𝜌<sub>ℎ,𝑗,𝑦</sub>ℓ = ℎ<sup>2</sup>. TheoperatorLiealgebraisthus
1
spannedoverthespaceofuniformlysmoothfunctionsby ℎ𝜕<sub>𝑥</sub>, ℎ<sup>2</sup>𝜕<sub>𝑦</sub>ℓ. Theprincipal symbol now also captures the leading order behavior modulo 𝒪(ℎ<sup>21</sup>) as
ℎ ↘ 0,recoveringtheresultsin[Vas20,§2]. —The *semiclassicalscatteringfoliationalgebra* [Vas20]isanamalgamationofthiswiththescatteringalgebra,
sotheunitcellsare(1.19)foreach ℎ,butthescalingsare 𝜌ℎ,(𝑗,𝑘),𝑥= ℎ2<sup>−𝑗</sup> and
1
𝜌ℎ,(𝑗,𝑘),𝑦ℓ = ℎ<sup>2</sup>2<sup>−𝑗</sup>.

$$
M = \mathbb {R} ^ {n} = \mathbb {R} _ {x} \times \mathbb {R} _ {y} ^ {n - 1}
$$

$$
P=
\left(0,1\right]_{h}
$$

$$
U _ {h, j} := j + (- 4, 4) ^ {n}
$$

$$
j\in\mathbb{Z}^n
$$

$$
\rho_ {h, j, x} = h, \rho_ {h, j, y ^ {\ell}} = h ^ {\frac {1}{2}}
$$

$$
h\partial_{x},h^{\frac{1}{2}}\partial_{y^{\ell}}
$$

$$
h \searrow 0,
$$

$$
\mathcal {O} \left(h ^ {\frac {1}{2}}\right)
$$

$$
\rho_ {h, (j, k), x} = h 2 ^ {- j}
$$

$$
\rho_ {h, (j, k), y ^ {\epsilon}} = h ^ {\frac {1}{2}} 2 ^ {- j}
$$

(9) *00*-Algebra,forsharplylocalizedgluing[Hin24b, Maz]following[CD03, Del12],
with0-regularcoefficients. On 𝑀̄ = [0, 1)<sub>𝑥</sub> × ℝ<sub>𝑦</sub><sup>𝑛−1</sup>,wetake

$$
\bar {M} = [ 0, 1) _ {x} \times \mathbb {R} _ {y} ^ {n - 1}
$$

$$
U_{j,k}=(2^{-j-2},2^{-j+2})_x\times\{|y-2^{-jk}|<2^{-j+2}\}
$$

for ℕ ∋ 𝑗 ≥ 2 and 𝑘 ∈ ℤ<sup>𝑛−1</sup> (which is the b.g. structure for 0-vector fields
𝑥𝜕<sub>𝑥</sub>, 𝑥𝜕<sub>𝑦</sub>ℓ)andthescalings 𝜌<sub>(𝑗,𝑘),𝑖</sub> = 2<sup>−𝑗</sup> forall 𝑖. TheoperatorLiealgebrais
thusspannedby 𝑥<sup>2</sup>𝜕<sub>𝑥</sub>, 𝑥<sup>2</sup>𝜕<sub>𝑦</sub>ℓ overthespaceoffunctions 𝑎(𝑥, 𝑦) whichareuniformlyboundedtogetherwithallderivativesalong 𝑥𝜕<sub>𝑥</sub>, 𝑥𝜕<sub>𝑦</sub>ℓ. (Thereference
onlyconsiders00-operatorswithsmoothcoefficientson 𝑀̄ explicitly;however,
the proof of [Hin24b, Proposition 2.7] does use localizers to 0-unit cells.) In
addition to the standard principal symbol, there is now also a commutative
*boundary principal symbol* capturing leading order behavior as 𝑥 ↘ 0. Both
arecapturedsimultaneouslyby(1.13).

$$
\mathbb {N} \ni j \geq 2
$$

$$
k\in\mathbb{Z}^{n-1}
$$

$$
x\partial_{x},x\partial_{y^{\ell}})
$$

$$
\rho_ {(j, k), i} = 2 ^ {- j}
$$

$$
x ^ {2} \partial_ {x}, x ^ {2} \partial_ {y ^ {\ell}}
$$

$$
a(x,y)
$$

$$
x \partial_ {x}, x \partial_ {y ^ {\ell}}
$$

$$
x\searrow0
$$

(10) *Double-edge scattering (desc) algebra,* introduced for the detailed microlocal
andasymptoticanalysisofmassivewavesonasymptoticallyMinkowskispacetimes[Sus23],with[LM01]asapartialprecursor. Thelocalmodelneartheintersectionofspacelikeandnullinfinityis 𝑀̄ = [0, 1)<sub>𝜌</sub> × [0, 1)<sub>𝑥</sub> × ℝ<sup>𝑛−2</sup><sub>𝜔</sub> where
0 𝐼
𝑛 isthespacetimedimension,anddesc-vectorfieldsarespannedby 𝜌<sup>2</sup><sub>0</sub>𝑥<sub>𝐼</sub>𝜕<sub>𝜌</sub><sub>0</sub>,
𝜌<sub>0</sub>𝑥<sub>𝐼2</sub>𝜕<sub>𝑥</sub><sub>𝐼</sub>, 𝜌<sub>0</sub>𝑥<sub>𝐼2</sub>𝜕<sub>𝜔</sub>ℓ. If we choose to work with b-regular coefficients, the unit
cellsare

$$
\bar {M} = [ 0, 1) _ {\rho_ {0}} \times [ 0, 1) _ {x _ {I}} \times \mathbb {R} _ {\omega} ^ {n - 2}
$$

$$
\rho_{0}^{2}x_{I}\partial_{\rho_{0}}
$$

$$
\rho_{0}x_{I}^{2}\partial_{x_{I}},\rho_{0}x_{I}^{2}\partial_{\omega^{\ell}}
$$

$$
U _ {j, k, l} = \left(2 ^ {- j - 2}, 2 ^ {- j + 2}\right) _ {\rho_ {0}} \times \left(2 ^ {- k - 2}, 2 ^ {- k + 2}\right) _ {x _ {I}} \times \left(l + (- 4, 4) ^ {n - 2}\right),
$$ where ℕ ∋ 𝑗, 𝑘 ≥ 2 and 𝑙 ∈ ℤ<sup>𝑛−2</sup>,withscalings 𝜌(𝑗,𝑘,𝑙),𝜌= 𝜌(𝑗,𝑘,𝑙),𝑥= 2<sup>−𝑗</sup>2<sup>−𝑘</sup>
0 𝐼
and 𝜌(𝑗,𝑘,𝑙),𝜔𝑚 = 2<sup>−𝑗</sup>2<sup>−2𝑘</sup>. Thisgivesafullysymbolicalgebra,withtheprincipalsymbolcapturingleadingorderbehavioralsoat 𝜌<sub>0</sub> = 0 and 𝑥<sub>𝐼</sub> = 0. (Edgeb-regular coefficients would suffice for this purpose.) — The *edge-b-algebra,*
utilizedfortheanalysisofmasslesswavesin[HV23],canberecoveredusingthe
sameunitcellsbutwithscalings 𝜌(𝑗,𝑘,𝑙),𝜌= 𝜌(𝑗,𝑘,𝑙),𝑥= 1, 𝜌(𝑗,𝑘,𝑙),𝜔𝑚 = 2<sup>−𝑘</sup>. In
0 𝐼
thatpaper,regularitywithrespecttob-vectorfields(whichinthissetupcomprisethecoefficientLiealgebra 𝒲)iscapturedrelativetomicrolocaledge-bregularity(cf.thediscussionofmixedfunctionspacesin§1.4.3).

$$
l\in\mathbb{Z}^{n-2}
$$

$$
\rho_ {(j, k, l), \rho_ {0}} = \rho_ {(j, k, l), x _ {I}} = 2 ^ {- j} 2 ^ {- k}
$$

$$
\rho_ {(j, k, l), \omega^ {m}} = 2 ^ {- j} 2 ^ {- 2 k}
$$

$$
\rho_ {0} = 0
$$

$$
x _ {I} = 0.
$$

$$
\rho_{(j,k,l),\rho_{0}}=\rho_{(j,k,l),x_{I}}=1,\rho_{(j,k,l),\omega^{m}}=2^{-k}
$$

(11) *3b*-Algebra,definedin[Hin23b]andusedin[Hin23a]inthestudyofwaveson
asymptotically stationary and asymptotically flat spacetimes. We only focus
ontheset 1 ≤ 𝑟 ≲ 𝑡 (whichinthenotationof[Hin23b,Definition3.1]isthe
intersectionof ℝ<sup>𝑛</sup> withaneighborhoodofthecornerof 𝒯 ∩ 𝒟)inthemanifold
(1, ∞)<sub>𝑡</sub>×(1, ∞)<sub>𝑟</sub>×𝕊<sup>𝑛−2</sup>;thevectorfieldsare 𝑟𝜕<sub>𝑡</sub>, 𝑟𝜕<sub>𝑟</sub>, 𝜕<sub>𝜔</sub>𝑚 (vectorfieldson 𝕊<sup>𝑛−2</sup>),
andwerequireb-regularity(onthe3b-singlespace)forthecoefficients,which
meansregularityunder 𝑡𝜕<sub>𝑡</sub>, 𝑟𝜕<sub>𝑟</sub>, 𝜕<sub>𝜔</sub>𝑚. Asunitcells,wethustake

$$
1 \leq r \lesssim t
$$

$$
\mathbb {R} ^ {n}
$$

$$
\mathcal {T} \cap \mathcal {D})
$$

$$
(1, \infty) _ {t} \times (1, \infty) _ {r} \times \mathbb {S} ^ {n - 2}
$$

$$
r \partial_ {t}, r \partial_ {r}, \partial_ {\omega m}
$$

$$
\mathbb {S} ^ {n - 2})
$$

$$
t \partial_ {t}, r \partial_ {r}, \partial_ {\omega^ {m}}
$$

(1.21)

$$
U _ {j, k, l} = \left(2 ^ {j - 2}, 2 ^ {j + 2}\right) _ {t} \times \left(2 ^ {k - 2}, 2 ^ {k + 2}\right) _ {r} \times \left(l + (- 4, 4) ^ {n - 2}\right) _ {\omega},
$$

where 𝑗, 𝑘 ∈ ℕ, 1 ≤ 𝑘 ≤ 𝑗, and 𝑙 ∈ ℤ<sup>𝑛−2</sup>; and the scalings are 𝜌(𝑗,𝑘,𝑙),𝑡=
2<sup>−𝑗+𝑘</sup>, 𝜌(𝑗,𝑘,𝑙),𝑟= 𝜌(𝑗,𝑘,𝑙),𝜔𝑚 = 1. Mixedspacescapturingb-regularityrelative
tomicrolocal3b-regularityareusedin[Hin23a,§§2.2.2and5].

$$
j, k \in \mathbb {N}, 1 \leq k \leq j
$$

$$
\rho_{(j,k,l),t}=
l\in\mathbb{Z}^{n-2};
$$

$$
2^{-j+k},\rho_{(j,k,l),r}=\rho_{(j,k,l),\omega^m}=1
$$

(12) *Semiclassicalconealgebra,definedin*[Hin22](includingalargecalculus)and
usedasatoolin[Hin24c]tostudythesemiclassicalpropagationofsingularities
throughconicsingularitiesofgeometricoranalytic(e.g.,inversesquaresingularities)character. Thelocalmodelis [0, 1)<sub>𝑟</sub> × ℝ<sup>𝑛−1</sup><sub>𝜔</sub>,withparameter ℎ ∈ (0, 1],
ℎ ℎ
andthebasicsemiclassicalconevectorfieldsare <sub>ℎ+𝑟</sub> 𝑟𝜕<sub>𝑟</sub>, <sub>ℎ+𝑟</sub> 𝜕<sub>𝜔</sub>𝑚. Wetakethe
coefficientstobeuniformlyconormal(i.e.,regularitywithrespectto 𝑟𝜕<sub>𝑟</sub>, 𝜕<sub>𝜔</sub>𝑚),
andcorrespondinglytheunitcellsare 𝑈<sub>𝑗,𝑘</sub> = (2<sup>−𝑗−2</sup>, 2<sup>−𝑗+2</sup>)<sub>𝑟</sub>×(𝑘+(−4, 4)<sup>𝑛−1</sup>)<sub>𝜔</sub>
for ℕ ∋ 𝑗 ≥ 2, 𝑘 ∈ ℤ<sup>𝑛−1</sup> as in (1.19), independently of ℎ; the scalings are
ℎ ℎ ℎ ℎ
𝜌ℎ,(𝑗,𝑘),𝑖=−𝑗∼ (or equivalently 1 when 2<sup>−𝑗</sup> ∼ 𝑟 ≤ ℎ, and−𝑗∼
ℎ+2 ℎ+𝑟 2 𝑟
otherwise). Theprincipalsymbolinthisalgebracapturesoperatorstoleading
ℎ
orderalsoas ↘ 0;thisrecoversthecorrespondingresultin[Hin24c,§3.2]
ℎ+𝑟
(whengeneralizedtovariableordersettings,cf.§4.2).

$$
[ 0, 1) _ {r} \times \mathbb {R} _ {\omega} ^ {n - 1}
$$

$$
h \in (0, 1 ]
$$

$$
\frac{h}{h+r}r\partial_r,\frac{h}{h+r}\partial_{\omega^m}
$$

$$
r \partial_ {r}, \partial_ {\omega^ {m}})
$$

$$
U_{j,k}=(2^{-j-2},2^{-j+2})_r\times(k+(-4,4)^{n-1})_\omega
$$

$$
\mathbb {N} \ni j \geq 2, k \in \mathbb {Z} ^ {n - 1}
$$

$$
\rho_{h,(j,k),i}=\frac{h}{h+2^{-j}}\sim\frac{h}{h+r}
$$

$$
2^{-j}\sim r\leq h
$$

$$
\frac {h}{2 ^ {- j}} \sim \frac {h}{r}
$$

$$
\frac {h}{h + r} \searrow 0;
$$

Thislistisnotexhaustive:otheralgebraswhichTheorem 1.5 coversare,forinstance,
the 𝐚-algebra introduced in [GH09a, GH14] for spectral theory on manifolds whose
boundaries are total spaces of iterated fibrations (this generalizes examples (2), (5),
and (6) above); the *q*-and *Q-algebras* introduced in [HX22, Hin24b, Hin] for certain
singulargluingproblems,andthecloselyrelated *surgeryalgebra* [McD90, MM95];the
3-bodyscattering(and,moregenerally, 𝑁-bodyscattering)algebrasintroducedbyVasy
[Vas00, Vas01];andtheleC-algebradefinedbySussman[Sus22]tostudyscatteringby
attractiveCoulomb-typepotentialsatsmallnonnegativeenergies.

*Remark* 1.12 (Relationships of norms). In settings which, in the above descriptions,
arise from Lie algebras on manifolds with corners, it often happens that the associated Sobolev norms localize to neighborhoods of suitable boundary hypersurfaces to
be equivalent to ‘simpler’ Sobolev norms. For example, the scattering-b-transition
Sobolev norm (see (7)) of a function with support in 𝜌 ≳ 𝜎 is uniformly (as 𝜎 ↘ 0)

$$
\rho \gtrsim \sigma
$$

$$
\sigma \searrow 0)
$$ equivalenttoitsb-Sobolevnorm. Thisisthecontentof[Hin23b,Proposition2.21(2)];
and it also follows directly from the bounded geometry perspective since in such regions, the scattering-b-transition unit cells are the same as the b-unit cells and their
scalingsareessentially 1.Inthesamefashion,werecover[Hin23b,Proposition2.21(1)],
[Hin24c,Corollary3.7](inthesemiclassicalconesetting (12)),andfurthersimilarresults.

Thereareseveralimportantps.d.o.algebraswhich *cannot* bedefinedusingscaled
b.g.structures. Theseincludecertainsecondmicrolocalalgebraswhosesymbolsdonot
lieinthe 𝑆<sub>𝜌,𝛿</sub> symbolclassesofHörmander[Hör71,Definition1.1.1]with 𝜌 = 1−𝛿 and
𝛿 ∈ [0, <sub>2</sub><sup>1</sup>),forexamplethesemiclassicalsecondmicrolocalcalculusdefinedin[SZ99]
for the study of resonances for scattering by convex obstacles, and the refinement of
thecuspcalculusdefinedbyJia[Jia22]toreduceregularitylossesatnormallyhyperbolictrapping. Wealsodonotrecovertheparaboliccalculususedin[GRGH22]forthe
Fredholmanalysisofthetime-dependentSchrödingerequation(seealso[Las77]),or
calculi on certain Lie groups[BFKG12]. Exceptin this final example, one mayhoweverentertaintheideaofdevelopingmodifiednotionsofscalingwhichguaranteethat
coordinatetransformationsacrossunitcellspreservetherelevantlocalstructures(e.g.,
the parabolic scaling in the fibers of the cotangent bundle). Another setting which
ourconstructiondoesnotaddressinasatisfactorywayisthatofperiodicoperatorson
Euclideanspace,e.g., Δ + 𝑉 where 𝑉 isaperiodicpotential;theirtreatmentrequires
ratherdifferentanalytictools.

$$
S _ {\rho , \delta}
$$

$$
\rho = 1 - \delta
$$

$$
\delta \in [ 0, \frac {1}{2})
$$

$$
\Delta + V
$$

1.5. **RelationwithLiealgebrasonmanifoldswithcorners.** Almostallexamples
givenin§1.4.4 wereoriginallyintroducedfromageometricsingularanalysispointof
view: thestartingpointisaLiealgebra 𝒱 ofvectorfieldsonamanifoldwithcorners 𝑀̄
whichonewishestomicrolocalize.<sup>8</sup> FollowingMelrose,spacesof 𝒱-pseudodifferential
operatorsweredefinedviaadescriptionoftheirSchwartzkernelsasdistributionsona
suitableresolution(iteratedblow-up[Mel96]) 𝑀̄𝒱<sup>2</sup> (the 𝒱-doublespace)of 𝑀̄<sup>2</sup> = 𝑀 ×̄ 𝑀̄
which are conormal to the lift diag<sub>𝒱</sub> ⊂ 𝑀̄𝒱<sup>2</sup> of the diagonal diag ⊂ 𝑀̄<sup>2</sup>. To show
𝑀̄
thatthespaceofsuchoperatorsdefinesanalgebra,oneconstructsa 𝒱-*triplespace* 𝑀̄𝒱<sup>3</sup>
withthepropertythatthethreenaturalprojectionmapsdownto 𝑀̄𝒱<sup>2</sup> are *b-fibrations;*
the composition formula then follows from pullback and pushforward theorems for
conormaldistributions[Mel92].

$$
\bar{M}_{\mathcal{V}}^{2}
$$

$$
\bar {M} ^ {2} = \bar {M} \times \bar {M}
$$

$$
\operatorname {d i a g} _ {\mathcal {V}} \subset \bar {M} _ {\mathcal {V}} ^ {2}
$$

$$
g_{\bar{M}}\subset\bar{M}^2
$$

$$
\bar{M}_{\mathcal{V}}^{3}
$$

$$
\bar {M} _ {\mathcal {V}} ^ {2}
$$

Thusfar,thereisnogeneralpurposemethodwhich,givenaLiealgebra 𝒱,produces
thecorrectdouble(letalonetriple)spaces;seehowever[KR23, Mel23]. Inthosecases
whereadoublespacehasbeenwrittendown,theps.d.o.algebra Ψ𝒱 (𝑀) givenbyTheorem 1.5, *inthecasethatallscalingsareequalto* 1 (orboundedawayfrom 0),canbe
characterized(exceptforadifferenceinthenotionsofregularityofthecoefficientsof
operators)toconsistofthoseoperatorswhoseSchwartzkernelshavesupportinacollar
neighborhoodof diag<sub>𝒱</sub>;thisissometimescalledthe verysmall 𝒱-calculus/algebra.

$$
\Psi_{\mathcal{V}}(M)
$$

When 𝒱 isa *Liestructureatinfinity* [ALN04]onacompactmanifoldwithcorners
𝑀̄, i.e., a Lie subalgebra 𝒱 ⊂ 𝒱<sub>b</sub>(𝑀)̄ whose elements span every tangent space over

$$
\mathcal {V} \subset \mathcal {V} _ {\mathrm {b}} (\bar {M})
$$

<sup>8</sup>Thus,whileacentralaimofthepresentpaperistoprovidegeneral-purposetoolsforanalysisonsingular
spacesinthecontextofMelrose’sprogram[Mel90]ongeometricmicrolocalanalysis,ourimplementationis
decidedlynongeometric,asitsidestepsmanifoldswithcornersandgeometriccompactificationsaltogether.

---

theinterior 𝑀 = 𝑀̄<sup>∘</sup>,thenbyaresultofBui[Bui22],theinjectivityradiusofeveryRiemannian 𝒱-metricispositive,andthus 𝒱 inducesaboundedgeometrystructureon 𝑀.
Inturn,thisstructuregivesrisetoanassociatedalgebra Ψ<sub>𝒱,uni</sub>(𝑀) ofuniformps.d.o.s
[Shu92]. Furthermore, Ammann–Lauter–Nistor [ALN07] construct a very small 𝒱calculus by quantizing symbols which are *smooth* down to 𝜕𝑀̄; let us denote their
ps.d.o.algebraby Ψ𝒱,ALN(𝑀)̄ here.<sup>9</sup> Thus,itissolelytheregularityofthecoefficients
oftheps.d.o.s(i.e.,theregularityoftheunderlyingsymbolsinthebasevariables)down
to 𝜕𝑀̄ whichdistinguishestheps.d.o.algebra Ψ𝒱,ALN(𝑀)̄ (whichworkswithsmooth
coefficientson 𝑀̄)fromtheuniformps.d.o.algebra Ψ<sub>𝒱,uni</sub>(𝑀) (whichuses 𝒱-regular
coefficients on 𝑀 = 𝑀̄<sup>∘</sup>) constructed in [Shu92] (or in the present paper when all
scalingsequal 1). Whilethecompositionoftwops.d.o.sin Ψ𝒱,ALN(𝑀)̄ producesauniformps.d.o.(simplybecause Ψ<sub>𝒱,uni</sub>(𝑀) ⊃ Ψ𝒱,ALN(𝑀)̄ isanalgebra),itisnotclearthat
the composition should have smooth coefficients down to 𝜕𝑀̄; this is the advance of
[ALN07].

$$
M = \bar {M} ^ {\circ}
$$

$$
\Psi_{\mathcal{V},\mathrm{uni}}(M)
$$

$$
\Psi_ {\mathcal {V}, \mathrm {A L N}} (\bar {M})
$$

$$
\Psi_ {\mathcal {V}, \mathrm {A L N}} (\bar {M})
$$

$$
\Psi_{\mathcal{V},\mathrm{uni}}(M)
$$

$$
M\;=\;\bar{M}^{\circ})
$$

$$
\Psi_ {\mathcal {V}, \mathrm {A L N}} (\bar {M})
$$

$$
\Psi_{v,\mathrm{uni}}(M)\supset\Psi_{v,\mathrm{ALN}}(\bar{M})
$$

$$
\partial \bar {M}
$$

Insettings(suchastheoneconsideredin§1.4.1)wheretheoperatorLiealgebrais
equal to the Lie structure at infinity<sup>10</sup> 𝒱 but the coefficient Lie algebra 𝒲 is strictly
smaller,i.e., 𝒲 ⊊ 𝒱—whichhappensifandonlyif inf<sub>𝛼</sub> min𝑖=1,. . .,𝑛𝜌<sub>𝛼,𝑖</sub> = 0,i.e.,the
scalingisnontrivial—ourps.d.o.algebra Ψ𝒱 (𝑀) stillcontains Ψ𝒱,ALN(𝑀)̄,buttherelationshipismorecomplex. Firstly,thecoefficientsofelementsof Ψ𝒱 (𝑀) have,atbest,
conormalregularitydownto 𝜕𝑀̄,but Ψ𝒱 (𝑀) doesnottrack *smoothness* downto 𝜕𝑀̄.<sup>11</sup>
Secondly,theSchwartzkernelsofelementsof Ψ𝒱,ALN(𝑀) arelocalizedwithinafinite
distanceofthediagonalasmeasuredby 𝒱,whereasthoseof Ψ𝒱 (𝑀) (ignoringresidual
operators,whoseSchwartzkernelsmayhavefullsupport)arelocalizedwithinafinite
distance of the diagonal *as measured by* 𝒲; the latter localization becomes infinitely
weakernearsequencesofpoints (𝑝, 𝑝) ∈ 𝑀 × 𝑀 whenthesmallestscalingat 𝑝 tends
to 0. (Inparticular, Ψ𝒱 (𝑀) isnota‘verysmall’algebra.) Infullysymbolicsettings,the
flexibilityaffordedbysuchaweakerlocalizationiscrucial,asitpermits Ψ𝒱 (𝑀) (without residual operators) to contain Fredholm parametrices. (As a concrete example,
consider 𝐿 = Δℝ𝑛 +1. AFredholmparametrix 𝑄 of 𝐿,i.e., 𝑄𝐿−𝐼, 𝐿𝑄 −𝐼 arecompacton
𝐿<sup>2</sup>(ℝ<sup>𝑛</sup>),cannothaveSchwartzkernelsupportedinaneighborhood |𝑥−𝑥<sup>′</sup>| ≲ 1 ofthediagonalin ℝ<sub>𝑥</sub><sup>𝑛</sup>×ℝ<sub>𝑥</sub><sup>𝑛</sup><sub>′</sub>;however,aFredholmparametrixsupportedin |𝑥−𝑥<sup>′</sup>| ≲ |𝑥|+|𝑥<sup>′</sup>|+1
does exist,andindeeditexistsin Ψ𝒱<sup>−2</sup>(ℝ<sup>𝑛</sup>) inthenotationof§1.4.1. Itis,infact,given
by(1.22)with 𝑎(𝑥, 𝜉) = (|𝜉|<sup>2</sup> + 1)<sup>−1</sup>. SeeTheorem 3.53 forthegeneralresult.)

$$
\inf_{\alpha}
$$

$$
\mathcal{W}\subsetneq\mathcal{V}
$$

$$
\min _ {i = 1, \dots , n} \rho_ {\alpha , i} = 0, \mathrm {i . e}
$$

$$
\Psi_ {\mathcal {V}} (M)
$$

$$
\Psi_ {\mathcal {V}, \mathrm {A L N}} (\bar {M})
$$

$$
\Psi_{\mathcal{V}}(M)
$$

$$
\Psi_{\mathcal{V}}(M)
$$

$$
\Psi_ {\mathcal {V}, \mathrm {A L N}} (M)
$$

$$
\Psi_{\mathcal{V}}(M)
$$

$$
\mathcal{W};
$$

$$
(p,p)\in M\times M
$$

$$
\Psi_{\mathcal{V}}(M)
$$

$$
\Psi_{\mathcal{V}}(M)
$$

$$
L = \Delta_ {\mathbb {R} ^ {n}} + 1
$$

$$
L ^ {2} \left(\mathbb {R} ^ {n}\right)
$$

$$
\left|x-x^{\prime}\right|\lesssim1
$$

$$
\mathbb {R} _ {x} ^ {n} \times \mathbb {R} _ {x ^ {\prime}} ^ {n}
$$

$$
| x - x ^ {\prime} | \lesssim | x | + | x ^ {\prime} | + 1
$$

$$
\Psi_ {\mathcal {V}} ^ {- 2} \left(\mathbb {R} ^ {n}\right)
$$

$$
a (x, \xi) = \left(| \xi | ^ {2} + 1\right) ^ {- 1}
$$

Returningtosettingswhere 𝒱-doublespacesareavailable,letusnowconsiderthe
fully symbolic case 𝜌<sub>𝛼</sub>̄ → 0. Then the weak localization of elements in our algebra

$$
\bar{\rho}_{\alpha}\rightarrow0
$$

<sup>9</sup>Theconstructionof[ALN07]doesnotrelyontheexistenceofa 𝒱-doublespace. Insomesense,though,
thegroupoidconstructionsin[Deb01, CF03]usedin[Bui22]doconstructaneighborhoodofthe 𝒱-diagonal
ofaputative 𝒱-doublespace.

<sup>10</sup>Moreprecisely: equalto 𝒱 tensoredover 𝒞<sup>∞</sup>(𝑀)̄ withthespaceof 𝒲-regularfunctions;weshallnot
makethisexplicitinthesubsequentdiscussion.

$$
\mathcal {C} ^ {\infty} (\bar {M})
$$

<sup>11</sup>While, inviewof[ALN07], itwouldbeinterestingtodetermineifonecanconstructasubalgebraof
Ψ𝒱 (𝑀) withsmoothcoefficientsdownto 𝜕𝑀̄, weshallnotattemptthishere. Animportantreasonisthat
thesmoothnessofcoefficientsat 𝜕𝑀̄ istoostrongarequirementinapplications. Forexample,innonlinear
geometricproblems, theregularityof, say, themetricon 𝑀 onetriestofindasthesolutionofanonlinear
PDEisoften,atbest,conormalonsomecompactification 𝑀̄;correspondinglythe(non)linearoperatorsone
must study only have conormal coefficients. A concrete example is the analysis in [HV16, HV18], which
utilizes the b-algebra with (finite regularity) conormal coefficients on [0, 1)<sub>𝜏</sub>× 𝑋 where 𝑋 is a (compact)
spatialmanifoldand 𝜏 = 𝑒<sub>−𝑡∗</sub>vanishesatinfinitetimes(𝑡 = ∞).
∗

$$
\Psi_ {\mathcal {V}} (M)
$$

$$
\left[0,1\right)_{\tau}\times X
$$

$$
\left(t_{*}=\infty\right)
$$

$$
\tau = e ^ {- t _ {*}}
$$

---

Ψ𝒱 (𝑀) near diag<sub>𝒱</sub> iscrucialforallowingfortheexistenceoftherefinedprincipalsymbol(1.13). Forexample, inthescatteringsetting(1.15a)–(1.15b), Schwartzkernelsof
elementsof Ψ𝒱<sup>𝑚</sup>(ℝ<sup>𝑛</sup>) (againignoringresidualoperators)areoftheform

$$
\Psi_{\mathcal{V}}(M)
$$

$$
g_{\mathcal{V}}
$$

$$
\Psi_{\mathcal{V}}^{m}(\mathbb{R}^{n})
$$

(1.22)

$$
K _ {A} \left(x, x ^ {\prime}\right) = (2 \pi) ^ {- n} \int e ^ {i \left(x - x ^ {\prime}\right) \cdot \xi} \chi \left(\frac {\left| x - x ^ {\prime} \right|}{\left| x \right| + \left| x ^ {\prime} \right| + 1}\right) a (x, \xi) \mathrm {d} \xi | \mathrm {d} x ^ {\prime} |,
$$

where 𝜒 ∈ 𝒞<sub>c∞</sub>(ℝ) equals 1 near 0;thus,theyarelocalizedtoanasymptoticallyconic
neighborhoodof {𝑥 = 𝑥<sup>′</sup>} ratherthantoaneighborhood |𝑥 − 𝑥<sup>′</sup>|≤𝐶. Fromtheperspective of the scattering double space [Mel94, §21] of ℝ<sup>𝑛</sup>, the cutoff 𝜒 is equal to 1
not only near the scattering diagonal but also in a full neighborhood of the scattering front face. Operators of the form (1.22) thus lie in what one might call the *fairly
small* (but not very small) scattering calculus. (The adjective ‘fairly small’<sup>12</sup> reflects
the vanishing of 𝐾𝐴(𝑥, 𝑥<sup>′</sup>) when 𝑥 → ∞ while 𝑥<sup>′</sup> remains fixed, as enforced by the
cutoff 𝜒. Forexample, (Δ + 1)<sup>−1</sup> isascatteringps.d.o.butitsSchwartzkernelhasfull
support and is thus not of the form (1.22); it *is,* however, the sum of an operator of
theform(1.22)andaresidualoperator,whichheremeansanoperatorwithSchwartz
kernelin 𝒮(ℝ<sup>𝑛</sup> × ℝ<sup>𝑛</sup>).) WealsorecallthattheFouriertransformofSchwartzkernels
alongthe(vectorspace)fibersofthescatteringfrontfacegivesrise, geometrically, to
theboundaryprincipalsymbolofthescatteringcalculus;thus,itisnecessarytolocalize
onlyweakly,asin(1.22),inordertocapturethisboundaryprincipalsymbol: sharper
localizationusingcutoffsin 𝑥 − 𝑥<sup>′</sup> wouldaltertherestrictionsofSchwartzkernelsto
the scattering front face. — The semiclassical setting on ℝ<sup>𝑛</sup> is similar: semiclassical
ps.d.o.swithuniformlysmoothcoefficientshaveSchwartzkernels
<sup>′</sup>

$$
\chi \in \mathcal {C} _ {\mathrm {c}} ^ {\infty} (\mathbb {R})
$$

$$
0;
$$

$$
\{x = x ^ {\prime} \}
$$

$$
| x - x ^ {\prime} | \leq C.
$$

$$
\overline{\mathbb{R}^n}
$$

$$
\chi
$$

$$
K _ {A} \left(x, x ^ {\prime}\right)
$$

$$
x\to\infty
$$

$$
x^{\prime}
$$

$$
(\Delta + 1) ^ {- 1}
$$

$$
\chi.
$$

$$
\mathcal {S} \left(\mathbb {R} ^ {n} \times \mathbb {R} ^ {n}\right).)
$$

$$
x - x ^ {\prime}
$$

$$
\mathbb{R}^n
$$

$$
(2 \pi) ^ {- n} \int e ^ {i (x - x ^ {\prime}) \cdot \xi / h} \chi (| x - x ^ {\prime} |) a (h, x, \xi) d \xi \frac {\left| \mathrm {d} x ^ {\prime} \right|}{h ^ {n}}
$$

andtheFouriertransformoftheirrestrictiontothesemiclassicalfrontface—whichisa
𝑥−𝑥′
bundleofvectorspaces,withcoordinate,overthediagonal diag<sub>ℝ</sub>𝑛(see[BGIM22,
ℎ
§4])—givesthesemiclassicalprincipalsymbol(i.e., 𝑎(0, 𝑥, 𝜉)). (Bycontrast,bounded
|𝑥−𝑥′|
geometryps.d.o.swouldfeaturealocalizationby 𝜒() whichdestroysthisprinciℎ
palsymbol.)

$$
\frac {x - x ^ {\prime}}{h}
$$

$$
\mathrm {a g} _ {\mathbb {R} ^ {n}}
$$

$$
(i. e., a (0, x, \xi))
$$

$$
\chi(\frac{|x-x'|}{h})
$$

1.6. **Furtherremarksonapplicabilityandlimitations.** Weendtheintroduction
bypointingoutthemaindisadvantagesofthe(scaled)boundedgeometryperspective
espousedinthepresentpaper.

(1) Generalizedinversesofelliptic 𝒱-operatorstypicallydonotexistin Ψ𝒱 (except
infullysymbolicsettings).

$$
\Psi_{\mathcal{V}}
$$

(2) We do not have access to noncommutative normal operators, i.e., restriction
mapsfrom Ψ𝒱 to *noncommutative<sup>13</sup>* algebrasofoperatorsonboundaryhypersurfaces, whenmicrolocalizingLiealgebras 𝒱 onmanifoldswithcorners 𝑀̄.
Thereasonisthatweareonlyabletokeeptrackofconormal(butnotsmooth)
regularityof coefficients/symbols down tothe boundary hypersurfaces of 𝑀̄,

$$
\Psi_{\mathcal{V}}
$$

<sup>12</sup>Wecannotusetheadjective‘small’heresincethisalreadyhasameaninginthecontextoftheb-calculus
[Mel93, Chapter 4]: it refers to the rapid vanishing of Schwartz kernels of b-ps.d.o.s at the left and right
boundaryhypersurfacesoftheb-doublespace.

<sup>13</sup>Normal operators valued in *commutative* algebras arise for example in the scattering calculus as
the boundary principal symbol, i.e., the equivalence class 𝑆<sup>𝑚</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>ℝ<sup>𝑛</sup>)/⟨𝑥⟩<sup>−1</sup>𝑆<sup>𝑚</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>ℝ<sup>𝑛</sup>) in the notation
of§1.4.1. Therefinedprincipalsymbol(1.13) *does* capturethese.

$$
S^{m}(^{v}T^{*}\mathbb{R}^{n})/\langle x\rangle^{-1}S^{m}(^{v}T^{*}\mathbb{R}^{n})
$$ whereas normal operators are obtained by restricting (‘freezing’) coefficients
at a boundary hypersurface. Typically, a ps.d.o. algebra Ψ𝒱 (𝑀)̄ on a smooth
manifold with corners 𝑀̄ that is built from a Lie algebra at infinity 𝒱 comes
equipped with noncommutative normal operators at those boundary hypersurfaces 𝐻 ⊂ 𝜕𝑀̄ for which it is not the case that [𝒱, 𝒱] ⊂ 𝜌<sub>𝐻</sub>𝒱 for a defin-
∞
ing function 𝜌<sub>𝐻</sub> ∈ 𝒞 (𝑀)̄ of 𝐻. (Contrast this with Remark 1.6.) A standardexampleisthenormaloperatorofab-ps.d.o.,calledindicialoperatorin
[Mel93,§4.15].

$$
\Psi_{\mathcal{V}}(\bar{M})
$$

$$
H\subset\partial\bar{M}
$$

$$
[\mathcal{V},\mathcal{V}]\subset\rho_{H}\mathcal{V}
$$

$$
\rho_ {H} \in \mathcal {C} ^ {\infty} (\bar {M})
$$

Itappearsthatthefullpowerofthegeometricmicrolocalapproachisrequiredwhen
oneneedseitherofthese,asthedefinitionofa *large* 𝒱-calculus(whoseSchwartzkernels may have nontrivial behavior also on those boundary hypersurfaces of the 𝒱doublespacewhichdonotintersectthe 𝒱-diagonal,orwhich,moregenerally,arenot
atafinitedistancefromitasmeasuredby 𝒲)isunavoidable. Recentexamplesinclude
[GH08, GH09b, GHS13, GS14, AGR17, GTV20, FGS23, Nüt24].

Wefurtherpointoutthatif 𝒱 isnotfullysymbolic,i.e., 𝜌̄ doesnottendto 0 atinfinity,
thenthestudyofaPDE 𝑃𝑢 = 𝑓 where 𝑃 isa 𝒱-(pseudo)differentialoperator *onlyusing*
Ψ𝒱 cannot,ingeneral,yieldFredholm(letaloneinvertibility)propertiesof 𝑃.<sup>14</sup> (The
bestonecantypicallygetisaprecise 𝒱-regularitytheory.) Thereasonforthisisthat
usageofsymbolicpropertiesof 𝒱-ps.d.o.sonlyenablesonetocontrol 𝑢 ina 𝒱-Sobolev
space 𝐻𝒱<sup>𝑠</sup> intermsof 𝑃𝑢 insomeother 𝒱-Sobolevspace plus anerrortermthatisofthe
form ‖𝑢‖<sub>𝜌</sub>−𝑁̄= ‖𝜌<sup>𝑁</sup>̄𝑢‖<sub>𝐻−𝑁</sub>, i.e., weaker in terms of regularity and 𝜌-weight than̄
𝐻−𝑁𝒱 𝒱
‖𝑢‖<sub>𝐻𝒱</sub>𝑠. (Cf.(1.8)where 𝜌̄ = 1.) Asaconcreteexample, themostpreciseparametrix
onecanconstructforanelliptic 𝒱-operator 𝑃 ∈ Ψ𝒱<sup>𝑚</sup> usingthesymbolcalculusofthe
∞ −∞
𝒱-algebra is an operator 𝑄 ∈ Ψ𝒱<sup>−𝑚</sup> such that 𝑅 = 𝑄𝑃 − 𝐼 ∈ 𝜌̄Ψ𝒱; therefore 𝑢 =
𝑄𝑃𝑢 + 𝑅𝑢, and taking 𝐻𝒱<sup>𝑠</sup>-norms yields ‖𝑢‖<sub>𝐻𝒱</sub>𝑠 ≲ ‖𝑃𝑢‖<sub>𝐻𝒱</sub>𝑠−𝑚 + ‖𝑢‖<sub>𝜌</sub>−𝑁 <sub>𝐻−𝑁</sub>. But the
̄𝒱
inclusion 𝜌<sup>−𝑁</sup>̄ 𝐻𝒱<sup>−𝑁</sup> ↪ 𝐻𝒱<sup>𝑠</sup> isnotcompactwhen 𝜌̄ 6→ 0 atinfinity(seethediscussion
afterthestatementofTheorem 3.21). Theupshotisthattheanalysisof 𝑃 innotfully
symbolicsettingsmust,ingeneral,involvethestudyofappropriatemodeloperatorsof
𝑃 ‘atinfinity’,whichour Ψ𝒱 doesnotprovideaccessto.

$$
\bar{\rho}
$$

$$
P u=f
$$

$$
\mathcal{V}-
$$

$$
\Psi_{\mathcal{V}}
$$

$$
P.^{14}
$$

$$
H_{\mathcal{V}}^{s}
$$

$$
\left\|u\right\|_{\bar{\rho}^{-N}H_v^{-N}}=\left\|\bar{\rho}^N u\right\|_{H_v^{-N}}
$$

$$
\bar {\rho} - \mathrm {w e i g h}
$$

$$
\|u\|_{H^s_{\mathcal{V}}}
$$

$$
\bar {\rho} = 1.)
$$

$$
P \in \Psi_ {\mathcal {V}} ^ {m}
$$

$$
u=
Q\in\Psi_{\mathcal{V}}^{-m}
$$

$$
R=Q P-I\in\bar{\rho}^{\infty}\Psi_{V}^{-\infty}
$$

$$
Q P u + R u,
$$

$$
H_{V}^{s}-n\alpha\mathrm{rms}
$$

$$
\left\|u\right\|_{H_{v}^{s}}\lesssim\left\|P u\right\|_{H_{v}^{s-m}}+\left\|u\right\|_{\bar{\rho}^{-N}H_{v}^{-N}}
$$

$$
\bar {\rho} ^ {- N} H _ {\mathcal {V}} ^ {- N} \hookrightarrow H _ {\mathcal {V}} ^ {s}
$$

$$
\bar {\rho} 6 \rightarrow 0
$$

$$
\Psi_{\mathcal{V}}
$$

On the other hand, in many applications of the calculi in §1.4.4 both to elliptic
andnonellipticproblems,notonlythefirstbutalsotheseconddisadvantageisirrelevant:differentialoperatorsofinterest(whichonestudiesusingmicrolocal tools)which
havesufficientlyregularcoefficientsonsuitablemanifoldswithcorners *do* havewelldefinednormaloperators(givenbyrestrictingtheircoefficients,suitablyinterpreted,
toappropriateboundaryhypersurfaces)—whichinturncanoftenbestudiedusing(parameterized)scaledb.g.ps.d.o.sontherespectiveboundaryhypersurfacesafterpassing
toaMellinorFouriertransforminadefiningfunctionforthatboundaryhypersurface.
The key analytic input here is a precise relationship between operators and function
spaceson 𝑀 = ℝ<sub>𝑡</sub> × 𝑋 andparameterizedoperatorsandfunctionspaceson 𝑋 (where,
forpresentdiscussion, oneshouldthinkof 𝑒<sup>−𝑡</sup> asadefiningfunctionforaboundary
hypersurface 𝑋 ofinterest)whichisdescribedinPropositions 4.16 and 4.19.

$$
M = \mathbb {R} _ {t} \times X
$$

$$
e^{-t}
$$

<sup>14</sup>Thereareimportantexceptionsofnotfullysymbolicsettingswhentheprincipalsymbol *does* control
themappingpropertiesofa *family* ofoperatorsincertainparameterranges. Themostimportantexampleis
thesemiclassicalsetting,inwhichonestartswithascaledb.g.structure {(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>, 𝜌<sub>𝛼</sub>)},usestheparameter
space 𝑃 = (0, 1)<sub>ℎ</sub>,anddefinesaparameterizedscaledb.g.structurevia 𝑈<sub>ℎ,𝛼</sub>= 𝑈<sub>𝛼</sub>, 𝜙<sub>ℎ,𝛼</sub>= 𝜙<sub>𝛼</sub>, 𝜌<sub>ℎ,𝛼</sub>= ℎ𝜌<sub>𝛼</sub>.
Thenresidualoperatorshave *small* operatornormson 𝐿<sup>2</sup>,say,when ℎ issmall,andthereforeellipticitydoes
implyinvertibilityforsmall ℎ. SeeRemark 3.61.

$$
\left\{\left(U _ {\alpha}, \phi_ {\alpha}, \rho_ {\alpha}\right) \right\}
$$

$$
P = (0, 1) _ {h}
$$

$$
U _ {h, \alpha} = U _ {\alpha}, \phi_ {h, \alpha} = \phi_ {\alpha}, \rho_ {h, \alpha} = h \rho_ {\alpha}
$$

$$
L^{2}
$$

---

## 2. Aspectsofboundedgeometrystructures

Weconsideraboundedgeometrystructure 𝔅 = {(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>) ∶ 𝛼 ∈ 𝒜} onthemanifold
𝑀.

$$
\mathfrak {B} = \left\{\left(U _ {\alpha}, \phi_ {\alpha}\right): \alpha \in \mathcal {A} \right\}
$$

(1) In§2.1,weexplaininwhatsensespacesofuniformlysmoothfunctionsorvectorfieldsdetermine 𝔅 (seeProposition 2.3);

(2) in§2.2,wediscussmetricson (𝑀, 𝔅);

(3) in§2.3,weproveresultsregardingpartitionsandrefinementsof (𝑀, 𝔅);

(4) in§2.4 finally,wediscussanalyticnotionsrelatedtothe *uniformcompactification* 𝔲𝑀 of 𝑀,asmotivatedinRemark 1.9.

∞
2.1. Compatibility and uniqueness. The space 𝒞<sub>uni,𝔅</sub>(𝑀; 𝑇𝑀) of uniformly
∞
bounded vector fields is a module over 𝒞<sub>uni,𝔅</sub>(𝑀). It is also a Lie algebra since for
two vector fields on (−2, 2)<sup>𝑛</sup>, the 𝒞<sup>𝑘</sup>-norms of the coefficients of their commutator
are bounded by the product of their 𝒞<sup>𝑘+1</sup>-norms. We shall explain in which sense
∞ ∞
𝒞<sub>uni,𝔅</sub>(𝑀) and 𝒞<sub>uni,𝔅</sub>(𝑀; 𝑇𝑀) (individually)determine 𝔅.

$$
\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^{\infty}(M;T M)
$$

$$
\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^{\infty}(M)
$$

$$
(- 2, 2) ^ {n}
$$

$$
\mathcal{C}^{k}.
$$

$$
\mathcal {C} ^ {k + 1}
$$

$$
\mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M)
$$

$$
\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^{\infty}(M;T M)
$$

**Definition 2.1** (Compatibility of b.g. structures).
{(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>) ∶ 𝛼 ∈ 𝒜} and 𝔅̃ = {(𝑈̃, 𝜙<sub>𝛼</sub>̃) ∶ ̃𝛼 ∈ 𝒜}̃. Set 𝑈
𝛼̃ ̃
−1̃̃
𝜙<sub>𝛼</sub> ((− <sup>3</sup>/<sub>2</sub>, <sub>2</sub><sup>3</sup>)<sup>𝑛</sup>).

Consider two b.g. structures 𝔅 =
′ ̃
<sub>𝛼′</sub> ≔ 𝜙<sup>−1</sup><sub>𝛼</sub> ((− <sub>2</sub><sup>3</sup>, <sup>3</sup>/<sub>2</sub>)<sup>𝑛</sup>) and 𝑈̃<sub>𝛼</sub> ≔

$$
\mathfrak {B} =
\{(U _ {\alpha}, \phi_ {\alpha}): \alpha \in \mathcal {A} \}
$$

$$
\tilde{\mathfrak{B}}=\{(\tilde{U}_{\tilde{\alpha}},\tilde{\phi}_{\tilde{\alpha}}):\tilde{\alpha}\in\tilde{\mathcal{A}}\}
$$

$$
U _ {\alpha} ^ {\prime} := \phi_ {\alpha} ^ {- 1} \left(\left(- \frac {3}{2}, \frac {3}{2}\right) ^ {n}\right)
$$

$$
\tilde {U} _ {\bar {\alpha}} ^ {\prime} :=
\tilde {\phi} _ {\bar {\alpha}} ^ {- 1} \left(\left(- \frac {3}{2}, \frac {3}{2}\right) ^ {n}\right)
$$

(1) 𝔅 is *coarser* than 𝔅̃ (denoted 𝔅 ≥ 𝔅̃)ifthemaps

$$
\tilde{\mathfrak{B}}
$$

$$
\mathfrak {B} \geq \tilde {\mathfrak {B}})
$$

(2.1)

$$
\phi_{\alpha}\circ\tilde{\phi}_{\tilde{\alpha}}^{-1}:\tilde{\phi}_{\tilde{\alpha}}(U_{\alpha}^{\prime}\cap\tilde{U}_{\tilde{\alpha}}^{\prime})\rightarrow\phi_{\alpha}(U_{\alpha}^{\prime}\cap\tilde{U}_{\tilde{\alpha}}^{\prime})
$$

areuniformly(in 𝛼 ∈ 𝒜, ̃𝛼 ∈ 𝒜)boundedwithallderivatives.̃

$$
\alpha\in\mathcal{A},\tilde{\alpha}\in\tilde{\mathcal{A}})
$$

(2) 𝔅 and 𝔅̃ are *compatible* if 𝔅 ≥ 𝔅̃ and 𝔅 ≥ 𝔅̃.

$$
\tilde{\mathfrak{B}}
$$

$$
\mathfrak {B} \geq \tilde {\mathfrak {B}}
$$

$$
\tilde {\mathfrak {B}} \geq \mathfrak {B}.
$$

′ ̃
(3) 𝔅 is strongly coarser than 𝔅̃ if the maps (2.1) with 𝑈<sub>𝛼</sub>, 𝑈̃𝛼̃in place of 𝑈<sub>𝛼′</sub>, 𝑈̃<sub>𝛼</sub>
areuniformlyboundedwithallderivatives. Similarly, 𝔅 is *stronglycompatible*
with 𝔅̃ if 𝔅 isstronglycoarserthan 𝔅̃ andviceversa.

$$
\tilde{\mathfrak{B}}
$$

$$
U _ {\alpha}, \tilde {U} _ {\tilde {\alpha}}
$$

$$
U_{\alpha}^{\prime},\tilde{U}_{\tilde{\alpha}}^{\prime}
$$

∞ ∞
Thus, 𝔅 ≥ 𝔅̃ implies 𝒞<sub>uni,𝔅</sub>(𝑀) ⊂ 𝒞<sub>uni,</sub> (𝑀). Roughlyspeaking, 𝔅 ≥ 𝔅̃ meansthat
𝔅̃
theunitcellsof 𝔅 arelargerthanthoseof 𝔅̃.

$$
\mathfrak {B} \geq \tilde {\mathfrak {B}}
$$

$$
\mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M) \subset \mathcal {C} _ {\mathrm {u n i}, \tilde {\mathfrak {B}}} ^ {\infty} (M)
$$

$$
\mathfrak {B} \geq \tilde {\mathfrak {B}}
$$

*Remark* 2.2(Equivalenceclasses). Towardsananalogywithsmoothstructuresonmanifolds, wenotethefollowing. Giventwob.g.structures 𝔅 and 𝔅̃ asinDefinition 2.1,
letuscall 𝔅 and 𝔅̃ *equivalent* if 𝔅 ∪ 𝔅̃ isab.g.structureaswell. Thisisequivalentto
𝔅 and 𝔅̃ beingstronglycompatible,asparts (1) and (2) ofDefinition 1.2 areautomatic
for 𝔅 ∪ 𝔅̃,whilepart (3) isthecontentofDefinition 2.1(3). Itwouldthenbenaturalto
call 𝔅 (or 𝔅̃)ab.g.atlas,andtoreservetheterminology‘b.g.structure’foranequivalenceclassofb.g.atlases. However, fortechnicalreasons, e.g., intheproofofProposition 2.3 below,theweakernotionofcompatibilityintroducedinDefinition 2.1(2) is
slightlymoreconvenienttoworkwith(andleadstoslightlystrongerstatements,e.g.,
asregardstheindependenceofclassesoffunctionsandoperatorsonthechoiceofb.g.
structures modulo mere *compatibility).* Hence, we do not adopt this terminology in
thispaper.

$$
\tilde{\mathfrak{B}}
$$

$$
\tilde{\mathfrak{B}}
$$

The shrinkage to (−<sub>2</sub><sup>3</sup>, <sup>3</sup>/<sub>2</sub>)<sup>𝑛</sup> is inconsequential in the following sense. Fix a diffeomorphism Ψ ∶ (− <sub>2</sub><sup>3</sup>, <sup>3</sup>/<sub>2</sub>)<sup>𝑛</sup> → (−2, 2)<sup>𝑛</sup> whichistheidentityon [−1, 1]<sup>𝑛</sup>. Then:

$$
\left(- \frac {3}{2}, \frac {3}{2}\right) ^ {n}
$$

$$
\Psi:\left(-\frac{3}{2},\frac{3}{2}\right)^n\xrightarrow{-2}(-2,2)^n
$$

$$
\left[-1,1\right]^n
$$

---

(1) Define 𝜙<sup>′𝛼</sup> ≔ Ψ ∘ 𝜙<sub>𝛼</sub>|<sub>𝑈</sub><sub>𝛼</sub>′; then 𝔅<sup>′</sup> ≔ {(𝑈<sub>𝛼′</sub>, 𝜙<sup>′𝛼</sup>)} and 𝔅 arestronglycompatible
(and thus give rise to the same notions of uniformly bounded smooth functions,etc.).

$$
\phi_ {\alpha} ^ {\prime} := \Psi \circ \phi_ {\alpha} | _ {U _ {\alpha} ^ {\prime}}
$$

$$
\mathfrak {B} ^ {\prime} := \left\{\left(U _ {\alpha} ^ {\prime}, \phi_ {\alpha} ^ {\prime}\right) \right\}
$$

̃′ ̃̃
(2) Suppose 𝔅, 𝔅̃ arecompatible. Define 𝜙<sup>′𝛼</sup>̃similarlyto 𝜙<sup>′𝛼</sup> andset 𝔅̃<sup>′</sup> ≔ {(𝑈̃<sub>𝛼</sub>, 𝜙<sup>′𝛼</sup>̃)}.
Thentheb.g.structures 𝔅<sup>′</sup> and 𝔅̃<sup>′</sup> arestronglycompatible.

$$
\mathfrak{B}^{\prime}
$$

$$
\tilde{\phi}'_{\tilde{\alpha}}
$$

$$
\phi_ {\alpha} ^ {\prime}
$$

$$
\tilde{\mathfrak{B}}'
$$

$$
\tilde{\mathfrak{B}}^{\prime}:=\{(\tilde{U}_{\tilde{\alpha}}^{\prime},\tilde{\phi}_{\tilde{\alpha}}^{\prime})\}
$$

**Proposition2.3** (Uniquenessofb.g.structures). *Let* 𝔅 *and* 𝔅̃ *betwob.g.structureson*
𝑀. *Then* 𝔅 *and* 𝔅̃ *arecompatibleifandonlyifeitherofthefollowingconditionsholds:*
∞ ∞

$$
\mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M) = \mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M);
$$

<sub>uni,𝔅</sub>
∞
(2) 𝒞<sub>uni,𝔅</sub>(𝑀; 𝑇𝑀) = 𝒞

<sub>uni,</sub>
𝔅̃
∞
<sub>uni,</sub> (𝑀; 𝑇𝑀).
𝔅̃

$$
\mathcal{C}_{\mathrm{uni},\tilde{\mathfrak{g}}}^{\infty}(M;T M)=\mathcal{C}_{\mathrm{uni},\tilde{\mathfrak{g}}}^{\infty}(M;T M).
$$

∞
Proof. Fix 𝜒 ∈ 𝒞 ((− <sub>2</sub><sup>3</sup>, <sup>3</sup>/<sub>2</sub>)<sup>𝑛</sup>) tobeequalto 1 on [−1, 1]<sup>𝑛</sup>. Sinceasmoothfunction 𝑓,
∞ ∞
resp.vectorfield 𝑊 on 𝑀 liesin 𝒞<sub>uni,𝔅</sub>(𝑀),resp. 𝒞<sub>uni,𝔅</sub>(𝑀; 𝑇𝑀) ifandonlyif 𝜒⋅(𝜙<sub>𝛼</sub>)<sub>∗</sub>𝑓,
resp. 𝜒 ⋅ (𝜙<sub>𝛼</sub>)<sub>∗</sub>𝑊 is uniformly bounded, resp. has uniformly bounded coefficients in
∞
𝒞 ((−2, 2)<sup>𝑛</sup>),thecompatibilityof 𝔅 and 𝔅̃ impliesboth (1) and (2).

$$
\chi \in \mathcal {C} ^ {\infty} \left(\left(- \frac {3}{2}, \frac {3}{2}\right) ^ {n}\right)
$$

$$
\left[-1,1\right]^n
$$

$$
\mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M)
$$

$$
f,
$$

$$
\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^{\infty}(M;T M)
$$

$$
\chi \cdot \left(\phi_ {\alpha}\right) _ {*} f,
$$

$$
\chi\cdot(\phi_{\alpha})
$$

$$
\mathcal {C} ^ {\infty} \left((- 2, 2) ^ {n}\right)
$$

Wefirstprovethatcondition (1) impliesthecompatibilityof 𝔅 and 𝔅̃. Weneedto
∞ −1̃̃
prove uniform 𝒞-bounds on (− <sup>3</sup>/<sub>2</sub>, <sup>3</sup>/<sub>2</sub>)<sup>𝑛</sup> ∋ 𝑝 ↦ (𝜙<sub>𝛼</sub> ∘ 𝜙<sub>𝛼</sub>)<sup>𝑖</sup>(𝑝) for all 𝑖, 𝛼, ̃𝛼. Now, if
∞
𝜒 ∈ 𝒞 ((−2, 2)<sup>𝑛</sup>) equals 1 on [− <sub>2</sub><sup>3</sup>, <sup>3</sup>/<sub>2</sub>]<sup>𝑛</sup>, thenthefamilyoffunctions 𝑓<sub>𝛼,𝑖</sub> ≔ 𝜙<sup>∗𝛼</sup>(𝜒𝑥<sup>𝑖</sup>),
∞ ∞
where 𝛼 ∈ 𝒜 and 𝑖 = 1,..., 𝑛,isaboundedsubsetof 𝒞<sub>uni,𝔅</sub>(𝑀). Since 𝒞<sub>uni,𝔅</sub>(𝑀) and
∞ ∞ ∞
𝒞<sub>uni,</sub> (𝑀) areFréchetspaces,theidentitymap 𝒞<sub>uni,𝔅</sub>(𝑀) → 𝒞<sub>uni,</sub> (𝑀) iscontinuous
𝔅̃ 𝔅̃
∞
bytheclosedgraphtheorem;therefore, {𝑓<sub>𝛼,𝑖</sub>} isuniformlyboundedin 𝒞<sub>uni,</sub> (𝑀). This
𝔅̃
∞ −1̃̃−1̃̃
nowimpliestheuniformboundednessin 𝒞 of (𝜙<sub>𝛼</sub>)<sup>∗</sup>𝑓<sub>𝛼,𝑖</sub> = (𝜙<sub>𝛼</sub> ∘ 𝜙<sub>𝛼</sub>)<sup>∗</sup>(𝜒𝑥<sup>𝑖</sup>) andthus
−1̃̃ ̃
ofthefunction (𝜙<sub>𝛼</sub>∘𝜙<sub>𝛼</sub>)<sup>𝑖</sup> restrictedto 𝜙<sub>𝛼</sub>̃(𝜙<sup>−1</sup><sub>𝛼</sub> ((− <sub>2</sub><sup>3</sup>, <sup>3</sup>/<sub>2</sub>)<sup>𝑛</sup>)∩𝑈̃𝛼̃) since 𝜒 = 1 ontheimage
−1̃̃
ofthissetunder 𝜙<sub>𝛼</sub> ∘ 𝜙<sub>𝛼</sub>. Thisimpliestheuniformboundednessofthemaps(2.1),so
𝔅 ≥ 𝔅̃. Theotherdirection 𝔅 ≥ 𝔅̃ isprovedbyreversingtherolesof 𝔅 and 𝔅̃.

$$
\mathcal{C}^{\infty}
$$

$$
(-\frac{3}{2},\frac{3}{2})^{n}\ni p\mapsto(\phi_{\alpha}\circ\tilde{\phi}_{\tilde{\alpha}}^{-1})^{i}(p)
$$

$$
i, \alpha , \tilde {\alpha}.
$$

$$
\chi \in \mathcal {C} ^ {\infty} ((- 2, 2) ^ {n})
$$

$$
[ - \frac {3}{2}, \frac {3}{2} ] ^ {n}
$$

$$
f_{\alpha,i}:=\phi_{\alpha}^{*}(\chi x^{i})
$$

$$
\alpha \in \mathcal {A}
$$

$$
i = 1, \dots , n
$$

$$
\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^{\infty}(M)
$$

$$
\mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M)
$$

$$
\mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M) \rightarrow \mathcal {C} _ {\mathrm {u n i}, \bar {\mathfrak {B}}} ^ {\infty} (M)
$$

$$
\mathcal {C} _ {\mathrm {u n i}, \tilde {\mathfrak {B}}} ^ {\infty} (M)
$$

$$
\{f _ {\alpha , i} \}
$$

$$
\mathcal {C} _ {\mathrm {u n i}, \tilde {\mathfrak {B}}} ^ {\infty} (M)
$$

$$
\mathcal{C}^{\infty}
$$

$$
\left(\tilde {\phi} _ {\bar {\alpha}} ^ {- 1}\right) ^ {*} f _ {\alpha , i} = \left(\phi_ {\alpha} \circ \tilde {\phi} _ {\bar {\alpha}} ^ {- 1}\right) ^ {*} \left(\chi x ^ {i}\right)
$$

$$
\left(\phi_ {\alpha} \circ \tilde {\phi} _ {\bar {\alpha}} ^ {- 1}\right) ^ {i}
$$

$$
\tilde {\phi} _ {\tilde {\alpha}} \left(\phi_ {\alpha} ^ {- 1} \left(\left(- \frac {3}{2}, \frac {3}{2}\right) ^ {n}\right) \cap \tilde {U} _ {\tilde {\alpha}}\right)
$$

$$
\chi = 1
$$

$$
\phi_ {\alpha} \circ \tilde {\phi} _ {\bar {\alpha}} ^ {- 1}
$$

$$
\mathfrak {B} \geq \tilde {\mathfrak {B}}
$$

$$
\tilde {\mathfrak {B}} \geq \mathfrak {B}
$$

Thatcondition (2) impliesthecompatibilityof 𝔅 and 𝔅̃ canbeprovedinasimilar
manner,nowconsideringtheuniformlyboundedfamilyofvectorfields 𝜙<sup>∗𝛼</sup>(𝜒𝜕<sub>𝑖</sub>). Alternatively, one can first show that (2) implies (1) and thus reduce to a case already
treated. Tothisend,weclaimthat

$$
\phi_{\alpha}^{*}(\chi\partial_{i})
$$

(2.2)

$$
\{u\in\mathcal{C}^{\infty}(M):u V\in\mathcal{C}_{\mathbf{uni},\mathfrak{B}}^{\infty}(M;T M)\forall V\in\mathcal{C}_{\mathbf{uni},\mathfrak{B}}^{\infty}(M;T M)\}=\mathcal{C}_{\mathbf{uni},\mathfrak{B}}^{\infty}(M).
$$

∞ ∞
(Thisallowsonetorecover 𝒞<sub>uni,𝔅</sub>(𝑀) from 𝒞<sub>uni,𝔅</sub>(𝑀; 𝑇𝑀) andthesmoothstructureon
𝑀.) Theinclusion‘⊇’in(2.2)isclear. Fortheconverse,supposewearegivenasmooth
∞
function 𝑢 ∉ 𝒞<sub>uni,𝔅</sub>(𝑀). Then there exists a sequence 𝛼<sub>𝑖</sub> in 𝒜 such that (𝜙<sup>−1</sup><sub>𝛼</sub>)<sup>∗</sup>𝑢 is
𝑖
∞
unboundedin 𝒞 ((− <sup>3</sup>/<sub>2</sub>, <sup>3</sup>/<sub>2</sub>)<sup>𝑛</sup>) andthusin 𝒞<sup>𝑘</sup> forsome 𝑘. Ifoneelementof 𝒜 appears
infinitelyoften,passtothecorrespondingconstantsubsequenceof {𝛼<sub>𝑖</sub>};otherwise,by
Definition 1.2(1), we may pass to a subsequence such that the sets 𝑈<sub>𝛼</sub> are pairwise
𝑖
disjoint. Upon passing to a further subsequence, there exist a multiindex 𝛽 ∈ ℕ<sub>0</sub><sup>𝑛</sup>,
|𝛽| ≤ 𝑘,andasequenceofpoints 𝑥<sub>𝑖</sub> ∈ (− <sub>2</sub><sup>3</sup>, <sup>3</sup>/<sub>2</sub>)<sup>𝑛</sup> convergingtosomelimit ̄𝑥 ∈ [− <sub>2</sub><sup>3</sup>, <sup>3</sup>/<sub>2</sub>]<sup>𝑛</sup>
suchthat |(𝜕<sup>𝛽</sup>(𝜙<sup>−1</sup><sub>𝛼</sub>)<sup>∗</sup>𝑢)(𝑥<sub>𝑖</sub>)| → ∞. Fixnow 𝜒 ∈ 𝒞c∞((−2, 2)<sup>𝑛</sup>) tobeequalto 1 near ̄𝑥.
𝑖
If 𝛼<sub>𝑖</sub> = 𝛼 is constant, set 𝑉 = 𝜙<sup>∗𝛼</sup>(𝜒𝜕<sub>1</sub>), and otherwise set 𝑉 = ∑<sub>𝑖</sub> 𝜙<sup>∗𝛼</sup><sub>𝑖</sub>(𝜒𝜕<sub>1</sub>); in both
∞
cases, 𝑉 ∈ 𝒞<sub>uni,𝔅</sub>(𝑀; 𝑇𝑀). Theninthecharts 𝜙<sub>𝛼</sub><sub>𝑖</sub>, thefirstcomponentofthevector
∞
field 𝑢𝑉 has 𝜕<sup>𝛽</sup>-derivativeat 𝑥<sub>𝑖</sub> tendingtoinfinity;so 𝑢𝑉 ∉ 𝒞<sub>uni,𝔅</sub>(𝑀; 𝑇𝑀),finishing
theproof. □

$$
\mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M)
$$

$$
\supset^ {\prime}
$$

$$
\notin \mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M)
$$

$$
\alpha_{i}
$$

$$
\left(\phi_ {\alpha_ {i}} ^ {- 1}\right) ^ {*} u
$$

$$
\mathcal{C}^{\infty}\left(\left(-\frac{3}{2},\frac{3}{2}\right)^n\right)
$$

$$
\mathcal {C} ^ {k}
$$

$$
\{\alpha_{i}\}
$$

$$
U_{\alpha_{i}}
$$

$$
x_{i}\in(-\frac{3}{2},\frac{3}{2})^{n}
$$

$$
\beta\in\mathbb{N}_0^n
$$

$$
|\beta|\leq k
$$

$$
\bar {x} \in [ - \frac {3}{2}, \frac {3}{2} ] ^ {n}
$$

$$
| \left(\partial^ {\beta} \left(\phi_ {\alpha_ {i}} ^ {- 1}\right) ^ {*} u\right) \left(x _ {i}\right)| \rightarrow \infty
$$

$$
\chi \in \mathcal {C} _ {\mathrm {c}} ^ {\infty} ((- 2, 2) ^ {n})
$$

$$
\alpha_ {i} = \alpha
$$

$$
V=\phi_{\alpha}^{*}(\chi\partial_{1})
$$

$$
V = \sum_ {i} \phi_ {\alpha_ {i}} ^ {*} (\chi \partial_ {1});
$$

$$
V \in \mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M; T M)
$$

$$
\phi_ {\alpha_ {i}}
$$

$$
\partial^{\beta}
$$

$$
x_{i}
$$

$$
\iota V \notin \mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M; T M)
$$

2.2. **Compatiblemetrics.** Whileonecandefinedistancefunctionson 𝑀 compatible
withtheboundedgeometrystructure 𝔅 bytakingtheRiemanniandistancefunction foraRiemannianmetricasinRemark 1.3,wefollowhereamorepedestrianroute(in
linewithourinsistencethatRiemannianstructuresshouldnotberegardedascentral
objectsforourpresentpurelyanalyticpurposes)toprovethefollowingresult:

**Proposition2.4** (Compatiblemetrics). *Thereexistsametric𝑑* ∶ 𝑀 ×𝑀 → [0, ∞) *which
is* compatible *with* 𝔅 *inthefollowingsense: thereexistconstants* 𝛿<sub>0</sub> ∈ (0, 1) *and* 𝐶≥1
*suchthat*

$$
M \times M \rightarrow [ 0, \infty)
$$

$$
\delta_{0}\in(0,1)
$$

$$
C\geq1
$$

(1) forall 𝛼 ∈ 𝒜 and 𝑝, 𝑞 ∈ 𝑈<sub>𝛼′</sub> ≔ 𝜙<sup>−1</sup><sub>𝛼</sub> ((− <sup>3</sup>/<sub>2</sub>, <sup>3</sup>/<sub>2</sub>)<sup>𝑛</sup>),wehave

$$
\alpha\in\mathcal{A}
$$

(2.3)

$$
p, q \in U _ {\alpha} ^ {\prime}: = \phi_ {\alpha} ^ {- 1} \left(\left(- \frac {3}{2}, \frac {3}{2}\right) ^ {n}\right)
$$

$$
C^{-1}d(p,q)\leq|\phi_{\alpha}(p)-\phi_{\alpha}(q)|\leq C d(p,q);
$$

(2) *for* 𝑝, 𝑞 ∈ *𝑀,let* 𝐷(𝑝, 𝑞) *denotethesmallestnumber* 𝐷 ∈ ℕ<sub>0</sub> *forwhichthereexist*
elements 𝛼<sub>0</sub>, 𝛼<sub>1</sub>,..., 𝛼<sub>𝐷</sub> ∈ 𝒜 with 𝑝 ∈ 𝑈<sub>𝛼</sub><sub>0</sub>,further 𝑈<sub>𝛼</sub> ∩ 𝑈<sub>𝛼</sub> ≠ ∅ for 𝑖 = 0,...,
𝑖 𝑖+1
𝐷 − 1,andfinally 𝑞 ∈ 𝑈<sub>𝛼</sub><sub>𝐷</sub>;then

$$
p, q \in M, \text {l e t} D (p, q)
$$

$$
D \in \mathbb {N} _ {0}
$$

$$
\alpha_ {0}, \alpha_ {1}, \dots , \alpha_ {D} \in \mathcal {A}
$$

$$
p \in U _ {\alpha_ {0}}
$$

$$
U _ {\alpha_ {i}} \cap U _ {\alpha_ {i + 1}} \neq \emptyset f o r i = 0, \dots ,
$$

$$
q \in U _ {\alpha_ {D}},
$$

$$
D - 1
$$

(2.4)

$$
\delta_{0}D(p,q)\leq d(p,q)\leq\delta_{0}^{-1}(D(p,q)+1).
$$

*Thesameremainstrue,foradifferentconstant* 𝛿<sub>0</sub> > *0,ifweusethesmallersets*
𝑈<sub>𝛼′</sub> inthedefinitionof 𝐷(𝑝, 𝑞).

$$
\delta_ {0} > 0,
$$

$$
U _ {\alpha} ^ {\prime}
$$

$$
D(p,q)
$$

Thesamemetric𝑑 isalsocompatiblewithanyotherb.g.structure𝔅<sup>′</sup> thatisstronglycom-
*patiblewith* 𝔅.

$$
\mathfrak{B}^{\prime}
$$

Proof. For 𝑝, 𝑞 ∈ 𝑀,definetheset 𝒞<sub>𝑝,𝑞</sub> ofalltriples (𝛾, 𝑇, 𝐼) ofpiecewisesmoothcurves
𝛾 ∶ [0, 1] → 𝑀 with 𝛾(0) = 𝑝, 𝛾(1) = 𝑞,andtuples 𝑇 = (𝑡<sub>0</sub>, . . . , 𝑡<sub>𝑘</sub>), 𝐼 = (𝛼<sub>0</sub>, . . . , 𝛼<sub>𝑘−1</sub>)
where 0 = 𝑡<sub>0</sub> < 𝑡<sub>1</sub> < . . . < 𝑡<sub>𝑘</sub> = 1, and 𝛾|<sub>[𝑡</sub>,𝑡]is smooth for 𝑖 = 0, ..., 𝑘 − 1 and
𝑖 𝑖+1
containedin 𝑈<sub>𝛼</sub><sub>𝑖</sub>. Wethenset

$$
p,q\in M
$$

$$
\mathcal{C}_{p,q}
$$

$$
(\gamma,T,I)
$$

$$
\gamma : [ 0, 1 ] \rightarrow
$$

$$
\gamma (0) = p, \gamma (1) = q
$$

$$
T=(t_0,\ldots,t_k),I=(\alpha_0,\ldots,\alpha_{k-1})
$$

$$
0 = t _ {0} < t _ {1} < \dots < t _ {k} = 1
$$

$$
\gamma | _ {[ t _ {i}, t _ {i + 1} ]}
$$

$$
i = 0, \dots , k - 1
$$

$$
U_{\alpha_{i}}
$$

(2.5)

$$
L(\gamma,T,I):=\sum_{i=0}^{k-1}L(\phi_{\alpha_{i}}\circ\gamma|_{[t_{i},t_{i+1}]}),\qquad d(p,q):=\operatorname*{i n f}_{(\gamma,T,I)\in\mathcal{C}_{p,q}}L(\gamma,T,I);
$$

here,foracurve 𝛽 ∶ [𝑎, 𝑏] → (−2, 2)
length. Theset 𝒞<sub>𝑝,𝑞</sub>

<sup>𝑛</sup>,wewrite 𝐿(𝛽) = ∫
isnonemptysincethesets 𝑈<sub>𝛼</sub>

<sub>𝑎</sub><sup>𝑏</sup> |𝛽<sup>′</sup>
cover 𝑀.

(𝑡)| d𝑡 foritsEuclidean

$$
\beta : [ a, b ] \rightarrow (- 2, 2) ^ {n}
$$

$$
L(\beta)=\int_{a}^{b}|\beta'(t)|
$$

$$
U_{\alpha}
$$

$$
\mathcal{C}_{p,q}
$$

Inthesubsequentarguments, 𝑐, 𝑐<sup>′</sup> and 𝐶 denoteconstantswhichmayvaryfromline
tolinebutwhichareuniformforallpoints 𝑝, 𝑞 andallcharts. Thelowerboundin(2.3)
follows(for 𝐶 = 1)bytaking 𝜙<sub>𝛼</sub> ∘ 𝛾 tobetheaffinelinearcurvefrom 𝜙<sub>𝛼</sub>(𝑝) to 𝜙<sub>𝛼</sub>(𝑞).
For the upper bound, consider any (𝛾, 𝑇, 𝐼) ∈ 𝒞<sub>𝑝,𝑞</sub>. Suppose that 𝛾([0, 1]) ⊂ 𝑈<sub>𝛼</sub>. In
viewoftheuniformboundsonthe 𝒞<sup>1</sup>-normsofthetransitionfunctionsbetween 𝑈<sub>𝛼</sub>
and 𝑈<sub>𝛽</sub> with 𝑈<sub>𝛼</sub> ∩ 𝑈<sub>𝛽</sub> ≠ ∅,wehave 𝐿(𝛾, 𝑇, 𝐼) ≥ 𝑐|𝜙<sub>𝛼</sub>(𝑝) − 𝜙<sub>𝛼</sub>(𝑞)|. Ontheotherhand,
if 𝛾([0, 1]) isnotcontainedin 𝑈<sub>𝛼</sub>,thereexists 𝑡<sub>0</sub> ∈ (0, 1) with 𝛾(𝑡<sub>0</sub>) ∈ 𝜙<sup>−1</sup><sub>𝛼</sub> (𝜕([− <sub>4</sub><sup>7</sup>, <sub>4</sub><sup>7</sup>]<sup>𝑛</sup>))
and 𝛾([0, 𝑡<sub>0</sub>)) ⊂ 𝜙<sup>−1</sup><sub>𝛼</sub> ((− <sub>4</sub><sup>7</sup>, <sub>4</sub><sup>7</sup>)<sup>𝑛</sup>). Since 𝜙<sub>𝛼</sub>(𝑝) ∈ (− <sup>3</sup>/<sub>2</sub>, <sup>3</sup>/<sub>2</sub>)<sup>𝑛</sup>, the length of 𝜙<sub>𝛼</sub> ∘ 𝛾|<sub>[0,𝑡</sub>]
0
exceedssomeuniversalconstant 𝑐 > 0,whichislargerthanaconstanttimes |𝜙<sub>𝛼</sub>(𝑝) −
𝜙<sub>𝛼</sub>(𝑞)| (since |𝜙<sub>𝛼</sub>(𝑝) − 𝜙<sub>𝛼</sub>(𝑞)| ≤ |𝜙<sub>𝛼</sub>(𝑝)| + |𝜙<sub>𝛼</sub>(𝑞)| < 4√𝑛). Thisestablishes(2.3).

$$
c, c ^ {\prime}
$$

$$
C = 1)
$$

$$
\phi_ {\alpha} (p)
$$

$$
\phi_ {\alpha} \circ \gamma
$$

$$
\phi_ {\alpha} (q)
$$

$$
\left(\gamma,T,I\right)\in\mathcal{C}_{p,q}
$$

$$
\gamma([0,1])\subset U_{\alpha}
$$

$$
\mathcal{C}^{1}
$$

$$
U_{\alpha}
$$

$$
U_{\beta}
$$

$$
U _ {\alpha} \cap U _ {\beta} \neq \emptyset
$$

$$
L (\gamma , T, I) \geq c | \phi_ {\alpha} (p) - \phi_ {\alpha} (q)
$$

$$
\gamma(t_0)\in\phi_{\alpha}^{-1}(\partial([-\frac{7}{4},\frac{7}{4}]^n))
$$

$$
t _ {0} \in (0, 1)
$$

$$
\mathrm {f} \gamma ([ 0, 1 ])
$$

$$
U_{\alpha}
$$

$$
\gamma ([ 0, t _ {0})) \subset \phi_ {\alpha} ^ {- 1} ((- \frac {7}{4}, \frac {7}{4}) ^ {n})
$$

$$
\phi_ {\alpha} (p) \in \left(- \frac {3}{2}, \frac {3}{2}\right) ^ {n}
$$

$$
\phi_ {\alpha} \circ \gamma | _ {[ 0, t _ {0} ]}
$$

$$
\phi_ {\alpha} (q)
$$

$$
c > 0
$$

$$
|\phi_{\alpha}(p)-\phi_{\alpha}(q)|\leq|\phi_{\alpha}(p)|+|\phi_{\alpha}(q)|<4\sqrt{n}
$$

$$
\phi_{\alpha}(p)-
$$

Turningto(2.4),weobservethattheupperboundfollowsbyconcatenating 𝐷(𝑝, 𝑞)+
1 many curves, the 𝑖-th of which is linear in 𝑈<sub>𝛼</sub><sub>𝑖−1</sub>. To prove the lower bound, select
(𝛾, 𝑇, 𝐼) ∈ 𝒞<sub>𝑝,𝑞</sub> with 𝐿(𝛾, 𝑇, 𝐼) ≤ 2𝑑(𝑝, 𝑞). Since 𝑀 iscoveredbythesets 𝜙<sup>−1</sup><sub>𝛼</sub> ((−1, 1)<sup>𝑛</sup>),
wemaymodify 𝑇 and 𝐼 suchthat 𝛾(𝑡<sub>𝑖</sub>) ∈ 𝜙<sup>−1</sup><sub>𝛼</sub> ([−1, 1]<sup>𝑛</sup>) and 𝛾|<sub>[𝑡</sub>,𝑡]∈ 𝜙<sup>−1</sup><sub>𝛼</sub> ([−<sup>3</sup>/<sub>2</sub>, <sup>3</sup>/<sub>2</sub>]<sup>𝑛</sup>)
𝑖 <sup>𝑖</sup> 𝑖+1 𝑖
forall 𝑖;inviewoftheuniform 𝒞<sup>1</sup> boundsonthe 𝜏<sub>𝛽𝛼</sub>,wehave

$$
\left(\gamma,T,I\right)\in\mathcal{C}_{p,q}
$$

$$
U _ {\alpha_ {i - 1}}
$$

$$
D(p,q)+
L (\gamma , T, I) \leq 2 d (p, q)
$$

$$
\phi_ {\alpha} ^ {- 1} \left((- 1, 1) ^ {n}\right)
$$

$$
\gamma \left(t _ {i}\right) \in \phi_ {\alpha_ {i}} ^ {- 1} \left([ - 1, 1 ] ^ {n}\right)
$$

$$
\gamma|_{[t_{i},t_{i+1}]}\in\phi_{\alpha_{i}}^{-1}([-\frac{3}{2},\frac{3}{2}]^{n})
$$

$$
\tau_ {\beta \alpha}
$$

$$
\mathcal{C}^{1}
$$

(2.6)

$$
L (\gamma , T, I) = \sum_ {i = 0} ^ {k - 1} L _ {i} \leq C d (p, q), \quad L _ {i} := L \left(\phi_ {\alpha_ {i}} \circ \gamma | _ {[ t _ {i}, t _ {i + 1} ]}\right),
$$ after this modification. For a small constant 𝑐 > 0, to be determined below, we furthermore subdivide each segment 𝛾|<sub>[𝑡</sub>,𝑡]into a finite number of segments each of
𝑖 𝑖+1
which has length ≤ 𝑐; this modification does not change the value of 𝐿(𝛾, 𝑇, 𝐼). We
nowgroupthetermsinthesumin(2.6): weset 𝑖<sub>0</sub> = 0 anddefine 𝑖<sub>𝑙</sub> for 𝑙 ≥ 1 inductivelyasfollows,aslongas 𝑖<sub>𝑙−1</sub> ≤ 𝑘: welet 𝑖<sub>𝑙</sub> ≥ 𝑖<sub>𝑙−1</sub> + 1 tobethelargestinteger ≤ 𝑘
𝑖 −1
suchthat ∑ <sup>𝑙</sup> 𝐿<sub>𝑖</sub> < 𝑐. (Theexistenceofsuchanindex 𝑖<sub>𝑙</sub> usesthat 𝐿<sub>𝑖</sub> < 𝑐 forall 𝑖.)
𝑖=𝑖𝑙−1
Since 𝛾(𝑡<sub>𝑖</sub><sub>𝑙−1</sub>) ∈ 𝜙<sup>−1</sup><sub>𝛼</sub> ([−1, 1]<sup>𝑛</sup>),weconclude,forsufficientlysmall 𝑐,that
𝑖𝑙−1

$$
c > 0
$$

$$
\gamma \mid_ {[ t _ {i}, t _ {i + 1} ]}
$$

$$
\leq c;
$$

$$
L(\gamma,T,I)
$$

$$
i_{l}
$$

$$
i _ {0} = 0
$$

$$
l \geq 1
$$

$$
i _ {l - 1} \leq k:
$$

$$
i _ {l} \geq i _ {l - 1} + 1
$$

$$
\leq k
$$

$$
\sum_ {i = i _ {l - 1}} ^ {i _ {l} - 1} L _ {i} < c
$$

$$
i_{l}
$$

$$
L _ {i} < c
$$

$$
\gamma(t_{i_{l-1}})\in\dot{\phi}_{\alpha_{i_{l-1}}}^{-1}([-1,1]^n)
$$

(2.7)

$$
\gamma | _ {[ t _ {i _ {l - 1}}, t _ {i _ {l}} ]} \subset \phi_ {\alpha_ {i _ {l - 1}}} ^ {- 1} ((- 2, 2) ^ {n}).
$$

Let ℓ ̄ ∈ ℕ<sub>0</sub> be the index with 𝑖<sub>ℓ+1̄</sub>= 𝑘. In the case ℓ ̄ = 0, the curve 𝛾 is entirely
containedin 𝑈<sub>𝛼</sub>,so 𝐷(𝑝, 𝑞) = 0 and(2.4)istriviallysatisfied. Otherwise,notethatfor
𝑖0
𝑖 −1
𝑙 ≤ ℓ − 1̄ wehave ∑ <sup>𝑙+2</sup> 𝐿<sub>𝑖</sub> ≥ 𝑐 bymaximalityof 𝑖<sub>𝑙</sub>,andtherefore
𝑖=𝑖𝑙

$$
\bar {\ell} \in \mathbb {N} _ {0}
$$

$$
i _ {\bar {\ell} + 1} = k
$$

$$
\bar{\ell}=0
$$

$$
\gamma
$$

$$
U_{\alpha_{i_0}}
$$

$$
D (p, q) = 0
$$

$$
l \leq \bar {\ell} - 1
$$

$$
\sum_ {i = i _ {l}} ^ {i _ {l + 2} - 1} L _ {i} \geq c
$$

$$
i_{l},
$$

$$
\frac{\bar{\ell}c}{2}\leq\frac{1}{2}\sum_{l=0}^{\bar{\ell}-1}\sum_{i=i_l}^{i_{l+2}-1}L_i\leq\sum_{i=0}^{k-1}L_i\leq Cd(p,q).
$$

This gives ℓ ̄ ≤ <sup>2𝐶</sup> 𝑑(𝑝, 𝑞). But by (2.7), we have 𝐷(𝑝, 𝑞) ≤ ℓ, and we have thereforē
𝑐
𝑐
proved (2.4) for 𝛿<sub>0</sub> = <sub>2𝐶</sub>. The argument for the sets 𝑈<sub>𝛼′</sub> in place of 𝑈<sub>𝛼</sub> is analogous,
exceptonereplaces [− <sup>3</sup>/<sub>2</sub>, <sup>3</sup>/<sub>2</sub>]<sup>𝑛</sup> abovebythesmallerset [−<sub>4</sub><sup>5</sup>, <sub>4</sub><sup>5</sup>]<sup>𝑛</sup>.

$$
\bar{\ell}\leq\frac{2C}{c}d(p,q)
$$

$$
D (p, q) \leq \bar {\ell},
$$

$$
\dot{\delta}_{0}=\frac{c}{2C}
$$

$$
U _ {\alpha} ^ {\prime}
$$

$$
U_{\alpha}
$$

$$
[ - \frac {3}{2}, \frac {3}{2} ] ^ {n}
$$

$$
[-\frac{5}{4},\frac{5}{4}]^n
$$

$$
\tilde{\mathfrak{B}}
$$

Toprovethefinalclaim,considertheunion 𝔅̃ oftheb.g.structures 𝔅 and 𝔅<sup>′</sup>,which
isitselfab.g.structure;definingametric 𝑑̃ foritasabove,onethenfindsthat 𝐶<sup>−1</sup>𝑑 ≤̃
𝑑 ≤ 𝐶𝑑̃ for some constant 𝐶. The same holds for the metric 𝑑<sup>′</sup>, and thus 𝐶<sup>−2</sup>𝑑<sup>′</sup> ≤
𝑑 ≤ 𝐶<sup>2</sup>𝑑<sup>′</sup>, from which one obtains (2.3) and (2.4) for 𝑑<sup>′</sup> in place of 𝑑, with different
constants. □

$$
\mathfrak{B}^{\prime}
$$

$$
\tilde{d}
$$

$$
d\leq C\tilde{d}
$$

$$
C ^ {- 1} \tilde {d} \leq
$$

$$
d'
$$

$$
C ^ {- 2} d ^ {\prime} \leq
$$

$$
d \leq C ^ {2} d ^ {\prime}
$$

$$
d'
$$

$$
d,
$$

## Corollary2.5

*thatfor𝑝* ∈ 𝜙
*(andthus* |𝜙

(Shortdistances)
<sup>−1</sup><sub>𝛼</sub> ([−1, 1]<sup>𝑛</sup>)and
<sub>𝛼</sub>(𝑝) − 𝜙<sub>𝛼</sub>(𝑞)| < 𝐶𝑑(𝑝, 𝑞)

**.** *Let* 𝑑 *beasinProposition* 2.4. *Thereexists* 𝛿<sub>1</sub> > 0 *such*
𝑞 ∈ 𝑀 with𝑑(𝑝, 𝑞) < 𝛿<sub>1</sub>,wehave𝑞 ∈ 𝑈<sub>𝛼</sub> = 𝜙<sup>−1</sup><sub>𝛼</sub> ((−2, 2)<sup>𝑛</sup>)
*).*

$$
\delta_{1}>0
$$

$$
p\in\phi_{\alpha}^{-1}([-1,1]^n)
$$

$$
q\in M
$$

$$
d (p, q) < \delta_ {1}
$$

$$
q \in U _ {\alpha} = \phi_ {\alpha} ^ {- 1} ((- 2, 2) ^ {n})
$$

$$
\left| \phi_ {\alpha} (p) - \phi_ {\alpha} (q) \right| < C d (p, q))
$$

Proof. Ifwetake 𝛿<sub>1</sub> < 𝛿<sub>0</sub>,thenbyProposition 2.4(2),thereexists 𝑈<sub>𝛽</sub> containingboth
𝑝 and 𝑞,and |𝜙<sub>𝛽</sub>(𝑝) − 𝜙<sub>𝛽</sub>(𝑞)| < 𝐶𝛿<sub>1</sub>. Considerthecurve 𝛾(𝑠) = 𝜙<sup>−1</sup><sub>𝛽</sub> (𝜙<sub>𝛽</sub>(𝑝) + 𝑠[𝜙<sub>𝛽</sub>(𝑞) −
𝜙<sub>𝛽</sub>(𝑝)]), 𝑠 ∈ [0, 1], in 𝑈<sub>𝛽</sub>; once we show that 𝛾 remains also in 𝑈<sub>𝛼</sub>, then |𝜙<sub>𝛼</sub>(𝑝) −
𝜙<sub>𝛼</sub>(𝑞)| < 𝐶𝐶<sup>′</sup>𝛿<sub>1</sub> < 1 (forsmall 𝛿<sub>1</sub> > 0)where 𝐶<sup>′</sup> boundsthe 𝒞<sup>1</sup>-normofthetransition
function 𝜏<sub>𝛼𝛽</sub>. Now 𝛾(0) = 𝑝 ∈ 𝑈<sub>𝛼</sub>,andthus 𝜙<sub>𝛼</sub>(𝛾(𝑠)) = 𝜏<sub>𝛼𝛽</sub>(𝜙<sub>𝛽</sub>(𝑝) + 𝑠[𝜙<sub>𝛽</sub>(𝑞) − 𝜙<sub>𝛽</sub>(𝑝)])
iswell-definedforsmall 𝑠 andattainsavaluein [−1, 1]<sup>𝑛</sup> for 𝑠 = 0. Let 𝐼 ⊂ [0, 1] denote
thesetofall 𝑠<sub>0</sub> ∈ [0, 1] suchthat 𝛾(𝑠) ∈ 𝜙<sup>−1</sup><sub>𝛼</sub> ([−<sup>3</sup>/<sub>2</sub>, <sup>3</sup>/<sub>2</sub>]<sup>𝑛</sup>) for 𝑠 ∈ [0, 𝑠<sub>0</sub>]. Then 𝐼 isclosed;
but for 𝑠<sub>0</sub> ∈ 𝐼, we have 𝑑(𝜙<sub>𝛼</sub>(𝛾(𝑠<sub>0</sub>)), [−1, 1]<sup>𝑛</sup>) ≤ 𝐶𝐶<sup>′</sup>𝛿<sub>1</sub> using the 𝒞<sup>1</sup>-bounds on 𝜏<sub>𝛼𝛽</sub>,
andthus 𝛾(𝑠<sub>0</sub>) ∈ 𝜙<sup>−1</sup><sub>𝛼</sub> ([− <sub>4</sub><sup>5</sup>, <sub>4</sub><sup>5</sup>]<sup>𝑛</sup>) ifwefix 𝛿<sub>1</sub> > 0 sufficientlysmall. Therefore,asmall
neighborhoodof 𝑠<sub>0</sub> liesin 𝐼. Thisimpliesthat 𝐼 isopen. Since 𝐼 ∋ 0 isnonempty,we
aredone. □

$$
\delta_ {1} < \delta_ {0}
$$

$$
U_{\beta}
$$

$$
q,
$$

$$
\left| \phi_ {\beta} (p) - \phi_ {\beta} (q) \right| < C \delta_ {1}
$$

$$
\gamma (s) = \phi_ {\beta} ^ {- 1} \left(\phi_ {\beta} (p) + s \left[ \phi_ {\beta} (q) - \right.\right.
U _ {\beta};
$$

$$
\phi_ {\beta} (p) ]), s \in [ 0, 1 ]
$$

$$
\gamma
$$

$$
U_{\alpha},
$$

$$
\left| \phi_ {\alpha} (p) - \right.
\phi_ {\alpha} (q) | < C C ^ {\prime} \delta_ {1} < 1
$$

$$
\delta_{1}>0)
$$

$$
\mathcal{C}^{1}
$$

$$
C'
$$

$$
\gamma(0)=p\in U_{\alpha}
$$

$$
\tau_{\alpha\beta}
$$

$$
\phi_{\alpha}(\gamma(s))=\tau_{\alpha\beta}(\phi_{\beta}(p)+s[\phi_{\beta}(q)-\phi_{\beta}(p)])
$$

$$
s _ {0} \in [ 0, 1 ]
$$

$$
I \subset [ 0, 1 ]
$$

$$
s = 0.
$$

$$
s _ {0} \in I
$$

$$
s \in [ 0, s _ {0} ]
$$

$$
\gamma (s) \in \phi_ {\alpha} ^ {- 1} \left(\left[ - \frac {3}{2}, \frac {3}{2} \right] ^ {n}\right)
$$

$$
d \left(\phi_ {\alpha} \left(\gamma \left(s _ {0}\right)\right), [ - 1, 1 ] ^ {n}\right) \leq C C ^ {\prime} \delta_ {1}
$$

$$
\mathcal{C}^{1}
$$

$$
\gamma \left(s _ {0}\right) \in \phi_ {\alpha} ^ {- 1} \left(\left[ - \frac {5}{4}, \frac {5}{4} \right] ^ {n}\right)
$$

$$
\tau_{\alpha\beta}
$$

$$
\delta_ {1} > 0
$$

$$
s_{0}
$$

2.3. **Partitionsandrefinements.** Werecordtwotechnicalresultsrelatedtocovering
propertiesoftheunitcells. Webeginwithapartitionof 𝑀 intofinitelymanyunions
ofpairwisedisjointunitcells.

---

Lemma2.6 (Partitionofdistinguishedcharts). Letℓ < 2 andset𝑈<sub>𝛼</sub>(ℓ) ≔ 𝜙<sup>−1</sup><sub>𝛼</sub> ((−ℓ, ℓ)<sup>𝑛</sup>).
𝐽
Thereexist 𝐽 < ∞ andapartition 𝒜 = ⨆ 𝒜<sub>𝑗</sub> of 𝒜 suchthatforeach 𝑗 = 1,..., 𝐽,any
𝑗=1
twosets 𝑈<sub>𝛼</sub>(ℓ), 𝑈<sub>𝛽</sub>(ℓ) with 𝛼, 𝛽 ∈ 𝒜<sub>𝑗</sub> aredisjoint.

$$
U _ {\alpha} (\ell) := \phi_ {\alpha} ^ {- 1} ((- \ell , \ell) ^ {n})
$$

$$
\ell < 2
$$

$$
\mathcal{A}=\bigsqcup_{j=1}^{J}\mathcal{A}_{j}
$$

$$
j = 1, \dots , J,
$$

$$
U _ {\alpha} (\ell), U _ {\beta} (\ell)
$$

$$
\alpha , \beta \in \mathcal {A} _ {j}
$$

*Proof.* Saythatasubset ℬ ⊂ 𝒜 satisfiesthe *disjointnessproperty* ifforall 𝛼, 𝛽 ∈ ℬ one
has 𝑈<sub>𝛼</sub>(ℓ) ∩ 𝑈<sub>𝛽</sub>(ℓ) = ∅. Pickany 𝛼<sub>1</sub> ∈ 𝒜, andtake 𝒜<sub>1</sub> ⊂ 𝒜 tobeamaximalsubset
satisfyingthedisjointnessproperty. If 𝒜<sub>1</sub> ≠ 𝒜,pick 𝛼<sub>2</sub> ∈ 𝒜 andtake 𝒜<sub>2</sub> ⊂ 𝒜 ⧵ 𝒜<sub>1</sub> to
beamaximalsubsetsatisfyingthedisjointnessproperty. Definesubsets 𝒜<sub>𝑗</sub> for 𝑗 = 1,
2,... inductivelyaslongas 𝒜<sub>1</sub> ∪ ⋯ ∪ 𝒜<sub>𝑗</sub> ≠ 𝒜. Let 𝐽 ∈ ℕ ∪ {∞} bethesupremumof 𝑗;
weneedtoshowthat 𝐽 isfinite.

$$
\mathcal {B} \subset \mathcal {A}
$$

$$
\alpha,\beta\in\mathcal{B}
$$

$$
U _ {\alpha} (\ell) \cap U _ {\beta} (\ell) = \emptyset
$$

$$
\alpha_{1}\in\mathcal{A}
$$

$$
\mathcal {A} _ {1} \subset \mathcal {A}
$$

$$
\mathcal{A}_{1}\neq\mathcal{A}
$$

$$
\alpha_ {2} \in \mathcal {A}
$$

$$
\mathcal {A} _ {2} \subset \mathcal {A} \backslash \mathcal {A} _ {1}
$$

$$
\mathcal {A} _ {j}
$$

$$
j = 1
$$

$$
2,..
$$

$$
\mathcal {A} _ {1} \cup \dots \cup \mathcal {A} _ {j} \neq \mathcal {A}
$$

$$
J \in \mathbb {N} \cup \{\infty \}
$$

Fix 𝜖 > 0 withthefollowingproperty: forall 𝛼, 𝛽, 𝛾 ∈ 𝒜, 𝑝 ∈ 𝑈<sub>𝛼</sub>(ℓ) ∩ 𝑈<sub>𝛽</sub>(ℓ),and
𝑞 ∈ 𝑈<sub>𝛼</sub>(ℓ) ∩ 𝑈<sub>𝛾</sub>(ℓ) with |𝜙<sub>𝛼</sub>(𝑝) − 𝜙<sub>𝛼</sub>(𝑞)| < 𝜖, one has 𝑞 ∈ 𝑈<sub>𝛽</sub> (and symmetrically
𝑝 ∈ 𝑈<sub>𝛾</sub>); such an 𝜖 can be chosen to depend only on ℓ and on the 𝒞<sup>1</sup>-norms of the
transitionfunctions 𝜏<sub>𝛽𝛼</sub>. Fixthen 𝐽<sub>0</sub>,onlydependingon 𝜖, 𝑛,andtheconstant 𝐴 ∈ ℕ
from Definition 1.2(1), such that for all 𝐽<sub>0</sub>-tuples of points in (−ℓ, ℓ)<sup>𝑛</sup> there exists a
subsetof 𝐴 + 1 manypointswithpairwisedistanceslessthan 𝜖. Weclaimthat 𝐽 ≤ 𝐽<sub>0</sub>.
𝐽0
Supposethiswerefalse, andlet 𝛼 ∈ 𝒜 ⧵ ⋃ 𝒜<sub>𝑗</sub>. Bythemaximalityofthesets 𝒜<sub>𝑗</sub>,
𝑗=1
thereexists,foreach 𝑗 = 1,..., 𝐽<sub>0</sub>,apoint 𝑝<sub>𝑗</sub> ∈ 𝑈<sub>𝛼</sub>(ℓ) ∩ 𝑈<sub>𝛼</sub>′ (ℓ) forsome 𝛼<sub>𝑗′</sub> ∈ 𝒜<sub>𝑗</sub>. By
𝑗
relabelingthepoints,wemayassumethat |𝜙<sub>𝛼</sub>(𝑝<sub>1</sub>) − 𝜙<sub>𝛼</sub>(𝑝<sub>𝑗</sub>)| < 𝜖 forall 𝑗 = 1,..., 𝐴 + 1.
𝐴+1
Butthisimpliesthat 𝑝<sub>1</sub> ∈ ⋂ 𝑈<sub>𝛼</sub>′,incontradictiontoDefinition 1.2(1). □
𝑘=1𝑘

$$
\epsilon > 0
$$

$$
\alpha,\beta,\gamma\in\mathcal{A},\mathrm{p}\in U_{\alpha}(\ell)\cap U_{\beta}(\ell)
$$

$$
q \in U _ {\alpha} (\ell) \cap U _ {\gamma} (\ell)
$$

$$
\left| \phi_ {\alpha} (p) - \phi_ {\alpha} (q) \right| < \epsilon ,
$$

$$
q\in U_{\beta}
$$

$$
p\in U_{\gamma})
$$

$$
\ell
$$

$$
\mathcal{C}^{1}
$$

$$
\tau_ {\beta \alpha}
$$

$$
J_{0},
$$

$$
A \in \mathbb {N}
$$

$$
(- \ell , \ell) ^ {n}
$$

$$
J _ {0} \text{-tuples}
$$

$$
J \leq J _ {0}
$$

$$
\alpha \in \mathcal {A} \backslash \bigcup_ {j = 1} ^ {J _ {0}} \mathcal {A} _ {j}
$$

$$
\mathcal {A} _ {j}
$$

$$
j=1,\ldots,J_0,
$$

$$
p _ {j} \in U _ {\alpha} (\ell) \cap U _ {\alpha_ {i} ^ {\prime}} (\ell)
$$

$$
\alpha_ {j} ^ {\prime} \in \mathcal {A} _ {j}
$$

$$
\left| \phi_ {\alpha} \left(p _ {1}\right) - \phi_ {\alpha} \left(p _ {j}\right) \right| < \epsilon
$$

$$
j=1,\cdots,A+1
$$

$$
p_{1}\in\bigcap_{k=1}^{A+1}U_{\alpha_{k}^{\prime}}
$$

Theproofalsoyieldsthefollowingusefulresult:

Lemma2.7 (Overlapswithagivenchart). Let ℓ < 2 andset 𝑈<sub>𝛼</sub>(ℓ) ≔ 𝜙<sup>−1</sup><sub>𝛼</sub> ((−ℓ, ℓ)<sup>𝑛</sup>).
*Thenthereexists* 𝐽<sub>0</sub> < ∞ *suchthatforeach* 𝛼 ∈ *𝒜,thereareatmost* 𝐽<sub>0</sub> *pairwisedistinct*
𝛽 ∈ 𝒜, 𝛽 ≠ 𝛼,suchthat 𝑈<sub>𝛼</sub>(ℓ) ∩ 𝑈<sub>𝛽</sub>(ℓ) ≠ ∅.

$$
\ell < 2
$$

$$
U _ {\alpha} (\ell) := \phi_ {\alpha} ^ {- 1} ((- \ell , \ell) ^ {n})
$$

$$
J_{0}<\infty
$$

$$
\alpha \in \mathcal {A}
$$

$$
J_{0}
$$

$$
\beta\in\mathcal{A},\beta\neq\alpha,
$$

$$
U _ {\alpha} (\ell) \cap U _ {\beta} (\ell) \neq \emptyset
$$

*Proof.* Let 𝜖 and 𝐽<sub>0</sub> beasinthepreviousproof. Supposethereexist 𝛼 ∈ 𝒜 and 𝐽<sub>0</sub> + 1
manypairwisedistinct 𝛼<sub>1</sub>, ..., 𝛼<sub>𝐽</sub> +1∈ 𝒜, 𝛼<sub>𝑗</sub> ≠ 𝛼, suchthat 𝑈<sub>𝛼</sub>(ℓ) ∩ 𝑈<sub>𝛼</sub><sub>𝑗</sub> (ℓ) ≠ ∅ for
0
all 𝑗 = 1, ..., 𝐽<sub>0</sub> + 1. Pick 𝑝<sub>𝑗</sub> ∈ 𝑈<sub>𝛼</sub>(ℓ) ∩ 𝑈<sub>𝛼</sub><sub>𝑗</sub> (ℓ); upon relabeling, we may assume
𝐴+1
that |𝜙<sub>𝛼</sub>(𝑝<sub>1</sub>) − 𝜙<sub>𝛼</sub>(𝑝<sub>𝑗</sub>)| < 𝜖 for all 𝑗 = 1, ..., 𝐴 + 1. This implies 𝑝<sub>1</sub> ∈ ⋂ 𝑈<sub>𝛼</sub><sub>𝑘</sub>;
𝑘=1
contradiction. □

$$
J_{0}
$$

$$
\alpha \in \mathcal {A}
$$

$$
J _ {0} + 1
$$

$$
\alpha_ {1}, \dots , \alpha_ {J _ {0} + 1} \in \mathcal {A}, \alpha_ {j} \neq \alpha ,
$$

$$
U _ {\alpha} (\ell) \cap U _ {\alpha_ {j}} (\ell) \neq \emptyset
$$

$$
j = 1, \dots , J _ {0} + 1
$$

$$
p _ {j} \in U _ {\alpha} (\ell) \cap U _ {\alpha_ {j}} (\ell);
$$

$$
\left| \phi_ {\alpha} \left(p _ {1}\right) - \phi_ {\alpha} \left(p _ {j}\right) \right| < \epsilon
$$

$$
j = 1, \dots , A + 1
$$

$$
p_{1}\in\bigcap_{k=1}^{A+1}U_{\underline{\alpha_{k}}};
$$

The following result provides a convenient modification of a given b.g. structure
whichwillbeusefulforstudyingcompositionsofps.d.o.swhicharegivenviasumsof
quantizationsinlocalcharts. (SeetheproofofTheorem 3.52.)

**Lemma 2.8** (Refinement). *Let* 1 < ℓ<sub>1</sub> < ℓ<sub>2</sub> < *2. Then there exists a b.g. structure*
𝔅<sup>′</sup> = {(𝑈<sub>𝛼′</sub><sub>′</sub>, 𝜙<sub>𝛼</sub><sup>′</sup> <sub>′</sub>)} on𝑀 whichisstronglycompatiblewith𝔅suchthatif𝜙<sub>𝛼</sub><sup>′−1</sup>′((−ℓ<sub>1</sub>, ℓ<sub>1</sub>)<sup>𝑛</sup>)∩
𝜙<sup>′−1</sup><sub>𝛽</sub>′((−ℓ<sub>1</sub>, ℓ<sub>1</sub>)<sup>𝑛</sup>) ≠ ∅,then 𝜙<sup>′−1</sup><sub>𝛽</sub>′((−ℓ<sub>1</sub>, ℓ<sub>1</sub>)<sup>𝑛</sup>) ⊂ 𝜙<sub>𝛼</sub><sup>′−1</sup>′((−ℓ<sub>2</sub>, ℓ<sub>2</sub>)<sup>𝑛</sup>).

$$
1 < \ell_ {1} < \ell_ {2} < 2
$$

$$
\mathfrak {B} ^ {\prime} = \left\{\left(U _ {\alpha^ {\prime}} ^ {\prime}, \phi_ {\alpha^ {\prime}} ^ {\prime}\right) \right\}
$$

$$
i f \phi_ {\alpha^ {\prime}} ^ {\prime - 1} \left(\left(- \ell_ {1}, \ell_ {1}\right) ^ {n}\right) \cap
$$

$$
\phi_ {\beta^ {\prime}} ^ {\prime - 1} \left(\left(- \ell_ {1}, \ell_ {1}\right) ^ {n}\right) \neq \emptyset
$$

$$
\phi_{\beta^{\prime}}^{\prime-1}\left(\left(-\ell_{1},\ell_{1}\right)^{n}\right)\subset\phi_{\alpha^{\prime}}^{\prime-1}\left(\left(-\ell_{2},\ell_{2}\right)^{n}\right)
$$

$$
S \geq 3
$$

*Proof.* Fixaninteger 𝑆 ≥ 3. Wesubdivide

$$
\phi_{\alpha}^{-1}\Big(\Big(-\frac{3}{2},\frac{3}{2}\Big)^{n}\Big)=\bigcup_{\gamma\in\{\frac{1}{8}2^{S},\ldots,\frac{7}{8}2^{S}-4\}^{n}}V_{\alpha,\gamma},
$$

$$
V_{\alpha,\gamma}:=\phi_{\alpha}^{-1}(Q_{\gamma}),\quad Q_{\gamma}=\prod_{j=1}^{n}\bigl(-2+4\cdot2^{-S}\gamma_{j},-2+4\cdot(2^{-S}(\gamma_{j}+4))\bigr).
$$

---

Suppose 𝑝 ∈ 𝑉<sub>𝛼,𝛾</sub>∩𝑉 <sub>𝛽,𝛿</sub> ≠ ∅,andsupposethat 𝑞 ∈ 𝑉 <sub>𝛽,𝛿</sub> issuchthat |𝜙<sub>𝛽</sub>(𝑞)−𝜙<sub>𝛽</sub>(𝑝)|∞<
16 ⋅ 2<sup>−𝑆</sup> (thesidelengthof 𝑄<sub>𝛿</sub>). Inviewoftheuniform 𝒞<sup>1</sup>-boundson 𝜏<sub>𝛼𝛽</sub>,wethenalso
have 𝑞 ∈ 𝑈<sub>𝛼</sub> providedwechoose 𝑆 sufficientlylarge,andindeed
1

$$
p \in V _ {\alpha , \gamma} \cap V _ {\beta , \delta} \neq \emptyset
$$

$$
q\in V_{\beta,\delta}
$$

$$
\left| \phi_ {\beta} (q) - \phi_ {\beta} (p) \right| _ {\infty} <
$$

$$
1 6 \cdot 2 ^ {- S}
$$

$$
Q _ {\delta})
$$

$$
\mathcal{C}^{1}
$$

$$
q \in U _ {\alpha}
$$

$$
\tau_{\alpha\beta}
$$

$$
|\phi_{\alpha}(p)-\phi_{\alpha}(q)|_{\infty}<16C\cdot2^{-S}<\frac{1}{2}
$$

forsomeuniformconstant 𝐶 ≥ 1.

$$
C \geq 1
$$

The idea is to make ℓ<sub>1</sub>-cubes very small (from the perspective of 𝔅) compared to
ℓ<sub>2</sub>-cubes. Tothisend,fixadiffeomorphism 𝜂 ∶ ℝ → ℝ with 𝜂(−𝑥) = −𝜂(𝑥) suchthat
𝜂(0) = 0, 𝜂(12 ⋅ 2<sup>−𝑆</sup>/2) = 1, 𝜂(16 ⋅ 2<sup>−𝑆</sup>/2) = ℓ<sub>1</sub>, 𝜂(16𝐶 ⋅ 2<sup>−𝑆</sup>/2) = ℓ<sub>2</sub>, and 𝜂(<sub>4</sub><sup>1</sup>) = 2.
Take 𝑈<sub>𝛼,𝛾</sub> tobethepreimageunder 𝜙<sub>𝛼</sub> ofthecubewiththesamecenteras 𝑄<sub>𝛾</sub> butwith
≅
side length 2 ⋅ <sub>4</sub><sup>1</sup>, and let 𝜙<sub>𝛼,𝛾</sub> ∶ 𝑈<sub>𝛼,𝛾</sub> −→ (−2, 2)<sup>𝑛</sup> be the composition of 𝜙<sub>𝛼</sub> with the
translation 𝑥 ↦ (𝑥<sup>𝑗</sup> + 2 − 4 ⋅ 2<sup>−𝑆</sup>(𝛾<sub>𝑗</sub> + 2))𝑗=1,. . .,𝑛(whichmaps 𝑄<sub>𝛾</sub> to (−<sub>4</sub><sup>1</sup>, <sub>4</sub><sup>1</sup>)<sup>𝑛</sup>)followed
by 𝜂 × ⋯ × 𝜂. Itthenfollowsthat {(𝑈<sub>𝛼,𝛾</sub>, 𝜙<sub>𝛼,𝛾</sub>) ∶ 𝛼 ∈ 𝒜, 𝛾 ∈ {<sub>8</sub><sup>1</sup> 2<sup>−𝑆</sup>, . . . , <sub>8</sub><sup>7</sup> 2<sup>𝑆</sup> − 4}<sup>𝑛</sup>} isa
b.g.structurewiththedesiredproperties. □

$$
\ell_ {1} \mathrm {- c u b e s}
$$

$$
\eta(-x)=-\eta(x)
$$

$$
\eta(0)=0,\eta(12\cdot2^{-S}/2)=1,\eta(16\cdot2^{-S}/2)=\ell_{1},\eta(16C\cdot2^{-S}/2)=\ell_{2},
$$

$$
\eta \left(\frac {1}{4}\right) = 2
$$

$$
U_{\alpha,\gamma}
$$

$$
\phi_ {\alpha}
$$

$$
Q_{\gamma}
$$

$$
2 \cdot \frac {1}{4}
$$

$$
\phi_ {\alpha , \gamma}: U _ {\alpha , \gamma} \xrightarrow {\cong} (- 2, 2) ^ {n}
$$

$$
\phi_ {\alpha}
$$

$$
x\mapsto(x^{j}+2-4\cdot2^{-S}(\gamma_{j}+2))_{j=1,\cdots,n}
$$

$$
Q_{\gamma}\mathrm{to}\left(-\frac{1}{4},\frac{1}{4}\right)^{n}
$$

$$
\eta\times\cdots\times\eta
$$

$$
\{(U_{\alpha,\gamma},\phi_{\alpha,\gamma}):\alpha\in\mathcal{A},\gamma\in\{\frac{1}{8}2^{-S},\ldots,\frac{7}{8}2^{S}-4\}^{n}\}
$$

2.4. **Compactificationandsupports.**
∞
notationandthuswrite 𝒞<sub>uni</sub>(𝑀) = 𝒞

With 𝔅 fixedthroughout,wedropitfromthe
∞
<sub>uni,𝔅</sub>(𝑀),etc. Wemoreoverfixa bounded metric
𝑑 ∶ 𝑀 × 𝑀 → [0, 1]

$$
\mathcal {C} _ {\mathrm {u n i}} ^ {\infty} (M) = \mathcal {C} _ {\mathrm {u n i}, \mathfrak {B}} ^ {\infty} (M)
$$

$$
d: M \times M \rightarrow [ 0, 1 ]
$$

on 𝑀 whichisweaklycompatiblewiththeboundedgeometrystructureinthesense
thatthereexistconstants 𝛿<sub>0</sub> < 1 and 𝐶 > 1 suchthat 𝑝 ∈ 𝜙<sup>−1</sup><sub>𝛼</sub> ([−1, 1]<sup>𝑛</sup>) and 𝑑(𝑝, 𝑞) <
𝛿 ≤ 𝛿<sub>0</sub> imply 𝑞 ∈ 𝜙<sup>−1</sup><sub>𝛼</sub> ((−2, 2)<sup>𝑛</sup>) and |𝜙<sub>𝛼</sub>(𝑝) − 𝜙<sub>𝛼</sub>(𝑞)| < 𝐶𝛿,andconverselyfor 𝑝, 𝑞 ∈
𝜙<sup>−1</sup><sub>𝛼</sub> ((−2, 2)<sup>𝑛</sup>) with |𝜙<sub>𝛼</sub>(𝑝) − 𝜙<sub>𝛼</sub>(𝑞)| < 𝛿 onehas 𝑑(𝑝, 𝑞) < 𝐶𝛿. Suchafunction 𝑑 canbe
definedby 𝑑(𝑝, 𝑞) = min (𝑑(𝑝, 𝑞), 1)̃ where 𝑑̃ isametricasinProposition 2.4.

$$
\delta_ {0} < 1
$$

$$
C > 1
$$

$$
p \in \phi_ {\alpha} ^ {- 1} ([ - 1, 1 ] ^ {n})
$$

$$
d (p, q) <
$$

$$
\delta \leq \delta_ {0}
$$

$$
q \in \phi_ {\alpha} ^ {- 1} ((- 2, 2) ^ {n})
$$

$$
\left| \phi_ {\alpha} (p) - \phi_ {\alpha} (q) \right| < C \delta
$$

$$
p,q\in
$$

$$
\phi_ {\alpha} ^ {- 1} \left((- 2, 2) ^ {n}\right)
$$

$$
\left| \phi_ {\alpha} (p) - \phi_ {\alpha} (q) \right| < \delta
$$

$$
d (p, q) < C \delta
$$

$$
\tilde{d}
$$

$$
(\tilde{d}(p,q),1)
$$

We denote by 𝒞<sup>0</sup><sub>uni</sub>(𝑀) the subspace of the Banach algebra 𝒞<sup>0</sup>(𝑀) of continuous
functions 𝑢 whichareuniformlycontinuous. Thismeansthatforall 𝜖 > 0 thereexists 𝛿 > 0 such that for all 𝛼 ∈ 𝒜 and 𝑥, 𝑦 ∈ (−2, 2)<sup>𝑛</sup> with |𝑥 − 𝑦| < 𝛿 we have
|𝑢(𝜙<sup>−1</sup><sub>𝛼</sub> (𝑥)) − 𝑢(𝜙<sup>−1</sup><sub>𝛼</sub> (𝑦))| < 𝜖; or equivalently (for a possibly different 𝛿), 𝑑(𝑝, 𝑞) < 𝛿
implies |𝑢(𝑝) − 𝑢(𝑞)| < 𝜖; or equivalently (for yet another value of 𝛿), the family
{(𝜙<sub>𝛼</sub>)<sub>∗</sub>𝑢 ∶ 𝛼 ∈ 𝒜} ⊂ 𝒞<sup>0</sup>((−2, 2)<sup>𝑛</sup>) is equicontinuous. Equipped with the supremum
norm,thespace 𝒞<sup>0</sup><sub>uni</sub>(𝑀) isagainaBanachalgebra.

$$
\mathcal {C} _ {\mathrm {u n i}} ^ {0} (M)
$$

$$
\mathcal {C} ^ {0} (M)
$$

$$
\epsilon > 0
$$

$$
\delta > 0
$$

$$
\alpha \in \mathcal {A}
$$

$$
x,y\in(-2,2)^n
$$

$$
| x - y | < \delta
$$

$$
\left| u \left(\phi_ {\alpha} ^ {- 1} (x)\right) - u \left(\phi_ {\alpha} ^ {- 1} (y)\right) \right| < \epsilon ;
$$

$$
d (p, q) < \delta
$$

$$
| u (p) - u (q) | < \epsilon ;
$$

$$
\{(\phi_{\alpha})_{*}u:\alpha\in\mathcal{A}\}\subset\mathbb{C}^{0}((-2,2)^{n})
$$

$$
\mathcal {C} _ {\mathrm {u n i}} ^ {0} (M)
$$

The following compactification was introduced (albeit in a different fashion) in
[Sam48]. We follow, to some extent, the paper [GW95], but operate entirely in the
concretesettingofinterestinthepresentpaper.

**Definition 2.9** (Uniform compactification of 𝑀). The *uniform compactification* 𝔲𝑀
of (𝑀, 𝔅) istheGelfandspectrum 𝜎(𝒞<sup>0</sup><sub>uni</sub>(𝑀)) of 𝒞<sup>0</sup><sub>uni</sub>(𝑀) asaunital*-algebra,i.e.,the
set of all continuous<sup>15</sup> *-algebra homomorphisms 𝜙 ∶ 𝒞<sup>0</sup><sub>uni</sub>(𝑀) → ℂ equipped with
the Gelfand topology, which is the coarsest topology with respect to which the maps
𝜙 ↦ 𝜙(𝑢) arecontinuousforall 𝑢 ∈ 𝒞<sup>0</sup><sub>uni</sub>(𝑀). Ifweneedtospecifytheb.g.structure,
wewrite 𝔲(𝑀, 𝔅) for 𝔲𝑀.

$$
\sigma \left(\mathcal {C} _ {\mathrm {u n i}} ^ {0} (M)\right)
$$

$$
\mathcal {C} _ {\mathrm {u n i}} ^ {0} (M)
$$

$$
\phi : \mathcal {C} _ {\mathrm {u n i}} ^ {0} (M) \rightarrow \mathbb {C}
$$

$$
u \in \mathcal {C} _ {\mathrm {u n i}} ^ {0} (M)
$$

$$
\phi \mapsto \phi (u)
$$

Some authors use the terminology *Samuel compactification.* Since 𝔲𝑀 is a closed
subsetoftheunitballof (𝒞<sup>0</sup><sub>uni</sub>(𝑀))<sup>∗</sup> intheweak-*topology, 𝔲𝑀 isacompactHausdorff

$$
(\mathcal{C}_{\mathrm{uni}}^0(M))^*
$$

<sup>15</sup>Werecallthatcontinuityisautomatic: ker 𝜙 isamaximalidealandthusnecessarilyclosedsinceotherwiseitsclosurewouldcontaintheidentityelement;butthesetofinvertibleelementsinaBanachalgebra
isopen.

$$
'\phi
$$ space.<sup>16</sup> Of course, in practice one does not work with 𝔲𝑀, but rather with smaller
compactifications;thisisdiscussedinandafterLemma 2.16.

Proposition2.10 (Towardsanalternativeconstructionof 𝔲𝑀). Let 𝐶 = 𝒞<sup>0</sup><sub>uni</sub>(𝑀; [0, 1])
andconsider [0, 1]<sup>𝐶</sup> equippedwiththeproducttopology.<sup>17</sup> Write 𝜄 ∶ 𝑀 → [0, 1]𝐶 forthe
map 𝜄(𝑝)<sub>ᵆ</sub> ≔ 𝑢(𝑝). Thenthemap

$$
C = \mathcal {C} _ {\mathrm {u n i}} ^ {0} (M; [ 0, 1 ])
$$

$$
\left[0,1\right]^{C}
$$

$$
:M\rightarrow\left[0,1\right]^{C}f_{}{o r}
$$

$$
\iota (p) _ {u} := u (p)
$$

$$
j _ {0}: \mathcal {C} _ {\mathrm {u n i}} ^ {0} (M; [ 0, 1 ]) \rightarrow \mathcal {C} ^ {0} \left(\overline {{\iota (M)}}; [ 0, 1 ]\right) \quad j _ {0} (u): \left([ 0, 1 ] ^ {C} \ni \left(c _ {v}\right) _ {v \in C} \mapsto c _ {u} \in [ 0, 1 ]\right)
$$

*extendsbylinearitytoan(isometric)*-algebraisomorphism*

𝑗 ∶ 𝒞<sup>0</sup><sub>uni</sub>(𝑀) → 𝒞<sup>0</sup>(𝜄(𝑀)).

Sinceall 𝑢 ∈ 𝐶 arecontinuous,themap 𝜄 isacontinuousinjection. Via 𝑗,wecan
identify 𝔲𝑀 with 𝜎(𝒞<sup>0</sup>(𝜄(𝑀))),whichinturnisisomorphicto 𝜄(𝑀);thelatterisomorphismisgivenbyevaluations ev<sub>𝑝</sub> atpoints 𝑝 ∈ 𝜄(𝑀). Thus,

$$
\mathcal {C} _ {\mathrm {u n i}} ^ {0} (M) \rightarrow \mathcal {C} ^ {0} (\overline {{\iota (M)}})
$$

$$
u \in C
$$

$$
\sigma \left(\mathcal {C} ^ {0} \left(\iota (M)\right)\right)
$$

$$
\iota (M)
$$

(2.8)

$$
\mathrm{ev}_{p}
$$

$$
p \in \iota (M)
$$

$$
\overline{{u(M)}}\cong\mathbf{u}M,\qquad p\mapsto\left(\overline{{C_{\mathbf{uni}}^{0}(M)}}\ni u\mapsto j(u)(p)\right).
$$

*ProofofProposition* 2.10. Notethat 𝑗<sub>0</sub>(𝑢)(𝜄(𝑝)) = 𝑗<sub>0</sub>(𝑢)((𝑣(𝑝))<sub>𝑣∈𝐶</sub>) = 𝑢(𝑝). Therefore,
themap 𝑗,definedbylinearextensionof 𝑗<sub>0</sub>,satisfies ‖𝑗(𝑢)‖<sub>𝒞</sub>0 = ‖𝑢‖<sub>𝒞</sub>0 bythedensity
of 𝜄(𝑀) ⊂ 𝜄(𝑀);inparticular,itisinjective.

$$
j_{0}(u)(\iota(p))=j_{0}(u)((v(p))_{v\in C})=u(p)
$$

$$
j,
$$

$$
j_{0}
$$

$$
\iota (M) \subset \iota (M);
$$

$$
\|j(u)\|_{\mathcal{C}^0}=\|u\|_{\mathcal{C}^0}
$$

We must show that 𝑗<sub>0</sub> is surjective; that is, given ̃𝑢 ∈ 𝒞<sup>0</sup>(𝜄(𝑀); [0, 1]), we define
𝑢(𝑝) ≔ ̃𝑢(𝜄(𝑝)) for 𝑝 ∈ 𝑀, and we need to show that 𝑢 ∈ 𝒞<sup>0</sup><sub>uni</sub>(𝑀). Let 𝜖 > 0. For
all ̃𝑝 ∈ 𝜄(𝑀), thecontinuityof ̃𝑢 at ̃𝑝 (intheproducttopologyon [0, 1]<sup>𝐶</sup>)impliesthe
existenceof 𝜖<sub>𝑝</sub>̃̃> 0, 𝑁𝑝̃∈ ℕ,and 𝑢𝑝,1̃,..., 𝑢𝑝,𝑁̃∈ 𝐶 ⊂ 𝒞<sup>0</sup><sub>uni</sub>(𝑀) withthepropertythat
𝑝̃
<u>𝜖</u>

$$
j_{0}
$$

$$
\tilde {u} \in \mathcal {C} ^ {0} (\overline {{\iota (M)}}; [ 0, 1 ])
$$

$$
u(p):=\tilde{u}(\iota(p))
$$

$$
p \in M
$$

$$
u\in\mathcal{C}_{\mathrm{uni}}^0(M)
$$

$$
\epsilon > 0
$$

$$
\tilde {p} \in \iota (M)
$$

$$
\tilde{p}
$$

$$
\left[0,1\right]^{C})
$$

$$
\tilde{\epsilon}_{\tilde{p}}>0,N_{\tilde{p}}\in\mathbb{N}
$$

$$
u _ {\tilde {p}, 1}, \dots , u _ {\tilde {p}, N _ {\tilde {p}}} \in C \subset \mathcal {C} _ {\mathrm {u n i}} ^ {0} (M)
$$

(2.9)

$$
\tilde{q}\in\overline{{\iota(M)}},\quad\max_{1\leq j\leq N_{\tilde{p}}}|u_{\tilde{p},j}(\tilde{q})-u_{\tilde{p},j}(\tilde{p})|<\tilde{\epsilon}_{\tilde{p}}\implies|\tilde{u}(\tilde{q})-\tilde{u}(\tilde{p})|<\frac{\epsilon}{2}.
$$

(Herewewrite 𝑢<sub>𝑝,𝑗̃</sub>(

̃𝑞) = <sub>ᵆ</sub>̃𝑞 for
𝑝,𝑗̃

̃𝑞 ∈ [0, 1]<sup>𝐶</sup>

.) Letnow

$$
u _ {\tilde {p}, j} (\tilde {q}) = \tilde {q} _ {u _ {\tilde {p}, j}}
$$

$$
\tilde {q} \in [ 0, 1 ] ^ {C}.)
$$

$$
\mathcal {U} _ {\bar {p}} := \left\{\tilde {q} \in \overline {{\iota (M)}}: \max _ {1 \leq j \leq N _ {\bar {p}}} | u _ {\bar {p}, j} (\tilde {q}) - u _ {\bar {p}, j} (\tilde {p}) | < \frac {\bar {\epsilon} _ {\bar {p}}}{2} \right\}.
$$

Then 𝜄(𝑀) = ⋃<sub>𝑝</sub> 𝒰𝑝̃, so by the compactness of 𝜄(𝑀) there exist finitely many points
̃
𝑁
<sub>1</sub>̃𝑝 , ..., <sub>𝑁</sub>̃𝑝 ∈ 𝜄(𝑀) suchthat 𝜄(𝑀) = ⋃ 𝒰<sub>𝑝</sub><sub>𝑖</sub>̃. Let 𝜖 ̃ ≔ min1≤𝑖≤𝑁𝜖<sub>𝑖</sub>̃. Fix 𝛿 > 0 such
𝑖=1
𝜖̃
thatwhenever 𝑝, 𝑞 ∈ 𝑀 aresuchthat 𝑑(𝑞, 𝑝) < 𝛿,then |𝑢<sub>𝑝</sub>̃ ,𝑗(𝑝) − 𝑢<sub>𝑝</sub>̃ ,𝑗(𝑞)| < forall
𝑖 𝑖 2
1 ≤ 𝑖 ≤ 𝑁 and 1 ≤ 𝑗 ≤ 𝑁<sub>𝑝</sub><sub>𝑖</sub>̃;thisispossiblesincethe 𝑢<sub>𝑝</sub>̃ ,𝑗areuniformlycontinuous.
𝑖

$$
\overline{u(M)}=\bigcup_{\tilde{p}}\mathcal{U}_{\tilde{p}}
$$

$$
\overline {{\iota (M)}}
$$

$$
\tilde {p} _ {1}, \dots , \tilde {p} _ {N} \in \iota (M)
$$

$$
\overline{u(M)}=\bigcup_{i=1}^{N}\mathcal{U}_{\tilde{p}_i}
$$

$$
\tilde {\epsilon} := \min _ {1 < i < N} \tilde {\epsilon} _ {i}
$$

$$
\delta>0
$$

$$
p, q \in M
$$

$$
d (q, p) < \delta
$$

$$
\left| u _ {\tilde {p} _ {i}, j} (p) - u _ {\tilde {p} _ {i}, j} (q) \right| < \frac {\epsilon}{2}
$$

$$
1 \leq i \leq N
$$

$$
1 \leq j \leq N _ {\tilde {p} _ {i}}
$$

$$
u _ {\tilde {p} _ {i}, j}
$$

Let now 𝑝, 𝑞 ∈
|𝑢<sub>𝑝</sub>̃ ,𝑗(𝜄(𝑝)) − 𝑢<sub>𝑝</sub>̃ ,𝑗( ̃𝑝<sub>𝑖</sub>
𝑖 𝑖
butalso(using 𝑢<sub>𝑝</sub>̃ ,𝑗
𝑖

𝑀, 𝑑(𝑝, 𝑞) < 𝛿. Take 𝑖
𝜖̃
)| < forall 𝑗 = 1,..., 𝑁
2
(𝑝) = 𝑢<sub>𝑝</sub>̃ ,𝑗(𝜄(𝑝)) for 𝑝 ∈ 𝑀)
𝑖

∈ {1, . . . , 𝑁} such that 𝜄(𝑝)
<sub>𝑝</sub>̃andthus | ̃𝑢(𝜄(𝑝)) − ̃𝑢(
𝑖

∈ 𝒰<sub>𝑝</sub><sub>𝑖</sub>̃, then
𝜖
̃𝑝<sub>𝑖</sub>)| < by(2.9);
2
<u>𝜖̃</u> 𝜖̃

$$
(p,q)\;<\;\delta
$$

$$
i \in \{1, \dots , N \}
$$

$$
p, q \in M
$$

$$
\iota (p) \in \mathcal {U} _ {\tilde {p} _ {i}}
$$

$$
\left| u _ {\tilde {p} _ {i}, j} \left(\iota (p)\right) - u _ {\tilde {p} _ {i}, j} \left(\tilde {p} _ {i}\right) \right| < \frac {\epsilon}{2}
$$

$$
j = 1, \dots , N _ {\tilde {p} _ {i}}
$$

$$
| \tilde {u} (\iota (p)) - \tilde {u} \left(\tilde {p} _ {i}\right) | < \frac {\epsilon}{2} \text {b y} (2. 9)
$$

$$
u _ {\tilde {p} _ {i}, j} (p) = u _ {\tilde {p} _ {i}, j} (\iota (p))
$$

$$
p \in M)
$$

$$
\left| u _ {\tilde {p} _ {i}, j} \left(\iota (q)\right) - u _ {\tilde {p} _ {i}, j} \left(\tilde {p} _ {i}\right) \right| \leq \left| u _ {\tilde {p} _ {i}, j} (q) - u _ {\tilde {p} _ {i}, j} (p) \right| + \left| u _ {\tilde {p} _ {i}, j} \left(\iota (p)\right) - u _ {\tilde {p} _ {i}, j} \left(\tilde {p} _ {i}\right) \right| < \frac {\tilde {\epsilon}}{2} + \frac {\tilde {\epsilon}}{2} = \tilde {\epsilon},
$$

andthereforealso |

𝜖
̃𝑢(𝜄(𝑞)) − ̃𝑢( ̃𝑝<sub>𝑖</sub>)| < by(2.9);thisimpliesthat
2
𝜖

$$
| \tilde {u} (\iota (q)) - \tilde {u} (\tilde {p} _ {i}) | < \frac {\epsilon}{2}
$$

$$
|u(p)-u(q)|=|\tilde{u}(\iota(p))-\tilde{u}(\iota(q))|<\frac{\epsilon}{2}+\frac{\epsilon}{2}=\epsilon,
$$

finishingtheproof.

<sup>16</sup>The more well-known Stone–Čech compactification 𝛽𝑀 is the spectrum of the algebra of bounded
continuousfunctions. Muchlike 𝛽𝑀,thespace 𝔲𝑀 isverylarge,see[GW95,Theorem4.9(b)];forexample,
0
for 𝑀 = ℝ, restricting an element of 𝒞<sub>uni</sub>(ℝ) to the integer points gives a surjective *-homomorphism to
ℓ<sub>∞</sub>(ℤ) (boundedcontinuousfunctionson ℤ),andthusanembedding 𝛽ℤ ↪ 𝔲ℝ.

$$
\beta M,
$$

$$
M=\mathbb{R}
$$

$$
\mathcal {C} _ {\mathrm {u n i}} ^ {0} (\mathbb {R})
$$

$$
\ell^ {\infty} (\mathbb {Z})
$$

$$
\mathbb{Z})_{\circ}
$$

$$
\beta \mathbb {Z} \hookrightarrow
$$

<sup>17</sup>ThisisthusacompactHausdorffspacebyTychonoff’stheorem.

---

We shall henceforth typically drop the identification 𝑗 from the notation, and we
alsoidentify 𝔲𝑀 = 𝜄(𝑀).

$$
\mathfrak {u} M = \iota (M)
$$

**Lemma2.11** (𝑀 and 𝔲𝑀). *Themap𝜄* ∶ 𝑀 → 𝔲𝑀 *isopen,andthus<sup>18</sup> ahomeomorphism
ontoitsimage. Inparticular,* 𝜄(𝑀) *isanopensubsetof 𝔲𝑀,and* 𝜕(𝔲𝑀) = 𝔲𝑀 ⧵ 𝜄(𝑀) *is
compact.*

$$
M \rightarrow \mathfrak {u} M
$$

$$
\partial (\mathfrak {u} M) = \mathfrak {u} M \backslash \iota (M)
$$

Proof. Let 𝑉 ⊂ 𝑀 be open and nonempty. Let 𝑝 ∈ 𝑉. Pick 𝑢 ∈ 𝒞<sup>0</sup><sub>uni</sub>(𝑀) such that
𝑢(𝑝) = 0 and 𝑢|𝑀⧵𝑉≥ 1. Then 𝜄(𝑉 ) containstheopensubset { ̃𝑞 ∈ 𝜄(𝑀) ∶ | <sub>ᵆ</sub>̃𝑞 | < <sub>2</sub><sup>1</sup>} of
𝜄(𝑀). □

$$
V \subset M
$$

$$
p\in V.
$$

$$
u\in\mathcal{C}_{\mathrm{uni}}^0(M)
$$

$$
u (p) = 0
$$

$$
u(V)
$$

$$
u|_{M\setminus V}\geq1
$$

$$
\{\tilde {q} \in \iota (M): | \tilde {q} _ {u} | < \frac {1}{2} \}
$$

Wemaythusalsodrop 𝜄 fromthenotationandregard 𝑀 ⊂ 𝔲𝑀 asthedenseinterior
ofthecompactspace 𝔲𝑀.

$$
M \subset \mathfrak {u} M
$$

Remark 2.12(Vanishingattheboundary). Let 𝑢 ∈ 𝒞<sup>0</sup><sub>uni</sub>(𝑀). Then 𝑢|𝜕(𝔲𝑀)= 0 ifand
onlyif 𝑢 vanishesatinfinity,i.e.,forall 𝜖 > 0 thereexistsacompactset 𝐾 ⊂ 𝑀 such
that |𝑢| < 𝜖 on 𝑀 ⧵ 𝐾. Thedirection‘⟹’followsfromthecontinuityof 𝑢 ∈ 𝒞<sup>0</sup>(𝔲𝑀),
which yields an open neighborhood 𝑈 ⊂ 𝔲𝑀 of 𝜕(𝔲𝑀) such that |𝑢| < 𝜖 on 𝑈, and
thus 𝐾 ≔ 𝔲𝑀 ⧵ 𝑈 ⊂ 𝑀 isacompactsetwiththedesiredproperty. Thedirection‘⟸’
followsfrom 𝐾 ∩ 𝜕(𝔲𝑀) = ∅ for 𝐾 ⊂ 𝑀,so |𝑢|<sub>𝜕(𝔲𝑀)</sub>| < 𝜖 forall 𝜖 > 0.

$$
u \in \mathcal {C} _ {\mathrm {u n i}} ^ {0} (M)
$$

$$
u | _ {\partial (\mathrm {u} M)} = 0
$$

$$
\epsilon > 0
$$

$$
K\subset M
$$

$$
|u|<\epsilon\;\mathrm{on}\;M\setminus K
$$

$$
\Rightarrow^ {\prime}
$$

$$
u \in \mathcal {C} ^ {0} (\mathfrak {u} M)
$$

$$
U \subset \mathfrak {u} M
$$

$$
\partial (\mathfrak {u} M)
$$

$$
| u | < \epsilon \text {o n} U
$$

$$
K := \mathfrak {u} M \backslash U \subset M
$$

$$
K\cap\partial(\mathfrak{u}M)=\emptyset
$$

$$
| u | _ {\partial (\mathrm {u} M)} | < \epsilon
$$

$$
K \subset M,
$$

$$
\Rightarrow ,
$$

$$
\epsilon > 0
$$

Thefollowingresultisstatedin[GW95,Theorem1.1];wegiveaself-containedproof
forcompleteness. Wewrite cl<sub>𝔲𝑀</sub>(𝐴) fortheclosureof 𝐴 in 𝔲𝑀.

$$
\operatorname {c l} _ {\mathfrak {u} M} (A)
$$

Lemma2.13 (Intersectionsin 𝔲𝑀). Let 𝐴, 𝐵 ⊂ 𝑀. Then cl<sub>𝔲𝑀</sub>(𝐴) ∩ cl<sub>𝔲𝑀</sub>(𝐵) ≠ ∅ ifand
*onlyif* 𝑑(𝐴, 𝐵) = *0.*

$$
\operatorname {c l} _ {\mathrm {u} M} (A) \cap \operatorname {c l} _ {\mathrm {u} M} (B) \neq \emptyset
$$

$$
i f d (A, B) = 0.
$$

$$
A, B \subset M
$$

Proof. By Urysohn’s lemma, cl<sub>𝔲𝑀</sub>(𝐴) ∩ cl<sub>𝔲𝑀</sub>(𝐵) = ∅ is equivalent to the existence of
𝑢 ∈ 𝒞<sup>0</sup>(𝔲𝑀) with 𝑢|<sub>𝐴</sub> = 1, 𝑢|<sub>𝐵</sub> = 0. Given such a 𝑢, the uniform continuity of 𝑢
implies that there exists 𝛿 > 0 such that for all 𝑝, 𝑞 ∈ 𝑀 with 𝑑(𝑝, 𝑞) < 𝛿 one has
|𝑢(𝑝) − 𝑢(𝑞)| < <sub>2</sub><sup>1</sup>, andthus 𝑑(𝐴, 𝐵) ≥ 𝛿. Conversely, supposethat 𝑑(𝐴, 𝐵) ≥ 𝛿 > 0,
thenwecanconstructaseparatingfunction 𝑢 asfollows:inviewof |𝑑(𝐴, 𝑝)−𝑑(𝐴, 𝑞)| ≤
𝑑(𝑝, 𝑞),wehave 𝑑(𝐴, ⋅) ∈ 𝒞<sup>0</sup><sub>uni</sub>(𝑀). Pickacontinuousfunction 𝑓 ∶ ℝ → [0, 1] which
equals 1 on [0, <sup>𝛿</sup><sub>3</sub>] and 0 on [<sup>2𝛿</sup>, ∞),then 𝑢 ≔ 𝑓 ∘ 𝑑(𝐴, ⋅) ∈ 𝒞<sup>0</sup><sub>uni</sub>(𝑀) equals 1 on 𝐴 and
3
0 on 𝐵,asrequired. □

$$
\mathrm{cl}_{\mathfrak{u}M}(A)\cap\mathrm{cl}_{\mathfrak{u}M}(B)=\varnothing
$$

$$
u\in\mathcal{C}^0(\mathfrak{u}M)
$$

$$
u | _ {A} = 1, u | _ {B} = 0
$$

$$
p,q\in M
$$

$$
d(A,B)\geq\delta>0,
$$

To illustrate how one can work with 𝔲𝑀, we now study the support of uniformly
continuousfunctions. Anotherexampleillustratingtheutilityof 𝔲𝑀 isgivenin(2.13).

**Definition2.14** (𝔲𝑀-support). 
supp 𝑗(𝑢) ⊂ 𝔲𝑀.

Let 𝑢 ∈ 𝒞<sup>0</sup><sub>uni</sub>(𝑀). Thenits 𝔲𝑀-support is supp<sub>𝔲𝑀</sub> 𝑢 ≔

$$
j(u)\subset\mathfrak{u}M
$$

Wehavetheusualproperties

$$
u,v\in\mathcal{C}_{\mathrm{uni}}^{0}(M)
$$

for 𝑢, 𝑣 ∈ 𝒞<sup>0</sup><sub>uni</sub>(𝑀). Furthermore,oneeasilyshows

$$
\mathrm{supp}_{\mathfrak{u}M}u\subset M\quad(\mathrm{i.e.,s u p p}_{\mathfrak{u}M}u\cap\partial(\mathfrak{u}M)=\emptyset)\iff u\in\mathcal{C}_{\mathfrak{C}}^{0}(M).
$$

<sup>18</sup>Wearguedabovethat 𝜄 iscontinuous.

---

Moreover, supp<sub>𝔲𝑀</sub> 𝑢 isequaltotheclosureofitsinterior {𝑢 ≠ 0}; andinparticularit
doesnothaveisolatedpoints. Finally,notethat supp 𝑢 = 𝑀 ∩ supp<sub>𝔲𝑀</sub> 𝑢 ⊂ 𝑀 recovers
thestandardnotionofthesupportof 𝑢 on 𝑀. Conversely,wehave

(2.10)

where cl<sub>𝔲𝑀</sub> denotestheclosurein 𝔲𝑀. Indeed,theinclusion‘⊇’isclear,andtoprove
‘⊆,’wenotethatif 𝑝 ∈ supp<sub>𝔲𝑀</sub> 𝑢,then(bythedensityof 𝑀 ⊂ 𝔲𝑀)allopenneighborhoods 𝑉 ⊂ 𝔲𝑀 of 𝑝 containapoint 𝑝<sub>𝑉</sub> ∈ 𝑉 ∩ 𝑀 with 𝑢(𝑝<sub>𝑉</sub>) ≠ 0 andthus 𝑝<sub>𝑉</sub> ∈ supp 𝑢;
so 𝑝 isanaccumulationpointof {𝑝<sub>𝑉</sub>} ⊂ supp 𝑢,andtherefore 𝑝 ∈ cl<sub>𝔲𝑀</sub>(supp 𝑢).

$$
\text{"}\supseteq\text{"}
$$

$$
\text{"}\subseteq\text{"}
$$

$$
p\in\mathrm{cl}_{\mathfrak{u}M}(\mathrm{supp}u)
$$

Wealsonotethefollowingtestingdefinitionof supp<sub>𝔲𝑀</sub> 𝑢: apoint 𝑝 ∈ 𝔲𝑀 does not
liein supp<sub>𝔲𝑀</sub> 𝑢 ifandonlyifthereexists 𝜒 ∈ 𝒞<sup>0</sup><sub>uni</sub>(𝑀) with 𝜒(𝑝) ≠ 0 suchthat 𝜒𝑢 = 0.
Forlaterpurposes,wepointoutthatonecanuseuniformly *smooth* witnesses 𝜒 forthe
absenceofsupport:

$$
\chi u=0
$$

$$
\chi
$$

Lemma 2.15 (Smooth witnesses). Let 𝑢 ∈ 𝒞<sup>0</sup><sub>uni</sub>(𝑀). Then 𝑝 ∈ 𝔲𝑀 does not lie in
∞
supp<sub>𝔲𝑀</sub> 𝑢 ifandonlyifthereexists 𝜒 ∈ 𝒞<sub>uni</sub>(𝑀) with 𝜒(𝑝) ≠ 0 and 𝜒𝑢 = 0.

$$
u\in\mathcal{C}_{\mathrm{uni}}^0(M)
$$

$$
\chi u=0
$$

*Proof.* We use a smoothing procedure; the case 𝑝 ∈ 𝑀 is clear, and thus we only
consider the case 𝑝 ∈ 𝜕(𝔲𝑀), 𝑝 ∉ supp<sub>𝔲𝑀</sub> 𝑢. Let 𝜒 ∈ 𝒞<sup>0</sup><sub>uni</sub>(𝑀) with 𝜒(𝑝) ≠ 0 and
𝜒𝑢 = 0. Let 𝜂 ∈ 𝒞<sup>0</sup><sub>uni</sub>(𝑀) = 𝒞<sup>0</sup>(𝔲𝑀) beafunctionwhichequals 1 at 𝑝 andwhose 𝔲𝑀support is disjoint from 𝜒<sup>−1</sup>(0); thus 𝑑(supp 𝜂, 𝜒<sup>−1</sup>(0)) > 0 by Lemma 2.13. We can
write 𝜂 = ∑<sub>𝛼</sub>(𝜙<sub>𝛼</sub>)<sup>∗</sup>𝜂<sub>𝛼</sub> where 𝜂<sub>𝛼</sub> ∈ 𝒞<sub>c0</sub>((−2, 2)<sup>𝑛</sup>), with supp 𝜂<sub>𝛼</sub> ⊂ [−1, 1]<sup>𝑛</sup> forall 𝛼, is
anequicontinuousfamily;andthentaking 𝜓<sub>𝜖</sub>(𝑥) = 𝜖<sup>−𝑛</sup>𝜓<sub>1</sub>(𝑥/𝜖) tobeastandardmollifier, with 𝜓<sub>1</sub> ∈ 𝒞c∞((−1, 1)<sup>𝑛</sup>) and ∫ 𝜓<sub>1</sub>(𝑥) d𝑥 = 1, we let 𝜂<sub>𝜖</sub> ≔ ∑<sub>𝛼</sub>(𝜙<sub>𝛼</sub>)<sup>∗</sup>(𝜓<sub>𝜖</sub> ∗ 𝜂<sub>𝛼</sub>).
∞
Then 𝜂<sub>𝜖</sub> ∈ 𝒞<sub>uni</sub>(𝑀) converges to 𝜂 in 𝒞<sup>0</sup><sub>uni</sub>(𝑀) as 𝜖 ↘ 0, and thus 𝜂<sub>𝜖</sub>(𝑝) ≠ 0 for
sufficiently small 𝜖 > 0 (since 𝑗(𝜂<sub>𝜖</sub>) → 𝑗(𝜂) in 𝒞<sup>0</sup>(𝔲𝑀)). Since 𝑑(supp 𝜂<sub>𝜖</sub>, 𝜒<sup>−1</sup>(0)) ≥
𝑑(supp 𝜂, 𝜒<sup>−1</sup>(0)) − 𝐶𝜖 is positive for all sufficiently small 𝜖 > 0, this implies that
𝜂𝜖𝜂𝜖
𝜂<sub>𝜖</sub>𝑢 = ⋅ 𝜒𝑢 = 0 since ∈ 𝒞<sup>0</sup><sub>uni</sub>(𝑀). □
𝜒 𝜒

$$
\chi\in\mathcal{C}_{\mathrm{uni}}^0(M)
$$

$$
\chi u=0
$$

$$
\alpha,
$$

$$
\eta_{\epsilon}:=\sum_{\alpha}(\phi_{\alpha})^{*}(\psi_{\epsilon}*\eta_{\alpha}).
$$

$$
\eta_{\epsilon}\in\mathcal{C}_{\mathrm{uni}}^{\infty}(M)
$$

$$
\epsilon\searrow0
$$

$$
\mathcal{C}^{0}(\mathfrak{u}M))
$$

$$
\eta_{\epsilon},\chi^{-1}(0))\geq
$$

$$
\frac{\eta_{c}}{\chi}\in\mathcal{C}_{\mathrm{uni}}^{0}(M)
$$

Wenextdescribehow 𝔲𝑀 relatestomorepractical(foranalyticpurposes)compactificationsof 𝑀. Wefirstrecordthefollowinguniversalpropertyof 𝔲𝑀:

**Lemma 2.16** (Smaller compactifications). *Suppose* 𝑀̄ *is a compact Hausdorff space*
*suchthat* 𝑀 *ishomeomorphicallyembeddedinto* 𝑀̄ *astheinterior 𝑀̄<sup>∘</sup>;andsupposethat*
restriction to 𝑀 induces a continuous map 𝑟 ∶ 𝒞<sup>0</sup>(𝑀)̄ → 𝒞<sup>0</sup><sub>uni</sub>(𝑀). Then there exists a
*uniquesurjectivecontinuousmap* β ∶ 𝔲𝑀 → 𝑀̄ *whichistheidentityover* 𝑀 *andhasthe
property*
𝑟(𝒞<sup>0</sup>(𝑀)) = {𝑢 ∈ 𝒞̄<sup>0</sup> (𝑀) ∶ 𝑢 isconstantonthefibersof β}.

$$
\bar{M}^{\circ},
$$

$$
\beta
$$

$$
M\rightarrow\bar{M}
$$

Proof. Themap 𝑟 inducesacontinuousmapofGelfandspectra β ∶ 𝔲𝑀 = 𝜎(𝒞<sup>0</sup><sub>uni</sub>(𝑀)) →
𝜎(𝒞<sup>0</sup>(𝑀)) ≅̄ 𝑀̄ bymapping 𝜙 ∶ 𝒞<sup>0</sup><sub>uni</sub>(𝑀) → ℂ tothemap 𝑟<sup>∗</sup>𝜙 ∶ 𝒞<sup>0</sup>(𝑀) ∋ 𝑢 ↦ 𝜙(𝑟(𝑢))̄;
thatis, β = 𝑟<sup>∗</sup>. Since β(𝔲𝑀) ⊂ 𝑀̄ iscompact,beingthecontinuousimageofacompact
set,andsince β(𝑀) = 𝑀 isdense,wemusthave β(𝔲𝑀) = 𝑀̄,i.e., β issurjective. We
claim that this map β satisfies the desired conclusions. The uniqueness of β follows
fromtherequiredcontinuityof β andthedensityof 𝑀 in 𝔲𝑀.

$$
\beta
$$

$$
\sigma(\mathcal{C}^{0}(\bar{M}))\cong\bar{M}
$$

$$
\beta=r^{*}
$$

$$
\beta
$$

$$
\beta
$$

$$
\beta
$$

$$
\beta
$$

Weclaimthat 𝑀̄ carriesthequotienttopologyof 𝔲𝑀/ ∼ where 𝑝 ∼ 𝑞 ifandonly
if β(𝑝) = β(𝑞). Since {(𝑝, 𝑞) ∈ 𝔲𝑀 × 𝔲𝑀 ∶ β(𝑝) = β(𝑞)} (the graph of ∼) is closed,
𝔲𝑀/ ∼ isacompactHausdorffspace[Bou98,§10,no.4,Proposition8(a),(d)]. Butthe
continuousmap β ∶ 𝔲𝑀 → 𝑀̄ factorsthroughacontinuousmap 𝔲𝑀/∼ → 𝑀̄,which

$$
\{(p,q)\in\mathfrak{u}M\times\mathfrak{u}M:\beta(p)=\beta(q)\}
$$

$$
\mathfrak{u}M/\sim
$$

$$
\beta
$$ isacontinuousbijectionofcompactHausdorffspacesandthusahomeomorphism,as
desired.

Regarding 𝒞<sup>0</sup>(𝑀)̄ ⊂ 𝒞<sup>0</sup>(𝔲𝑀) viatheisometry 𝑟,acontinuousmap 𝑢 ∶ 𝔲𝑀 → ℂ is
constant on the fibers of β ∶ 𝔲𝑀 → 𝑀̄ if and only if it factors through a continuous
map 𝑢<sup>′</sup> ∶ 𝑀̄ → ℂ,i.e., 𝑢 = 𝑢<sup>′</sup> ∘ β;butfor 𝑝 ∈ 𝑀,thismeans 𝑢(𝑝) = 𝑢<sup>′</sup>(𝑝),sothisisin
turnequivalentto 𝑢 ∈ 𝒞<sup>0</sup>(𝑀)̄. □

$$
p\in M
$$

For 𝑢 ∈ 𝒞<sup>0</sup><sub>uni</sub>(𝑀),wecanthenconsideritssupportasasubsetof 𝑀̄,

$$
\bar{M}
$$

(2.11)

Equivalently,if 𝑝 ∈ 𝑀̄,then

(2.12)

Indeed,suchafunction 𝜒 restrictsto 𝑀 asanelementof 𝒞<sup>0</sup><sub>uni</sub>(𝑀) whichdoesnotvanish
anywhere on β<sup>−1</sup>(𝑝), so supp<sub>𝔲𝑀</sub> 𝑢 ∩ β<sup>−1</sup>(𝑝) = ∅ or equivalently 𝑝 ∉ β(supp<sub>𝔲𝑀</sub> 𝑢).
Conversely,if 𝑝 doesnotlieinthecompactset β(supp<sub>𝔲𝑀</sub> 𝑢),thenthereexistsanopen
neighborhood 𝑈 ⊂ 𝑀̄ of 𝑝 disjoint from β(supp<sub>𝔲𝑀</sub> 𝑢), and thus for any 𝜒 ∈ 𝒞<sup>0</sup>(𝑀)̄
withsupportin 𝑈 wehave 𝜒𝑢 = 0; choosing 𝜒 tobenonzeroat 𝑝 finishestheproof
of (2.12). Asaconsequence,thedefinition(2.11)of supp 𝑢 coincidesfor 𝑢 ∈ 𝒞<sup>0</sup>(𝑀)̄
𝑀̄
withthestandardnotionofsupport.

$$
\mathrm{supp}_{\mathfrak{u}M}u\cap\beta^{-1}(p)=\emptyset
$$

$$
U\subset\bar{M}
$$

$$
\chi
$$

Inthecasethat 𝑀̄ isasmoothmanifoldwithcorners—thatis,eachpoint 𝑝 ∈ 𝑀̄ has
aneighborhooddiffeomorphicto [0, ∞)<sup>𝑘</sup> × ℝ<sup>𝑛−𝑘</sup> where 𝑘 dependson 𝑝—onecanuse
𝜒 ∈ 𝒞<sup>∞</sup> (𝑀)̄ in (2.12). (For manifolds with corners, one often requires the boundary
hypersurfacesof 𝑀 tobeembedded[Mel96],butthisisnotneededhere.)

$$
[0,\infty)^k\times\mathbb{R}^{n-k}
$$

Example2.17 (Supports on compactifications of ℝ<sup>𝑛</sup>). We consider the bounded geometry structure (1.5) on ℝ<sup>2</sup>. We write points in ℝ<sup>2</sup> as (𝑥, 𝑦). Consider a function
𝑢(𝑥, 𝑦) = 𝜙(𝑥)𝜒(𝑦 − 𝑦<sub>0</sub>) where 𝜙 ∈ 𝒞<sup>∞</sup> (ℝ) equals 1 on [0, ∞) and 0 on (−∞, −1],and
𝜒 ∈ 𝒞<sub>c∞</sub>(ℝ) hasnonemptysupport 𝐾 ≔ supp 𝜒 ≠ ∅; weareinterestedinitssupport
properties‘atinfinity.’ Weconsiderthreecompactificationsof ℝ<sup>2</sup> tosmoothmanifolds
(withorwithoutboundaryorcorners).

$$
\mathbb{R}^n)
$$

$$
\mathbb{R}^2
$$

$$
\mathbb{R}^2
$$

$$
\mathbb{R}^2
$$

(1) Intheone-pointcompactification 𝑀̄<sub>1</sub> = ℝ<sup>2</sup>⊔{∞} = 𝕊<sup>2</sup> of ℝ<sup>2</sup>,wehave supp 𝑢
𝑀̄1
= supp<sub>ℝ</sub>2𝑢 ∪ {∞}.

$$
\bar{M}_{1}=\mathbb{R}^{2}\sqcup\{\infty\}=\mathbb{S}^{2}\cup\mathbb{R}^{2}
$$

(2) Intheradialcompactification 𝑀̄<sub>2</sub> = (ℝ<sup>2</sup> ⊔ ([0, ∞)
(𝑟<sup>−1</sup>, 𝜔) (whichisamanifoldwithboundary 𝜕𝑀̄<sub>2</sub>
{𝐸} where 𝐸 ∈ 𝜕𝑀̄<sub>2</sub> isthepointwith 𝜌 = 0, 𝜔 = (1, 0) ∈ 𝕊<sup>1</sup>

<sub>𝜌</sub> × 𝕊<sup>1</sup><sub>𝜔</sub>))/ ∼, 0 ≠ 𝑥 = 𝑟𝜔 ∼
= 𝕊<sup>1</sup>), supp 𝑢 = supp<sub>ℝ</sub>2𝑢∪
𝑀̄2
.

$$
\bar{M}_{2}=\left(\mathbb{R}^{2}\sqcup\left(\left[0,\infty\right)_{\rho}\times\mathbb{S}_{\omega}^{1}\right)\right)/\sim,0\neq x=r\omega\sim
$$

$$
\partial\bar{M}_{2}=\mathbb{S}^{1})
$$

(3) In the product compactification 𝑀̄<sub>3</sub> = ℝ×ℝ where ℝ
supp 𝑢 = supp<sub>ℝ</sub>2𝑢 ∪ ({+∞} × 𝐾).
𝑀̄3

= ℝ ∪ {−∞, +∞},

$$
\mathrm{supp}_{\tilde{M}_3}u=\mathrm{supp}_{\mathbb{R}^2}u\cup(\{+\infty\}\times K).
$$

Theconceptualbenefitofworkingwith 𝔲ℝ<sup>2</sup> isthatitincludesthesecases(andinfinitelymanyothers)asspecialcasesinthesenseof (2.11).

Weendthissectionbypointingoutthatanadvantageofcompactspacesisthatthe
validity of a local property near every point implies its global uniform validity. For
example,letusdefinefor 𝑢 ∈ 𝒞<sup>0</sup><sub>uni,𝔅</sub>(𝑀) its 𝒞<sub>uni,𝔅</sub><sup>𝑘</sup> (𝑀)-singularsupport byitscomplement

$$
u\in\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^0(M)
$$

(2.13)
𝔲𝑀 ⧵ sing supp

---

Then sing supp<sub>𝒞</sub>𝑘 <sub>(𝑀)</sub> 𝑢 = ∅ if and only if 𝑢 ∈ 𝒞<sub>uni,𝔅</sub><sup>𝑘</sup> (𝑀). (By contrast, merely asuni,𝔅
∞
suming sing supp<sub>𝒞</sub>𝑘𝑢 = ∅,i.e.,forall 𝑝 ∈ 𝑀 thereexists 𝜒 ∈ 𝒞 (𝑀), 𝜒(𝑝) ≠ 0,with
𝜒𝑢 ∈ 𝒞<sup>𝑘</sup>,does not imply 𝑢 ∈ 𝒞<sub>uni,𝔅</sub><sup>𝑘</sup> (𝑀) when 𝑘 ≥ 1,duetoalackofuniformcontrol
onderivativesof 𝑢.)

$$
u\in\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^k(M)
$$

$$
\mathrm{pp}_{\mathcal{C}^k}u=\emptyset,\mathrm{i.e.}
$$

$$
u\in\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^k(M)
$$

## 3. Scaledboundedgeometrystructures

Wenowdevelopthetheoryof(parameterized)scaledb.g.structures(Definitions 1.4
and 1.10)andoftheassociatedclassesof(pseudo)differentialoperatorsandweighted
functionspacesindetail. Themainresultsinthissectionareasfollows.

• §3.1: we show that the operator Lie algebra 𝒱 of a scaled b.g. structure 𝔅<sub>×</sub>
essentiallydetermines 𝔅<sub>×</sub>;seeProposition 3.2.

$$
\mathfrak{B}_{\times}
$$

$$
\mathfrak{B}_{\times};
$$

• §3.2: wedescribeasecondaryboundedgeometrystructure(correspondingto
thenotionofregularityinducedbytheoperatorLiealgebra)inProposition 3.3.

• §3.3: westudy 𝒱-differentialoperatorsandtheirprincipalsymbols;seeinparticularTheorem 3.10.

• §3.4: weintroduceweighted 𝒱-Sobolevspaces,andversionsthereofwithadditional 𝒲-regularity. Differential operators act boundedly between these
spaces.

• §3.5: theheartofthepaper;wedefine 𝒱-pseudodifferentialoperatorsinDefinition 3.44,provetheirmappingproperties(Theorem 3.45),anddeveloptheir
principalsymbolcalculus(Theorem 3.52).

• §3.6: we define Sobolev wave front sets adapted to the scaled b.g. structure
usingthe 𝒱-calculus.

• §3.7: wediscussgeneralizationsofthesenotionsto *parameterized* scaledb.g.
structures.

3.1. **Compatibilityanduniqueness.**
inition 1.4,andrecall 𝜏<sub>𝛼𝛽</sub>
similarlytothatof 𝒲 = 𝒞
subtle. Weremarkthatfor 𝜒 ∈ 𝒞
𝑖 = 1,..., 𝑛;indeed,

Weusethenotation 𝔅<sub>×</sub>, 𝔅, 𝒲 , 𝒱 , 𝒱’fromDef-
= 𝜙<sub>𝛼</sub> ∘𝜙<sup>−1</sup><sub>𝛽</sub>. TheLiealgebrapropertyofthespace 𝒱<sup>′</sup> isproved
∞
<sub>uni,𝔅</sub>(𝑀; 𝑇𝑀) (see§2.1). Thepropertiesof 𝒱 areslightlymore
c∞((−2, 2)<sup>𝑛</sup>),wehave 𝜙<sup>∗𝛼</sup>(𝜒 𝜌<sub>𝛼,𝑖</sub>𝜕<sub>𝑖</sub>) ∈ 𝒱 forall 𝛼 ∈ 𝒜,

$$
\mathfrak{B}_{\times}
$$

$$
\mathcal{V}'
$$

$$
\phi_{\alpha}^{*}(\chi\rho_{\alpha,i}\partial_{i})\in\mathcal{V}
$$

andthesmoothnessof 𝜏<sub>𝛼𝛽</sub><sup>∗</sup> 𝜒 togetherwiththecondition(1.11)givestherequireduni-
∞
form 𝒞 bounds of 𝑉<sub>𝛽</sub><sup>𝑗</sup>. For the proof that 𝒱 is a Lie algebra, let 𝑋, 𝑌 ∈ 𝒱 and 𝜒 ∈
𝑛 𝑛
𝒞c∞((−2, 2)<sup>𝑛</sup>);then,writing (𝜙<sub>𝛼</sub>)<sub>∗</sub>𝑋=∑ 𝑋<sup>𝑖</sup> 𝜌<sub>𝛼,𝑖</sub>𝜕<sub>𝑖</sub> and (𝜙<sub>𝛼</sub>)<sub>∗</sub>𝑌=∑ 𝑌<sup>𝑗</sup> 𝜌<sub>𝛼,𝑗</sub>𝜕<sub>𝑗</sub>,we
𝑖=1 𝑗=1
have

$$
\mathcal{C}^{\infty}
$$

$$
X,Y\in\mathcal{V}
$$

$$
(\phi_{\alpha})_{*}X=\sum_{i=1}^{n}X^{i}\rho_{\alpha,i}\partial_{i}
$$

$$
(\phi_{\alpha})_{*}Y=\sum_{j=1}^{n}Y^{j}\rho_{\alpha,j}\partial_{j}
$$

notethenthattheexpressioninparenthesesisuniformlyboundedin 𝒞<sup>∞</sup>.

$$
\mathcal{C}^{\infty}
$$

Weshallnowexplaininwhatsense 𝒱 determinestheunderlyingscaledb.g.structure.

---

Definition3.1 (Compatibilityofscaledb.g.structures). Let 𝔅×= {(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>, 𝜌<sub>𝛼</sub>)} and
𝔅̃ = {(𝑈̃, 𝜙<sub>𝛼</sub>̃, 𝜌<sub>𝛼</sub>̃)} denote two scaled b.g. structures. We say they are compatible if
× 𝛼̃ ̃ ̃
theb.g.structures {(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>)} and {(𝑈̃, 𝜙<sub>𝛼</sub>̃)} arecompatibleandif,moreover,thereexist
𝛼̃ ̃
−1̃̃ ̃
constants 𝐶<sub>𝛾</sub> < ∞ suchthatthetransitionfunctions 𝜏𝛼𝛼̃≔ 𝜙<sub>𝛼</sub> ∘ 𝜙<sub>𝛼</sub> and 𝜏𝛼𝛼̃≔ 𝜙<sub>𝛼</sub>̃∘𝜙<sup>−1</sup><sub>𝛼</sub>
satisfy

$$
\tau_{\tilde{\alpha}\alpha}:=\tilde{\phi}_{\tilde{\alpha}}\circ\phi_{\alpha}^{-1}
$$

(3.1)

$$
\big|\partial^{\gamma}\tilde{\rho}_{\tilde{\alpha},i}\partial_{i}\tau_{\alpha\tilde{\alpha}}^{j}\big|\leq C_{\gamma}\rho_{\alpha,j},\quad\big|\partial^{\gamma}\rho_{\alpha,i}\partial_{i}\tau_{\tilde{\alpha}\alpha}^{j}\big|\leq C_{\gamma}\tilde{\rho}_{\tilde{\alpha},j}\qquad\forall i,j=1,\dots,n,\quad\gamma\in\mathbb{N}_{0}^{n},
$$

̃′ ̃ ′ ̃
on 𝜙<sub>𝛼</sub>̃(𝑈<sub>𝛼′</sub> ∩ 𝑈̃<sub>𝛼</sub>) and 𝜙<sub>𝛼</sub>(𝑈<sub>𝛼′</sub> ∩ 𝑈̃<sub>𝛼</sub>) inthenotationofDefinition 2.1 forall 𝛼, ̃𝛼.

$$
\alpha,\tilde{\alpha}.
$$

Astrongernotionofstrongcompatibility(orequivalence)isslightlylessconvenient
toworkwithandthuswedonotintroduceithere;seealsoRemark 2.2.

**Proposition3.2** (Uniquenessofscaledb.g.structures). *Let* 𝔅<sub>×</sub>*and* 𝔅̃<sub>×</sub>*be two scaled
b.g.structureson* 𝑀. *ThentheoperatorLiealgebras* 𝒱 *and* 𝒱̃ *of* 𝔅<sub>×</sub>*and* 𝔅̃<sub>×</sub>*areequalif
andonlyif* 𝔅<sub>×</sub>*and* 𝔅̃<sub>×</sub>*arecompatible. Inparticular,* 𝒱=𝒱̃ *impliestheequalityalsoof
thecoefficientLiealgebrasandlargeoperatorLiealgebrasof* 𝔅<sub>×</sub>*and* 𝔅̃<sub>×</sub>*.*

$$
\mathfrak{B}_{\times}
$$

$$
\tilde{\mathfrak{B}}_{\times}
$$

$$
\tilde{\mathcal{V}}
$$

$$
:\mathfrak{B}_{\times}
$$

$$
\tilde{\mathfrak{B}}_{\times}
$$

$$
\mathfrak{B}_{\times}
$$

$$
\tilde{\mathfrak{B}}_{\times}
$$

$$
\mathfrak{B}_{\times}
$$

$$
\tilde{\mathfrak{B}}_{\times}
$$

*Proof.* Weonlyproveonedirection, namelythat 𝒱 = 𝒱̃ impliesthecompatibilityof
𝔅<sub>×</sub>and 𝔅̃<sub>×</sub>. Write 𝔅 and 𝔅̃ for the b.g. structures underlying 𝔅<sub>×</sub>and 𝔅̃<sub>×</sub>. Following
theargumentsafter(2.2),oneshows,nowusing 𝑉 = 𝜙<sup>∗𝛼</sup>(𝜒 ⋅ 𝜌<sub>𝛼,1</sub>𝜕<sub>1</sub>) or 𝑉 = ∑<sub>𝑖</sub> 𝜙<sup>∗𝛼</sup><sub>𝑖</sub>(𝜒 ⋅
𝜌<sub>𝛼</sub><sub>,1</sub>𝜕<sub>1</sub>) inthefinalstepoftheargumentbycontradiction,that
𝑖

$$
\tilde{\mathfrak{B}}_{\times}
$$

$$
\mathfrak{B}_{\times}
$$

$$
\tilde{\mathfrak{B}}
$$

$$
\mathfrak{B}_{\times}
$$

$$
\tilde{\mathfrak{B}}_{\times}
$$

$$
V=\sum_{i}\phi_{\alpha_{i}}^{*}(\chi\cdot
\mathcal{C}_{\mathrm{uni},\mathfrak{A}}^{\infty}(M)=\{u\in\mathcal{C}^{\infty}(M):u V\in\mathcal{V}\forall V\in\mathcal{V}\}.
$$

Since the space on the right is unchanged when replacing 𝒱 by 𝒱̃, in which case it
∞ ∞ ∞
equals 𝒞<sub>uni,</sub> (𝑀),wededuce 𝒞<sub>uni,𝔅</sub>(𝑀) = 𝒞<sub>uni,</sub> (𝑀) andthusthecompatibilityof 𝔅
𝔅̃ 𝔅̃
and 𝔅̃ byProposition 2.3(1).

$$
\tilde{\mathcal{V}},
$$

Inordertoestablish(3.1),let 𝜒 ∈ 𝒞c∞((−2, 2)<sup>𝑛</sup>) beequalto 1 on [−<sub>2</sub><sup>3</sup>, <sup>3</sup>/<sub>2</sub>]<sup>𝑛</sup>,andconsider 𝑉<sub>𝛼,𝑖</sub> ≔ 𝜙<sup>∗𝛼</sup>(𝜒 ⋅ 𝜌<sub>𝛼,𝑖</sub>𝜕<sub>𝑖</sub>);thisisaboundedfamilyofelementsof 𝒱,whereweequip
𝒱 withtheFréchetspacestructuregivenbythe 𝒞<sup>𝑘</sup>-seminormsofthecoefficients 𝑉<sup>𝑖</sup> in
𝑛
thelocalcoordinatedescription 𝜒 ⋅ (𝜙<sub>𝛼</sub>)<sub>∗</sub>𝑉=∑ 𝑉<sup>𝑖</sup> 𝜌<sub>𝛼,𝑖</sub>𝜕<sub>𝑖</sub>. AsintheproofofProposi𝑖=1
tion 2.3,theclosedgraphtheoremimpliestheboundednessof 𝑉<sub>𝛼,𝑖</sub> in 𝒱̃,whichmeans
inthenotationofDefinition 3.1 that
𝑛

$$
\mathcal{V}
$$

$$
\mathcal{C}^{k}
$$

$$
V^{i}
$$

$$
\tilde{\mathcal{V}}
$$

$$
(\tilde{\phi}_{\tilde{\alpha}})_{*}V_{\alpha,i}=(\tau_{\tilde{\alpha}\alpha})_{*}(\chi\cdot\rho_{\alpha,i}\partial_{i})=\sum_{j=1}^{n}V_{\tilde{\alpha},\alpha,i}^{j}\tilde{\rho}_{\tilde{\alpha},j}\partial_{j},
$$

∞
where the 𝑉𝛼,𝛼,𝑖̃<sup>𝑗</sup> are uniformly bounded in 𝒞. In particular, this implies that there
exists 𝐶 < ∞ suchthaton [−<sub>2</sub><sup>3</sup>, <sub>2</sub><sup>3</sup>]<sup>𝑛</sup> wehave

$$
\mathcal{C}^{\infty}
$$

$$
C<\infty
$$

$$
|\rho_{\alpha,i}\partial_{i}\tau_{\tilde{\alpha}\alpha}^{j}|=|V_{\tilde{\alpha},\alpha,i}^{j}\tilde{\rho}_{\tilde{\alpha},j}|\leq C\tilde{\rho}_{\tilde{\alpha},j}
$$

forall 𝛼, ̃𝛼, 𝑖, 𝑗,provingthesecondinequalityin(3.1)for 𝛾 = (0, . . . , 0);andtheuniform
∞
boundednessin 𝒞 of 𝑉𝛼,𝛼,𝑖̃<sup>𝑗</sup> infactgivesthesecondestimatein(3.1)forall 𝛾. Thefirst
estimatefollowsbyexchangingtherolesof 𝔅<sub>×</sub>and 𝔅̃<sub>×</sub>. □

$$
\mathcal{C}^{\infty}
$$

$$
\mathfrak{B}_{\times}
$$

$$
\gamma.
$$

$$
\tilde{\mathfrak{B}}_{\times}
$$

3.2. **Secondary bounded geometry structures.** We briefly address the change of
perspective explained prior to Definition 1.4. Let 𝔅×= {(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>, 𝜌<sub>𝛼</sub>) ∶ 𝛼 ∈ 𝒜} be a
scaledb.g.structure. Definethefollowingobjects:

• 𝐷<sub>𝛼,𝑖</sub> ∈ ℕ,thelargestintegerwith 𝜌<sub>𝛼,𝑖</sub>𝐷<sub>𝛼,𝑖</sub> ≤ 1,or 𝐷<sub>𝛼,𝑖</sub> = 4,whicheverislarger
(thus, 𝐷<sub>𝛼,𝑖</sub> ∼ 𝜌<sub>𝛼,𝑖</sub><sup>−1</sup>);

---

• for each 𝑛-tuple 𝑘 = (𝑘<sub>1</sub>
𝑘𝑖
(− <sub>2</sub><sup>3</sup> +, − <sup>3</sup>/<sub>2</sub> +
𝐷𝛼,𝑖
lineardiffeomorphism,andset

, . . . , 𝑘<sub>𝑛</sub>) of integers 0 ≤ 𝑘<sub>𝑖</sub> ≤ 3𝐷<sub>𝛼,𝑖</sub> − 4, set 𝐼<sub>𝛼,𝑘,𝑖</sub> =
𝑘 +4𝑖
),denoteby Ψ<sub>𝛼,𝑘,𝑖</sub> ∶ 𝐼<sub>𝛼,𝑘,𝑖</sub> → (−2, 2) themonotoneaffine
𝐷𝛼,𝑖

$$
U_{\alpha,k}:=\phi_{\alpha}^{-1}\Biggl(\prod_{i=1}^{n}I_{\alpha,k,i}\Biggr),\qquad\phi_{\alpha,k}:=\Biggl(\prod_{i=1}^{n}\Psi_{\alpha,k,i}\Biggr)\circ\phi_{\alpha}\colon U_{\alpha,k}\to(-2,2)^{n};
$$

WereferbacktotherighthandsideofFigure 1.3 foranillustrationof 𝜌𝔅.

**Proposition3.3** (Secondaryb.g.structure). *Intheabovenotation,*
If 𝒱,resp. 𝒱<sup>′</sup> denotestheoperator,resp.largeoperatorLiealgebraof

𝜌𝔅 *isab.g.structure.*
𝔅<sub>×</sub>*,then*

$$
\rho\mathfrak{B}
$$

$$
\mathcal{V}'
$$

(3.2)

$$
\mathfrak{B}_{\times},
$$

𝐼
Proof. Suppose (𝛼<sub>𝑖</sub>, 𝑘<sub>𝑖</sub>), 𝑖 = 1,..., 𝐼,arepairwisedistinctandsuchthat ⋂ 𝑈<sub>𝛼</sub>,𝑘≠ ∅.
𝑖=1 𝑖 𝑖
Uponrelabeling,wefind 1 ≤ 𝑖<sub>1</sub> < 𝑖<sub>2</sub> < . . . < 𝑖<sub>𝐿+1</sub> = 𝐼+1 suchthat 𝛼<sub>𝑖</sub><sub>ℓ</sub> = ⋯ = 𝛼<sub>𝑖</sub><sub>ℓ+1</sub>−1=
𝛼<sub>(ℓ)</sub> for ℓ = 1, ..., 𝐿 where the 𝛼<sub>(1)</sub>, ..., 𝛼<sub>(𝐿)</sub> ∈ 𝒜 are pairwise distinct. But then
𝑖 −𝑖ℓ−1
⋂ <sup>ℓ+1</sup> 𝑈<sub>𝛼</sub>,𝑘≠ ∅, which by the definition of the sets 𝑈<sub>𝛼,𝑘</sub> (more specifically,
𝑗=0 (ℓ) 𝑖ℓ+𝑗
thegeometryofthecuboids 𝐼<sub>𝛼,𝑘,𝑖</sub>)impliesauniformupperbound 𝑖<sub>ℓ+1</sub> − 𝑖<sub>ℓ</sub> − 1 ≤ 𝑆 ∈ ℕ
(which one can, in principle, determine by inspection of the definition of the 𝐼<sub>𝛼,𝑘,𝑖</sub>).
𝐿
Moreover, ⋂ 𝑈<sub>𝛼</sub> ≠ ∅, so 𝐿 ≤ 𝐴 where 𝐴 is the covering constant of Definiℓ=1 (ℓ)
tion 1.2(1). Therefore, 𝐼 ≤ 𝑆 ⋅ 𝐴,andhence 𝑆 ⋅ 𝐴 isacoveringconstantfor 𝜌𝔅.

$$
\bigcap_{i=1}^{I}U_{\alpha_{i},k_{i}}\neq\varnothing.
$$

$$
\alpha_{(\ell)}
$$

$$
\ell=1,\ldots,L
$$

$$
\bigcap_{j=0}^{i_{\ell+1}-i_{\ell}-1}U_{\alpha_{(\ell)},k_{i_{\ell}+j}}\neq\emptyset
$$

$$
\bigcap_{\ell=1}^{L}U_{\alpha_{(\ell)}}\;\neq\;\emptyset
$$

$$
\rho\mathfrak{B}
$$

Theuniformboundednessin 𝒞<sup>∞</sup> ofthetransitionfunctionsfor 𝜌𝔅 follows *afortiori*
𝑥𝑖
fromthebounds(1.11)forgeneral 𝛾,asintherescaledcoordinates ̃𝑥<sup>𝑖</sup> = and ̃𝑥<sup>′𝑗</sup> =
𝜌𝛼,𝑖
𝑥′ 𝑗
thebounds(1.11)areequivalenttouniformboundsonthe ̃𝑥<sup>′𝑗</sup>-componentsof
𝜌𝛽,𝑗
𝜕 (𝜙 ∘ 𝜙<sup>−1</sup>)

$$
\mathcal{C}^{\infty}
$$

$$
\rho\mathfrak{B}
$$

$$
\gamma,
$$

$$
\tilde{x}'^{j}.
$$

(3.3)

togetherwithallderivativesalong 𝜌<sub>𝛼,𝑖</sub><sup>−1</sup>𝜕𝑥̃𝑖.

Finally, using the same rescaling, one sees that a smooth function 𝑢, resp. vector
∞ ∞
field 𝑉 lies in 𝒞<sup>uni,𝜌𝔅</sup>(𝑀), resp. 𝒞<sub>uni,𝜌𝔅</sub>(𝑀; 𝑇𝑀) if and only if its pushforward along
𝑛
𝜙<sub>𝛼</sub> is of the form 𝑢<sub>𝛼</sub>, resp. ∑ 𝑉<sub>𝛼𝑖</sub> 𝜌<sub>𝛼,𝑖</sub>𝜕<sub>𝑖</sub>, where 𝑢<sub>𝛼</sub>, resp. 𝑉<sub>𝛼𝑖</sub> obeys uniform bounds
𝑖=1
|(𝜌<sub>𝛼</sub>𝜕<sub>𝑥</sub>)<sup>𝛾</sup>𝑢<sub>𝛼</sub>|≤𝐶<sub>𝛾</sub> forall 𝛼 ∈ 𝒜 and 𝛾 ∈ ℕ<sub>0</sub><sup>𝑛</sup>,resp. |(𝜌<sub>𝛼</sub>𝜕<sub>𝑥</sub>)<sup>𝛾</sup>𝑉<sub>𝛼𝑖</sub>|≤𝐶<sub>𝛾</sub> forall 𝛼, 𝑖, 𝛾;here
wewrite
𝑛

$$
u,
$$

$$
\mathcal{C}_{\mathrm{uni},\rho\mathfrak{B}}^{\infty}(M;T M)
$$

$$
\phi_{\alpha}
$$

$$
u_{\alpha}
$$

$$
V_{\alpha}^{i}
$$

$$
|(\rho_{\alpha}\partial_{x})^{\gamma}u_{\alpha}|\leq C_{\gamma}
$$

$$
|(\rho_{\alpha}\partial_{x})^{\gamma}V_{\alpha}^{i}|\leq C_{\gamma}
$$

$$
(\rho_{\alpha}\partial_{x})^{\gamma}=\prod_{i=1}^{n}(\rho_{\alpha,i}\partial_{x^{i}})^{\gamma_{i}}.
$$

(3.4)

Thisimpliesbothequalitiesin(3.2)andfinishestheproof.

3.3. **Weights, symbols, differentialoperators.** From now on, we fix a scaled b.g.
structure 𝔅×= {(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>, 𝜌<sub>𝛼</sub>) ∶ 𝛼 ∈ 𝒜} on 𝑀, with underlying b.g. structure 𝔅, co-
∞
efficient Lie algebra 𝒲 = 𝒞<sub>uni,𝔅</sub>(𝑀; 𝑇𝑀), and operator Lie algebra 𝒱. We begin by
capturingtheclassofweightsthatwecanallowinouroperatorandfunctionspaces.

Definition3.4 (Weightson (𝑀, 𝔅)). Let 𝑈<sub>𝛼′</sub> ≔ 𝜙<sup>−1</sup><sub>𝛼</sub> ((− <sup>3</sup>/<sub>2</sub>, <sup>3</sup>/<sub>2</sub>)<sup>𝑛</sup>). A weight on (𝑀, 𝔅) isa
∞ <u>𝑊 𝑤</u> ∞
smoothfunction 0 < 𝑤 ∈ 𝒞 (𝑀) suchthat ∈ 𝒞<sub>uni,𝔅</sub>(𝑀) forall 𝑊 ∈ 𝒲. A weight
𝑤
family is a collection {𝑤<sub>𝛼</sub> ∶ 𝛼 ∈ 𝒜} of positive real numbers for which there exists

$$
\frac{W w}{w}\in\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^{\infty}(M)
$$

$$
\{w_{\alpha}:\alpha\in\mathcal{A}\}
$$

---

𝐶 < ∞ suchthatforall 𝛼, 𝛽 ∈ 𝒜 with 𝑈<sub>𝛼′</sub>
weights 𝑤, 𝑤<sup>′</sup>, resp. weight families {𝑤<sub>𝛼</sub>
𝑤 𝑤′
𝛼
resp. <sup>𝛼</sup>′, ≤ 𝐶 (forsomeuniformconstant 𝐶).
<sub>𝑤</sub>𝛼<sub>𝑤</sub>𝛼

∩ 𝑈<sub>𝛽′</sub> ≠ ∅,wehave 𝐶
}, {𝑤<sup>′𝛼</sup>} are

<sup>−1</sup>𝑤<sub>𝛽</sub> ≤ 𝑤<sub>𝛼</sub> ≤ 𝐶𝑤<sub>𝛽</sub>. Two
𝑤 𝑤′
∞
equivalent if <sub>′</sub>, ∈ 𝒞<sub>uni,𝔅</sub>(𝑀),
𝑤 𝑤

$$
C<\infty
$$

$$
\alpha,\beta\in\mathcal{A}
$$

$$
\{w_{\alpha}\},\{w_{\alpha}^{\prime}\}
$$

Givenaweight 𝑤,onecanthendefinethespace

(3.5)

$$
w\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^{\infty}(M):=\{w u:u\in\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^{\infty}(M)\}
$$

ofweighteduniformlysmoothfunctions;thisspaceisunchangedwhenpassingfrom
𝑤 toanequivalentweight,andtheseminormsareunchangeduptoequivalence.

**Lemma3.5** (Weightsandweightfamilies)
whichisstrictlypositiveon [−1, 1]<sup>𝑛</sup>.

**.** *Fixanonnegativefunction*

𝜒 ∈ 𝒞c∞((−2, 2)<sup>𝑛</sup>)

$$
\left[-1,1\right]^n
$$

(1) If 𝑤 isaweight,then 𝔴̄ ≔ {sup<sub>𝑈</sub>′
𝛼
*weightfamilies.*

𝑤 ∶ 𝛼 ∈ 𝒜} *and* 𝔴 = {inf

<sub>𝑈</sub>′ 𝑤 ∶ 𝛼 ∈ 𝒜} are
𝛼

$$
\bar{\mathfrak{w}}:=\left\{\sup_{U_{\alpha}^{\prime}}w:\alpha\in\mathcal{A}\right\}
$$

(2) If 𝔴 = {𝑤<sub>𝛼</sub> ∶ 𝛼 ∈ 𝒜} is a weight family, then 𝑊 (𝔴) ≔ ∑ (𝜙<sup>∗𝛼</sup>𝜒)𝑤<sub>𝛼</sub> is a
𝛼∈𝒜
*weight.*

$$
W(\mathfrak{m}):=\sum_{\alpha\in\mathcal{A}}(\phi_{\alpha}^{*}\chi)w_{\alpha}
$$

(3) *The weights* 𝑤 *and* 𝑊 (𝔴)̄, 𝑊 (𝔴) *are equivalent; and if* 𝑤 = 𝑊 (𝔴), *then the
weightfamilies* 𝔴 *and* 𝔴̄, 𝔴 *areequivalent.*

*Proof.* For the proof of part (1), let 𝐶 < ∞ denote the supremum over 𝛼 ∈ 𝒜 and
𝜕 (𝜙𝑖 𝛼) 𝑤∗
𝑖 = 1,..., 𝑛 ofthesupnormsof = 𝜕<sub>𝑖</sub>((𝜙<sub>𝛼</sub>)<sub>∗</sub> log 𝑤) on (−<sup>3</sup>/<sub>2</sub>, <sup>3</sup>/<sub>2</sub>)<sup>𝑛</sup>. If 𝑈<sub>𝛼′</sub> ∩ 𝑈<sub>𝛽′</sub> ≠ ∅,
(𝜙𝛼) 𝑤∗
let 𝑥<sub>𝛼</sub>, 𝑥<sub>𝛽</sub> ∈ (− <sup>3</sup>/<sub>2</sub>, <sup>3</sup>/<sub>2</sub>)<sup>𝑛</sup> besuchthat 𝑤(𝜙<sup>−1</sup><sub>𝛼</sub> (𝑥<sub>𝛼</sub>)) < 2 inf<sub>𝑈</sub>′ 𝑤 = 2𝔴<sub>𝛼</sub> and 𝑤(𝜙<sup>−1</sup><sub>𝛽</sub> (𝑥<sub>𝛽</sub>)) >
𝛼
1
sup<sub>𝑈</sub>′ 𝑤 = <sub>2</sub>𝔴<sup>1</sup> ̄ <sub>𝛽</sub>;andlet 𝑝<sub>𝛼𝛽</sub> ∈ 𝑈<sub>𝛼</sub><sup>′</sup> ∩ 𝑈<sub>𝛽</sub><sup>′</sup>. Then
2𝛽

$$
C<\infty
$$

$$
\frac{\partial_{i}(\phi_{\alpha})_{*}w}{(\phi_{\alpha})_{*}w}=\partial_{i}((\phi_{\alpha})_{*}\log w)\mathrm{on}(-\frac{3}{2},\frac{3}{2})^{n}
$$

$$
w(\phi_{\alpha}^{-1}(x_{\alpha}))<2\inf_{U_{\alpha}^{\prime}}w=2\underline{w}_{\alpha}
$$

$$
w(\phi_{\beta}^{-1}(x_{\beta}))>
$$

$$
p_{\alpha\beta}\in U_{\alpha}^{\prime}\cap U_{\beta}^{\prime}
$$

𝔴̄𝛽6𝐶√𝑛 𝔴̄𝛽𝔴̄𝛽𝔴𝛽𝔴̄𝛽
Thisimplies ≤ 𝐶<sup>′</sup> ≔ 4𝑒 andthusalso ≤ ≤ 𝐶<sup>′</sup> and ≤ ≤ 𝐶<sup>′</sup>.
𝔴𝛼𝔴̄𝛼𝔴𝛼𝔴𝛼𝔴𝛼

Forpart (2),considerforanygiven 𝑝 ∈ 𝑀 all 𝛼 ∈ 𝒜 suchthat 𝑝 ∈ 𝑈<sub>𝛼</sub>. Themaximumamongthecorresponding 𝑤<sub>𝛼</sub> canbeboundedfromabovebyauniformconstant
∑ 𝑤 𝑊 (𝜙∗𝜒)
𝛼 𝛼 𝛼 ∞
(independentof 𝑝)timestheminimum. Thisimpliesthat∗∈ 𝒞<sub>uni,𝔅</sub>(𝑀)
∑𝛼𝑤𝛼𝜙𝛼𝜒
for all 𝑊 ∈ 𝒲. The proof of part (3) follows along similar lines and is left to the
reader. □

$$
\frac{\underline{\mathfrak{w}}_{\beta}}{\underline{\mathfrak{w}}_{\alpha}}\leq\frac{\overline{\mathfrak{w}}_{\beta}}{\underline{\mathfrak{w}}_{\alpha}}\leq C'.
$$

$$
p\in M
$$

$$
w_{\alpha}
$$

$$
p)
$$

Thescaledb.g.structuregivesrisetoaparticularlyimportantweight:

Definition 3.6 (Weight family from scaling). In terms of the scaling {𝜌<sub>𝛼</sub>} of 𝔅×, we
define

$$
\mathfrak{B}_{\times}
$$

$$
\bar{\rho}:=\{\bar{\rho}_{\alpha}:\alpha\in\mathcal{A}\},\qquad\bar{\rho}_{\alpha}:=\max_{1\leq i\leq n}\rho_{i,\alpha}.
$$

Wefurthermoreabusenotation andwrite 𝜌̄ ∈ 𝒞<sup>∞</sup> (𝑀) fora weightequivalenttothe
weightfamily 𝜌̄ (suchas 𝑊 (𝜌)̄ inthenotationofLemma 3.5),andcallsuchafunction
𝜌̄ a *scalingweight.*

$$
\bar{\rho}
$$

$$
\bar{\rho}
$$

---

∞
Sincethetransitionfunctions 𝜏<sub>𝛽𝛼</sub> of 𝔅 areuniformlyboundedin 𝒞,thereexistsa
uniformconstant 𝐶 suchthat 𝜌<sub>𝛽,𝑗</sub> ≤ 𝐶𝜌<sub>𝛼,𝑖</sub> forall 𝑗, 𝑖 when 𝑈<sub>𝛼</sub> ∩ 𝑈<sub>𝛽</sub> ≠ ∅;bytakingthe
maximumover 𝑗, 𝑖 = 1,..., 𝑛,thisshowsthat 𝜌̄ isaweightfamily.

$$
\tau_{\beta\alpha}
$$

$$
\mathcal{C}^{\infty}
$$

$$
j,i=1,\ldots,n,
$$

$$
\bar{\rho}
$$

Symbolsof 𝒱-(pseudo)differentialoperatorswillbefunctionsonthecotangentbundle 𝑇<sup>∗</sup>𝑀;itisconvenient,however,toencodethescalingdirectlyinthetransitionfunctionsofabundle <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀 → 𝑀. Notethatthetransitionmaps 𝜏<sub>𝛽𝛼</sub> inducemapsbetween
thecotangentbundlesofopensubsetsof (−2, 2)<sup>𝑛</sup> intheusualfashion;takingthescalingintoaccount,wewrite

$$
\tau_{\beta\alpha}
$$

(3.6)

$$
(\tau_{\beta\alpha})_{*}:\sum_{i=1}^{n}\xi_{\alpha,i}\frac{\mathrm{d}x_{\alpha}^{i}}{\rho_{\alpha,i}}\mapsto\sum_{j=1}^{n}\xi_{\beta,j}\frac{\mathrm{d}x_{\beta}^{j}}{\rho_{\beta,j}},
$$

where 𝑥<sub>𝛼</sub><sup>𝑖</sup> = 𝜙<sup>𝑖𝛼</sup>, 𝑥<sub>𝛽</sub><sup>𝑗</sup> = 𝜙<sup>𝑗</sup><sub>𝛽</sub>
since 𝜕<sub>𝑥</sub>𝑖𝛼 = ∑<sub>𝑗</sub>(𝜕<sub>𝑥</sub>𝑖𝛼𝑥<sub>𝛽</sub><sup>𝑗</sup>)𝜕<sub>𝑥</sub>𝑗
𝛽

arethecoordinatefunctions,and 𝑥
,wehave

<sub>𝛽</sub> = 𝜏<sub>𝛽𝛼</sub>(𝑥<sub>𝛼</sub>). Explicitly,

$$
x_{\beta}=\tau_{\beta\alpha}(x_{\alpha})
$$

(3.7)

Definition 3.7 (𝒱-cotangent bundle). The 𝒱-cotangent bundle <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀 → 𝑀 is the
bundlewithlocaltrivializations 𝑈<sub>𝛼</sub> × ℝ<sup>𝑛</sup> andtransitionfunctions (𝑈<sub>𝛼</sub> ∩ 𝑈<sub>𝛽</sub>) × ℝ<sup>𝑛</sup> ∋
(𝑝, 𝜉<sub>𝛼</sub>) ↦ (𝑝, 𝜉<sub>𝛽</sub>) where 𝜉<sub>𝛼</sub>, 𝜉<sub>𝛽</sub> arerelatedby(3.7). Itisidentifiedwith 𝑇<sup>∗</sup>𝑀 via 𝑈<sub>𝛼</sub> ×
d 𝑥𝑖
𝑝 𝛼
ℝ<sup>𝑛</sup> ∋ (𝑝, 𝜉<sub>𝛼</sub>) ↦ ∑ 𝜉<sub>𝛼,𝑖</sub> ∈ 𝑇𝑈<sup>∗</sup><sub>𝛼</sub>𝑀.
𝜌𝛼,𝑖

$$
{}^{\mathcal{V}}T^{*}M\;\rightarrow\;M
$$

$$
(p,\xi_{\alpha})\mapsto(p,\xi_{\beta})
$$

$$
\mathbb{R}^{n}\ni(p,\xi_{\alpha})\mapsto\sum\xi_{\alpha,i}\frac{\mathtt{d}_{p}x_{\alpha}^{i}}{\rho_{\alpha,i}}\in T_{U_{\alpha}}^{*}M.
$$

∞
Thetransitionfunctionsof <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀 areuniformlyboundedin 𝒞 by(3.7)and(1.11).
Notethatthesmoothbundleisomorphism <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀 → 𝑇<sup>∗</sup>𝑀 isnotuniformlybounded(in
𝑛
thegiventrivializationsfor <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀 andthestandardtrivializations (𝑝, 𝜉) ↦ ∑ 𝜉<sub>𝑖</sub> d𝑥<sup>𝑖</sup>
𝑖=1
for 𝑇<sup>∗</sup>𝑀) when inf<sub>𝛼,𝑖</sub> 𝜌<sub>𝛼,𝑖</sub> = 0. Thus, in this case, <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀 and 𝑇<sup>∗</sup>𝑀 are not (canonically)isomorphic *asvectorbundlesofboundedgeometry* [Shu92,§A.1.1](seealsoRemark 3.13).

$$
\mathcal{C}^{\infty}
$$

$$
^{v}T^{*}M
$$

$$
{}^{\mathcal{V}}T^{*}M\rightarrow T^{*}M
$$

$$
^{v}T^{*}
$$

Forafunction 𝑝<sub>𝛼</sub> = 𝑝<sub>𝛼</sub>

(𝑥<sub>𝛼</sub>, 𝜉<sub>𝛼</sub>) where 𝑥<sub>𝛼</sub> ∈ (−2, 2)

<sup>𝑛</sup> and 𝜉<sub>𝛼</sub> ∈ ℝ<sup>𝑛</sup>,weshallwrite

$$
x_{\alpha}\in(-2,2)^{n}
$$

$$
((\tau_{\beta\alpha})_{*}p_{\alpha})(x_{\beta},\xi_{\beta})=p_{\alpha}(x_{\alpha},\xi_{\alpha})
$$

forthesamefunctionon <sup>𝒱</sup>𝑇
→ ℂ,wewrite (𝜙<sub>𝛼</sub>)<sub>∗</sub>𝑝 ∶ (𝑥<sub>𝛼</sub>
ization.

<sup>∗</sup>𝑀 expressedinthechart 𝑈
𝑛 d𝑥𝑖
, 𝜉<sub>𝛼</sub>) ↦ 𝑝(∑ 𝜉𝛼,𝑖 𝜌 <sup>𝛼</sup>
<sub>𝑖=1</sub>𝛼,𝑖

<sub>𝛽</sub>. Furthermore,for 𝑝 ∶ <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀
) for 𝑝 expressedinthelocaltrivial-

$$
^{v}T^{*}M
$$

$$
U_{\beta}
$$

$$
(\phi_{\alpha})_{*}p:(x_{\alpha},\xi_{\alpha})\mapsto p(\sum_{i=1}^{n}\xi_{\alpha,i}\frac{\mathrm{d}x_{\alpha}^{i}}{\rho_{\alpha,i}})
$$

Definition 3.8 (𝒱-symbols). Let 𝑚 ∈ ℝ. Then 𝑆<sup>𝑚</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>𝑀) consists of all functions
𝑎 ∶ <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀 → ℂ forwhichthereexistconstants 𝐶<sub>𝛽𝛾</sub> forall 𝛽, 𝛾 ∈ ℕ<sub>0</sub><sup>𝑛</sup> suchthatinallof
theabovelocaltrivializationsof <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀 onehas

$$
m\in\mathbb{R}
$$

$$
a\colon^{\mathcal{V}}T^{*}M\to\mathbb{C}
$$

$$
|\partial_{x}^{\beta}\partial_{\xi}^{\gamma}((\phi_{\alpha})_{*}a)(x,\xi)|\leq C_{\beta\gamma}\langle\xi\rangle^{m-|\gamma|}\quad\forall\alpha\in\mathcal{A},x\in(-2,2)^{n},\xi\in\mathbb{R}^{n}.
$$

Foraweight 𝑤 on (𝑀, 𝔅),wemoreoverdefinethespaceofweightedsymbols

$$
w S^{m}(^{\mathcal{V}}T^{*}M):=\{w a:\;a\in S^{m}(^{\mathcal{V}}T^{*}M)\}.
$$

By 𝑃<sup>𝑚</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>𝑀) and 𝑤𝑃<sup>𝑚</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>𝑀),wedenotethesubspaceoffiberwisepolynomials.

---

Thespace 𝑆

<sup>𝑚</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>𝑀) isaFréchetspaceifweequipitwiththeseminorms

$$
|a|_{S^{m};k}:=\operatorname*{s u p}_{\alpha\in\mathcal{A}}\operatorname*{m a x}_{|\beta|+|\gamma|\leq k}\operatorname*{s u p}_{(x,\xi)\in(-2,2)^{n}\times\mathbb{R}^{n}}\langle\xi\rangle^{-m+|\gamma|}|\partial_{x}^{\beta}\partial_{\xi}^{\gamma}((\phi_{\alpha})_{*}a)(x,\xi)|,\quad k\in\mathbb{N}_{0}.
$$

**Definition3.9**

(𝒱-differentialoperators).

Wewrite

forthespace 𝒱-differentialoperators. Furthermore,foraweight 𝑤 weset

$$
w\operatorname{\bf  Diff}_{\mathcal{V}}^{m}(M):=\{wP_{0}:\;P_{0}\in\operatorname{\bf  Diff}_{\mathcal{V}}^{m}(M)\}.
$$

ItfollowsfromDefinition 3.9 thatthespace Diff<sup>𝑚</sup><sub>𝒱</sub> (𝑀) isunchangedwhenpassing
to a compatible scaled b.g. structure; in view of Proposition 3.2, the notation ‘Diff<sub>𝒱</sub>’
is therefore justified. We also remark that an 𝑚-th order differential operator 𝑃 ∈
Diff<sup>𝑚</sup>(𝑀) isanelementof Diff<sup>𝑚</sup><sub>𝒱</sub> (𝑀) ifandonlyifforall 𝛼 ∈ 𝒜,wehave

$$
``Diff_{\mathcal{V}}''
$$

(3.8)

wherethe 𝑝<sub>𝛼𝛾</sub>
quiresthat 𝑤<sup>−1</sup><sub>𝛼</sub>

areuniformlyboundedin 𝒞
𝑝<sub>𝛼𝛾</sub> beuniformlyboundedin 𝒞
equivalentto 𝑤;orequivalently ((𝜙<sub>𝛼</sub>)<sub>∗</sub>𝑤<sup>−1</sup>

∞
((−2, 2)<sup>𝑛</sup>). For 𝑃 ∈ 𝑤 Diff
∞
((−2, 2)<sup>𝑛</sup>) where 𝑤
)𝑝<sub>𝛼𝛾</sub> isuniformlybounded.

<sup>𝑚</sup><sub>𝒱</sub> (𝑀), onere-
<sub>𝛼</sub> isaweightfamily

$$
P\in w\operatorname{Diff}_{\mathcal{V}}^{m}(M)
$$

$$
w_{\alpha}
$$

$$
((\phi_{\alpha})_{*}w^{-1})p_{\alpha\gamma}
$$

## Theorem 3.10

*Define a function*
∑ 𝑝<sub>𝛼𝛾</sub>(𝑥)(𝜌
|𝛾|≤𝑚

(Principal symbols of 𝒱-differential operators).
∞
𝑝 ∈ 𝒞 (<sup>𝒱</sup>𝑇<sup>∗</sup>𝑀) as follows. For 𝛼 ∈
<sub>𝛼</sub>𝐷)<sup>𝛾</sup>. Set

Let 𝑃 ∈ Diff<sup>𝑚</sup><sub>𝒱</sub> (𝑀).
𝒜, write (𝜙<sub>𝛼</sub>)<sub>∗</sub>𝑃 =

$$
P\in\mathrm{Diff}_{\mathcal{V}}^{m}(M)
$$

$$
p_{\alpha}(x,\xi)=\sum_{|\gamma|\leq m}p_{\alpha\gamma}(x)\xi^{\gamma},\quad x\in U_{\alpha},\xi\in\mathbb{R}^{n},
$$

andput 𝑝 = ∑<sub>𝛼</sub> 𝜒<sub>𝛼</sub>𝜙<sup>∗𝛼</sup>𝑝<sub>𝛼</sub> where,forfixed 𝜒 ∈ 𝒞c∞((−2, 2)<sup>𝑛</sup>)equalto1on [−1, 1]<sup>𝑛</sup>,weset
𝜙∗𝜒
𝛼
𝜒<sub>𝛼</sub> ≔∗ <sub>𝜒</sub>. Then,usingthescalingweight 𝜌̄ fromDefinition 3.6,theequivalenceclass
∑𝛽𝜙𝛽
σ<sup>𝑚</sup>(𝑃) ≔ [𝑝] ∈ 𝑃<sup>𝑚</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>𝑀)/𝜌𝑃̄<sup>𝑚−1</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>𝑀)

$$
\chi\in\mathcal{C}_{\mathfrak{c}}^{\infty}((-2,2)^{n})
$$

(3.9)

$$
\sigma_{\mathcal{V}}^{m}(P):=[p]\in P^{m}(^{\mathcal{V}}T^{*}M)/\bar{\rho}P^{m-1}(^{\mathcal{V}}T^{*}M)
$$

*(calledthe* 𝒱-principalsymbolof *𝑃)iswell-defined, inthesensethat* (1) *itdoesnotdependonthechoiceof* 𝜒, *and* (2) *itdoesnotchangewhencomputingitwithrespecttoa
compatiblescaledb.g.structure. Itfitsintotheshortexactsequence*

(3.10)

$$
0\to\bar{\rho}\operatorname{Diff}_{\mathcal{V}}^{m-1}(M)\hookrightarrow\operatorname{Diff}_{\mathcal{V}}^{m}(M)\xrightarrow{\sigma_{\mathcal{V}}^{m}}P^{m}({}^{\mathcal{V}}T^{*}M)/\bar{\rho}P^{m-1}({}^{\mathcal{V}}T^{*}M)\to0.
$$

Furthermore,forweightedoperators 𝑃 ∈ 𝑤 Diff<sup>𝑚</sup><sub>𝒱</sub> (𝑀),theprincipalsymbol

*iswell-defined(inthatitdoesnotchangewhenusinganequivalentweightinsteadof 𝑤),*
𝑚
andfitsintoananalogousshortexactsequence. Finally,for 𝑃<sub>𝑗</sub> ∈ 𝑤<sub>𝑗</sub> Diff<sub>𝒱</sub> <sup>𝑗</sup> (𝑀),wehave
1+𝑚1+𝑚2,𝑤1𝑤
𝑃<sub>1</sub> ∘ 𝑃<sub>2</sub> ∈ 𝑤<sub>1</sub>𝑤<sub>2</sub> Diff<sup>𝑚</sup><sub>𝒱</sub> <sup>2</sup>(𝑀), with principal symbol given by σ<sub>𝒱</sub><sup>𝑚</sup> <sup>2</sup>(𝑃<sub>1</sub> ∘ 𝑃<sub>2</sub>) =
1,𝑤2,𝑤<sub>1</sub>+𝑚<sub>2</sub>
σ<sub>𝒱</sub><sup>𝑚</sup> <sup>1</sup>(𝑃<sub>1</sub>) ⋅ σ<sub>𝒱</sub><sup>𝑚</sup> <sup>2</sup>(𝑃<sub>2</sub>),andmoreover 𝑖[𝑃<sub>1</sub>, 𝑃<sub>2</sub>] ∈ 𝑤<sub>1</sub>𝑤<sub>2</sub>𝜌 Diff̄<sup>𝑚</sup><sub>𝒱</sub> <sup>−1</sup>(𝑀),withprincipal
*symbolgivenbythePoissonbracket*

$$
i\left[P_{1},P_{2}\right]\in w_{1}w_{2}\bar{\rho}\mathrm{Diff}_{\gamma}^{m_{1}+m_{2}-1}(M)
$$

(3.11)

$$
\sigma_{\mathcal{V}}^{m_{1}+m_{2}-1,w_{1}w_{2}\bar{\rho}}(i[P_{1},P_{2}])=\{\sigma_{\mathcal{V}}^{m_{1}}(P_{1}),\sigma_{\mathcal{V}}^{m_{2}}(P_{2})\}.
$$

---

Intheformula(3.11),thePoissonbracketoftwosymbols 𝑝<sub>1</sub>
𝑈<sub>𝛼</sub> withcoordinates 𝑥 ∈ (−2, 2)<sup>𝑛</sup> and 𝜉 ∈ ℝ<sup>𝑛</sup> onthefibersof

, 𝑝<sub>2</sub> is,inalocalchart
<sup>𝒱</sup>𝑇<sup>∗</sup>𝑀,givenby

$$
U_{\alpha}
$$

$$
\xi\in\mathbb{R}^n
$$

$$
^{v}T^{*}M
$$

(3.12)

(Thisisequalto 𝜕
<u>𝜉</u>
𝜉<sub>𝑖</sub>̃ = <sup>𝛼,𝑖</sup>.)
𝜌𝛼,𝑖

𝑝<sub>1</sub>⋅ 𝜕<sub>𝑥</sub>𝑝<sub>2</sub>− 𝜕<sub>𝑥</sub>𝑝<sub>1</sub>⋅ 𝜕
𝜉 ̃

𝑝<sub>2</sub> whenusingthestandardmomentumvariables
𝜉 ̃

$$
\tilde{\xi}_{i}=\frac{\xi_{\alpha,i}}{\rho_{\alpha,i}}.)
$$

Thefamily {𝜒<sub>𝛼</sub>} isauniformpartitionofunitysubordinateto {𝑈<sub>𝛼</sub>} whichisuniformly
∞
boundedin 𝒞<sub>uni,𝔅</sub>(𝑀). Wewillusesuchpartitionsfrequentlyintheremainderofthe
paper.

$$
\left\{U_{\alpha}\right\}
$$

Only in the case that 𝜌̄ is equivalent to 1 (which happens if and only if inf<sub>𝛼</sub> 𝜌<sub>𝛼</sub> >
0)canoneidentify [𝑝] withitsfiberwisehomogeneousdegree 𝑚 part;otherwise,the
principal symbol (3.9) is more precise. For the proof of Theorem 3.10 and its later
pseudodifferentialgeneralization,wenote:

$$
\bar{\rho}
$$

Lemma3.11 (Equivalenceclassofsymbols). Let 𝑆<sup>𝑚</sup>̃ bethespaceoffamilies {𝑝<sub>𝛼</sub> ∶ 𝛼 ∈
𝒜} where 𝑝<sub>𝛼</sub> ∶ (−2, 2)<sup>𝑛</sup> × ℝ<sup>𝑛</sup> → ℂ is a symbol of order 𝑚, and (𝜏<sub>𝛽𝛼</sub>)<sub>∗</sub>𝑝<sub>𝛼</sub> = 𝑝<sub>𝛽</sub> + 𝑟<sub>𝛽𝛼</sub>
where (𝜌<sub>𝛽</sub>̄ )<sup>−1</sup>𝑟<sub>𝛽𝛼</sub> is uniformly bounded in the space of symbols of order 𝑚 − 1. Define
anequivalencerelationon 𝑆<sup>𝑚</sup>̃ asfollows: {𝑝<sub>𝛼</sub>} ∼ {𝑝<sub>𝛼</sub><sup>′</sup>} ifandonlyif (𝜌<sub>𝛼</sub>̄)<sup>−1</sup>(𝑝<sub>𝛼</sub> − 𝑝<sub>𝛼</sub><sup>′</sup>) is
uniformlyboundedinthespaceofsymbolsoforder 𝑚 − 1;write 𝑆<sup>𝑚</sup>̃ /𝜌𝑆̄<sup>𝑚−1</sup>̃ forthespace
*ofequivalenceclasses. Thenthemap*

$$
\tilde{S}^{m}
$$

$$
\mathcal{A}\}
$$

$$
p_{\alpha}:(-2,2)^n\times\mathbb{R}^n\to\mathbb{C}
$$

$$
\tilde{S}^{m}
$$

$$
f(\bar{\rho}_{\alpha})^{-1}(p_{\alpha}-p_{\alpha}')
$$

$$
\tilde{S}^{m}/\bar{\rho}\tilde{S}^{m-1}
$$

$$
S^{m}(^{\mathcal{V}}T^{*}M)/\bar{\rho}S^{m-1}(^{\mathcal{V}}T^{*}M)\ni[p]\mapsto\{(\phi_{\alpha})_{*}p:\alpha\in\mathcal{A}\}\in\bar{S}^{m}/\bar{\rho}\bar{S}^{m-1}
$$

isalinearisomorphism. Itsinverseis [{𝑝<sub>𝛼</sub>}] ↦ ∑<sub>𝛼</sub> 𝜒<sub>𝛼</sub>
*titionofunity.*

𝜙<sup>∗𝛼</sup>𝑝<sub>𝛼</sub> where 𝜒

<sub>𝛼</sub> isauniformpar-

*Proof.* Weonlychecktheformulafortheinverse: wehave

$$
\begin{align*}(\phi_{\beta})_{*}\biggl(\sum_{\alpha}\chi_{\alpha}\phi_{\alpha}^{*}p_{\alpha}\biggr)&=\sum_{\alpha}((\phi_{\beta})_{*}\chi_{\alpha})(\tau_{\beta\alpha})_{*}p_{\alpha}\\&=\sum_{\alpha}((\phi_{\beta})_{*}\chi_{\alpha})(p_{\beta}+r_{\beta\alpha})=p_{\beta}+\sum_{\alpha}((\phi_{\beta})_{*}\chi_{\alpha})r_{\beta\alpha},\end{align*}
$$

with (𝜌<sub>𝛽</sub>̄ )<sup>−1</sup> timesthesecondsummanduniformlyboundedinsymbolsoforder 𝑚 −
1. □

*ProofofTheorem* 3.10. Ifwewrite 𝑥

<sub>𝛽</sub> = 𝜏<sub>𝛽𝛼</sub>(𝑥<sub>𝛼</sub>),then

$$
\rho_{\alpha,i}\partial_{x_{\alpha}^{i}}=\sum_{j=1}^{n}\psi_{i}^{j}\rho_{\beta,j}\partial_{x_{\beta}^{j}},\quad\psi_{i}^{j}:=\frac{\rho_{\alpha,i}\partial_{x_{\alpha}^{i}}x_{\beta}^{j}}{\rho_{\beta,j}};
$$

therefore,

$$
(\rho_{\alpha}\partial_{x_{\alpha}})^{\gamma}=\prod_{i=1}^{n}\biggl(\sum_{j=1}^{n}\psi_{i}^{j}\rho_{\beta,j}\partial_{x_{\beta}^{j}}\biggr)^{\gamma_{i}}=\prod_{i=1}^{n}\bigg(\sum_{|\delta|=\gamma_{i}}\prod_{j=1}^{n}(\psi_{i}^{j})^{\delta_{j}}(\rho_{\beta,j}\partial_{x_{\beta}^{j}})^{\delta_{j}}+R_{i}\bigg),
$$

wherethe (|𝛾|−1)-thorderoperator 𝑅<sub>𝑖</sub> isaproductofcoordinatederivativesof 𝜌<sub>𝛽,𝑗</sub>𝜕<sub>𝑥</sub>𝑗 𝜓<sup>𝑙𝑖</sup>
𝛽
andcompositionsof 𝜌<sub>𝛽,𝑙</sub>𝜕<sub>𝑥</sub>𝑙 (forvarying 𝑙 = 1,..., 𝑛);inviewoftheuniformbounds
𝛽
(1.11), the coefficients of (𝜌<sub>𝛽</sub>̄ )<sup>−1</sup>𝑅<sub>𝑖</sub> expressed in terms of 𝜌<sub>𝛽</sub>𝜕<sub>𝑥</sub> are thus uniformly
𝛽

$$
R_{i}
$$ bounded when 𝛼, 𝛽 vary. Since the symbol 𝜉<sub>𝛼</sub><sup>𝛾</sup> of (𝜌<sub>𝛼</sub>𝜕<sub>𝑥</sub><sub>𝛼</sub>)<sup>𝛾</sup> pushes forwardunder 𝜏<sub>𝛽𝛼</sub>
to the symbol of ∏<sub>𝑖</sub> ∑<sub>𝛿</sub> ∏<sub>𝑗</sub>(𝜓<sup>𝑗</sup><sub>𝑖</sub>)<sup>𝛿</sup><sup>𝑗</sup> (𝜌<sub>𝛽,𝑗</sub>𝜕<sub>𝑥</sub>)<sup>𝛿</sup>𝑗(cf. (3.6)), we conclude that 𝑝<sub>𝛼</sub> pushes
𝑗
𝛽
forwardunder 𝜏<sub>𝛽𝛼</sub> to 𝑝<sub>𝛽</sub> plusatermwhich,whenmultipliedby (𝜌<sub>𝛽</sub>̄ )<sup>−1</sup>,isuniformly
boundedinthespaceofsymbolsoforder 𝑚 − 1. Thiscompletestheproofofthewelldefinednessoftheprincipalsymbol.

$$
\alpha,\beta
$$

$$
\xi_{\alpha}^{\gamma}
$$

$$
(\rho_{\alpha}\partial_{x_{\alpha}})^{\gamma}
$$

$$
p_{\alpha}
$$

$$
\tau_{\beta\alpha}
$$

Regarding the short exact sequence (3.10), only the surjectivity requires an argument. Butgivenafamily {𝑝<sub>𝛼</sub>} ofsymbolsasinLemma 3.11,wemaysimplyset

$$
\left\{p_{\alpha}\right\}
$$

$$
P:=\sum_{\alpha}\chi_{\alpha}\phi_{\alpha}^{*}P_{\alpha},\qquad P_{\alpha}=p_{\alpha}(x,\rho_{\alpha}D),
$$

whereforafunction 𝑝<sub>𝛼</sub>(𝑥, 𝜉) = ∑
|𝛾|≤𝑚

𝑝<sub>𝛼𝛾</sub>(𝑥)𝜉<sup>𝛾</sup>

wewrite

$$
p_{\alpha}(x,\rho_{\alpha}D):=\sum_{|\gamma|\leq m}p_{\alpha\gamma}(x)(\rho_{\alpha}D)^{\gamma}.
$$

Theproofof(3.11)followsfromashortcalculationindistinguishedcharts,withthe
weight 𝜌̄ comingfromtheweights 𝜌<sub>𝛼,𝑖</sub> in(3.12). □

$$
\bar{\rho}
$$

Example3.12 (Laplacianforcertainmetricson ℝ<sup>𝑛</sup>). Wefixthescaledb.g.structure
on ℝ<sup>𝑛</sup> from§1.4.1;thus 𝒱 isthespaceoflinearcombinationsofthecoordinatevector
fields 𝜕<sub>𝑥</sub>𝑖 withcoefficientswhichareuniformlyboundedtogetherwithallderivatives
𝑛
along ⟨𝑥⟩𝜕<sub>𝑥</sub>. Moreover, 𝜌 = ⟨𝑥⟩̄<sup>−1</sup> isascalingweight. Let 𝑔 = ∑ 𝑔<sub>𝑖𝑗</sub>d𝑥<sup>𝑖</sup> ⊗d𝑥<sup>𝑗</sup> where
𝑖,𝑗=1
(𝑔<sub>𝑖𝑗</sub>)1≤𝑖,𝑗≤𝑛is uniformly positive definite and satisfies uniform bounds |𝜕<sub>𝑥</sub><sup>𝛽</sup>𝑔<sup>𝑖𝑗</sup>(𝑥)| ≤
−|𝛽|
𝐶<sub>𝛽</sub>⟨𝑥⟩ forall 𝛽 ∈ ℕ<sub>0</sub><sup>𝑛</sup>. Set 𝐿<sub>𝑧</sub> = Δ<sub>𝑔</sub> − 𝑧. Then σ<sup>2</sup><sub>𝒱</sub>(𝐿<sub>𝑧</sub>) = |𝜉|<sup>2</sup><sub>𝑔</sub>−1− 𝑧 (moreprecisely,its
equivalenceclassin 𝑃<sub>𝒱2</sub>(𝑇<sup>∗</sup>ℝ<sup>𝑛</sup>)/⟨𝑥⟩<sup>−1</sup>𝑃<sub>𝒱1</sub>(𝑇<sup>∗</sup>ℝ<sup>𝑛</sup>)). Thisiselliptic(hasaninversemodulo
𝑆<sup>−1</sup> in 𝑆<sup>−2</sup>(<sup>𝒱</sup>𝑇<sup>∗</sup>ℝ<sup>𝑛</sup>))ifandonlyif 𝑧 ∉ [0, ∞).

$$
\mathbb{R}^n
$$

$$
(g_{ij})_{1\leq i,j\leq n}
$$

$$
\beta\in\mathbb{N}_0^n
$$

*Remark* 3.13(Operatorsonvectorbundles). Thevectorbundlesofinterestare *vector
bundlesofboundedgeometry* 𝐸 → 𝑀 [Shu92,§A.1.1],whichmeansthatforeach 𝛼 ∈ 𝒜
a trivialization 𝐸|𝑈<sub>𝛼</sub> ≅ 𝑈<sub>𝛼</sub> × ℂ<sup>𝑘</sup> is chosen such that the transition functions (which
∞
are 𝐺𝐿(ℂ, 𝑘)-valuedsmoothfunctionson 𝑈<sub>𝛼</sub> ∩ 𝑈<sub>𝛽</sub>)areuniformlyboundedin 𝒞. If
𝐸, 𝐹 → 𝑀 arevectorbundlesofboundedgeometry,then

$$
\alpha\in\mathcal{A}
$$

$$
GL(\mathbb{C},k)
$$

$$
\mathcal{C}^{\infty}
$$

$$
\mathrm{Diff}_{V}^{m}(M;E,F)\subset\mathrm{Diff}^{m}(M;E,F)
$$

ischaracterizedasthesubspaceofoperatorswhich,inthecharts 𝑈<sub>𝛼</sub> andinsuchtrivializationsof 𝐸|𝑈<sub>𝛼</sub> and 𝐹|𝑈<sub>𝛼</sub>,arematricesofoperatorsoftheform(3.8),withcoefficients
∞
whichareuniformlyboundedin 𝒞. Wethenhaveaprincipalsymbolmap

$$
\mathcal{C}^{\infty}
$$

where 𝜋 ∶ <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀 → 𝑀 isthebaseprojection. (Thespaceontherightconsistsofequivalence classes of 𝜋<sup>∗</sup> Hom (𝐸, 𝐹)-valued symbols.) There is an analogue for weighted
operators;andwehaveaprincipalsymbolshortexactsequenceanalogousto(3.10).

3.4. Weighted 𝒱-Sobolevspaces. For 𝑠 ∈ ℝ,theSobolevspace 𝐻<sup>𝑠</sup>
tempereddistributions 𝑢 ∈ 𝒮<sup>′</sup>(ℝ<sup>𝑛</sup>) whoseFouriertransform ̂𝑢(𝜉) = ∫
definesanelementof ⟨𝜉⟩<sup>−𝑠</sup>𝐿<sup>2</sup>(ℝ<sup>𝑛</sup>);andwefixthenorm

(ℝ<sup>𝑛</sup>) consistsofall
−𝑖𝑥⋅𝜉
<sub>ℝ</sub>𝑛𝑒 𝑢(𝑥) d𝑥

$$
H^{s}(\mathbb{R}^{n})
$$

---

**Definition 3.14** (Weighted 𝒱-Sobolev spaces). Let 𝑠 ∈ ℝ, and let 𝑤 ∈ 𝒞<sup>∞</sup> (𝑀) be a
weighton (𝑀, 𝔅) equivalenttoaweightfamily {𝑤<sub>𝛼</sub> ∶ 𝛼 ∈ 𝒜}. Fix 𝜒 ∈ 𝒞c∞((−2, 2)<sup>𝑛</sup>)
with 𝜒 = 1 on [−1, 1]<sup>𝑛</sup>;let 𝜒<sub>𝛼</sub> = 𝜙<sup>∗𝛼</sup>𝜒 anddefinethemap<sup>19</sup>

$$
\{w_{\alpha}\colon\alpha\in\mathcal{A}\}
$$

$$
\chi_{\alpha}=\phi_{\alpha}^{*}\chi
$$

(3.13)

$$
S_{\alpha}:(-2,2)^{n}\ni x_{\alpha}\mapsto\tilde{x}_{\alpha}:=\Big(\frac{x_{\alpha}^{1}}{\rho_{\alpha,1}},\ldots,\frac{x_{\alpha}^{n}}{\rho_{\alpha,n}}\Big).
$$

Thenthespace 𝑤𝐻𝒱<sup>𝑠</sup> (𝑀) consistsofalldistributions 𝑢 ∈ 𝒟<sup>′</sup>(𝑀) suchthat (𝜙<sub>𝛼</sub>)<sub>∗</sub>(𝜒<sub>𝛼</sub>𝑢) ∈
𝐻<sup>𝑠</sup>(ℝ<sup>𝑛</sup>) forall 𝛼 ∈ 𝒜 and

$$
(\phi_{\alpha})_{*}(\chi_{\alpha}u)\in
$$

(3.14)

$$
\|u\|_{w H_{\mathcal{V}}^{s}(M)}^{2}:=\sum_{\alpha}\|w_{\alpha}^{-1}(S_{\alpha})_{*}(\phi_{\alpha})_{*}(\chi_{\alpha}u)\|_{H^{s}(\mathbb{R}^{n})}^{2}.
$$

Remark 3.15(UniformSobolevspaces). Inthecasethat 𝜌<sub>𝛼,𝑖</sub> = 1 forall 𝛼, 𝑖,themaps
𝑆<sub>𝛼</sub> aretheidentitymaps, andiffurther 𝑤<sub>𝛼</sub> = 1 forall 𝛼, thenthespace 𝐻𝒱<sup>𝑠</sup> (𝑀) thus
definedistheusualuniformSobolevspacefortheb.g.structure 𝔅 (denoted 𝑊<sub>2𝑠</sub>(𝑀) in
[Shu92,Appendix1]).

$$
w_{\alpha}=1
$$

$$
H_{\mathcal{V}}^{s}(M)
$$

As an illustration for general scalings 𝜌<sub>𝛼</sub>, consider the special case 𝑠 ∈ ℕ and set
𝑢<sub>𝛼</sub> ≔ (𝜙<sub>𝛼</sub>)<sub>∗</sub>(𝜒<sub>𝛼</sub>𝑢);then,usingthenotation(3.4), ‖(𝑆<sub>𝛼</sub>)<sub>∗</sub>𝑢<sub>𝛼</sub>‖<sup>2</sup><sub>𝐻</sub>𝑠 𝑛isequivalentto(i.e.,
(ℝ)
boundedaboveandbelowbyan 𝛼-independentconstantby)

$$
\rho_{\alpha}
$$

(3.15)

wherewewrite ̃𝑢<sub>𝛼</sub>( ̃𝑥) = 𝑢<sub>𝛼</sub>(𝑥) (i.e., ̃𝑢<sub>𝛼</sub> = (𝑆<sub>𝛼</sub>)<sub>∗</sub>𝑢<sub>𝛼</sub>).

$$
\tilde{u}_{\alpha}(\tilde{x})=u_{\alpha}(x)\left(\mathrm{i.e.},\tilde{u}_{\alpha}=(S_{\alpha})_{*}u_{\alpha}\right).
$$

Returningtothecaseofgeneral 𝑠 ∈ ℝ,wenotethefollowingclassicalnormequivalence,whoseproofweincludeforcompleteness.

Lemma3.16. With𝜒asinDefinition 3.14,wehave ‖𝑢‖<sup>2</sup><sub>𝐻</sub>𝑠 𝑛∼ ∑𝑛‖𝜒(⋅)𝑢(⋅−𝑗)‖<sup>2</sup><sub>𝐻</sub>𝑠.
(ℝ) 𝑗∈ℤ

$$
\left\|u\right\|_{H^s(\mathbb{R}^n)}^2\sim\sum_{j\in\mathbb{Z}^n}\left\|\chi(\cdot)u(\cdot-j)\right\|_{H^s}^2
$$

Therighthandsidehereisessentiallythesameas(andinanycaseequivalentto)
thenorm(3.14)for 𝑤 = 1 fortheboundedgeometrystructure(1.5)on ℝ<sup>𝑛</sup>.

$$
\mathbb{R}^n
$$

*ProofofLemma* 3.16. Weclaimthattheoperators

$$
\begin{align*}\Phi_{s}&\colon H^{s}(\mathbb{R}^{n})\quad&\ni u\quad&\mapsto\big(\chi(\cdot)u(\cdot+j)\big)_{j\in\mathbb{Z}^{n}}\in\ell^{2}\big(\mathbb{Z}^{n};H^{s}(\mathbb{R}^{n})\big),\\\Psi_{s}&\colon\ell^{2}\big(\mathbb{Z}^{n};H^{s}(\mathbb{R}^{n})\big)\ni(u_{j})_{j\in\mathbb{Z}^{n}}\mapsto\sum_{j\in\mathbb{Z}^{n}}(\chi u_{j})(\cdot-j)\quad&\in H^{s}(\mathbb{R}^{n})\end{align*}
$$

arewell-definedandbounded. Notethat Ψ<sub>−𝑠</sub> = Φ
sufficestoprovetheboundednessof Φ<sub>𝑠</sub> and Ψ<sub>𝑠</sub>

<sub>𝑠∗</sub>. Bycomplexinterpolation,itthus
for 𝑠 ∈ ℕ<sub>0</sub>. For 𝑠 = 0,wehave

<sup>19</sup>Thus (𝑆) (𝜌 𝜕) = 𝜕.
𝛼 <sub>∗</sub> <sub>𝛼</sub>,𝑖 <sub>𝑥𝛼</sub>𝑖<sub>𝑥̃𝛼</sub>𝑖 thisprovestheboundednessof Φ<sub>0</sub>
tively: theboundednessof Φ<sub>𝑠</sub> followsfrom

andthusof Ψ<sub>0</sub> = Φ<sub>0</sub><sup>∗</sup>. For 𝑠 ∈ ℕ,weargueinduc-

$$
\Phi_{0}
$$

$$
s\in\mathbb{N}
$$

$$
\Phi_{s}
$$

$$
\begin{align*}\|\Phi_s(u)\|_{\ell^2(\mathbb{Z}^n;H^s(\mathbb{R}^n))}^2&\sim\sum_{j\in\mathbb{Z}^n}\|\partial_x^{\leq1}(\chi(\cdot)u(\cdot+j))\|_{H^{s-1}}^2\\&\lesssim\sum_{j\in\mathbb{Z}^n}\|\chi(\cdot)\partial_x^{\leq1}u(\cdot+j)\|_{H^{s-1}}^2+\|[\partial_x,\chi]u(\cdot+j)\|_{H^{s-1}}^2\\&\lesssim\|\partial_x^{\leq1}u\|_{H^{s-1}}^2+\|u\|_{H^{s-1}}^2\\&\lesssim\|u\|_{H^s}^2,\end{align*}
$$

whereinthesecondinequalityweusedthat [𝜕<sub>𝑥</sub>, 𝜒] = ̃𝜒[𝜕<sub>𝑥</sub>, 𝜒] where ̃𝜒 ∈ 𝒞c∞((−2, 2)<sup>𝑛</sup>)
equals 1 on supp 𝜒 togetherwiththeinductivehypothesis(appliedwith ̃𝜒 inplaceof
𝜒). For Ψ<sub>𝑠</sub>,weestimate

$$
\left[\partial_{x},\chi\right]=\tilde{\chi}\left[\partial_{x},\chi\right]
$$

$$
\chi
$$

$$
\tilde{\chi}
$$

$$
\chi)
$$

$$
\Psi_{s}
$$

We can now complete the proof. Let 𝑋 = ∑𝑛𝜒(⋅ − 𝑗)<sup>2</sup>; then 1 ≤ 𝑋 ≤ 𝐶 ≔
𝑗∈ℤ
sup 𝑋 < ∞, andallderivativesof 𝑋 areuniformlybounded. Theboundednessof Φ<sub>𝑠</sub>
gives ‖Φ<sub>𝑠</sub>𝑢‖<sub>ℓ</sub>2𝐻𝑠 ≲ ‖𝑢‖<sub>𝐻</sub>𝑠. Ontheotherhand, <sub>𝑋</sub><sup>1</sup> Ψ<sub>𝑠</sub>Φ<sub>𝑠</sub>𝑢 = 𝑢 forall 𝑢 ∈ 𝐻<sup>𝑠</sup>;sincemulti-
1
plicationby isboundedoneverySobolevspace,thisimplies ‖𝑢‖<sub>𝐻</sub>𝑠 ≲ ‖Ψ<sub>𝑠</sub>Φ<sub>𝑠</sub>𝑢‖<sub>𝐻</sub>𝑠 ≲
𝑋
‖Φ<sub>𝑠</sub>𝑢‖<sub>ℓ</sub>2𝐻𝑠. □

$$
1\leq X\leq C:=
\Phi_{s}
$$

$$
u\in H^{s}
$$

$$
\frac{1}{X}
$$

$$
\left\|\Phi_{s}u\right\|_{\ell^{2}H^{s}}
$$

Lemma 3.16 implies,inviewofthesecondexpressionin(3.15),that 𝐻𝒱<sup>𝑠</sup> (𝑀) isthe
uniform Sobolev space for the secondary b.g. structure 𝜌𝔅; thus, recalling the large
operatorLiealgebra 𝒱<sup>′</sup> fromDefinition 1.4,wehave

$$
H_{\mathcal{V}}^{s}(M)
$$

$$
\mathcal{V}'
$$

Westicktothenotation 𝐻𝒱<sup>𝑠</sup> (𝑀) however,asitiscleanernotationally;and,moresubtly,
only through working with 𝒱 and the *scaled* b.g. structure 𝔅<sub>×</sub>is it possible to define
spaceswithvariabledecayorderwhen inf<sub>𝛼</sub> 𝜌<sub>𝛼</sub>̄ = 0,cf.§4.2.

$$
H_{\mathcal{V}}^{s}(M)
$$

$$
\mathfrak{B}_{\times}
$$

Itiseasytosee(usingtheinvarianceofSobolevspacesundercompactlysupported
coordinate changes) that 𝐻𝒱<sup>𝑠</sup> (𝑀), and thus also 𝑤𝐻𝒱<sup>𝑠</sup> (𝑀), as a Hilbert space, is unchanged (up to equivalence of norms) when defined with respect to a b.g. structure
compatiblewith 𝜌𝔅;correspondingly,thesespacesareunchangedwhendefinedwith
respect to a scaled b.g. structure compatible with 𝔅<sub>×</sub>. Similarly, these spaces are unchanged when different cutoffs 𝜒 are used, or indeed when a family 𝜒<sub>𝛼</sub> ∈ 𝒞c∞(𝑈<sub>𝛼</sub>),
𝛼 ∈ 𝒜,ofcutoffsisusedsubjectonlytotheconditionsthat (𝜙<sub>𝛼</sub>)<sub>∗</sub>𝜒<sub>𝛼</sub> ∈ 𝒞c∞((−2, 2)<sup>𝑛</sup>) is
uniformlybounded,all 𝜒<sub>𝛼</sub> arenonnegative,and inf<sub>𝑀</sub> ∑<sub>𝛼</sub> 𝜒<sub>𝛼</sub> > 0. Onecantheneasily
showthatevery 𝑉 ∈ 𝒱 definesaboundedlinearmap

$$
H_{\mathcal{V}}^{s}(M)
$$

$$
\mathfrak{B}_{\times}
$$

$$
\chi_{\alpha}\in\mathcal{C}_{\mathrm{c}}^{\infty}(U_{\alpha})
$$

$$
\chi
$$

---

Indeed, using the norm (3.14), this follows from the fact that 𝑉<sub>𝛼</sub>̃ ≔ (𝑆<sub>𝛼</sub>)<sub>∗</sub>(𝜙<sub>𝛼</sub>)<sub>∗</sub>𝑉 =
𝑛 ∞
∑ 𝑉<sub>𝛼</sub>̃<sup>𝑖</sup>𝜕 𝑖,wherethe 𝑉<sub>𝛼</sub>̃<sup>𝑖</sup> haveuniformlybounded 𝒞-seminormson 𝑆<sub>𝛼</sub>((−2, 2)<sup>𝑛</sup>) ⊂
𝑖=1 𝑥̃
ℝ<sup>𝑛</sup>; and moreover the commutators [𝑉 , 𝜒<sub>𝛼</sub>] = 𝑉 (𝜒<sub>𝛼</sub>) are supported in 𝑈<sub>𝛼</sub> and have
∞
uniformlybounded(in 𝒞)pushforwardsalong 𝑆<sub>𝛼</sub> ∘ 𝜙<sub>𝛼</sub> (infact,alreadytheirpushforwardsalong 𝜙<sub>𝛼</sub> areuniformlybounded).

$$
\sum_{i=1}^{n}\tilde{V}_{\alpha}^{i}\partial_{\tilde{x}^{i}}
$$

$$
\mathcal{C}^{\infty}
$$

$$
\tilde{V}_{\alpha}^{i}
$$

$$
S_{\alpha}((-2,2)^n)\subset
$$

$$
\mathbb{R}^n;
$$

$$
\left[V,\chi_{\alpha}\right]=V\left(\chi_{\alpha}\right)
$$

$$
\mathcal{C}^{\infty})
$$

$$
S_{\alpha}\circ\phi_{\alpha}
$$

Mixed 𝒱-𝒲-function spaces, which capture additional integer degrees of 𝒲regularity,featurefrequentlyinapplicationswheresolutionsofa 𝒱-equationturnout
tohave 𝒲-regularity;seeRemark 1.8. Theyarealsotherightspacesforcharacterizing
themappingpropertiesofresidualoperators(Definition 3.34).

$$
\mathcal{W}.
$$

$$
\mathcal{V}.
$$

**Definition3.17** (Weighted 𝒱-Sobolevspaceswithadditional 𝒲-regularity). Let 𝑠 ∈
ℝ, 𝑘 ∈ ℕ<sub>0</sub>,andlet 𝑤 ∈ 𝒞<sup>∞</sup> (𝑀) beaweighton (𝑀, 𝔅). Then 𝑤𝐻𝒱;𝒲 (𝑀) isdefinedas<sup>(𝑠;𝑘)</sup>
thespaceofall 𝑢 ∈ 𝑤𝐻𝒱<sup>𝑠</sup> (𝑀) suchthat 𝑊<sub>1</sub> ⋯ 𝑊 <sub>𝑗</sub>𝑢 ∈ 𝑤𝐻𝒱<sup>𝑠</sup> (𝑀) forall 𝑗 ≤ 𝑘 and 𝑊<sub>1</sub>,...,
𝑊 <sub>𝑗</sub> ∈ 𝒲.

$$
s\in
$$

$$
\mathbb{R},k\in\mathbb{N}_0
$$

## Lemma 3.18

∞
over 𝒞<sub>uni,𝔅</sub>(𝑀)

(Towards a norm). *There exists a finite subset* 𝒲⊂𝒲 *which spans* 𝒲
*.*

Proof. Fix 𝜒 ∈ 𝒞c∞((−2, 2)<sup>𝑛</sup>) with 𝜒 = 1 on [−1, 1]<sup>𝑛</sup> and consider the vector fields
𝑊<sub>𝛼,𝑖</sub> ≔ 𝜙<sup>∗𝛼</sup>(𝜒𝜕<sub>𝑥</sub>𝑖). Theseareuniformlyboundedin 𝒲. InthenotationofLemma 2.6,
wenowset,for 𝑗 = 1,..., 𝐽 and 𝑖 = 1,..., 𝑛,

$$
\boldsymbol{W}_{j,i}:=\sum_{\alpha\in\mathcal{A}_{j}}W_{\alpha,i}\in\mathcal{W}.
$$

We claim that 𝒲 = {𝑊
𝑛
(𝜙<sub>𝛼</sub>)<sub>∗</sub>𝑍 = ∑ 𝑍<sub>𝛼</sub><sup>𝑖</sup> 𝜕<sub>𝑥</sub>𝑖. Set
𝑖=1

<sub>𝑗,𝑖</sub>} spans 𝒲 over 𝒞

∞
<sub>uni,𝔅</sub>(𝑀). Indeed, given 𝑍 ∈ 𝒲, write

$$
Z\in\mathcal{W}
$$

(Weuseherethat 𝜙<sup>∗𝛼</sup>(𝜒𝑍<sup>𝑖</sup>
thevectorfield 𝑍<sub>(1)</sub>
𝜒<sup>2</sup>)𝑍<sub>𝛼</sub><sup>𝑖</sup> 𝜕<sub>𝑥</sub>𝑖; therefore, 𝑍<sub>(1)</sub>
moreoverensuresthat supp
𝑍<sub>(1)</sub> and 𝒜<sub>2</sub>,thusproducing 𝑓
𝑀-supportcontainedinthatof 𝑍
vanishesin ⋃ 𝜙<sup>−1</sup><sub>𝛼</sub>
𝛼∈𝒜2

<sub>𝛼</sub>)𝑊 <sub>𝛽,𝑖</sub> = 0 when 𝛼, 𝛽 ∈ 𝒜<sub>1</sub> aredistinct.) Thenfor 𝛼 ∈ 𝒜<sub>1</sub>,
𝑛 𝑛
pushesforwardalong 𝜙<sub>𝛼</sub> to (𝜙<sub>𝛼</sub>)<sub>∗</sub>𝑍 − ∑ 𝜒𝑍<sub>𝛼</sub><sup>𝑖</sup> 𝜒𝜕<sub>𝑥</sub>𝑖 = ∑ (1 −
𝑖=1 𝑖=1
vanishes on ⋃ 𝜙<sup>−1</sup><sub>𝛼</sub> ([−1, 1]<sup>𝑛</sup>). The construction of 𝑍<sub>(1)</sub>
𝛼∈𝒜1
<sub>𝑀</sub> 𝑍<sub>(1)</sub> ⊂ supp<sub>𝑀</sub> 𝑍. Wenowapplythesameprocedureto
∞ 𝑛
<sub>(2)</sub><sup>𝑖</sup> ∈ 𝒞<sub>uni,𝔅</sub>(𝑀) suchthat 𝑍<sub>(2)</sub> ≔ 𝑍<sub>(1)</sub> − ∑ 𝑓<sub>(2)</sub><sup>𝑖</sup> 𝑊<sub>2,𝑖</sub> has
𝑖=1
<sub>(1)</sub> (thusvanishingon ⋃ 𝜙<sup>−1</sup><sub>𝛼</sub> ([−1, 1]<sup>𝑛</sup>) still)and
𝛼∈𝒜1
([−1, 1]<sup>𝑛</sup>). After 𝐽 steps,weobtain

$$
\alpha,\beta\in\mathcal{A}_{1}
$$

$$
Z_{(1)}
$$

$$
\phi_{\alpha}
$$

$$
(\phi_{\alpha})_{*}Z-\sum_{i=1}^{n}\chi Z_{\alpha}^{i}\chi\partial_{x^{i}}=\sum_{i=1}^{n}(1-
$$

$$
Z_{(1)}
$$

$$
\mathcal{A}_{2}
$$

$$
Z_{(1)}
$$

∞
for suitable 𝑓<sub>(𝑗)</sub><sup>𝑖</sup> ∈ 𝒞<sub>uni,𝔅</sub>
𝑗 = 1,..., 𝐽;thus, 𝑍<sub>(𝐽+1)</sub>

(𝑀), with 𝑍<sub>(𝐽+1)</sub> vanishing on ⋃
𝛼∈𝒜
= 0,andtheproofiscomplete.

𝜙<sup>−1</sup><sub>𝛼</sub> ([−1, 1]<sup>𝑛</sup>) for all
𝑗
□

$$
Z_{(J+1)}=0
$$

---

(𝑠;𝑘)
Wecannowdefineanormon 𝑤𝐻𝒱;𝒲 (𝑀) bysetting

$$
\|u\|_{w H_{\mathcal{V};\mathcal{W}}^{(s;k)}}^{2}:=\sum_{j=0}^{k}\sum_{W_{1},\ldots,W_{j}\in\mathcal{W}}\|W_{1}\cdots W_{j}u\|_{w H_{\mathcal{V}}^{s}}^{2}.
$$

∞
Sincemultiplicationbyafunctionin 𝒞<sub>uni,𝔅</sub>(𝑀) definesaboundedlinearmaponevery
weighted 𝒱-Sobolevspace,thisnormisindependent(uptoequivalence)ofthechosen
spanningset 𝒲. Furthermore,inthenotationof(3.14),wehavethenormequivalence

$$
\mathcal{C}_{\mathrm{uni},\mathfrak{B}}^{\infty}(M)
$$

**Proposition 3.19** (Boundedness of 𝒱-differential operators).
*weightson* (𝑀, 𝔅); *let* 𝑠 ∈ *ℝ,* 𝑚 ∈ ℕ<sub>0</sub>. *Thenevery* 𝑃 ∈ 𝑤 Diff
*linearmap*
𝑃 ∶ 𝑤<sup>′</sup>𝐻𝒱<sup>𝑠</sup> (𝑀) → 𝑤𝑤<sup>′</sup>𝐻𝒱<sup>𝑠−𝑚</sup>(𝑀).

∞
Let 𝑤, 𝑤<sup>′</sup> ∈ 𝒞 (𝑀) be
<sup>𝑚</sup><sub>𝒱</sub> (𝑀) definesabounded

$$
s\in\mathbb{R},m\in\mathbb{N}_0
$$

$$
P:w^{\prime}H_{v}^{s}(M)\rightarrow ww^{\prime}H_{v}^{s-m}(M).
$$

(𝑠;𝑘)
Moregenerally,for 𝑘 ∈ ℕ<sub>0</sub>,wehave 𝑃 ∶ 𝑤<sup>′</sup>𝐻𝒱;𝒲 (𝑀) → 𝑤𝑤<sup>′</sup>𝐻𝒱;𝒲<sup>(𝑠−𝑚;𝑘)</sup>(𝑀).

$$
k\in\mathbb{N}_{0},
$$

$$
P:w^{\prime}H_{\mathcal{V};\mathcal{W}}^{(s;k)}(M)\rightarrow w w^{\prime}H_{\mathcal{V};\mathcal{W}}^{(s-m;k)}(M).
$$

Thestraightforwardproof(whichuses [𝒲, 𝒱] ⊂ 𝒲)islefttothereader.

$$
\left[\mathcal{W},\mathcal{V}\right]\subset\mathcal{W})
$$

Wemoreoverhaveausefuldensityresult;wefirstintroducefor 𝑠 ∈ ℝ, 𝑘 ∈ ℕ<sub>0</sub>,and
𝜌 = (𝜌<sub>1</sub>, . . . , 𝜌<sub>𝑛</sub>) ∈ (0, 1]<sup>𝑛</sup> thespace 𝐻<sub>𝜌</sub><sup>(𝑠;𝑘)</sup>(ℝ<sup>𝑛</sup>) ≔ 𝐻<sup>𝑠+𝑘</sup>(ℝ<sup>𝑛</sup>) withnorm

$$
\rho=(\rho_{1},\ldots,\rho_{n})\in(0,1]^{n}
$$

(3.16)

$$
\|u\|_{H_{\rho}^{(s;k)}(\mathbb{R}^{n})}^{2}:=\sum_{|\beta|\leq k}\|(\rho^{-1}\partial_{\tilde{x}})^{\beta}u\|_{H^{s}(\mathbb{R}^{n})}^{2},\qquad(\rho^{-1}\partial_{\tilde{x}})^{\beta}:=\prod_{j=1}^{n}(\rho_{j}^{-1}\partial_{\tilde{x}^{j}})^{\beta_{j}}.
$$

Herewewrite ̃𝑥 forthestandardcoordinatesin ℝ

<sup>𝑛</sup>.

$$
\mathbb{R}^n
$$

Lemma 3.20 (Density). The space 𝒞c∞(𝑀) is dense in 𝑤𝐻𝒱<sup>𝑠</sup> (𝑀) for all weights 𝑤 ∈
∞ (𝑠;𝑘)
𝒞 (𝑀) *on* (𝑀, 𝔅) *and* 𝑠 ∈ *ℝ,andalsoin* 𝑤𝐻𝒱;𝒲 (𝑀) *forall* 𝑘 ∈ ℕ<sub>0</sub>.

$$
\mathcal{C}^{\infty}(M)
$$

$$
\mathcal{C}_{\mathfrak{c}}^{\infty}(M)
$$

$$
k\in\mathbb{N}_0
$$

Proof. Fixing a nonnegative function 𝜒 ∈ 𝒞c∞((−2, 2)<sup>𝑛</sup>) with 𝜒 = 1 on [−1, 1]<sup>𝑛</sup>, set
𝜙∗𝜒 (𝑠;𝑘) (𝑠;𝑘)
𝛼
𝜒<sub>𝛼</sub> =∗ <sub>𝜒</sub>. Let 𝑢 ∈ 𝑤𝐻𝒱;𝒲 (𝑀). Thentheseries ∑ 𝜒<sub>𝛼</sub>𝑢 convergesin 𝑤𝐻𝒱;𝒲 (𝑀)
∑ <sub>𝜙</sub> <sub>𝛼</sub>∈𝒜
𝛽 𝛽
to 𝑢,andthusthesubspaceconsistingoffunctionssupportedinfinitelymanydistinguished open sets is dense. It remains to smooth out the localizations 𝑢<sub>𝛼</sub> ≔
(𝑆<sub>𝛼</sub>)<sub>∗</sub>(𝜙<sub>𝛼</sub>)<sub>∗</sub>(𝜒<sub>𝛼</sub>𝑢) ∈ 𝐻<sub>𝜌</sub><sup>(𝑠;𝑘)</sup>𝛼(ℝ<sup>𝑛</sup>). Let 𝜙<sub>𝜖</sub>( ̃𝑥) = 𝜖<sup>−𝑛</sup>𝜙( ̃𝑥/𝜖), 𝜙 ∈ 𝒞c∞(ℝ<sup>𝑛</sup>), ∫ 𝜙( ̃𝑥) d ̃𝑥 = 1.
Weclaimthat 𝜙<sub>𝜖</sub> ∗ 𝑢<sub>𝛼</sub> → 𝑢<sub>𝛼</sub> in 𝐻<sub>𝜌</sub><sup>(𝑠;𝑘)</sup>𝛼(ℝ<sup>𝑛</sup>) as 𝜖 ↘ 0. For 𝑘 = 0,thisfollowsbytaking
Fouriertransformsin ̃𝑥,i.e., 𝜙(𝜖𝜉)ˆ𝑢 ˆ <sub>𝛼</sub>(𝜉) → ˆ𝑢<sub>𝛼</sub>(𝜉) in ⟨𝜉⟩<sup>𝑠</sup>𝐿<sup>2</sup>(ℝ<sup>𝑛</sup><sub>𝜉</sub>). Thecaseofgeneral 𝑘
reducestothecase 𝑘 = 0 inviewof (𝜌<sup>−1</sup><sub>𝛼</sub> 𝜕𝑥̃)<sup>𝛽</sup>(𝜙<sub>𝜖</sub> ∗ 𝑢<sub>𝛼</sub>) = 𝜙<sub>𝜖</sub> ∗ (𝜌<sup>−1</sup><sub>𝛼</sub> 𝜕𝑥̃)<sup>𝛽</sup>𝑢<sub>𝛼</sub>. □

$$
u\in w H_{\mathcal{V};\mathcal{W}}^{(s;k)}(M)
$$

$$
\sum_{\alpha\in\mathcal{A}}\chi_{\alpha}u
$$

$$
u,
$$

$$
H_{\rho_{\alpha}}^{(s;k)}(\mathbb{R}^{n})
$$

$$
\epsilon\searrow0
$$

$$
\langle\xi\rangle^{s}L^{2}(\mathbb{R}_{\xi}^{n})
$$

$$
(\rho_{\alpha}^{-1}\partial_{\bar{x}})^{\beta}(\phi_{\epsilon}*u_{\alpha})=\phi_{\epsilon}*(\rho_{\alpha}^{-1}\partial_{\bar{x}})^{\beta}u_{\alpha}.
$$

Weendthissectionbyrecordingtwocrucialcompactnessanddualityresults.

∞
Theorem3.21 (Rellichcompactness). Let 𝑤, 𝑤<sup>′</sup> ∈ 𝒞 (𝑀) beweights on (𝑀, 𝔅) with
𝑤/𝑤<sup>′</sup> → 0 atinfinity. Let 𝑠, 𝑠<sup>′</sup> ∈ ℝ. Supposethat 𝑠 > 𝑠<sup>′</sup>. Thentheinclusionmap

$$
w/w^{\prime}\rightarrow0
$$

(3.17)

is compact. More generally, if 𝑘, 𝑘<sup>′</sup> ∈ ℕ<sub>0</sub>, and 𝑠 ≥ 𝑠<sup>′</sup> and 𝑘 ≥ 𝑘<sup>′</sup>, with at least one
*inequalitystrict,thentheinclusionmap*

$$
if k,k'\in\mathbb{N}_0,
$$

$$
s\geq s'
$$

(3.18)

*iscompact.*

---

The compact inclusion of standard weighted Sobolev spaces ⟨𝑥⟩<sup>𝑙</sup>𝐻<sup>𝑠</sup>(ℝ<sup>𝑛</sup>) →
′ ′
⟨𝑥⟩<sup>𝑙</sup> 𝐻<sup>𝑠</sup> (ℝ<sup>𝑛</sup>) (when 𝑠 > 𝑠<sup>′</sup>, 𝑙 > 𝑙<sup>′</sup>) is a special case, as is the inclusion of b-Sobolev
𝑠 ,𝑙′ ′
spaces 𝐻<sub>b</sub><sup>𝑠,𝑙</sup>(𝑀)̄ → 𝐻<sub>b</sub> (𝑀)̄ on compact manifolds 𝑀̄ with boundary. Theorem 3.21
hasaconverse: if 𝑤 ≤ 𝐶𝑤<sup>′</sup> and 𝑠 ≥ 𝑠<sup>′</sup> aresuchthat(3.17)iscompact,then 𝑤/𝑤<sup>′</sup> → 0
atinfinityand 𝑠 > 𝑠<sup>′</sup>. Weleavetheprooftotheinterestedreader.

$$
s>s',l>l')
$$

$$
w\leq C w'
$$

$$
w/w^{\prime}\rightarrow0
$$

*ProofofTheorem* 3.21. For completeness, we give a proof (which is essentially standard). It suffices to consider the case 𝑤<sup>′</sup> = 1, so 𝑤 → 0 at infinity. If {𝑤<sub>𝛼</sub>} is an
equivalentweightfamily,thisimpliesthat 𝑤<sub>𝛼</sub> → 0 when 𝛼 → ∞ in 𝒜 (withthediscretetopology,i.e.,forall 𝜖 > 0 thereexistsafinitesubset 𝒜(𝜖) ⊂ 𝒜 suchthat 𝑤<sub>𝛼</sub> < 𝜖
for 𝛼 ∈ 𝒜 ⧵ 𝒜(𝜖)). Let 𝜒 ∈ 𝒞c∞((−2, 2)<sup>𝑛</sup>) benonnegativewith 𝜒 = 1 on [−1, 1]<sup>𝑛</sup>,and
𝜙∗𝜒
𝛼
set 𝜒<sub>𝛼</sub> =∗ <sub>𝜒</sub>.
∑𝛽𝜙𝛽

$$
\alpha\to\mathfrak{c}
$$

$$
\left[-1,1\right]^n
$$

Wefirstconsider(3.17). Let {𝑢<sub>𝑗</sub>}𝑗∈ℕ⊂ 𝑤𝐻𝒱<sup>𝑠</sup> (𝑀) beaboundedsequence. Foreach
𝛼 ∈ 𝒜,also {𝑢<sub>𝑗,𝛼</sub>}𝑗∈ℕwith 𝑢<sub>𝑗,𝛼</sub> = (𝑆<sub>𝛼</sub>)<sub>∗</sub>(𝜙<sub>𝛼</sub>)<sub>∗</sub>(𝜒<sub>𝛼</sub>𝑢) ∈ 𝐻<sup>𝑠</sup>(ℝ<sup>𝑛</sup>) isaboundedsequence,
withnormboundedby 𝐶𝑤<sub>𝛼</sub> where 𝐶 canbetakentobeaconstanttimes ‖𝑢<sub>𝑗</sub>‖<sub>𝑤𝐻𝒱(𝑀)</sub>𝑠,
and with compact support supp 𝑢<sub>𝑗,𝛼</sub> ⊂ 𝑆<sub>𝛼</sub>((−2, 2)<sup>𝑛</sup>). We may thus pass to a subse-
′
quence of 𝑢<sub>𝑗,𝛼</sub> which converges in 𝐻<sup>𝑠</sup> (ℝ<sup>𝑛</sup>) to some 𝑣<sub>𝛼</sub> with support in 𝑆<sub>𝛼</sub>((−2, 2)<sup>𝑛</sup>).
Passingtoadiagonalsubsequence,wemayassumethatwehaveconvergence 𝑢<sub>𝑗,𝛼</sub> →
′
𝑣<sub>𝛼</sub> ∈ 𝐻<sup>𝑠</sup> (ℝ<sup>𝑛</sup>) forall 𝛼 ∈ 𝒜. Set

$$
u_{j,\alpha}=(S_{\alpha})_{*}(\phi_{\alpha})_{*}(\chi_{\alpha}u)\in H^{s}(\mathbb{R}^{n})
$$

$$
u_{j,\alpha}
$$

$$
H^{s'}(\mathbb{R}^n)
$$

$$
v_{\alpha}\in H^{s^{\prime}}(\mathbb{R}^{n})
$$

$$
v:=\sum_{\alpha}\phi_{\alpha}^{*}S_{\alpha}^{*}v_{\alpha}.
$$

′
Then 𝑣 ∈ 𝐻𝒱<sup>𝑠</sup> since(byFatou’slemma)

$$
v\in H_{\mathcal{V}}^{s'}
$$

Furthermore,foranyfixed 𝜖 > 0,wehave 𝜖𝑤<sup>−1</sup><sub>𝛼</sub>

≥ 1 for 𝛼 ∉ 𝒜(𝜖) andthus

The first (finite) sum converges to 0 as 𝑗 → ∞. We can estimate the third sum by
𝐶𝜖‖𝑢<sub>𝑗</sub>‖<sup>2</sup> 𝑠′≤ 𝐶<sup>′</sup>𝜖. The second sum is estimated similarly using Fatou’s lemma.
𝑤𝐻𝒱 (𝑀)
′
Weconcludethat 𝑢<sub>𝑗</sub> → 𝑣 in 𝐻𝒱<sup>𝑠</sup> (𝑀),asclaimed.

$$
H_{\mathcal{V}}^{s'}(M)
$$

$$
u_{j}\rightarrow v
$$

Next, consider (3.18) for 𝑠 > 𝑠<sup>′</sup> and 𝑘 = 𝑘<sup>′</sup>. Then all derivatives (𝜌<sup>−1</sup><sub>𝛼</sub> 𝜕𝑥̃)<sup>𝛾</sup>𝑢<sub>𝑗,𝛼</sub> for
𝛾 ∈ ℕ<sub>0</sub><sup>𝑛</sup>, |𝛾| ≤ 𝑘,areuniformlyboundedin 𝐻<sup>𝑠</sup> by 𝐶𝑤<sub>𝛼</sub>;passingtoasubsequence,we
′
have (𝜌<sup>−1</sup><sub>𝛼</sub> 𝜕𝑥̃)<sup>𝛾</sup>𝑢<sub>𝑗,𝛼</sub> → 𝑣<sup>(𝛾)</sup><sub>𝛼</sub> ∈ 𝐻<sup>𝑠</sup> (ℝ<sup>𝑛</sup>),andinfact (𝜌<sup>−1</sup><sub>𝛼</sub> 𝜕𝑥̃)<sup>𝛾</sup>𝑣<sub>𝛼</sub> = 𝑣<sup>(𝛾)</sup><sub>𝛼</sub> (where 𝑣<sub>𝛼</sub> = 𝑣<sup>(0)</sup><sub>𝛼</sub>)
sincedifferentiationcommuteswithdistributionallimits;thus 𝑢<sub>𝑗,𝛼</sub> → 𝑣<sub>𝛼</sub> in 𝐻<sub>𝜌</sub><sup>(𝑠;𝑘)</sup>𝛼(ℝ<sup>𝑛</sup>).
Theremainderoftheproofisthenthesame, *mutatismutandis.*

$$
k=k'
$$

$$
H^{s}
$$

$$
(\rho_{\alpha}^{-1}\partial_{\bar{x}})^{\gamma}u_{j,\alpha}\to v_{\alpha}^{(\gamma)}\in H^{s^{\prime}}(\mathbb{R}^{n})
$$

$$
v_{\alpha}=v_{\alpha}^{\left(0\right)})
$$

$$
H_{\rho_{\alpha}}^{(s;k)}(\mathbb{R}^{n})
$$

$$
s=s'
$$

Finally, when 𝑠 = 𝑠<sup>′</sup> but 𝑘 > 𝑘<sup>′</sup>
composition

(so 𝑘 − 1 ≥ 𝑘<sup>′</sup>), wewritetheinclusion(3.18)asa

$$
w H_{\mathcal{V};\mathcal{W}}^{(s;k)}(M)\hookrightarrow w H_{\mathcal{V};\mathcal{W}}^{(s+1;k-1)}(M)\hookrightarrow w^{\prime}H_{\mathcal{V};\mathcal{W}}^{(s;k-1)}(M)\hookrightarrow w^{\prime}H_{\mathcal{V};\mathcal{W}}^{(s^{\prime},k^{\prime})}(M).
$$

Thefirstandthirdarrowsarecontinuousandthemiddlearrowiscompactbywhatwe
haveshown. Thiscompletestheproof. □

---

**Proposition 3.22** (Duality).
meanthat (𝜙<sub>𝛼</sub>)<sub>∗</sub>𝜇 = 𝜇<sub>𝛼</sub>(𝑥)| <sub>𝜌</sub><sup>d𝑥</sup>
and inf<sub>𝛼</sub> inf<sub>(−2,2)</sub>𝑛 𝜇<sub>𝛼</sub> > 0. Let
*the* 𝐿<sup>2</sup>(𝑀; 𝜇)-*pairing*
anondegeneratepairing 𝑤𝐻𝒱<sup>𝑠</sup>

*Fix a uniformly positive*
1d𝑥𝑛
𝛼
⋯ <sup>𝛼</sup> | where
𝛼,1𝜌𝛼,𝑛
∞
𝑤 ∈ 𝒞 (𝑀)
(𝑢, 𝑣) ↦ ⟨𝑢, 𝑣⟩ ≔ ∫<sub>𝑀</sub> 𝑢
(𝑀) × 𝑤<sup>−1</sup>𝐻𝒱<sup>−𝑠</sup>

𝒱-*density* 𝜇 *on* 𝑀, *by which we*
∞
𝜇<sub>𝛼</sub> ∈ 𝒞 ((−2, 2)<sup>𝑛</sup>) isuniformlybounded
*beaweighton* (𝑀, *𝔅),andlet* 𝑠 ∈ *ℝ. Then*
̄𝑣 d𝜇 *extendsfrom* 𝒞<sub>c∞</sub>(𝑀) × 𝒞<sub>c∞</sub>(𝑀) → ℂ *to*
(𝑀) → *ℂ,andthus*

$$
\mu
$$

(3.19)

Proof. Let 𝜒 ∈ 𝒞c∞((− <sup>3</sup>/<sub>2</sub>, <sup>3</sup>/<sub>2</sub>)<sup>𝑛</sup>) benonnegativeandequalto 1 on [−1, 1]<sup>𝑛</sup>,andset 𝜒<sub>𝛼</sub> =
𝜙∗𝜒
𝛼 ∞
∗ <sub>𝜒</sub>. Note now that for 𝑢, 𝑣 ∈ 𝒞<sub>c</sub> (𝑀), we can write ⟨𝑢, 𝑣⟩ = ∑<sub>𝛼,𝛽</sub>⟨𝜒<sub>𝛼</sub>𝑢, 𝜒<sub>𝛽</sub>𝑣⟩,
∑𝛽𝜙𝛽
whereforeach 𝛼 thereisauniformfiniteupperboundonthenumberof 𝛽 forwhich
𝜒<sub>𝛼</sub>𝜒<sub>𝛽</sub> ≠ 0; this uses Lemma 2.7 with ℓ = <sup>3</sup>/<sub>2</sub>. Using the well-definedness of the 𝐿<sup>2</sup>-
pairing 𝐻<sup>𝑠</sup>(ℝ<sup>𝑛</sup>) × 𝐻<sup>−𝑠</sup>(ℝ<sup>𝑛</sup>)→ℂ andthecoordinate-invarianceof 𝐻<sup>𝑠</sup>-spaces,thisimpliesthewell-definednessofthepairing(3.19).

$$
u,v\in\mathcal{C}_{\mathfrak{c}}^{\infty}(M)
$$

$$
\frac{\phi_{\alpha}^{*}\chi}{\sum_{\beta}\phi_{\beta}^{*}\chi}
$$

$$
\beta
$$

$$
\ell=\frac{3}{2}
$$

$$
H^{s}(\mathbb{R}^{n})\times H^{-s}(\mathbb{R}^{n})\rightarrow\mathbb{C}
$$

$$
L^{2}.
$$

$$
H^{s}.
$$

Next,let 𝜆 ∈ (𝑤𝐻𝒱<sup>𝑠</sup> (𝑀))<sup>∗</sup>. Since 𝑢 ↦ ((𝑆<sub>𝛼</sub>)

<sub>∗</sub>(𝜙<sub>𝛼</sub>)<sub>∗</sub>𝜒<sub>𝛼</sub>𝑢)𝛼∈𝒜

definesacontinuousmap

$$
\lambda\in(wH_{\mathcal{V}}^s(M))^*.\mathrm{Since}u\mapsto((S_{\alpha})_*(\phi_{\alpha})_*\chi_{\alpha}u)_{\alpha\in\mathcal{A}}
$$

$$
\Phi:w H_{V}^{s}(M)\to\ell^{2}(A;w_{\alpha}H^{s}(\mathbb{R}^{n}))
$$

(where {𝑤<sub>𝛼</sub>} isequivalentto 𝑤)with ‖Φ(𝑢)‖<sub>ℓ</sub>2𝑤 𝐻𝑠 = ‖𝑢‖<sub>𝑤𝐻𝒱(𝑀)</sub>𝑠, wecanextendthe
𝛼
functional 𝜆<sup>′</sup> ∶ Φ(𝑤𝐻𝒱<sup>𝑠</sup> (𝑀)) → ℂ, 𝜆<sup>′</sup>(Φ(𝑢)) ≔ 𝜆(𝑢), toa continuous linear functional
on ℓ<sup>2</sup>𝑤<sub>𝛼</sub>𝐻<sup>𝑠</sup> whichisthusrealizedby (𝑣<sub>𝛼</sub>)𝛼∈𝒜∈ ℓ<sup>2</sup>𝑤<sup>−1</sup><sub>𝛼</sub> 𝐻<sup>−𝑠</sup>. Thatis,

$$
\lambda^{\prime}:\Phi(w H_{\mathcal{V}}^{s}(M))\to\mathbb{C},\lambda^{\prime}(\Phi(u)):=\lambda(u)
$$

$$
\lambda(u)=\sum_{\alpha}\langle(S_{\alpha})_{*}(\phi_{\alpha})_{*}\chi_{\alpha}u,v_{\alpha}\rangle_{L^{2}(\mathbb{R}^{n};|\mathrm{d}\tilde{x}|)}.
$$

Let 𝑓<sub>𝛼</sub> ∈ 𝒞

∞
((−2, 2)<sup>𝑛</sup>) bethe(uniformlybounded)familyoffunctionsforwhich

$$
(S_{\alpha})_{*}(f_{\alpha}(\phi_{\alpha})_{*}\mu)=|\mathrm{d}\tilde{x}|.
$$

Wethenconcludethat 𝜆(𝑢) = ⟨𝑢, 𝑣⟩ where

$$
\boldsymbol{v}=\sum_{\alpha}\chi_{\alpha}(\phi_{\alpha})^{*}f_{\alpha}S_{\alpha}^{*}\boldsymbol{v}_{\alpha}\in w^{-1}H_{\mathcal{V}}^{-s}(M).
$$

3.5. Pseudodifferentialoperators. Let ℬ×= {(𝑈<sub>𝛼</sub>, 𝜙<sub>𝛼</sub>, 𝜌<sub>𝛼</sub>) ∶ 𝛼 ∈ 𝒜} denoteascaled
b.g. structure on 𝑀, and let 𝒱 be its operator Lie algebra. Since our aim is to define 𝒱-pseudodifferentialoperatorsastoolsformicrolocalanalysis,webeginbydefining the most general locus where microlocal analysis can take place in §3.5.1. 𝒱quantization maps and residual operators are defined in §3.5.2. In §3.5.3, we define
𝒱-pseudodifferentialoperatorsandstudytheircompositionandsymbolicproperties.

3.5.1. *Phasespaceb.g.structure; microlocalizationlocus.* Weshalldefineascaledb.g.
structureon <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀 bycombining ℬ×withtheb.g.structureon ℝ<sup>𝑛</sup> from§1.4.1. Symbols
willthenbecertaintypesofweighteduniformlysmoothfunctions.

$$
\mathcal{B}_{\times}
$$

**Definition3.23** (Phasespaceb.g.structure)
weset
𝑈 ≔ 𝑈 × (−4, 4)

**.** Weusethenotation(1.15a). For 𝛼 ∈ 𝒜,
𝑈 ≔ 𝑈 × 𝑈,

(3.20)

Set 𝒜<sup>∗</sup> = {(𝛼, 0), (𝛼, 𝑗, 𝑘, ±) ∶ 𝛼 ∈ 𝒜, 𝑗 = 1, . . . , 𝑛, 𝑘 ∈ ℕ<sub>0</sub>
structure on <sup>𝒱</sup>𝑇<sup>∗</sup>𝑀,withrespecttothetrivializationsof
Definition 3.7,is
𝔅<sup>∗</sup> = {(𝑈, 𝜙

<sup>𝒱</sup>
) ∶ 𝛼<sup>∗</sup> ∈ 𝒜<sup>∗</sup>}.

}. Thenthe *phasespaceb.g.*
𝑇<sup>∗</sup>𝑀 overeach 𝑈<sub>𝛼</sub> givenby

$$
^{v}T^{*}M
$$

$$
^{v}T^{*}M
$$

---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---



---

