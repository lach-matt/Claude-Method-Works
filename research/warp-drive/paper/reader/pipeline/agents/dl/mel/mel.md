Spectral and scattering theory for the Laplacian on asymptotically Euclidian spaces

## Richard B. Melrose

## Massachusetts Institute of Technology

Introduction. There are many approaches to conventional Euclidian scattering theory. In this exposition an essentially microlocal view is adopted. Apart from its intrinsic in- terest this is intended as preparation for later generalization, to more complicated geometric settings. In fact, the treatment given here extends beyond the usual connes of scattering theory in that the spectral and scattering theory, at least the elementary part, is covered for the Laplacian associated to a ‘scattering metric’ on any compact manifold with boundary. By a scattering metric on a compact manifold with boundary, X; we shall mean a Riemann metric on the interior of X which can be brought to the form

dx2 h

(1) gsc=
4 + 2 x x

where x 2 C1(X) is a boundary dening function and h is a smooth symmetric 2-tensor on X which is non-degenerate when restricted to the boundary. Clearly the existence of x and h such that (1) holds is only a limitation on the behaviour of the metric near the boundary. Such a metric is asymptotically at in the sense that the Riemann curvature tensor extends smoothly up to the boundary and vanishes there. One virtue of scattering metrics is that they exist on any compact manifold with boundary and in this sense the theory is universal. The prototypical example is Euclidian space. Namely if R n is compactied to a unit hemisphere by stereographic projection, as discussed in x1, then the Euclidian metric takes the form (1) near the boundary. A scattering metric is a, rather special, example of a metric on the structure bundle of the Lie algebra Vsc(X) = xVb(X); where Vb(X) is the Lie algebra of all smooth vector elds on X which are tangent to the boundary. The space Vsc(X) is a boundary-bration structure (which notion we do not dene or use here) in the sense of [8], with structure bundle

(2)
sc T X = 1=x b T X;

this is discussed in x2. The basic approach taken here and examined in some generality in [8] is that the boundary-bration structure, in this case just Vsc(X);

---

should be thought of as a geometry. This approach is based on the development of a calculus of pseudodierential operators, appropriate to the context and coming from the geometry. This calculus can then be applied, much as the usual calculus of pseudodierential operators on a compact manifold without boundary can be applied, to give regularity, and in particular propagation, results. Here the ‘small calculus’ of scattering pseudodierential operators is discussed and used to prove commutator estimates analogous to those found in scattering theory on Euclidian space. In particular we give a variant of Mourre’s estimate ([11]) in this setting. For the half-sphere, S n +; this calculus reduces to one of the standard versions of the global pseudodierential calculus on R n ; via stereographic projection. In fact three examples of boundary-bration structures occur here; they can be recognized by the elliptic operators associated to each. Let x 0 be a coordinate dening the boundary (which is ‘at innity’) and let y = (y1; : : :; yn 1) be tangential coordinates. Then, with Dx= i@=@x and Dy= i@=@y; typical (invertible) elliptic operators are

(xDx) 2 + jDyj2 + 1 b(=boundary)-calculus

(3) (x2Dx)
2 + jDyj2 + 1 c(=cusp)-calculus

(x2Dx) 2 + jxDyj2 + 1 sc(=scattering)-calculus.

Although the cusp calculus is not discussed in detail here, it would be natural to do so since its use makes the regularity results of x11 more precise. Whereas the scattering calculus is tempered, in the sense that it is locally contained in the Weyl calculus of Hormander [5], this is not the case for either the boundary or cusp calculi. The material below falls naturally into three parts, the contents of which are described in more detail below. In xx1-7 the quantization of the Lie algebra of vector elds associated to the metric (1) is explained. The central sections, xx8- 16 contain the main analytic results, concerning the behaviour of the limit of the resolvent of the Laplacian on the spectrum and leading in particular to the denition of the scattering operator. In the third part, consisting of the appendices, the direct and intrinsic approach to the quantization is outlined. The properties of the scattering operator in this generality remain to be investi- gated. In the Euclidian context, the scattering operator (at xed energy) as dened in x15 is of the form R + A; where R is the anitpodal reection of the sphere and A is a smoothing operator. In the general case of a scattering metric the appropriate generalization is expected to be:

Conjecture. The scattering operator associated to a scattering metric is a Fourier integral operator with canonical relation the geodesic ow, at time; of the boundary metric.

---

This can be construed as the statement that, for a metric (1), innity always has
width :
Other topics which remain to be treated include:

\pi

Other topics which remain to be treated include:
a) The behaviour of the resolvent near = 0: This is considerably more complicated

a) The behaviour of the resolvent near = 0: This is considerably more complicated
than in the Euclidian setting since it is inuenced strongly by the eigenvalues of
the induced Laplacian on @X:
b) The asymptotic behaviour of the resolvent kernel.

\lambda=0

\partial X.

b) The asymptotic behaviour of the resolvent kernel.
c) The derivation of a trace formula.

c) The derivation of a trace formula.
The central result proved below, as Proposition 12, is that the

The central result proved below, as Proposition 12, is that the-outgoing solution
2
to ()u = f; where f 2 C1(X) vanishes with all its derivatives at @X and
0 6= 2 R; has a complete asymptotic expansion with leading term

(\varDelta-\lambda^{2})u=f.

f\in{\mathcal{C}}^{\infty}(X)

\partial X

0\neq\lambda\in\mathbb{R}

u\sim e^{i\lambda/x}a(\theta)x^{\frac{1}{2}(n-1)}+O(x^{\frac{1}{2}(n+1)}),\ a\in\mathcal{C}^{\infty}(\partial X).

(4)

This result, well known in the Euclidian setting, can be viewed as either a strong
form of the Sommerfeld radiation condition or a weak form of b) above. The space
of square-integrable functions with respect to the metric volume form is written here
t 1 t 1
L2sc(X): Then u 2 x L2sc(X) for t < : Moreover if u 2 x L2sc(X) for any t
2 2
1
then a 0 and u vanishes rapidly at @X: The critical exponent t = is seen to
2
arise from the commutator formula in the calculus of scattering pseudodierential
operators.
The structure of scattering dierential operators is discussed in x2, after it is

u\in x^{t}L_{\mathrm{s c}}^{2}(X)

L_{\mathrm{s c}}^{2}(X)

u\in x^{t}L_{\mathrm{s c}}^{2}(X)

t<-{\frac{1}{2}}

t\geq-{\frac{1}{2}}

a\equiv0

t=-{\frac{1}{2}}

The structure of scattering dierential operators is discussed in x2, after it is
n
shown in x1 that stereographic projection, i.e. radial compactication, of R converts the translation invariance to such a structure. The properties of the Laplacian,
acting on forms, associated to a metric (1), are examined in x3. The calculus of
pseudodierential operators obtained by quantization of the structure algebra is
n
introduced in x4 by reduction to R and many of its properties are described in x5;
although full proof are not given. Further discussion is relegated to Appendix B.
In x6 the properties of the calculus are used to show that the resolvent family for
the Laplacian of (1) is holomorphic in C n [0; 1) with values in the calculus. The
wavefront set associated to the scattering calculus, and a uniform version of it, is
investigated in x7; this language is used as a convenient way to state microlocal
estimates.
The rst such estimates, reducing to Hormander’s propagation theorem for op-

\mathbb{R}^{n}

\S4

\mathbb{R}^{n}

\mathbb{C}\setminus[0,\infty)

The rst such estimates, reducing to Hormander’s propagation theorem for operators of real-principal type, are given in x8. The more subtle estimates, again
proved by the positive-commutator method, around the radial surfaces for the op-
2
erator; are given in x9. These are the main estimates used in the subsequent
analysis and amount to a version in this context of Mourre’s estimate for the N -
body problem. In x10 these basic estimates, together with a unique continuation
theorem, or Aronszajn-Cordes type, proved by Hormander ([6]), show the absence
of L2 eigenfunctions for the Laplacian. Various forms of the Sommerfeld radiation
condition are discussed in x11 and the asymptotic expansion of-outgoing solutions

\varDelta-\lambda^{2}

L^{2} is deduced in x12. The boundary pairing for asymptotic data in x13 is used in x14
to prove the limiting absorption principle, i.e. to examine the limit of the resolvent
as the parameter approaches the spectrum. Finally in x15 these results are used
to dene the scattering operator for the Laplacian. In x16 the minor modications
needed to treat long-range potentials are described.
The discussion below is intended to provide a bridge between the traditional

The discussion below is intended to provide a bridge between the traditional
methods of Euclidian scattering theory, which depends ultimately on the explicit
inversion of the Euclidian Laplacian, and the more geometric problems encountered
in the analysis of the Laplacian on complete Riemannian manifolds with uniform
degeneracy at innity, as typied by a metric singular at the boundary of a compact
manifold with boundary. Indeed these scattering metrics form just such a class, but
there are others of interest. Although all the results proved here are well known
in the Euclidian setting we give proofs in this wider context. It is anticipated that
the methods used here can be further generalized to give a unied treatment of the
N -body problem and classes of singular metrics on manifolds with corners. For a
recent discussion of the N-body problem see [13].

Section 1: Stereographic projection.

Consider the map

(1.1)

\begin{aligned}{\operatorname{S P}\colon\mathbb{R}^{n}\ni z\longmapsto\left(\frac{1}{(1+|z|^{2})^{\frac{1}{2}}},\frac{z}{(1+|z|^{2})^{\frac{1}{2}}}\right)\in\mathbb{S}_{+}^{n}}\\ {\mathbb{S}_{+}^{n}=\{t=(t_{0},\dots,t_{n})\in\mathbb{R}^{n+1};t_{0}\geq0,\ |t|=1\}.}\\ \end{aligned}

n n
This is clearly an isomorphism onto the interior of S+; so it compacties R : We
21
call this the radial compactication. Indeed the function t0 = (1 + jzj)2is a
n
dening function for the boundary of S+; hence so is x = 1=jzj; which is dened in
n
t0 < 1: If we identify the collar neighbourhood f0 t0 < 1g S+of the boundary
n n 1
of S+with [0; 1) S by

\mathbb{S}_{+}^{n}

\mathbb{R}^{n}

t_{0}\,=\,(1+|z|^{2})^{-\frac{1}{2}}

\mathbb{S}_{+}^{n}

t_{0}<1

:x=1/|z

\{0\leq t_{0}<1\}\subset\mathbb{S}_{+}^{n}

\mathbb{S}_{+}^{n}

[0,\infty)\times\mathbb{S}^{n-1}

t\longmapsto\left(\frac{t_{0}}{\sqrt{1-t_{0}^{2}}},\frac{t^{\prime}}{\sqrt{1-t_{0}^{2}}}\right)=(x,\omega),\ t^{\prime}=(t_{1},\ldots,t_{n})

the Euclidian metric becomes

|d z|^{2}=d r^{2}+r^{2}d\omega^{2}=\frac{d x^{2}}{x^{4}}+\frac{|d\omega|^{2}}{x^{2}},\ r=\frac{1}{x},

(1.2)

where jd!j2 is the standard metric on the sphere. Thus under the radial compactin
cation of R the Euclidian metric is transformed to a scattering metric, as in (1),
n
on S+:

|d\omega|^{2}

\mathbb{R}^{n}

\mathbb{S}_{+}^{n} n
Lemma 1. The group of ane-linear transformations of R lifts under SP to a
n
group of global dieomorphisms of S+; the linear vector elds lift to span, over
n n
C1(S+); the space Vb(S+) of all smooth vector elds tangent to the boundary and
n n n n
the constant vector elds on R lift to span, over C1(S+); Vsc(S+) = t0Vb(S+):

\mathbb{R}^{n}

\mathrm{S{}}\mathrm{{P}}

\mathbb{S}_{+}^{n}

{\mathcal{C}}^{\infty}(\mathbb{S}_{+}^{n})

\mathcal{V}_{\mathrm{b}}(\mathbb{S}_{+}^{n})

\mathbb{R}^{n}

\mathcal{C}^{\infty}(\mathbb{S}_{+}^{n}),\mathcal{V}_{\mathrm{s c}}(\mathbb{S}_{+}^{n})=t_{0}\mathcal{V}_{\mathrm{b}}(\mathbb{S}_{+}^{n})

Proof: The group of ane-linear transformations is the semi-direct product of
Gl(n; R) and the translation group, so it suces to show that both of these lift to
groups of dieomorphisms. Exponentiation of linear vector elds gives a neighbourhood of the identity in Gl(n; R) and this, together with the coordinate reections,
generates the whole group; the reections obviously lift to global dieomorphisms.
Similarly translations are just exponentials of constant vector elds so it suces to
prove the second part of the lemma.
Consider the basis z @=@z of the linear vector elds. These are invariant under

\mathrm{G l}(n,\mathbb{R})

\ {mathrm G l l}(n,\mathbb{R})

Consider the basis zi@=@zjof the linear vector elds. These are invariant under
n 1
radial scaling, so when written in polar coordinates x = r!; ! 2 S they take
the form

z_{i}\partial/\partial z_{j}

x=r\omega,\,\omega\in\mathbb{S}^{n-1}

(1.3)

z_{i}\frac{\partial}{\partial z_{j}}=a_{i j}(\omega)r\frac{\partial}{\partial r}+V_{i j}

n 1 n 1
where aij2 C1(S) and Vij2 V (S) is a smooth vector eld on the sphere.
Thus under the radial inversion, x = 1=jzj; we nd

a_{i j}\in\mathcal{C}^{\infty}(\mathbb{S}^{n-1})

V_{i j}\in\mathcal{V}(\mathbb{S}^{n-1})

x=1/|z|

\mathrm{S P}_{*}(z_{i}{\frac{\partial}{\partial z_{j}}})=-a_{i j}x{\frac{\partial}{\partial x}}+V_{i j}

n
is a smooth vector eld on S+and is tangent to the boundary. Furthermore these
span all the vector elds tangent to the boundary, a basis for which is given by
x@=@x; which is the lift of z @=@z; and the smooth vector elds on the sphere.
Similarly the constant vector elds, written in polar coordinates, take the form

\mathbb{S}_{+}^{n}

-x\partial/\partial x

z\cdot\partial/\partial z

Similarly the constant vector elds, written in polar coordinates, take the form

\frac{\partial}{\partial x_{j}}=b_{j}(\omega)\frac{\partial}{\partial r}+\frac{1}{r}W_{j}

where Wjis a smooth vector eld on the sphere. Under the radial inversion this
gives
@ @

W_{j}

\mathrm{S P}_{*}(\frac{\partial}{\partial x_{j}})=x(-b_{j}(\omega)x\frac{\partial}{\partial x}+W_{j}).

n n
Clearly these are elements of Vsc(X) = xVb(S+) and span this space over C1(S+):
The fact that the linear transformations lift to be smooth on the radial compact-

{\mathcal{C}}^{\infty}(\mathbb{S}_{+}^{n})

The fact that the linear transformations lift to be smooth on the radial compactication shows that there is a natural radial compactication of any vector space.
Thus if V is a vector space then

\mathcal{V}_{\mathrm{s c}}(X)=x\mathcal{V}_{\mathrm{b}}(\mathbb{S}_{+}^{n})

(1.4)

\ {\\ {\overline{{V}}}}=V\sqcup\big\big(V\setminus\{0\}\big)/\mathbb{R}^{+}\big)\approx\mathbb{S}_{+}^{n} has a natural smooth structure, independent of the basis used to dene it. Furthermore Lemma 1 shows that this also varies smoothly with parameters. In particular
if V! M is a vector bundle over a manifold M then the radial compactication
V is a ball (really a half-sphere) bundle over M with bre Vmat m 2 M; where
Vmis the bre of V:

V\longrightarrow M

\overline{{V}}_{m}

m\in M

V_{m}

Section 2: Structure algebra.

\overline{V{}

Let X be a general compact manifold with boundary and let x 2 C1(X) be a
dening function for the boundary. Consider the space Vsc(X) = xVb(X) of smooth
vector elds which are the product of x and a smooth vector eld on X which is
tangent to the boundary. That is, V 2 Vb(X) if and only if V x 2 xC1(X): If x is
any dening function for the boundary of X then a neighbourhood of the boundary
in X is dieomorphic to the product

x\in{\mathcal{C}}^{\infty}(X)

\mathcal{V}_{\mathrm{s c}}(X)=x\mathcal{V}_{\mathrm{b}}(X)

V\in\mathcal{V}_{\mathrm{b}}(X)

V x\in x\mathcal{C}^{\infty}(X)

(2.1)

\partial X\supset\mathcal{O}\equiv[0,\epsilon)_{x}\times\partial X,\:\epsilon>0.

In terms of any such decomposition Vsc(X) is spanned, over; by x2Dxand xV (@X)
where V (@X) is the space of all smooth vector elds on @X:
We shall denote by Di (X) the ‘enveloping algebra’ of V (X); meaning the

\mathcal{V}_{\mathrm{s c}}(X)

x^{2}D_{x}

x\mathcal{V}(\partial X)

\mathcal{V}(\partial X)

\partial X

We shall denote by Disc(X) the ‘enveloping algebra’ of Vsc(X); meaning the
ring of operators on C1(X) generated by Vsc(X) and C1(X): As is shown below
in this case the Laplacian of a scattering metric, acting on functions, is an element
of Di2sc(X); i.e. can be written everywhere locally in the form
X X

\mathrm{D i f f}{}_{\mathrm{s c}}^{*}(X)

\mathcal{V}_{\mathrm{s c}}(X)

{\mathcal{C}}^{\infty}(X)

\mathcal{V}_{\mathrm{s c}}(X)

{\mathcal{C}}^{\infty}(X)

\operatorname{D i f f}_{\operatorname{s c}}^{2}(X)

(2.2)

\varDelta=\sum_{j,k}a^{j k}V_{j}V_{k}+\sum_{j}b^{j}V_{j}

where the Vjform a local basis of Vsc(X) and the coecients are smooth. In fact
jk
a is the dual metric expressed with respect to this basis, so is positive denite. To
examine the structure of this operator in detail, especially near the boundary, we
shall consider two maps from Disc(X): The rst is the symbol map, the second is
the normal homomorphism. We subsequently combine them into a ‘joint symbol.’
The symbol map is simply the principal part of the operator, its existence depends

V_{j}

\mathcal{V}_{\mathrm{s c}}(X)

a^{j k}

{\bar{\mathrm{D i f}}}_{\mathrm{s c}}^{*}(X)

The symbol map is simply the principal part of the operator, its existence depends
on the Lie algebra structure. On Vsc(X)

\mathcal{V}_{\mathrm{s c}}(X)

(2.3)

\sigma_{\operatorname{s c},1}\colon\mathcal{V}_{\operatorname{s c}}(X)\longrightarrow\mathcal{C}^{\infty}(X;{}^{\operatorname{s c}}T^{*}X),\ \sigma_{\operatorname{s c},1}(V)=i V

sc
is dened by the identication of a vector eld as a section of T X; with a linear
map on the bres of the dual bundle. This extends multiplicatively to dene the
symbol on dierential operators of order m :

^\\\mathrm{}{s c}T X.

\sigma_{\mathrm{s c},m}\colon\mathrm{D i f f}_{\mathrm{s c}}^{m}(X)\longrightarrow P^{[m]}\left(^\\\{{\mathrm{s c}}}T^{*}X\right)

sc
with the symbol a homogeneous polynomial of degree m on the bres of T X:
The symbol map gives a short exact sequence:

^{\ \mathrm{s c}}T^{*}X

(2.5)

0\longrightarrow\operatorname{D i f f}_{\mathrm{s c}}^{m-1}(X)\longrightarrow\operatorname{D i f f}_{\mathrm{s c}}^{m}(X)\overset{\sigma_{\mathrm{s c},m}}{\longrightarrow}P^{[m]}(\overset{\mathrm{s c}}{T^{*}X})\longrightarrow0.

---

The second map arises by freezing the coecients at a boundary point. Since
Vb(X) is a Lie algebra with Vb(X) x xC1(X);

\mathcal{V}_{\mathrm{b}}(X)

\mathcal{V}_{\mathrm{b}}(X)\cdot x\subset x\mathcal{C}^{\infty}(X)

(2.6)

[\mathcal{V}_{\operatorname{c c}}(X),\mathcal{V}_{\operatorname{s c}}(X)]=[x\mathcal{V}_{\operatorname{b}}(X),\:x\mathcal{V}_{\operatorname{b}}(X)]\subset x^{2}\mathcal{V}_{\operatorname{b}}(X)=x\mathcal{V}_{\operatorname{s s c}}(X).

Thus the evaluation map

(2.7)

N_{\mathrm{s c},p}:\mathcal{V}_{\mathrm{s c}}(X)\longrightarrow^{\mathfrak{s c}}T_{p}X,\,p\in\partial X,

is a Lie algebra homomorphism into a commutative algebra. With the corresponding restriction operation on functions, C1(X) 3 f 7! f (p) 2 C; for p 2 @X; thus
extends to dene the normal homomorphism at p :

{\mathcal{C}}^{\infty}(X)\ni f\longmapsto f(p)\in\mathbb{C},

p\in\partial X

(2.8)

N_{\operatorname{s c},p}\colon\operatorname{D i f f_{s c}^{\prime\prime}}(X)\longrightarrow\operatorname{D i f f_{I}^{\prime\prime\ }}(^{\operatorname{s c}}T_{p}X)

where the range space consists of the translation-invariant (i.e. constant coecient)
sc
dierential operators on the vector space TpX: For a vector bundle, U; we shall
m
denote by DiI(U) the space of such translation-invariant dierential operators on
the bres varying smoothly with the base point. Again this leads to a short exact
sequence

^{\mathrm{s c}}T_{p}X

^\mathrm{a}

U,

\operatorname{D i f f}_{\mathrm{I}}^{m}(U)

(2.9)

0\longrightarrow x\operatorname{D i f f}_{\mathrm{s c}}^{m}(X)\longrightarrow\operatorname{D i f f}_{\mathrm{s c}}^{m}(X)\longrightarrow\operatorname{D i f f}_{\mathbb{I}}^{m}(^{\mathrm{s c}}T X)\longrightarrow0.

A constant coecient dierential operator acting on functions on a vector space
is reduced to multiplication by a polynomial by the invariant Fourier transform
(to smooth densities on the dual space). Thus the normal operator can also be
reinterpreted as a map to polynomials:

(2.10)

\widehat{N}_{\mathrm{s c},p}\colon\mathrm{D i f f}_{\mathrm{s c}}^{m}(X)\longrightarrow P^{m}(^{\mathrm{s c}}T_{p}^{*}X),\ p\in\partial X.

The range here is the space of all, not just the homogeneous, polynomials of degree
mb
m: For P 2 Disc(X); Nsc;p(P) will be called the normal symbol of P at p:
It is important to understand the precise relationship between the symbols (P)

P\in\operatorname{D i f f}_{\mathrm{s c}}^{m}(X),\,\widehat{N}_{\mathrm{s c},p}(P)

sc sc;p
It is important to understand the precise relationship between the symbolssc;m(P)
and Nb (P): In fact the only relationship in general is the obvious one that the
sc;p
leading part of the normal symbol is the restriction of the symbol to the boundary:

\sigma_{\mathrm{s c},m}(P)

\widehat{N}_{\mathrm{s c},p}(P)

\widehat{N}_{\mathrm{s c},p}\big(P\big)-\sigma_{\mathrm{s c},m}\big(P\big)\in P^{m-1}\big(^{\mathrm{s c}}T_{p}^{*}X\big),\;p\in\partial X.

(2.11)

We shall write j (P) = ( (P); Nb (P)) for the joint symbol which takes
sc;m sc;m sc
values is
(2.12)

j_{\mathrm{s c},m}(P)\,=\,\big(\sigma_{\mathrm{s c},m}(P),\widehat{N}_{\mathrm{s c}}(P)\big)

\widetilde{\mathrm{s c p}}^{m,0}(X)=\big\{(p,\widehat{N})\in P^{[m]}(\ \ {}^{\ \mathrm{s c}}T^{*}X)\times P^{m}(\ {}^{\ \mathrm{s c}}T_{\partial X}^{*}X);\widehat{N}-p_{|\partial X}\in P^{m-1}(\ {}^{\ \mathrm{}{s c}}T_{\partial X}^{*}X)\big\}.

m
Lemma 2. For any P 2 Disc(X) the symbol and normal symbol are related by
(2.11) and

P\in\operatorname{D i f f}_{\operatorname{s c}}^{m}(X)

(2.13)

0\longrightarrow x\operatorname{D i f f}_{\operatorname{s c}}^{m-1}(X)\longrightarrow\operatorname{D i f f}_{\operatorname{s c}}^{m}(X)\overset{j_{\operatorname{s c},m}}{\longrightarrow}\operatorname{s c}\widetilde{\}^{m,0}(X)\longrightarrow0

is a short exact sequence.

---

Section 3: Scattering Laplacian.

For the Laplacian on functions we shall see below that

(3.1)

\sigma_{\mathrm{s c},2}(\varDelta)=|\zeta|^{2}\ mathrm{~a t~}\zeta\in{}^{\mathrm{s c}}T_{p}^{*}X,\ p\in X

is the metric function and

(3.2)

N_{\mathrm{s c},p}(\varDelta)=\varDelta_{p},\;p\in\partial X

^\\\mathrm{{s}}\_T{T}{X\}

sc
is just the at Laplacian on TpX: Thus, for the Laplacian, (2.11) holds in the
strong sense that Nb () = (); which leads to unfortunate confusion!
sc;p sc;2 @X
In fact the special form of the metric (1), as compared to a general bre metric on
sc
T X; allows (3.2) to be rened considerably. For the enveloping algebra Dib(X)
of the Lie algebra Vb(X) there are maps, discussed in [7], similar to those just
described:

\widehat{N}_{\mathrm{s c},p}(\varDelta)=\sigma_{\mathrm{s c},2}(\varDelta)\mid_{\partial X}

^\mathrm{s c}T X

\operatorname{D i f f}_{\mathrm{b}}^{*}(X)

\mathcal{V}_{\mathrm{b}}(X)

(3.3)

\begin{aligned}{\sigma_{\operatorname{b},m}}&{{}\colon\operatorname{D i f f}_{\operatorname{b}}^{m}(X)\longrightarrow P^{[m]}(^{\operatorname{b}}T^{*}X)}\\ {I}&{{}\colon\operatorname{D i f f}_{\operatorname{b}}^{m}(X)\longrightarrow\operatorname{D i f f}_{\operatorname{b},\operatorname{I}}^{m}(\overline{{N^{+}}}X).}\\ \end{aligned}

Here N+X is the radially compactied inward-pointing normal bundle to the boundm +
ary of X; this is a closed interval bundle over @X and Dib,I(N X) is the subspace
m + +
of Dib(N X) consisting of the operators invariant under the natural R-action
on N+X:

\overline{{N+X}}

\partial X

\mathrm{i f f}_{\mathrm{b,I}}^{m}(\overline{{N^{+}X}})

\mathrm{D i f f}_{\mathrm{b}}^{m}(\overline{{N^{+}}}X)

\mathbb{R}^{+}

\overline{{N+X}}

Lemma 3. For the Laplacian of a metric (1), acting on functions,

(3.4)

\varDelta=x Q x,\ Q\in\operatorname{D i f f}_{\operatorname{h}}^{2}(X),\ I(Q)=(x D_{x})^{2}+i n x D_{x}-(n-1)+\varDelta_{0}

where0is the Laplacian on @X of the metric h @X and dx is used to trivialize
the normal bundle to @X:

\Delta_{0}

\ \ \ partial X X

Proof: Choose local coordinates near any point of the boundary, with x as the
normal variable and y as tangential variables. To emphasize the similarity to the
Euclidian case near, but not at, the boundary consider the local coordinates r = 1=x
2
and y in terms of which the metric is of the form dr2 + r2h(x; y; dy; r dr): In
any coordinates the Laplacian can be written

r=1/x

d r^{2}+r^{2}h(x,y,d y,-r^{-2}d r)

(3.5)

\varDelta=\sum_{j,k=0}^{n}\frac{1}{\sqrt{g}}D_{j}\ g^{i k}\sqrt{g}D_{k}

where g is the determinant of the metric gjk: Applying this with r = z0; yj= zj;
the metric components satisfy

g_{j k}

r=z_{0},\,y_{j}=z_{j}

(3.6)

\begin{aligned}{}&{{}g_{00}=1+O(r^{-2}),\ g_{0j}=O(1),\ g_{i j}=r^{2}(\overline{{h}}_{i j}+O(r^{-1}))}\\ {}&{{}g^{00}=1+O(r^{-2}),\ g^{0j}=O(r^{-2})\ \mathrm}a n\ mathrm{g^{{i j}}=r^{-2}(\overline{{h}}^{i j i}+O(r^{-1}))}\\ \end{aligned} where h is the induced metric on the boundary.
It follows that the cross terms, with j = 0 and k 6= 0 or j 6= 0 and k = 0 vanish as

It follows that the cross terms, with j = 0 and k 6= 0 or j 6= 0 and k = 0 vanish as
x3 when expressed in terms of x@xand @y: Thus the computation is reduced to the
n
case where h does not depend on dx: Exactly as for the Laplacian on R expressed
in terms of polar coordinates it follows that

\overline{{h}}

j=0

j\neq0

k\neq0

x^{3}

x\partial_{x}

\partial_{y}

\mathbb{R}^{n}

(3.7)

\varDelta=D_{r}^{2}-i\frac{n-1}{r}D_{r}+r^{-2}\varDelta_{0}+x^{3}\operatorname{D i f f}_{\operatorname{b}}^{2}(X).

Reverting to the coordinate x = 1=r

x=1/r

\varDelta=(x^{2}D_{x})^{2}+i(n-1)x^{3}D_{x}+\ x x^{2}\varDelta_{0}+\ x^{3}\operatorname{D i f f}_{\operatorname{b}}^{2}(X)

and commuting one factor of x to the right gives (3.4).

For any m

(3.8)

x^{m}\operatorname{D i f f}_{\operatorname{b}}^{m}(X)\subset\operatorname{D i f f}_{\operatorname{s c}}^{m}(X)

m m
and the normal operator of x Q; for Q 2 Dib(X); is easily computed from either
the indicial operator of Q or the symbol of Q at the boundary:

x^{m}Q

Q\in\operatorname{D i f f}_{\operatorname{b}}^{m}(X)

Q

(3.9)

\widehat{N}_{\mathrm{s c}}(x^{m}Q)=x^{m}\sigma_{b,m}(I(Q)),

whereb;m(I (Q)) is interpreted as a homogeneous polynomial of degree m on the
b sc
bres of T@XX which becomes a homogeneous polynomial of degree m on T@XX
m m
after multiplication by x : In particular the normal operator of x Q is always
m
homogeneous of degree m; which is not the case for a general element of Disc(X):
It is convenient below to have a special type of extension of the boundary Lapla-

\sigma_{b,m}(I(Q))

{\mathrm{b}}T_{\partial X}^{*}X

^{\mathrm{s c}}T_{\partial X}^{*}X

x^{m}

x^{m}Q

\operatorname{D i f f}_{\operatorname{s c}}^{m}(X)

sc
It is convenient below to have a special type of extension of the boundary Laplacian to an operator on X: Such a possibility arises because the metric (1) forces a
choice of boundary dening function, x; up to O(x2):
Let V (X) V (X) denote the Lie algebra of vector elds with the property

Let Vc(X) Vb(X) denote the Lie algebra of vector elds with the property

O(x^{2})

\mathcal{V}_{\mathrm{c}}(X)\subset\mathcal{V}_{\mathrm{b}}(X)

(3.10)

V\in\mathcal{V}_{\operatorname{c}}(X)\Longleftrightarrow V\in\mathcal{V}_{\operatorname{b}}(X){\mathrm{~a n d~}}V x=0(x^{2}).

In terms of a product decomposition (2.1), Vc(X) is spanned by x2Dxand V (@X);
it depends on the choice of x: Any W 2 V (@X) can be extended to Wf 2 V (X): Let
c
Dic(X) be the enveloping algebra of Vc(X): Using (2.1) to extend the boundary
Laplacian to act on the second factor, and cutting o away from the boundary gives
an extension

\mathcal{V}_{\mathrm{c}}(X)

\mathcal{V}(\partial X)

W\in\mathcal{V}(\partial X)

\operatorname{D i f f}_{\operatorname{c}}^{*}(X)

\tilde{W}\in\mathcal{V}_{\mathrm{c}}(X)

\mathcal{V}_{\mathrm{c}}(X)

(3.11)

\widetilde{\varDelta}_{0}\in\operatorname{D i f f}_{\mathrm{c}}^{2}(X),\;\widetilde{\varDelta}_{0}u\restriction_{\partial X}=\varDelta_{0}(u\restriction_{\partial X}).

---

The fact that g00 = 1 + O(x2) in (3.6) shows that, in terms of (2.1), Q = I (Q) + xQ0 where I (Q0) has no term a(xDx) 2 : Thus xQ0 2 Di2c(X); so together with (3.4) this implies

(3.12) = xI (Q)x + G with G 2 x Di2sc(X) \ x2 Di2c(X):

Notice that (3.4) shows that G 2 x3 Di3b(X): We interpret (3.12) as meaning that the metric (1) is ‘short range.’ To see the relationship of (3.12) to more traditional notions of short-range, consider the oper- ator, + V; obtained by the addition of a potential V 2 C1(X): If V@X6= 0 then the addition of V completely disrupts (3.4), since it even changes the normal sym- bol. If V@X0; V = xV 0 ; then the addition of V still changes (3.4) substantially but the rst part of (3.12) still holds:

(3.13) + V = xI (Q)x + xG0; G0 2 Di2sc(X); V long-range.

If on the other hand V = x2V 00 then (3.4) is preserved in the sense that

(3.14) + V = x(Q + V 00 )x = xI (Q)x + G; G as in (3.12);

in this case it is reasonable to say that such a potential is short-range. The general case could be described as ‘very-long-range’. For the proof of global regularity below it is important to examine the commu- tator of e0 and :

Lemma 4. If e0 2 Di2c(X) is an extension of the boundary Laplacian into the enveloping algebra of Vc(X) then

(3.15) [; e0] 2 x3 Di3b(X) \ x2 Di3c(X) Di3sc(X):

If V 2 xC1(X) is long-range then

(3.16) [ + V; e0] 2 x2 Di3c(X) + x Di1c(X) Di3sc(X):

If V 2 x2C1(X) is short-range then

(3.17) [ + V; e0] 2 x2 Di3c(X) Di3sc(X):

Proof: Since e0 2 Di2c(X); the commutator [ e0; x] 2 x2 Di1c(X) x2 Di1b(X): From Lemma 3 the commutator can be written

(3.18) [; e0] = xQ[x; e0] + x[Q; e0]x + [x; e0]Qx the rst and the last term of which are therefore in x3 Di3(X): The fact that e0
b
restricts to the boundary to be0and Q is given by (3.4) shows that the middle
term in (3.18) is also in x3 Di3b(X): Thus [; e0] x3 Di3b(X):
The remainder of (3.15) follows from (3.12). Similarly (3.16) and (3.17) follow

x^{3}\operatorname{D i f f}_{\operatorname{b}}^{3}(X)

\widetilde{\Delta}_{0}

\var\Delta_{0}

Q

x^{3}\ \ {mathrm D i f}_{\mathrm{b}}^{3}(X)

[\varDelta,\widetilde{\varDelta}_{0}]\subset x^{3}\operatorname{D i f f}_{\mathrm{b}}^{3}(X)

b b
The remainder of (3.15) follows from (3.12). Similarly (3.16) and (3.17) follow
from the trivial observation that [ e0; C1(X)] Di1c(X):

[\tilde{\varDelta}_{0},\mathcal{C}^{\infty}(X)]\subset\mathrm{D i f f}_{\mathrm{c}}^{1}(X)

Although we shall mainly consider the Laplacian acting on functions it is hardly
any more trouble to treat the case of the Laplacian on forms, which is again short
sc
range. Following the principle that T X represents the geometry of the problem,
k
we shall replace the usual form bundles, (X); by the corresponding ‘scattering’
form bundles

^\mathrm{s c}T X

\Lambda^{k}(X)

(3.19)

^{\mathrm{s c}}\Lambda^{k}X=x^{-k}\,.^{\mathrm{b}}\Lambda^{k}X.

sc k k
Thus u 2 C1(X; X) means that u is a smooth section of X over the interior
of X and that in any coordinates near the boundary, x; y1; yn 1where x locally
denes the boundary,

u\in\mathcal{C}^{\infty}(X;{}^{\mathrm{s c}}\Lambda^{k}X)

u

A^{k}X

x,\:y_{1},\:y_{n-1}

(3.20)

u=\sum_{|\alpha|=k-1}a_{\alpha}(x,y)\frac{d x}{x^{2}}\wedge\frac{d y^{\alpha}}{x^{k-1}}+\sum_{|\beta|=k}b_{\beta}(x,y)\frac{d y^{\beta}}{x^{k}}

with the coecients smooth up to x = 0:
m
The space of operators Di (X) is a left C1

x=0

m
The space of operators Disc(X) is a left C1(X)-module, so the corresponding
m
operators Disc(X; E; F) from sections of one bundle, E; to sections of another
bundle, F; can be dened as

\operatorname{D i f f}_{\operatorname{s c}}^{m}(X)

{\mathcal{C}}^{\infty}(X)

\mathrm{D i f f}_{\mathrm{s c}}^{m}(X;E,F)

E,

(3.21)

\operatorname{D i f f}_{\mathrm{s c}}^{\mathrm{r n}}(X;E,F)=\mathcal{C}^{\infty}(X;\operatorname{H o m}(E,F))\otimes_{\mathcal{C}^{\infty}(X)}\operatorname{D i f f}_{\mathrm{s c}}^{\mathrm{r n}}(X).

m
This just means that P 2 Disc(X; E; F) is a local operator, P : C1(X; E)!
C1(X; F) which is such that if eiis a local basis for E and fjis a local basis for F
m
over an open set O X and K b O is compact there exist elements Pij2 Disc(X)
such that

P\in\operatorname{D i f f}_{\mathrm{s c}}^{m}(X;E,F)

P\colon{\mathcal{C}}^{\infty}(X;E)\longrightarrow

{\mathcal{C}}^{\infty}(X;F)

e_{i}

f_{j}

O\subset X

K\Subsetset

P_{i j}\in\operatorname{D i f f}_{\operatorname{s c}}^{m}(X)

P(\phi e_{i})=\sum_{j}(P_{i j}\phi)f_{j},\ \forall\ \phi\in\mathcal{C}_{c}^{\infty}(O)\ \mathrm{w i t h}\ \operatorname{s u p p}(\phi)\subset K.

Proposition 1. On any manifold with boundary the exterior dierential exsc k sc k+1
tends from the interior to dene d 2 Di1sc(X;;) and d = xA with
sc k sc k+1
A 2 Di1b(X;;): The adjoint of d with respect to a scattering metric
sc k sc k 1
is an element Di1sc(X;;) for each k and is similarly of the form xB with
sc k sc k 1
B 2 Di1b(X;;):

d\,\in\,\mathrm{D i f f}_{\mathrm{s c}}^{1}(X;{}^{\mathrm{s c}}\ {Lambda}^{k},{}^{\mathrm{s c}}{\Lambda}^{k+1})

A\in\mathrm{D i f f}_{\mathrm{h}}^{1}(X;{}{{\ {sf^{s c}}}\Lambda^{k}},{{{\ ^^{s c}}}\Lambda^{k+1}}{

d\,=\,x A

B\in\operatorname{D i f f}_{\mathsf{h}}^{1}(X;{}^{\mathrm{s c}}\Lambda^{k},{}^{\mathrm{s c}}\Lambda^{k-1})

---

Proof: The statements concerning d follow by explicit computation. Thus, in
terms of the basis given by (3.20)

\begin{aligned}{d(a\frac{d x}{x^{2}}\wedge\frac{d y^{\alpha}}{x^{k-1}})={x left\\-sum{{}}_{j}\frac{\partial a}{\partial y{}__j j}frac{d x}{x^{2}}\wedge\frac{d y_{j}}{x}\wedge\frac{d y^{\alpha}}{x^{k-1}}\right)}}\\ {d(b\frac{d y^{\beta}}{x^{k}})={{x}}\left([x\frac{\partial b}{\partial x}-k b]\frac{d x}{x^{2}}\wedge\frac{d y^{\beta}}{x^{k}}-\sum_{j}{{x}}\frac{\partial b}{\partial{_{}y_{j}}}\frac{d y^{\beta}}{x}\wedge\frac{d y^{\beta}}{x^{k}}\right)}\\ \end{aligned}

(3.22)

sc k sc k+1
from which it follows that d = xA with A 2 Di1b(X;;):
n 1
The Riemannian measure is of the form x; with a smooth non-vanishing

d=x A

A\in\mathrm{D i f f}_{\mathrm{h}}^{1}(X;{}{{\mathrm{s{}}}^{\mathrm{{s c}}}}{{mathrm{{{Alambda}}}}}}{^{{mathrm{{s s}}}}{{\ {\mathrm{{{A}}}}}^{k+1}})

b
n 1
The Riemannian measure is of the form x; with a smooth non-vanishing
measure. From this it follows that the adjoint of d = xA is = A x with A 2
sc k sc k 1 r r
Di1b(X;;): Since x Di1b(X; E; F)x = Di1b(X; E; F) for any vector
bundles the statements about also follow.

x^{-n-1}v

d=x A

\delta=A^{*}x\mathrm\{{~V~}}

A^{*}\;\in

\mathrm{D i f f}_{\mathrm{b}}^{1}(X;\mathit{\ }}^{\mathrm{s c}}\mathit{\Lambda}^{k},\mathit{\ }^{\mathrm{s c}}\mathit{\Lambda}^{k-1})

x^{r}\operatorname{D i f f}_{\mathrm{b}}^{1}(X;\dot{E,F})x^{-r}\ =\operatorname{D i f f}_{\mathrm{b}}^{1}(X;E,F)

\delta

Notice that this result implies that the Laplacian of a scattering metric, acting
on scattering forms, is again short range:

(3.23)

\begin{array}{r}{\varDelta\in\mathrm{D i f f}_{\mathrm{s c}}^{1}(X;{}^{\mathrm{s c}}\varLambda^{k})=x B_{k}x,\ B_{k}\in\mathrm{D i f f}_{\mathrm{b}}^{2}(X;{}^{\mathrm{s c}}\varLambda^{k}).}\end{array}

sc
This is not true if the bundles X are replaced by the ordinary form bundles
X:

\ ^{*}X

Section 4: The scattering calculus dened.

The (small) calculus of scattering pseudodierential operators on a compact manifold with boundary is very closely related to familiar spaces of pseudodierential
n
operators on R; essentially going back to Kohn and Nirenberg [1] and Hormander
[2]. This enables us to give an elementary, if somewhat clumsy, denition. In Appendix B this denition is replaced by one which is more geometric and intrinsic.
This latter denition ts into the general scheme of [8] and so has the advantage
that it can be integrated into other settings.
n
Consider the space of operators on S(R) arising in Hormander’s formulation of

\mathbb{R}^{n}

n
Consider the space of operators on S(R) arising in Hormander’s formulation of
the Weyl calculus [5] for the metric

\mathcal{S}(\mathbb{R}^{n})

{\frac{|d z|^{2}}{1+|z|^{2}}}+{\frac{|d\zeta|^{2}}{1+|\zeta|^{2}}}.

These operators have Schwartz kernels of the (left-reduced) form

(4.1)

A^{\prime}(z,z^{\prime})=\frac{1}{(2\pi)^{n}}\int e^{i(z-z^{\prime})\cdot\zeta}a_{L}(z,\zeta)d\zeta where the amplitude satises the estimates

(4.2)

\left vert D_{z}^{\alpha}D_{\zeta}^{\beta}a_{L}(z,\zeta)\right\vert\leq C_{\alpha\beta}(1+\vert\vert z\vert)^{-l-\vert\alpha\vert}(1+\vert\zeta\vert)^{m-\vert\beta\vert}

l m
the weight function being (1 + jzj) (1 + j j) :
We shall use stereographic projection, (1.1), to transfer these operators to S

(1+|z|)^{-l}(1+|\zeta|)^{m}

n
We shall use stereographic projection, (1.1), to transfer these operators to S+:
Clearly

\mathbb{S}_{\perp}^{n}

(4.3)

\operatorname{S P}^{*}\colon\dot{\mathcal{C}}^{\infty}(\mathbb{S}_{+}^{n})\longrightarrow\mathcal{S}(\mathbb{R}^{n})

T
1 k 1
is a isomorphism, with C_ (X) = x C (X) for any compact manifold with
k
boundary, X; and boundary dening function x:

\dot{\mathcal{C}}^{\infty}(X)\,=\,\bigcap x^{k}\mathcal{C}^{\infty}(X)

X,

m;l n 1 n
Definition 1. The spacescc(S+) consists of those operators A : C_ (S+)!
1 n
C_ (S+) such that if A0 is dened by

x

\Psi_{\mathrm{s c c}}^{m,l}(\mathbb{S}_{+}^{n})

A\colon\dot{\mathcal{C}}^{\infty}(\mathbb{S}_{+}^{n})\xrightarrow\quad

{\dot{\mathcal{C}}}^{\infty}(\mathbb{S}_{+}^{n})

A^{\prime}

(4.4)

\begin{array}{r}{\mathrm{S P}^{*}(A\varphi)=A^{\prime}(\mathrm{S P}^{*}\,\varphi)\quad\forall\;\varphi\in\dot{\mathcal{C}}^{\infty}(\mathbb{S}_{+}^{n})}\end{array}

then A0 is of the form (4.1), (4.2)

A^{\prime}

The subscript ‘scc’ stands for scattering-conormal; these spaces are rened below.
Applied in each factor stereographic projection also gives a compactication

\mathrm{S P}_{2}:\mathbb{R}^{n}\times\mathbb{R}^{n}\longrightarrow\mathbb{S}_{+}^{n}\times\mathbb{S}_{+}^{n}.

n n
LetNand be the lifts to S+S+of dening functions in the two factors; for
example one can take

\rho_{N}

\rho_{\sigma}

\mathbb{S}_{+}^{n}\times\mathbb{S}_{+}^{n}

\operatorname{S P}^{*}\rho_{N}=(1+\vert z\vert^{2})^{-\frac{1}{2}}\operatorname{a n d}\operatorname{S P}^{*}\rho_{\sigma}=(1\ +\vert\zeta\vert^{2})^{-\frac{1}{2}}.

n n
Let Vb(S+S+) be the Lie algebra of smooth vector elds which are tangent to
n n
both boundaries and let Dib(S+S+) be its enveloping algebra. For any l; m 2 R
dene

\mathcal{V}_{\mathrm{b}}(\mathbb{S}_{+}^{n}\times\mathbb{S}_{+}^{n})

\operatorname{D i f f}_{\operatorname{b}}^{*}(\mathbb{S}_{+}^{n}\times\mathbb{S}_{+}^{n})

l,m\in\mathbb{R}

(4.5)

\begin{aligned}{\mathcal{A}^{m,l}(\mathbb{S}_{+}^{n}\times\mathbb{S}_{+}^{n})}&{{}=\big\{u\in\rho_{N}^{l}\rho_{\sigma}^{-m}L^{\infty}(\mathbb{S}_{+}^{n}\times\mathbb{S}_{+}^{n});}\\ {}&{{}\qquad\qquad\qquad\qquad\operatorname{D i f f}_{\operatorname{b}}^{*}(\mathbb{S}_{+}^{n}\times\mathbb{S}_{+}^{n})u\subset\rho_{N}^{l}\rho_{\sigma}^{-m}L^{\infty}(\mathbb{S}_{+}^{n}\times\mathbb{S}_{+}^{n})\big\}.}\\ \end{aligned}

These are the L1-based conormal spaces of multi-order (m; l): In fact, under SP2;
the estimates in (4.5) correspond exactly to those in (4.2) in the obvious sense that

L^{\infty}

(4.6)

\mathrm{S P}_{2}^{*}

(m,l)

a_{L}\ \operatorname{s a t i s s i e s~(4.2)}\Long a_{L}\in\operatorname{S P}_{2}^{*}\mathcal{A}^{m,l}(\mathbb{S}_{+}^{n}\times\mathbb{S}_{+}^{n}).

We then x a (‘classical’) subspace of the scattering-conormal pseudodierential
n
operators on S+by:

\mathbb{S}_{+}^{n} m;l n m;l n
Definition 2. The spacesc(S+)scc(S+) consists of those operators for
which

\Psi_{\mathrm{s c}}^{m,l}(\mathbb{S}_{+}^{n})\subset\Psi_{\mathrm{s c c}}^{m,l}(\mathbb{S}_{+}^{n})

(4.7)

a_{L}\in\mathbb{S P}^{*}\left(\rho_{N}^{l}\rho_{\sigma}^{-m}\mathcal{C}^{\infty}(\mathbb{S}_{+}^{n}\times\mathbb{S}_{+}^{n})\right).

For notational convenience below we shall let ‘sk’ stand for either ‘sc’ or ‘scc’ but
xed throughout a particular discussion.
To transfer this denition to a general compact manifold with boundary we invoke

To transfer this denition to a general compact manifold with boundary we invoke
(but for the moment do not actually use) the coordinate invariance of these spaces.
n n
Thus if F : S+! S+is a dieomorphism then

F\colon\mathbb{S}_{+}^{n}\longrightarrow\mathbb{S}_{+}^{n}

(4.8)

\Psi_{\mathrm{s k}}^{m,l}(\mathbb{S}_{+}^{n})\ni A\longmapsto\left(F^{-1}\right)^{*}\cdot A\cdot F^{*}\in\Psi_{\mathrm{s k}}^{m,l}(\mathbb{S}_{+}^{n})

is an automorphism. This can be checked directly and in any case follows from the
discussion in Appendix B.
1
The Schwartz kernel theorem realizes the kernel of an operator A : C_ (X)!

1
The Schwartz kernel theorem realizes the kernel of an operator A : C_ (X)!
1
C_ (X); for X a compact manifold with boundary, as an (extendible) distribution
which we write as A 2 C1(X2;R) whereR: X2! X is the right projection
and is the density bundle on X: It is easy to see that the ‘residual spaces’

A\colon{\dot{\mathcal{C}}}^{\infty}(X)\longrightarrow{\quad}

{\dot{\mathcal{C}}}^{\infty}(X)

A\in\mathcal{C}^{-\infty}(X^{2};\pi_{R}^{*}\Omega)

\pi_{R}\colon X^{2}\longrightarrow X

(4.9)

\Psi_{\mathrm{s k}}^{-\infty,\infty}(\mathbb{S}_{+}^{n})\equiv\dot{\mathcal{C}}^{\infty}(\mathbb{S}_{+}^{n}\times\mathbb{S}_{+}^{n};\pi_{R}^{*}\Omega)

correspond to smooth kernels vanishing to all orders of both boundaries. In the
general case we simply dene

(4.10)

\Psi_{\mathrm{s k}}^{-\infty,\infty}(X)=\dot{\mathcal{C}}^{\infty}(X^{2};\pi_{R}^{*}\Omega).

To dene the full calculus we use a covering of X by coordinate systems F : O!
n
O0 S+where O X and O0 are relatively open sets and F is a dieomorphism
of manifolds with boundary.

F\colon O\longleftarrow

O^{\prime}\subset\mathbb{S}_{+}^{n}

O\subset X

O^{\prime}

Definition 3. If X is a compact manifold with boundary and m; l 2 R the spaces
m;l 1 1
(X); for sk = sc or scc; consists of those operators A : C_ (X)! C_ (X)
sk
1;1
such that if ’; 2 C1(X) have disjoint supports then ’A  2 (X) and if
sk
n n
F : O! O0 S+is a coordinates patch with ’ 2 C1(X); 2 C1(S+) having
supp(’) O; supp() O0 then

l\in\mathbb{R}

\Psi_{\mathrm{s k}}^{m,l}(X)

\mathrm{s k}\,=\,\mathrm{s c}

A\colon{\dot{\mathcal{C}}}^{\infty}(X)\longrightarrow{\dot{\mathcal{C}}}^{\infty}(X)

\varphi,\,\psi\in{\mathcal{C}}^{\infty}(X)

\varphi A\psi\in\Psi_{\mathrm{s k}}^{-\infty,\infty}(X)

F\colon O\longrightarrow O^{\prime}\subset\mathbb{S}_{+}^{n}

\varphi\in{\mathcal{C}}^{\infty}(X),\,\psi\in{\ddot{\mathcal{C}}}^{\infty}(\mathbb{S}_{+}^{n})

{mathrm s u u p}(\varphi)\subset O{\ ,\mathrm{s u p p}}(\psi)\subset{O^{\prime}}

A_{F,\psi,\varphi}=(F^{-1})^{*}\circ\psi\cdot A\circ F^{*}\circ\varphi\cdot\in\Psi_{\mathrm{s k}}^{m,l}(\mathbb{S}_{+}^{n}).

The properties of the calculus described in the next section can all be deduced
directly from this denition and the results of [5]; alternate more global arguments
n
are outlined in Appendix B. The model case of S+has one particularly useful
property, namely invariance under Fourier transformation.

\mathbb{S}_{+}^{n} n n
Proposition 2. Let F : S(R)! S(R) be the Fourier transform
Z

\mathcal{F}\colon\mathcal{S}(\mathbb{R}^{n})\longrightarrow\mathcal{S}(\mathbb{R}^{n})

(4.11)

\mathcal{F}\varphi(\zeta)=\int e^{-i z\cdot\zeta}\varphi(z)d z

1 n 1 n
and F : C_ (S+)! C_ (S+) be dened by

(4.12)

\overline{{\mathcal{F}}}\colon\dot{\mathcal{C}}^{\infty}(\mathbb{S}_{+}^{n})\longrightarrow\dot{\mathcal{C}}^{\infty}(\mathbb{S}_{+}^{n})

\overline{{\mathcal{F}}}=(\mathrm{S P}^{*})^{-1}\circ\mathcal{F}\circ\mathrm{S P}^{*}

then

(4.13)

\begin{array}{r}{\overline{{\mathcal{F}}}\circ\Psi_{\mathrm{s k}}^{m,l}(\mathbb{S}_{+}^{n})\circ\overline{{\mathcal{F}}}^{-1}=\Psi_{\mathrm{s k}}^{-l,-m}(\mathbb{S}_{+}^{n}).}\end{array}

Proof: The action of the operator in (4.1), (4.2) can be written
Z

(4.14)

A^{\prime}\varphi(z)=\frac{1}{2\pi)^{n}}\int e^{i z\cdot\zeta}a_{L}(z,\zeta)(\mathcal{F}\varphi)(\zeta)d\zeta.

1
Thus if A00 = F A0 F then

A^{\prime\prime}=\mathcal{F}\circ A^{\prime}\circ\mathcal{F}^{-1}

(4.15)

A^{\prime\prime}\psi(z)=\frac{1}{(2\pi)^{2}}\int e^{i(z^{\prime}-z)\cdot\zeta}a_{L}(\zeta,z^{\prime})\psi(z^{\prime})d z^{\prime}d\zeta.

That this can again be written in the form (4.1), (4.2) is just the equivalence of
left- and right-reduced forms for this calculus.

Section 5: Properties of the calculus.

Next various of the properties of the calculus of operators dened above are described. The most important property is that the spaces form a bi-ltered algebra:

(5.1)

\Psi_{\operatorname{s k}}^{m_{1},l_{1}}(X)\circ\Psi_{\operatorname{s k}}^{m_{2},l_{2}}(X)\subset\Psi_{\operatorname{s k}}^{m_{1}+m_{2},l_{1}+l_{2}}(X).

Furthermore they do indeed contain the scattering dierential operators

(5.2)

\mathrm{D i f f}_{\mathrm{s c}}^{m}(X)\subset\Psi_{\mathrm{s c}}^{m,0}(X),\;m\in\mathbb{N}_{0}.

There is also a basic conjugation-invariance under multiplication by powers of a
boundary dening functions x 2 C1(X) :

x\in{\mathcal{C}}^{\infty}(X)

x^{L}\cdot\Psi_{\mathrm{s k}}^{m,l}(X)=\Psi_{\mathrm{s k}}^{m,l}(X)\cdot x^{L}=\Psi_{\mathrm{s c}}^{m,l+L}(X).

As for the standard calculus on a compact manifold without boundary the main
computational tool is the symbol mapping; in this case it has two parts just as it
does for the scattering dierential operators.

---

sc
Figure 1. Boundary faces of T X.

\ mathrm s s c{\overline{{T}}}{}^{*}X

sc
Let T X be the compact manifold with corners of codimension two obtained by
sc
radial compactication of the bres of T X; as discussed in x1. We shall denote
its boundary by

\operatorname{s c}{\overline{{T}}}^{*}

\S1

^{\mathrm{s c}}T^{*}X

(5.4)

C_{\mathrm{s c}}X=\partial(^{\mathrm{s c}}\overline{{T}}^{*}X).

This is a topological but not, in any natural way, a C1 manifold without boundary.
Indeed it consists of two smooth manifolds with boundary

{mathcal{C}}^{\infty}

(5.5)

C_{\mathrm{s c}}X={}^{\mathrm{s c}}S^{*}X\cup{}^{\mathrm{s c}}\overline{{T}}_{\partial X}^{*}X

which meet at their boundaries, with a natural identication.

{{}^{\mathrm{s c}}}S{{}^{*X}}\capcap{{}^{\mathrm{s c}}}{overline{{T}}}_{\partial X}^{*}X={{}^{\mathrm{s c}}}S{{^*}}_{\partial X}{{^{}}X}.

sc
Here SpX is the sphere

{{}^{\mathrm{s c}}}S_{p}^{*}X=({{}^{\mathrm{s c}}}T_{p}^{*}X\backslash0)/{mathbb R^{+}}

{}^{\mathrm{s c}}S_{p}^{*}X

which is the sphere at innity of the radial compactication of the bre. We shall
use the notation

(5.6)

\begin{array}{c}{\mathcal{C}^{\infty}(C_{\operatorname{s c}}X)=\{(u_{\sigma},u_{N})\in\mathcal{C}^{\infty}({^{\operatorname{s c}}S{^*X}})\times\mathcal{C}^{\infty}({^{\operatorname{s c}}\ {{\}{\ }T}}_{\partial X}^{*}X);}\\ {(u_{\sigma})_{!^{\operatorname{s c}}S_{\partial X}^{*}X}=(u_{N})_{!^{\operatorname{s c}}S_{\partial X}^{*}X}\}.}\\ \end{array}

sc
More generally if E is a vector bundle over T X then

\mathrm{s c}{{\overline{{T}}}}{}^{*}X

(5.7)

\begin{array}{r c l}{5.7}&{\mathcal{C}^{\infty}(C_{\operatorname{s c}}X;E)=\{(u_{\sigma},u_{N})\in\mathcal{C}^{\infty}(^{\mathrm{}{s c}}S^{*}X;E)\times\mathcal{C}^{\infty}(^{\mathrm{}{s c}}\overline{{}}T_{\partial X}X;E);}\\ {}&{}&{(u_{\sigma})_{\mathcal{g}\ {}^{\mathrm{}{s c}}S_{\partial X}^{*}X}=(u_{N})_{\mathcal{g}^{\mathrm{}{s c}}S_{\partial X}^{*}X}\}.}\\ \end{array} sc sc
In fact this is well-dened if E and ENare vector bundles over S X and T@XX
sc
respectively, with an identication specied of their restrictions to S@XX: For any
m; l 2 R the space

{mathrm^{s c}}\overline{{T}}_{\partial X}^{*}X

E_{N}

E_{\sigma}

^{\mathrm{s c}}S^{*}X

^{\mathrm{s c}}S_{\partial X}^{*}X

m,l\in\mathbb{R}

(5.8)

\rho_{N}^{l}\rho_{\sigma}^{-m}\mathcal{C}^{\infty}({{}^{\mathrm{s c}}}\overline{{T}}^{*}X)

m;l
is the space of all sections of a trivial bundle, which we shall denote S; over
sc m;l
T X: Directly from the denition, (5.8), the bundles S all have b-connections,
m;l sc
i.e. we can identify V a as a section of S whenever V 2 Vb( T X) is a smooth
m;l
vector eld tangent to both boundaries and a is a smooth section of S :

\ ^{c}{\overline{{T}}}^{*}X

S^{m,l}

S^{m,l}

V a

S^{m,l}

V\in\mathcal{V}_{\mathrm{b}}(^{\mathrm{s c}}\overline{{T}}^{*}X)

S^{m,l}

Proposition 3. For any compact manifold with boundary, X; and any vector
bundles E and F over X the combined symbol map
b

X,

(5.9)

j_{\mathrm{s c},m,l}\big(A\big)=\big(\sigma_{\mathrm{s c},m}\big(A\big),\widehat{N}_{\mathrm{s c}}(A)\big)

gives an exact sequence
(5.10)

(5.10)
0

\begin{aligned}{0\longrightarrow}&{{}\ _{{\operatorname{s c}}}^{m-1,l+1}(X;E,F)\longrightarrow}&{}&{{}\Psi_{{\operatorname{s c}}}^{m,l}(X;E,F)}\\ {}&{{}\overset{j_{{operatorname{s c}},,l}}{\longrightarrow}\ \ &^{m,l}\mathcal{C}^{\infty}(C_{{\operatorname{s c}}}X;S^{m,l}\otimes\operatorname{H o m}_{\partial X}(E,F))\longrightarrow0.}\\ \end{aligned}

There is a similar result for the larger calculus with a more complicated image
space. Extending the denition (4.5) set

(5.11)

\begin{aligned}{\mathcal{A}^{m,l}({}{{}}^{s c}\overline{{T}}^{*}X)=\{u\in\rho_{N}^{l}\rho_{\sigma}^{-m}L^{\infty}}{}^{({}^{s c}\overline{{T}}^{*}X);}\\ {\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \operatorname\ {{i i f f}}_{\ }{{}}^{\ }({}^{s c}\overline{{T}}^{*}X)\subset}&{{}\rho{_{N}^{l}}^{}}\\ \end{aligned}

where nowNis the lift from X of a boundary dening function and denes the
other, bre, boundaries. Let us denote the quotient by
fm;lg m;l sc m 1;l+1 sc

\rho_{N}

(5.12)

\ {\mathcal A^{{\{m,l\}}}}(C_{\mathrm{s c}}X)={\mathcal A^{m m,l}}^{(\mathrm{s c}}\ \ {overline{{{T}}}^{*}X})\big/{\mathcal A^{m-1,l+1}}^{(\mathrm{s c}}{T^{*}}X)

where the notation is justied by the fact that it is at least a sheaf over CscX:
Notice that
sc m;l m;l sc
C1( T X; S) A ( T X)

C_{\mathrm{s c}}X

\mathcal{C}^{\infty}(^{\mathrm{s c}}\overline{{T}}^{*}X;S^{m,l})\subset\mathcal{A}^{m,l}(^{\mathrm{s c}}\overline{{T}}^{*}X)

m;l fm;lg
and that in a natural way C1(CscX; S) A (CscX): Proposition 3 is replaced for the scattering-conormal calculus by a short exact sequence
j

\mathcal{C}^{\infty}(\mathcal{C}_{\mathrm{s c}}X;\mathcal{S}^{m,l})\subset\mathcal{A}^{\{m,l\}}(\mathcal{C}_{\mathrm{s c}}X)

(5.13)

0\longrightarrow\Psi_{\operatorname{s c c}}^{m-1,l+1}(X)\longrightarrow\Psi_{\operatorname{s c c}}^{m,l}(X)\overset{j_{\operatorname{s c},m,l}}{\longrightarrow}\mathcal{A}^{\{m,l\}}\big(C_{\operatorname{s c}}X\big)\longrightarrow0

and similarly for operators on sections of vector bundles.
In both cases the symbol maps are multiplicative:

In both cases the symbol maps are multiplicative:

(5.14)

\begin{aligned}{\overset{\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \

with values in commutative algebras. For use in propagation theorems it is important to have a formula for the (joint) symbol of a commutator. Recall that the joint
sc
symbol is dened on the boundary of T X; the interior of which is canonically
identied with the interior of T X and then:

\mathrm{s c}{{\overline{{T}}}^{*}}X

T^{*}X

---

Proposition 4. The Poisson bracket on T X extends by continuity from the interior of sc T X to dene (5.15) f ; g : C1(CscX; S m1;l1

) C1(CscX; S
m2;l2

)! C1(CscX; S
m1+m2;l1+l2 )

f ; g : A fm1;l1 g (CscX) A fm2;l2g (CscX)! A fm1+m2;l1+l2 g (CscX)

and for any m1; m2; l1; l2 2 R

1 j sc;m1+m2;l1+l2([A; B]) = fjsc;m1;l1(A); jsc;m2;l2(B)g (5.16) i 8 A 2 m sk 1 ;l 1

(X); B 2
m sk 2 ;l 2

(X):
Proof: This follows from the symbol calculus of [5] and the local denition of the scattering calculus. Naturally we want an explicit formula for this bracket, especially near the bound- ary. Let us rst note what we need to compute:

Lemma 5. If a 2 C1( sc T X; S m;l ) the Hamilton vector eld extends from the interior to be of the form

(5.17) Ha= m+1 lN+1 sc Ham;l; sc Ham;l2 Vb( sc T X)

fm ;l g 0 0 sc and for any b 2 A ( T X)

m+1 lN+1 sc fm+m0 1;l+l +1g 0 sc (5.18) fa; bg = Ham;lb 2 A ( T X)

depends on a only through the indicial operator I sc Ham;l2 C1(Csc; b T ( sc T X)):

Note that, for a 2 C1(Csc; b T ( sc T X)); the vector eld sc Ham;lis not well dened, since it depends on the choices of andN: However dierent choices eect the multiplication of sc Ham;lby a positive smooth factor, so this is seldom signicant. In any case the metric (1) xes a choice of andNup to quadratic terms:

21 (5.19) = (1 + j j)2;N= x

so we can regard sc Ham;l2 C1(Csc; b T ( sc T X)) as well dened. We proceed to compute the form of this normalized Hamilton vector eld at a general boundary point in terms of coordinates x; y1; : : :; yn 1where x is a local dening function for the boundary. Let;1; : : :;n 1be the canonically dual coordinates in T X: The singular forms dx=x2; dyj=x give a basis for sc T X locally so ‘canonically dual’ coordinates in sc T X arise as the coecients,;1; : : :;n 1 of the form. Thus the identication of T X and sc T X in x > 0 is just

## (5.20) = x2; = x:

---

m1;l1 fm;l1 g
An element of S; or A; is locally of the form

S^{m_{1},l_{1}}

\mathcal{A}^{\{m,l_{1}\}}

(5.21)

a=x^{l_{1}}\alpha(x,y,\tau,\mu)

l2
with bounded. The Poisson bracket of a and b = x can be written

b=x^{l_{2}}\beta

(5.22)

\textsf{\{{a a,b}\}}=\frac{\partial x^{l_{1}}\alpha}{\partial\xi}\frac{\partial x^{l_{2}}\beta}{\partial x}-\frac{\partial x^{l_{1}}\alpha}{\partial x}\frac{\partial x^{l_{2}}\beta}{\partial\xi}+\sum_{i=1}^{n-1}\left(\frac{\partial x^{l_{1}}\alpha}{\partial\eta_{j}}\frac{\partial x^{l_{2}}\beta}{\partial y_{j}}-\frac{\partial x^{l_{1}}\alpha}{\partial y_{j}}\frac{\partial x^{l_{2}}\beta}{\partial\eta_{j}}\right)

Making the substitution (5.20) reduces this to

(5.23)

\begin{aligned}{x^{l_{1}+l_{2}+1}\big(\frac{\partial\alpha}{\partial\tau}(x\frac{\partial\beta}{\partial x}+}&{{}R_{\mu}\beta+l_{2}\beta)-(x\frac{\partial\alpha}{\partial x}+R_{\mu}\alpha+l_{1}a)\frac{\partial\beta}{\partial\tau}}\\ {}&{{}+\sum_{j=1}^{n-1}(\frac{\partial\alpha}{\partial\eta_{j}}\frac{\partial\beta}{\partial y_{j}}-\frac{\partial\alpha}{\partial y_{j}}\frac{\partial\beta}{\partial\eta_{j}})\big)+O(x^{l_{1}+l_{2}+2})}\\ \end{aligned}

sc
so at least near T@xX we nd

^{\mathrm{s c}}T_{\partial x}^{*}X

\begin{aligned}{^{\mathrm{s c}}H_{a}^{*,l_{1}}=\big(\frac{\partial\alpha}{\partial\tau}(x\frac{\partial}{\partial x}+R_{\mu})-(x\frac{\partial\alpha}{\partial x}+R_{\mu}\alpha+l_{1}\alpha)\frac{\partial}{\partial\tau}}\\ {+\sum_{j+1}^{n-1}(\frac{\partial\alpha}{\partial\eta_{j}}\frac{\partial}{\partial y_{j}}-\frac{\partial\alpha}{\partial y_{j}}\frac{\partial}{\partial\eta_{j}}))}\\ \end{aligned}

(5.24)

when R = @=@ is the-radial vector eld.
l;l sc sc
Then if b = x 2 A ( T X) near T X

R_{\mu}=\mu\cdot\partial/\partial_{\mu}

l2;l2 sc sc
Then if b = x 2 A ( T X) near T@XX

b=x^{l_{2}}\beta\in\mathcal{A}^{*,l_{2}}(^{\mathrm{s c}}\overline{{T}}^{*}X^{*}

^{\mathrm{s c}}T_{\partial X}^{*}X

(5.25)

\left\{a,b\right\}=x^{l_{1}+1\ \mathrm{s c}}H_{a}^{*,l_{1}}b=x^{l_{1}+l_{2}+1}\left(\ \mathrm{s c}H_{a}^{*,l_{1}}\beta+l_{2}\frac{\partial\alpha}{\partial\tau}\beta\right).

sc
Similar formul can easily be obtained near the other boundary faces of T X:
The boundedness of scattering pseudodierential operators on L2-based Sobolev

\mathrm{s c}{{\overline{{T}}}^{*}}X

The boundedness of scattering pseudodierential operators on L2-based Sobolev
spaces also follows from the work of Hormander [5]. Let L2sc(X) be the metric L2
space for a scattering metric
Z

L^{2}\ \mathrm{b a s e}

L_{\mathrm{s c}}^{2}(X)

L^{2}

(5.26)

L_{\mathrm{s c}}^{2}(X)=\{u\in L_{\mathrm{l o c}}^{2}(\overset{\circ}{X});\intop_{X}|u|^{2}d g<\infty\}.

n
For X = S+this is just the image of the Euclidian L2 space under stereographic
projection. For non-negative integers m; and l 2 R set

X=\mathbb{S}_{+}^{n}

L^{2}

l\in\mathbb{R}

H_{\mathrm{s c}}^{m,\ell}(X)=\{u\in\mathcal{C}^{\infty}(X);\,\mathrm{D i f f}_{\mathrm{s c}}^{m}(X)u\,\subset\,x^{l}L_{\mathrm{s c}}^{2}(X)\}

(5.27)

and for general m; l dene

m,l

\begin{array}{r}{H_{\mathrm{s c}}^{m,l}\big(X\big)=\big\{u\in\mathcal{C}^{-\infty}\big(X\big;)\\PsiPsi_{{\mathrmmathrm{s s}}}^{m,-l}\big(X\big)u\subset L_{\mathrm{s c}}^{2}\big(X\big)\big\}.}\end{array}

n m;0 n
For the case of S+; Hsc(S+) is the image under SP of the standard Sobolev space
m n
H (R): Naturally it needs to be checked that these denitions are consistent, that
this is so corresponds to:

\mathbb{S}_{+}^{n},\,H_{\mathrm{s c}}^{m,0}(\mathbb{S}_{+}^{n})

\mathrm{S P}^{*}

H^{m}(\mathbb{R}^{n})

---

Proposition 5. For any m; l; M; L 2 R each A 2 m;l scc(X) denes a continuous linear operator

(5.28) A : Hsc M;L

(X)! Hsc M m;L+l
(X);
if A 2 m;l sc(X) this map is compact if and only if jsc;m;l(A) 0:

In constructive arguments it is very useful to have asymptotic sums:

Lemma 6. If Aj2 sk m j;l

(X); Bj2
m;l sk +j

(X); and Cj2
sk m j;l+j

(X); for
j 2 N0; there exist asymptotic sums A; B; C 2 m;l sk

(X) in the sense that
N X1 A Aj2 m sk N;l

(X)
j=0 N X1 B B 2 m;l+N (5.29) j(X) sk j=0 N X1 C Cj2 m sk N;l+N

(X)
j=0

and the sums are determined uniquely modulo 1 sk ;l

(X); m; sk 1
(X) andsc 1;1
(X)
respectively.

The spaces m;l sk

(X) have natural complete locally convex topologies in which
1;1

(X) is strongly dense. Thus any A 2
m;l

(X) can be approximated by
sc sk Aj2 1 sc ;1

(X) in the topology of
m scc+ ;l(F) for any > 0 and such that Ajis bounded in m;l scc(X) with

(5.30) Aj! A in the strong operator topology for (5.28)

This approximability is closely related to the existence of quantization maps. There is no ‘natural’ quantization map but there does exist a continuous linear map

q : A 1;1 ( sc T X)! 1 scc;1(X) (5.31) m;l sc m;l q A ( T X)scc(X) 8 m; l

which is continuous and linear (not multiplicative) and such that

(5.32) q(C1( sc T X; S m;l )) m;l sc(X):

---

It can also be taken to project to a left inverse to the symbol map, in the sense that

(5.33)

j_{\ {operatorname s s c},m,l}\circ q\colon\mathcal{A}^{m,l}({}^{{\operatorname{{s c}}}}\overline{{T}}^{*}X)\longrightarrow\mathcal{A}^{\{m,l\}}(C_{{\operatorname{{s c}}}}X)

is the natural projection.
1
The residual space

1;1
The residual spacesc(X) is ‘highly ignorable’ in the sense that it is a bi-ideal
in the space of all operators on X: Thus

\Psi_{\mathrm{s c}}^{-\infty,\infty}(X)

(5.34)

\mathbf{\Psi}_{\mathrm{s c}}^{-\infty,\infty}(X)\ni A\colon\mathcal{C}^{-\infty}(X)\longrightarrow\dot{\mathcal{C}}^{\infty}(X)

1
and if Q : C_ (X)! C1(X) is any continuous linear operator then

(5.35)

Q\colon{\dot{\mathcal{C}}}^{\infty}(X)\longrightarrow{\mathcal{C}}^{-\infty}(X)

A\circ Q\circ B\in\Psi_{\mathrm{s c}}^{-\infty,\infty}(X){\mathrm{~i f~}}A,B\in\Psi_{\mathrm{s c}}^{-\infty,\infty}(X).

Section 6: Resolvent family.

Before turning to microlocal matters we illustrate the use of the global calculus.

Theorem 1. If is the Laplacian of a metric on a compact manifold with
sc
boundary, X; arising from a bre metric on T X and V 2 C1(X) is real-valued
then the resolvent family

\bigtriangleup

V\in{\mathcal{C}}^{\infty}(X)

^\mathrm{s c}T X

(6.1)

R(z)=(\varDelta+V-z)^{-1}

is a meromorphic function of z 2 Cn[inf@XV; 1) with values insc2;0(X) and
with only simple poles, if any, in [infXV; inf@XV) with residues of nite rank in
1;1
sc(X):

ztextstyle z\,\in\,\mathbb{C}\backslash[\operatorname*{i n f}_{\partial X}V,\infty)

\Psi_{\mathrm{s c}}^{-2,0}(X)

\textstyle\[operatorname**{i i f}_{X}V,\operatorname{*n f}_{\partial X}V)

\Psi_{\mathrm{s c}}^{-\infty,\infty}(X)

Proof: The symbol and normal operators of the Laplacian have already been
sc
computed in (3.1) and (3.2) (valid for general bre metrics on T X; not just those
of the special form (1)). For V 2 C1(X) and z 2 C the symbol of ( + V z) is
still j j2 whereas the normal symbol is j j2 + V (p) z at p 2 @X: If z 2= [inf@XV; 1)
then
1 sc 2;0
(j j2 + V z) 2 C1( T X; S)

V\in{\mathcal{C}}^{\infty}(X)

z\in\mathbb{C}

\ \ (\varDelta+V-z)

|\zeta|^{2}

|\zeta|^{2}\!+\!V(p)\!-\!z\,\mathrm{a t}\,p\in\partial X

(|\zeta|^{2}+V_{|\partial X}-z)^{-1}\in\mathcal{C}^{\infty}(^{\mathrm{s c}}\overline{{T}}_{\partial X}^{*}X;S^{-2,0})

\operatorname{I f}z\notin[\operatorname*{i n f}_{\partial X}V,\infty)

2 sc 2;0
is compatible with j j 2 C1( S X; S): Thus, from the exactness in (5.10)
there exists B0 2sc2;0(X) satisfying

|\zeta|^{-2}\in\mathcal{C}^{\infty}(^{\mathfrak{s c}}\mathcal{S}^{*}X;S^{-2,0})

B_{0}\in\Psi_{\mathrm{s c}}^{-2,0}(X)

(6.2)

\begin{aligned}{\widehat{N}_{\operatorname{s c},p}(B_{0})}&{{}=(|\zeta|^{2}+V(p)-z)^{-1}\ \ \ \ \forall\ p\in\partial X}\\ {}&{{}\ \ \ {{\operatorname{a n d}}}\ \sigma_{\operatorname{s c},-2}(B_{0})=|\zeta|^{-2}.}\\ \end{aligned}

0
Then both ( + V z) B0 and B0 ( + V z) are elements ofsc;0(X) with joint
symbol the same as that of the identity. Hence

B_{0}\!\cdot\!(left\var\ \+\!V-z\right)

\ \ (\var{+}\,V-,z z)\cdot\boldsymbol{B}_{0}

\Psi_{\mathrm{s c}}^{0,0}(X)

(6.3)

R_{1}=\operatorname{I d}-(\varDelta+V-z)\circ B_{0}\in\Psi_{\operatorname{s c}}^{-1,1}(X).

---

The formal Neumann series for (Id R1) :

Id +R1 + R1 2 + + R1 N + : : :

has N th term inscN;N(X) so, by Lemma 6, can be summed asymptotically modulo 1;1

(X) giving B0 = B (Id +R0) 2
2;0

(X) such that
sc R 0 sc

(6.4) ( + V z) BR 0 = Id R1;R; R1;R2 1 sc ;1

(X):
The same construction for z gives a left parametrix, BL 0 ; in the same sense. More- over (6.5) BR 0 BL 0 BL 0 ( + V z) BR 0 BL 0 ( + V z) BR 0 0 modulo 1 sc ;1

(X);
so either BL 0 or BR 0 gives a two-sided parametrix. In particular for these values of z; ( + V z) is Fredholm as an operator from Hsc m;l

(X) to Hsc m 2;l
(X) for any m
or l: The null space is in the range of R1;Lso is contained in C_ 1

(X) and hence is
independent of m or l: As a closed subspace of Hsc 0;0

(X) = L2sc(X) it is necessarily
nite dimensional. If z 2 C n [infXV; 1) integration by parts shows that there can be no such null space, so ( + V z) 1 then exists. The identity

(6.6) ( + V z) 1 = BL 0 + BL 0 R1;RR1;L( + V z) 1 R1;R

shows that ( + V z) 1 2sc2;0(X); by the bi-ideal property of the residual operators. Continuity in z 2 Cn[infXV; 1); and hence holomorphy, follows directly. Moreover the compactness of the error terms R1;Rand R1;Las operators on L2sc(X) allows analytic Fredholm theory to be applied, so the resolvent extends to be meromorphic in C n [inf@XV; 1); where the parametrix is holomorphic. Any poles must be simple, in view of the self-adjointness and non-negativity of + V; with residue the orthogonal projection onto the null space. No special properties of the Laplacian acting on functions have been used here, so the proof applies equally well to show that for the Laplacian on forms

(6.7) ( z) 1 2sc2;0(X; sc )

is holomorphic in z 2 C n [0; 1): The basic problem of spectral theory is to analyze the behavior of R(z) as z approaches [inf@XV; 1): We shall only do this in any detail for the metric (1) and for V 2 x2C1(X): The approach here is via commutator estimates; we give a good understanding of the ‘strong limit’

2 1 1 1 (6.8) + V ( i0) : C_ (X)! C (X)

but leave open the possible development of a ‘large calculus’ which would actually contain the limiting operator.

---

Section 7: Wavefront set.

The notion of wavefront set is based on a notion of operator wavefront set, or
essential support. For scattering pseudodierential operators this is described in
n
Appendix B; in the case of S+it amounts to the essential support of the amplitude
m;l 1;1
aLin (4.1). More abstractly, the spacessc(X)sc(X) form a sheaf of
algebras over CscX with support

\mathbb{S}_{\perp}^{n}

a_{L}

\Psi_{\mathrm{s c}}^{m,l}(X)\big/\Psi_{\mathrm{s c}}^{-\infty,\infty}(X)

C_{\mathrm{s c}}X

(7.1)

\begin array}{r l}{\mathrm{W F}_{\mathrm{s c}}^{\prime}(A)\subset C_{\mathrm{s c}}X}{{}}&{{}\forall\;A\in\Psi_{\mathrm{s k}}^{m,l}(X).}\end{array}

The scattering pseudodierential operators are microlocal in the sense that

(7.2)

\mathbf{W F}_{\operatorname{s c}}^{\prime}(A\circ B)\subset\mathbf{W F}_{\operatorname{s c}}^{\prime}(A)\cap\mathbf{W F}_{\operatorname{s c}}^{\prime}(B).

Moreover the closure of the elliptic set is a lower bound for the operator wavefront
m;l m;l
set. Thus if ellsc(A) is the set where jsc;m;l(A) 6= 0 for A 2sc(X)

\mathrm{e l l}_{\mathrm{s c}}^{m,l}(A)

j_{\mathrm{s c},m,l}(A)\neq0

A\in\Psi_{\mathrm{s c}}^{m,l}(X)

(7.3)

\begin array}{r l}{\mathrm{e l l}_{\mathrm{s c}}^{m,l}(A)\subset\mathrm{W F}_{\mathrm{s c}}^{\prime}(A)}&{{}\ \forall\ A\in\Psi_{\mathrm{s c}}^{m,l}(X).}\end{array}

The complement of the elliptic set is the (scattering) characteristic set:

(7.4)

\Sigma_{\mathrm{s c}}(P)=C_{\mathrm{s c}}X\setminus\operatorname{e l l}_{\mathrm{s c}}^{m,l}(P).

The quantization map can also be selected to be microlocal in this sense, so that

(7.5)

\operatorname{W F}_{\mathrm{s c}}^{\prime}(q_{m,l}(a))=\operatorname{e s s s u p}(a)

m;l sc
where the essential support of a 2 A ( T X) is the subset of CscX near which
1 sc
it is not equal to an element of C_ ( T X): In fact

a\in\mathcal{A}^{m,l}(^{\mathrm{s c}}\overline{{T}}^{*}X)

C_{\mathrm{s c}}X

\dot{\mathcal{C}}^{\infty}(^{\mathrm{s c}}\overline{{T}}^{*}X)

(7.6)

\operatorname{W F}_{\mathrm{s c}}^{\prime}(A)=\emptyset\Longleftrightarrow A\in\Psi_{\mathrm{s c}}^{-\infty,\infty}(X).

For distributions the ‘absolute’ scattering wavefront set is dened by

(7.7)

\operatorname{W F}_{\operatorname{s c}}(u)=\bigcap\left\{\Sigma_{\operatorname{s c}}(A);A\in\Psi_{\operatorname{s c}}^{m,l}(X){\mathrm{~a n d~}}A u\in{\dot{mathcal C}}^{\\infty}(X)\right\},

and then:

m;l
Proposition 6. For any A 2scc(X) and any u 2 C1(X)

A\in\Psi_{\mathrm{s c c}}^{m,l}(X)

u\in\mathcal{C}^{-\infty}(X)

\operatorname{W F}_{\operatorname{s c}}(A u)\subset\operatorname{W F}_{\operatorname{s c}}^{\prime}(A)\cap\operatorname{W F}_{\operatorname{s c}}(u).

(7.8)

---

In particular a relative version of this wavefront set, corresponding to the Sobolev
m;l
spaces Hsc(X); is also useful:
(7.9)

H_{\mathrm{s c}}^{m,l}(X)

(7.9)
C

\begin{array}{r l}&{C_{\mathrm{s c}}X\backslash\operatorname{W F}_{\mathrm{s c}}^{m,l}(u)=\{p\in C_{\mathrm{s c}}X;\exists\ A\in\Psi_{\mathrm{s c}}^{m,-l}(X)}\\ &{\qquad\qquad\qquad\qquad\qquad{\mathrm{w i t h~}}j_{\mathrm{s c},m,l}(A)(p)\neq0\mathrm{~a n d~}A u\in L_{\mathrm{s c}}^{2}(X)\}.}\end{array}

This can be written as in (7.7)

\mathrm{W F}_{\mathrm{s c}}^{m,l}(u)(u)=\bigcap\left\{\Sigma_{\mathrm{s c}}(A);A\in\Psi_{\mathrm{s c}}^{m,-l}(X){\mathrm{~a n d~}}A u\in L_{\mathrm{s c}}^{2}(X)\right\}.

m;l
Clearly WFsc(u) WFsc(u) for any m; l and basic elliptic regularity shows that

\mathrm{W F}_{\mathrm{s c}}(u)\supset\mathrm{W F}_{\mathrm{s c}}^{m,l}(u)

(7.10)

m,l

\begin{array}{r l}&{\quad\mathrm{i f~}u\in\mathcal{C}^{-\infty}(X),\ \mathrm{W F}_{\mathrm{s c}}^{m,l}(u)=\emptyset\Longleftrightarrow u\in H_{\mathrm{s c}}^{m,l}(X)}\\ &{\quad\mathrm{i f~}u\in\mathcal{C}^{-\infty}(X),\ A\in\Pi_{\mathrm{s c}}^{m,-l}(X)\ \mathrm{t h e n}\ A u\in H_{\mathrm{s c}}^{M,L}(X)}\\ &{\quad\Longrightarrow\mathrm{W F}_{\mathrm{s c}}^{M+m,L+l}(u)\cap\mathrm{e l l}_{\mathrm{s c}}^{M,-l}(A)=\emptyset.}\end{array}

(7.11)

In the sequel we often wish to consider convergence of functions depending on
a parameter and it is therefore convenient to extend the notion of wavefront set
M;L
to families. Let B be a metric space and let L1(B; Hsc(X)) be the space of
M;L
bounded maps B! Hsc(X): Typically we denote such a map by ut; t 2 B:
Since C1(X) is an LF space

L^{\infty}(B;H_{\ {mathrm s c c}}}^{{M,L}(X))

B\,\longrightarrow\,H_{\mathrm{s c}}^{M,L}(X)

u_{t},\:t\:\in\:B

{\mathcal{C}}^{-\infty}(X)

(7.12)

L^{\infty}(B;\mathcal{C}^{-\infty}(X))=\bigcup_{M,L}L^{\infty}(B;H_{\operatorname{s c}}^{M,L}(X)).

Definition 4. If ut2 L1(B; C1(X)) and m; l 2 R then
(7.13)
m;l m; l
C X n WF (u) = fp 2 C X; 9 A 2 (X)

u_{t}\in L^{\infty}(B;{mathcal}C^{-\infty}(X))

l\in\mathbb{R}

\begin{array}{r l}&\ {aligned\mathring\{C{__{\mathrm{s c}}}X\setminus\operatorname{W F}_{\mathrm{s c},L^{\infty}(B)}^{m,l}(u_{t})}\!=\{}&{{}p\in\ {cal C}_{\mathrm{s c}}X;\ \exists\ A\in\Psi_{\mathrm{c c}}^{m,-l}(X)}\\ &{{}\quad\quad\quad\quad\mathrm{w i t h}\ j j_{{{\mathrm{s c}}},m,-l}(p)\neq0\mathrm{~a n d~}A u_{t}\in L^{\infty}(B;L_{\mathrm{s c}}^{2}(X))\}.}\end{array}

m;l
Notice that we only dene WF1for bounded families. Although we have
sc;L (B)
taken the operator A in (7.13) to be independent of t 2 B this is by no means
necessary.

t\in\,B

m; l
Lemma 7. Let B 3 t 7! At2sc(X) be a continuous map with all semi
norms uniformly bounded for t 2 B and suppose that for some > 0 and some
open set G CscX

B\ni t\longmapsto A_{t}\in\Psi_{s c}^{m,-l}(X)

t\in B

\delta>0

G\subset C_{\mathrm{s c}}X

(7.14)

|j_{\operatorname{s c},m,-l}(A_{t})(p)|\geq\delta\;\;\;\;\forall\ p\in G then

(7.15)

\begin{aligned}{}&{{}u_{t}\in L^{\infty}(B;\mathcal{C}^{-\infty}(X))\mathrm{}{~a n d~}A_{t}u_{t}\in L^{\infty}(B;L_{\operatorname{s c}}^{2}(X))}\\ {}&{{}\qquad\qquad\qquad\Longrightarrow\operatorname{W F}_{\operatorname{s c},L^{\infty}(B)}^{m,l}(u_{t})\cap G=\emptyset.}\\ \end{aligned}

Section 8: Principal-type propagation.

Using the formul (5.24), (5.25) and (5.16) for the symbol of a commutator an
analogue, for scattering pseudodierential operators, of Hormander’s theorem on
the propagation of singularities is derived. Indeed the only cases of direct interest
sc
here concern the codimension-one boundary points of T X; at which the result
actually reduces to the standard one using Proposition 2. Nevertheless we briey
discuss the positive-commutator proof from [3] and then use it to extend the result
to a uniform one for the spectral family.

\operatorname{s c}{overline{}\overline{{T}}}^{*}X

m;l
Proposition 7. Suppose P 2sc(X) has real joint symbol, then for any
M; L 2 R and any u 2 C1(X)

P\;\in\;\Psi_{\mathrm{s c}}^{m,l}(X)

M,L\in\mathbb{R}

u\in\mathcal{C}^{-\infty}(X)

(8.1)

\operatorname{W F}_{\operatorname{s c}}^{M,L}(u)\setminus\operatorname{W F}_{\operatorname{s c}}^{M-m+1,L+l+1}(P u)

sc
is a union of maximally extended integral curves of Hpm;l; p = jsc;m;l(P); in

{}^{\mathrm{s c}}_{{p}}^{m,l},\,p=j_{\mathrm{s c},m,l}(P)

(8.2)

\Sigma_{\operatorname{s c}}(P)\setminus\operatorname{W F}_{\operatorname{s c}}^{M-m+1,L+l+1}(P u).

Proof: If A and B are elliptic operators with real principal symbols then the
validity of the result for P and u follows from its validity for AP B and v = Qu
where Q is a parametrix for B: Thus it suces to prove the proposition for m = 1;
l = 1 and M = L = 0:
Elliptic regularity shows that the set in (8.1) is contained in the set in (8.2). As

v=Q u

A P B

m=1

l=-1

M=L=0

Elliptic regularity shows that the set in (8.1) is contained in the set in (8.2). As
with all propagation results concerning ows, it suces to prove the local version.
Namely

(8.3)

\begin{array}{r}{\mathrm{i f~}q\in\Sigma_{\mathrm{s c}}(P),\ q\notin\mathrm{W F}{_{\mathrm{s c}}^{0,0}}(P u)\mathrm{~a n d~}}\\ {\mathrm{f o r~s o m e~}r_{0}>0\ exp t{{\ t t}^{\ \ ,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\

sc 1
The alternate assumption that exp(t Hp1;)(q) 2= WF0sc;0(u) for r 2 ( r0; 0) leads
to the same conclusion by reversing the sign of P: The implication in (8.3) is also
sc 1
trivially valid if Hp1;vanishes at q: It is enough to prove (8.3) for r0 > 0 small
enough, depending on q:
sc
If q lies in the interior of S X then the local result is just the local form of

(^\\\mathrm{{s}}\ \!\!\!\!\!H_{p}^{1,-1})(q)\notin\mathrm{W}\mathrm{F}_{\mathrm{s c}}^{0,0}(u)

r\in(-r_{0},0)

^{\mathrm{s c}}H_{p}^{1,-1}

r_{0}>0

sc
If q lies in the interior of S X then the local result is just the local form of
Hormander’s propagation theorem. To prove the general result, especially near the

^{\mathrm{s c}}S^{*}X sc
corner of T X we briey recall the structure of the positive-commutator proof,
in the context of the scattering calculus.
Let be a closed neighbourhood of q in C X and let r0 > 0 be such that the

\mathrm{s c}{{\overline{{T}}}}{}^{*}X

Let be a closed neighbourhood of q in CscX and let r0 > 0 be such that the
sc 1 0
point exp(r Hp1;)(q) lies in the interior of for r 2 [0; r0]; let be a closed
1
neighbourhood of exp(r0 scHp1;)(q): Then for any ; 2 R there exists a bounded
;
family Bt2 L1 (0; 1);scc(X); with various properties. First concerning its
boundedness and regularity

\gamma

C_{\mathrm{s c}}X

q

r_{0}>0

\exp(r^{\mathrm{s c}}H_{p}^{1,-1})(q)

\gamma

r\in[0,r_{0}]

\Im(r_{0}\,^{\mathrm{s c}}\!H_{p}^{1,-1})(q)

\gamma^{\prime}

B_{t}\,\in\,L^{\infty}\big((0,1);\Psi_{\mathrm{s c c}}^{\mu,\lambda}(X)\big)

\mu,\lambda\in\mathbb{R}

(8.4)

\operatorname{W F}_{\operatorname{s c},L^{\infty}((0,1))}^{\prime}(B_{t})\subset\gamma,\;B_{t}^{*}=B_{t}

and

(8.5)

\begin{array}{r l}&{[0,1]\ni t\longmapsto B_{t}\in\Psi_{\mathrm{s c}}^{\mu+\delta,\lambda-\delta}(X)\mathrm{~i s~c o n t i n u o u s~f o r~}\delta>0\mathrm{~w i t h~}}\\ &{\qquad B\_{0}\in\Psi_{\mathrm{s c}}^{\mu,\lambda}(X)\mathrm{~a n d~}B_{t}\in\Psi_{\mathrm{s c}}^{-\infty,\infty}(X)\mathrm{~f o r~}t>0.}\end{array}

The main properties are for the ‘commutator’ with the square:

(8.6)

\frac{1}{2i}\left(B_{t}^{2}P-P^{*}B_{t}^{2}\right)=G_{t}^{2}+E_{t}+F_{t}

where all three families on the right are of order 1; 1 for t > 0 and satisfy

-\infty,\infty

t>0

(8.7)

\begin{array}{c}{\operatorname{W F}_{\mathrm{s c},L^{\infty}(B)}^{\prime}(E_{t})\subset\gamma^{\prime},\ E_{t}\in L^{\infty}\left(X;\Psi_{\mathrm{s c}}^{\operatorname{s e c},2\lambda}B\right)}\\ {\operatorname{W F}_{\mathrm}s^L^{\infty}(B)\ F_{t}\subset\gamma,\ F_{t}\in L^{\infty}\left(X;\Psi_{\mathrm{{s c}}}^{\operatorname{s e c},2\lambda}B\right)}\\ {\operatorname{W F}_{\mathrm{}s L}^{\infty}(G)^{\prime}(G_{t})\subset\gamma,\ G_{t}\in L^{\infty}\left(X;\Psi_{\mathrm{s c}}^{\operatorname{s e c},2lambda B\\}right))}\\ {\operatorname{w i t h}\ 0,[1]\rh G\ \longmapsto G_{t}\in\Psi_{\mathrm{}{s c}}^{\operatorname{s e c},\lambda,\lambda}\in Lambda()\ mathrm c o o n i t u u u s~f o r~\delta>0,}\\ {G_{t}^{*}=G_{t},\ G_{0}\in\Psi_{\mathrm{}s s}^{\operatorname}{s e c}(X)\ mathrm a n n~q\in\Pi_{\mathrm{}{s s}}^{\operatorname{s e c},\ }(G_{0}).}\\ \end{array}

Assuming that such families have been constructed it is then easy to prove the
local result by iteration. In t > 0 the inequality

\mathrm{I m}\langle u,B_{t}^{2}P u\rangle\leq|\langle u,B_{t}^{2}P u\rangle|

(8.8)

L^{2}

\|G_{t}u\|^{2}\leq|\langle u,E_{t}u\rangle|+|\langle u,F_{t}u\rangle|+|\langle u,B_{t}^{2}P u\rangle|.

s; s
Under the assumptions of (8.3) set S = supfs; q 2= WFsc(u)g: Thus the local
statement in (8.3) is just that S 0 and that if S = 0 then q 2= WF0sc;0(u): Certainly
S is nite and the result is trivially true if S > 0: Thus, supposing that S 0;
1
choose (;) = (s; s) where S s; s < S +; s 0 and s > S unless S = 0:
2
As t # 0 all the terms on the right in (8.8) remain bounded. Thus Gtu is bounded

\ {tilde S==\operatornameoperatorname{{u p p}}\bigl\{s;q\notin\mathbb{W F}_{\mathrm{s c}}^{s,-s}(u)\bigr\}}

S=0

S\geq0

S

q\notin\mathrm{W F}_{\mathrm{s c}}^{0,0}(u).

S>0

S\leq0

(\mu,\lambda)=(s,-s)

\textstyle{\\ {\\ S{\leq s,\,s<S\+\frac{1}{2},\,s\leq0}}}

S=0

s>S

\operatorname{A s}t\downarrow0

G_{t}u in L2: Since Gtu ! G0u in distributions it follows that G0u 2 L2: Thus S < 0 is
s; s
not possible, since then q 2= WFsc(u) with s > S and if S = 0 it follows that
q 2= WF0sc;0(u) as expected.
Thus the result follows once such families, B; satisfying (8.4), (8.5) and (8.7)

G_{0}u\,\in\,L^{2}

G_{t}u\to G_{0}u

L^{2}

S<0

q\,\notin\mathrm{W F}_{\mathrm{s c}}^{s,-s}(u)

s>S

S=0

q\notin\bar{\mathrm{W F}}_{\mathrm{s c}}^{0,0}(u)

sc;0
Thus the result follows once such families, Bt; satisfying (8.4), (8.5) and (8.7)
have been constructed. In fact this just reduces to the solution of the transport
equation. Suppose that Btis given by a quantization map, Bt= q(bt): Then it
follows that

B_{t}.

B_{t}

B_{t}\,=\,q(b_{t})

(8.9)

B_{t}^{2}P-P^{*}B_{t}^{2}-\frac{1}{i}q\left(^{\mathrm{s c}}H_{p}^{1,-1}b_{t}^{2}-a b_{t}^{2}\right)=F_{t},

where a is the principal symbol of i(P P); is as required in (8.7). It remains
then to construct btwith appropriate order properties such that

a

i(P-P^{*})

b_{t}

(8.10)

^}\ \mathrm{{}}}^{{mathrmmathrm{s s}}_\mathrm{}{p}^{1,-1}b_{t}^{2}-a b_{t}^{2}=g_{t}^{2}+e_{t}.

0 sc 1 sc 1
where etis to have support in and by assumption Hp1;6= 0 at q: Since Hp1;
is a smooth, real vector eld non-vanishing at q and tangent to the boundary of
sc
the manifold with corners T X local coordinates xi; yjcan be introduced where
xi= 0 are the boundary hypersurfaces locally near q (there are either two or one of
sc 1
these as q lies in the corner of not) and Hp1;= @=@y1: The symbolic conditions
t
on b amount to conormal estimates; an explicit solution in these coordinates is
given by

e_{t}

\gamma^{\prime}

q.{\mathrm{S i n c e~}}^{\mathrm{s c}}!H_{p}^{1,-1}

^{\mathrm{s c}}H_{p}^{1,-1}\neq0

q

\mathrm{s c}^{\overline{{T}}^{*}X}

x_{i},y_{j}

x_{i}=0

^{\mathrm{s c}}{!H_{p}^{\dot{1},-1}}=\bar{\partial}/\partial y_{1}

b^{t}

(8.11) b

.811)\;\;b_{t}=(1{-}\phi(t x_{1}))(1{-}\phi(t x_{1}))x_{1}^{\mu}x_{2}^{\lambda}\operatorname{e x p}(\frac{1}{2}A y_{1})\psi(x,y^{\prime})\operatorname{e x p}(-\frac{1}{2(y_{1}-s)^{2}})g(y_{1})

in y1 s and bt= 0 in y1 < s: Here s < 0 is chosen small, is a smooth
function of small compact support in the remaining variables x and yjfor j 2;
with (0) = 1; A > 0 is a constant to be chosen large enough (compared to a);
2 Cc1(R) is non-negative and is identically equal to 1 near 0 and g 2 Cc1(R) is
non-negative, identically equal to 1 in s < y1 < r+s; and identically 0 in y1 > r0 s:
Notice that in this proof no use is made of the fact that the test operator, B; is

y_{1}\;\geq\;s

b_{t}\,=\,0

\psi

y_{1}\;<\;s

s\,<\,0

y_{j}

j\geq2

\psi(0)=1,\,A>0

a)

\phi\in\mathcal{C}_{c}^{\infty}(\mathbb{R})

g\in\mathcal{C}_{c}^{\infty}(\mathbb{R})

s<y_{1}<r{+}s

y_{1}>r_{0}-s

Notice that in this proof no use is made of the fact that the test operator, Bt2; is
sc 1
a square. Reversing the direction of Hp1;amounts to reversing the sign of P and
this in turn reverses the relative signs of b2tand gt2in (8.10). This has an immediate
eect when we consider operators for which the principal symbol has an imaginary
part of xed sign, see [3]. We are only interested here in the particularly simple
case of the resolvent family as the spectral parameter approaches the real axis.

B_{t}^{2}.

^{\mathrm{s c}}H_{p}^{1,-1}

b_{t}^{2}

g_{t}^{2}

m;l
Proposition 8. Suppose P 2sc(X) has real joint symbol, G (0; 1) is
bounded and that u 2 L1(G; C1(X)) then for any M; L 2 R

P\,\in\,\Psi_{\mathrm{s c}}^{m,l}(X)

u_{\tau}\in L^{\infty}(G;\mathcal{C}^{-\infty}(X))

M,L\in\mathbb{R}

(8.12)

\operatorname{W F}_{\operatorname{s c},L^{\infty}(G)}^{M,L}(u)\setminus\operatorname{W F}_{\operatorname{s c},L^{\infty}(G)}^{M-m+1,L+l+1}\left((P-i\tau)u_{\tau}\right)

---

sc
is a union of maximally forward-extended integral curves of Hpm;l; p = jsc;m;l(P)
in

{}^{\mathrm{s c}}!H_{p}^{m,l},\,p=j_{\mathrm{s c},m,l}(P)

(8.13)

\Sigma_{\operatorname{s c}}(P)\setminus\operatorname{W F}_{\operatorname{s c},L^{\infty}(G)}^{M-m+1,L+l+1}\left((P-i\tau)u_{\tau}\right).

Of course this result applies equally well when G is a bounded subset of (1; 0)
by reversing the sign of P:

(-\infty,0)

Proof: We shall only prove this result under the additional assumption that m 0
and l 0: Then i is at least as important as the principal symbol. In the other
sc
case, away from the corner of T X; the result essentially reduces to Proposition 7.
This assumption on the order means that the family P i is elliptic when 6= 0;
so there is no need to regularize the solution.
Only minor modications are needed to the proof of Proposition 7. In particular

m\leq0

l\geq0

i\tau

\mathrm{s c}{{\overline{{T}}}^{*}}X

P-i\tau

\tau\neq0

Only minor modications are needed to the proof of Proposition 7. In particular
the symbol (8.11) can be used with t = 0: The identity (8.9) is therefore replaced
by

t=0

(8.14) B

This just leads to

(8.15)

\frac{1}{2i}\left(B_{t}^{2}P-P^{*}B_{t}^{2}\right)=\tau B_{t}^{2}+G_{t}^{2}+E_{t}+F_{t}

as a replacement for (8.6). The extra term, Bt2; appears on the left in (8.8) and
so can be dropped, as 0: Thus the same estimate follows, uniformly in 2 G:
Applying this result to the resolvent family for the Laplacian gives useful infor-

\tau B_{t}^{2}

\tau\in G

\tau\geq0

Applying this result to the resolvent family for the Laplacian gives useful information at points on the characteristic variety where the Hamilton vector eld is
2
non-vanishing. For the operator; 6= 0; the characteristic variety is the
surface

\varDelta-\lambda^{2},\,\lambda\,\neq0,

(8.16)

\Sigma_{\mathrm{s c}}\ (var-Delta\ {}^{2})=\{|\zeta|^{2}=\lambda{}^{2}\}.

2
From (5.24) the Hamilton vector eld can be written, nearsc();

\Sigma_{\mathrm{s c}}(\varDelta-\lambda^{2})

^}{^{\mathrm{}{s c}}H_{|\zeta|^{2}-\lambda^{2}}^{2,0}=2\tau(x\frac{\partial}{\partial x}+R_{\mu})-2|\mu|^{2}\frac{\partial}{\partial\tau}+H_{h}+x V,\ V\in\mathcal{V}_{\flat}(^{\ {\ \mathrm}s c}T^{*}X),

(8.17)

where Hhis the Hamilton vector eld of the metric function on T @X: Here we are
using the natural choice of dening function, x; associated to the metric to decomsc
pose the inward-pointing normal bundle to T@XX; as a boundary hypersurface of
sc
T X; as

H_{h}

T^{*}\partial X

x,

^{\mathrm{s c}}T_{\partial X}^{*}X

^{\mathrm{s c}}T^{*}X

(8.18)

N^{+}\left(^{\mathrm{s c}}T_{\partial X}^{*}X\right)=[0,\infty)_{x}\times\mathbb{R}_{\tau}\times T^{*}\partial X.

---

2
Figure 2. Principal-type propagation for ( + i0); > 0:.

\varDelta-(\lambda+i0)^{2},\,\lambda>0.

m 1
We have also simply dropped the factor j j since this is non-zero near the
sc
interior of T@XX:
sc
We are therefore interested in the structure of the null integral curves of H;

|\zeta|^{m-1}

^{\mathrm{s c}}T_{\partial X}^{*}X

@X
sc
We are therefore interested in the structure of the null integral curves of H2 2;
j2;j0
2
i.e. those insc(); which itself lies inside x = 0: Thus

^{\mathrm{s c}}\!\ H_{|\zeta|^{2}-\lambda^{2}}^{2,0}

\Sigma_{\mathrm{s c}}(\varDelta-\lambda^{2})

x=0

(8.19)

^}{\operatorname{{s{}c}}}H_{|\zeta|^{2}-\lambda^{2}}^{2,0}=2\tau R_{\mu}-2|\mu|^{2}\frac{\partial}{\partial\tau}+H_{h}\ \{\operatorname{{o n}}}\ \Sigma_{\operatorname{{s c}}}(\varDelta-\lambda^{2}).

The tangent term Hhcommutes with the whole of the vector eld so it is natural
to consider the ‘normal’ part 2 R 2j j2@=@ : This vanishes precisely at = 0
so the three subsets of the characteristic variety

H_{h}

2\tau R_{\mu}-2|\mu|^{2}\partial/\partial\tau

\mu=0

(8.20)

\begin{aligned}{}&{{}R_{\pm}(\lambda)=\{\mu=0,\tau=\pm\lambda\}\subset{}^{\operatorname{s c}}\overline{{T}}_{\partial X}^{*}X}\\ {}&{{}\quad\Sigma_{\operatorname{s c}}(\varDelta-\lambda^{2})\setminus\left(R_{+}(\lambda)\cup R_{-}(\lambda)\right).}\\ \end{aligned}

(8.21)

are each invariant under the bicharacteristic ow.
In R () the integral curves are just geodesics in @X: The remaining, open, part

In R () the integral curves are just geodesics in @X: The remaining, open, part
sc
of the characteristic variety is bred by integral curves, exp(r H2 2); which each
j2;j0
approach R () uniformly as r ! (sgn)1 and R+() as r ! (sgn)1: Thus
the results given above cannot be used to determine whether R () as a whole is
in the wavefront set of a solution, but can be used to analyse the propagation of
singularities (or regularity) from R () into the set (8.21). We therefore think of
2
R () as ‘radial’ surfaces for the operator; although they might better be
thought of as ‘radially radial’ surfaces!
This is illustrated in Figure 2 and discussed further in x14 below.

R_{\pm}(\lambda)

\partial X

\ \mathrm{p.}(r^,{mathrm{s c}}\!H_{|\zeta|^{2}-\lambda^{2}}^{2,0},

R_{-}(\lambda)

r\to(\operatorname{s g n}\lambda)\infty

R_{+}(\lambda)

r\to-(\operatorname{s g n}\lambda)\infty

R_{\pm}(\lambda)

R_{\pm}(\lambda)

R_{\pm}(\lambda)

\varDelta-\lambda^{2}

---

Section 9: Radial surfaces.

In this section we prove results concerning the propagation of singularities for
2
( +it) near the radial surfaces (8.20). This is somewhat more complicated than
the principal-type propagation discussed above. In particular there is a fundamental
M;s
distinction for regularity with respect to the scattering Sobolev spaces Hsc(X)
1 1
between the cases s and s <; which reects the existence of asymptotic
2 2
solutions as in (4). In each of these two cases we prove two results, one uniform in
t (and depending on the sign) the other only for the case t = 0:
Since all four propagation results depend on the construction of appropriate test

\varDelta{-}(\lambda{+}i t)^{2}

s\geq-{\frac{1}{2}}

H_{\mathrm{s c}}^{M,s}(X)

s<-\frac{1}{2}

t=0

Since all four propagation results depend on the construction of appropriate test
operators we start with a general result which covers all cases.

1;S
Lemma 8. If Br2 L1 B;scc(X) is self-adjoint with respect to the metric
volume form and has symbol br= br(x;; j j) in terms of a decomposition (2.1)
then

B_{r}\in L^{\infty}\big(B;\Psi_{\mathrm{s c c}}^{-\infty,S}(X)\big)

b_{r}\,=\,b_{r}(x,\tau,|\mu|)

(9.1)

\big(\varDelta-(\lambda+i t)^{2})B_{r}^{2}-B_{r}^{2}(\varDelta-(\lambda-i t)^{2}\big)=-4i t\lambda B_{r}^{2}+2i x C_{r,i}

1;2S
where Cr2 L1 B G;scc(X) for any bounded G R has symbol

\mathcal{C}_{r}\in L^{\infty}\big(B\times G;\Psi_{\mathfrak{s c c}}^{-\infty,2S}(X)\big)

G\subset\mathbb{R}

(9.2)

c_{r}=-|\mu|^{2}\frac{\partial}{\partial\tau}b_{r}^{2}+\tau R_{\mu}b_{r}^{2}+2\tau x\frac{\partial}{\partial x}b_{r}^{2}.

Proof: This follows directly from (5.23).

By making appropriate choices of b so that the leading part of Cris a sum
of squares (to avoid use of Garding-type inequalities) we can proved propagation
results which are global near R (): In all cases the ‘interior’ regularity order is
totally irrelevant and is therefore written : First we give conditions under which
R () cannot be an isolated subset of the wavefront set.

C_{r}

R_{\pm}(\lambda)

R_{\pm}(\lambda)

1
Proposition 9. If 6= 0; s < and u 2 C1(X) then
2

Itextstyle\ \ !\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!

u\in\mathcal{C}^{-\infty}(X)

{3})begin{}{{{{}}}}&{R_{\pm}(\lambda)\cap\operatorname{W F}_{\operatorname{s c}}^{*,s+1}(({\ {\var}\lambda-\lambda^{2}})u)=\emptyset\mathrm{}{~a n d~}R_{\pm}(\lambda)\cap\operatorname{c l}\left(\operatorname{W F}_{\operatorname{s c}}^{*,s}(u)\setminus R_{\pm}(\lambda)\right)=\emptyset}\\ {{}}&{\qquad\qquad\qquad\qquad\qquad\qquad\qquad\Longrightarrow\operatorname{W F}_{\operatorname{s c}}^{*,s}(u)\cap R_{\pm}(\lambda)=\emptyset.}\\ \end{array}

(9.3)

If G (0; 1) or G (1; 0) is bounded and ut2 L1 (G; C1(X)) then
(9.4)
+1 2
R () \ WF (( ( + it))u) = ; and

\ G G\subset(0,\infty)\,\mathrm{o r}\,G\subset(-\infty,0)

u_{t}\in L^{\infty}\left(\mathcal{G};\mathcal{C}^{-\infty}(X)\right)

\begin{aligned}{}&{{}\dot{R}_{-\operatorname{s g n}G}(\lambda)\cap\operatorname{W F}_{\operatorname{s c},L^{\infty}(G)}^{*,s+1}((\varDelta-(\lambda+i t)^{2})u_{t})=\emptyset\mathrm{}{~a n d~}}\\ {}&{{}\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\operatorname\Sigma{}\operatorname{W F}_{\operatorname{s c},L^{\infty}(G)}^{*,s}(u_{t})\setminus R_{-\operatorname{s g n}G}(\lambda)\bigg)=\emptyset}\\ {}&{{}\qquad\qquad\qquad\qquad\Longrightarrow\operatorname{W F}_{\operatorname{s c},L^{\infty}(G)}^{*,s}(u_{t})\cap R_{-\operatorname{s g n}G}(\lambda)=\emptyset.}\\ \end{aligned}

Proof: To prove (9.3) we shall apply Lemma 8 with B = [0; 1] and with the
symbol of Brtaken in the form

B\,=\,[0,1]

(9.5)

B_{r}

b_{r}=b\phi_{3}(\frac{x}{r}),\ b=x^{-s-\frac{1}{2}}\phi_{1}(\frac{\tau^{2}+|\mu|^{2}}{\lambda^{2}})\phi_{2}(\pm\frac{\tau}{|\mu|})\phi_{4}(x).

---

2 2
Given > 0 we shall take1(z) 2 C1(R) to have support in < z < +
and to be positive denite in the interior of this set. We shall take22 C1(R) to
have support in [1=; 1); to be positive in the interior and to be identically equal
to 1 in [2=; 1);32 C1(R) to vanish in (1; 1) and to be identically equal to 1
in (2; 1) and nally42 C1(R) should be identically equal to 1 near 0 and have
support in the product neighbourhood of the boundary. Thus bris well-dened and
(1; s1) sc
bounded in A2( T X) for r 2 [0; 1]:
We shall choose and so that c; given by (9.2), is a sum of squares of

\phi_{1}(z)\in\mathcal{C}^{\infty}(\mathbb{R})

\lambda^{2}-\delta<z<\lambda^{2}+\delta

\delta>0

\phi_{2}\in\mathcal{C}^{\infty}(\mathbb{R})

[1/\delta,\infty)

[2/\delta,\infty),\,\phi_{3}\in\mathcal{C}^{\infty}(\mathbb{R})

(-\infty,1)

(2,\infty)

\phi_{4}\in\mathcal{C}^{\infty}(\mathbb{R})

b_{r}

\mathring{\mathcal{A}^{(-\infty,-s-\frac{1}{2})}(\operatorname{s c}\overline{{T}}^{*}X)}

r\in\left|0,1\right|

We shall choose2and3so that cr; given by (9.2), is a sum of squares of
symbols. The factor involving1is annihilated by the vector eld in (9.2) so can
be ignored. Similarly the factor4is 1 near the boundary, so does not aect the
symbol to any order. Thus

\phi_{2}

\phi_{3}

c_{r}

\phi_{1}

\phi_{4}

\begin{aligned}{\pm c_{r}}&{{}=|\tau|\left(2(2s-1)x b_{r}^{2}-2x b\phi_{3}^{\prime}\phi_{3}(\frac{x}{r})\right)+e_{r}}\\ {e_{r}=e\phi_{3}^{2}(\frac{x}{r}),\ e}&{{}=\mp2x^{-2s}\phi_{1}^{2}(\frac{\tau^{2}+|\mu|^{2}}{\lambda^{2}})\frac{\tau}{|\mu|}\phi_{2}^{\prime}(\pm\frac{\tau}{|\mu|})\phi_{2}(\pm\frac{\tau}{|\mu|})\phi_{4}(x).}\\ \end{aligned}

For an appropriate choice of3the rst two terms are squares of symbols; the third
term has support disjoint from R (): Thus

\phi_{3}

R_{\pm}(\lambda)

c_{r}=a^{2}\phi_{3}^{2}(\frac{x}{r})+f_{r}^{2}+g_{r},

a=\left(2|\tau|(-2s-1)\right)^{\frac{1}{2}}x^{\frac{1}{2}}b

1 1
where a = (2j j( 2s 1))2x2 b is a symbol of order s; elliptic in a neighbourhood
(1; s) sc (1; 2s) sc
of R (); fris bounded in A ( T X) and gris bounded in A ( T X)
and has support disjoint from R (): Each term has essential support in a neighbourhood of R () which becomes small with :
Now consider the identity (9.1) for t = 0; which can be written

-s.

\mathcal{A}^{(-\infty,-s)}(^{\operatorname{s c}}\overline{{T}}^{*}X)

R_{\pm}(\lambda),f_{r}

g_{r}

\mathcal{A}^{(-\infty,-2s)(\operatorname{s c}\overline{{T}}^{*}X)}

R_{\pm}(\lambda)

R_{\pm}(\lambda)

\delta

Now consider the identity (9.1) for t = 0; which can be written

(9.6)

t=0

\pm\left((\varDelta-\lambda^{2})B_{r}^{2}-B_{r}^{2}(\varDelta-\lambda^{2})\right)=2i(A_{r}^{2}+F_{r}^{2}+G_{r})

x
where Arand Frare self-adjoint with symbols a3() and frrespectively and Gr
r
is bounded of order s with essential support disjoint from R (): Since all terms
in (9.4) are of order 1 for r > 0 pairing with u is permissible and gives

A_{r}

F_{r}

a\phi_{3}({\textstyle{\frac{x}{r}}})

f_{r}

G_{r}

R_{\pm}(\lambda)

r>0

(9.7)

\mp\;\mathbf{I m}\langle B_{r}^{2}u,(\varDelta-\lambda^{2})u\rangle=\|A_{r}u\|^{2}+\|F_{r}u\|^{2}+\langle G_{r}u,u\rangle.

(9.8)

Using the Cauchy-Schwarz inequality

|\langle B_{r}^{2}u,(\varDelta-\lambda^{2})u\rangle|\leq\epsilon^{2}\|A_{r}u\|^{2}+C\epsilon^{-2}\|x^{-\frac{1}{2}}B_{r}(\varDelta-\lambda^{2})u\|^{2},\ \epsilon>0.

x^{\frac{1}{2}}B_{r}

1
Since the symbol of Aris an elliptic multiple of the symbol of x2Brnear R ();
(9.7) leads to a uniform estimate

A_{r}

R_{\pm}(\lambda)

(9.9)

\|x^{\frac{1}{2}}B_{r}u\|^{2}\leq C\left(\|x^{-\frac{1}{2}}B_{r}(\varDelta-\lambda^{2})u\|^{2}+\|E_{r}u\|^{2}+\|H_{r}u\|^{2}\right)

---

s+1 s
where Er2 L1 B;scc(X) and Hr2 L1(B;scc(X)) have essential support
near R () and that of Hris disjoint from R ():
Applying this estimate iteratively in s we may suppose that E has any given

E_{r}\in L^{\infty}\big(B;\Psi_{\mathrm{s c c}}^{-s+1}(X)\big)

H_{r}\in L^{\infty}\big(B;\Psi_{\mathrm{s c c}}^{-s}(X)\big)

H_{r}

R_{\pm}(\lambda)

R_{\pm}(\lambda)

r
Applying this estimate iteratively in s we may suppose that Erhas any given
order. This gives the estimate (9.3) on the wavefront set since the assumption in
(9.3) implies that all terms on the right in (9.9) are bounded. The ellipticity of B0
(sc;s)
on R () then implies that WF (u) does not meet R ():
The proof of (9.4) is very similar. Let us take G (0; 1) for the sake of de-

E_{r}

B_{0}

R_{\pm}(\lambda)

\mathrm{W F}_{\mathrm{s c}}^{(*,s)}(u)

R_{\pm}(\lambda)

The proof of (9.4) is very similar. Let us take G (0; 1) for the sake of de-
+1
niteness. Under the hypotheses of (9.4), WF1(ut) does not meet R () for
sc;s;L (G)
t 2 G: Thus it is not necessary to use the family Brsince integration by parts
involving B = B0 is already justied. Taking into account that t 6= 0; (9.8) is
replaced by

G\subset(0,\infty)

\operatorname{W F}_{{\operatorname{s c}},L^{\infty}(G)}^{*,s+1}(u_{t})

R_{-}(\lambda)

t\,\in\,G

B_{r}

B\,=\,B_{0}

t\,\neq\,0,\ 9.88)

(9.10)

-\operatorname{I m}\langle B^{2}u,(\varDelta-(\lambda+t)^{2})u\rangle=-2\lambda t\|B u\|^{2}+\|A u\|^{2}+\|F u\|^{2}+\langle G u,u\rangle.

Since the symbols are supported near = sgn G; t 0; and the argument
proceeds as before, giving (9.4).
1
When we pass to the consideration the ner regularity corresponding to s

\tau=-\lambda\operatorname{s g n},,\lambda t\geq0

1
When we pass to the consideration the ner regularity corresponding to s
2
three related changes occur. First the sign of the main term in the commutator is
reversed relative to the sign of the commutant. This means that the cuto factor
3in (9.5) must be changed but on the other hand means the term coming from the
cuto2is now positive. This allows us to obtain the following ‘absolute’ regularity
result.

s{\geq\ }textstyle{\ frac{1}}

\phi_{3}

\phi_{2}

1
Pr oposition 10. If 6= 0; s and u 2 C1(X) then
2

(9.11)

\begin{array}{r l}&{R_{\pm}(\lambda)\cap\operatorname{W F}_{\mathrm{s c}}^{*,s+1}((\varDelta-\lambda^{2})u)=\emptyset\mathrm{~a n d~}R_{\pm}(\lambda)\cap\operatorname{W F}_{\mathrm{s c}}^{*,-\frac{1}{2}}(u)=\emptyset}\\ &{\qquad\qquad\qquad\Longrightarrow\operatorname{W F}_{\mathrm{s c}}^{*,s}(u)\cap R_{\pm}(\lambda)=\emptyset.}\end{array}

If G (0; 1) or G (1; 0) is bounded and ut2 L1 (B; C1((X))) then

\ G\subset(0,\infty)

G\subset(-\infty,0)

(9.12)

u_{t}\in L^{\infty}\left(B;\mathcal{C}^{-\infty}((X))\right)

\begin{aligned}{}&{{}\operatorname{W F}_{\operatorname{s c},L^{\infty}(G)}^{*,s+1}((\varDelta-(\lambda+i t)^{2})u_{t})\cap R_{\operatorname{s g n}G}(\lambda)=\emptyset\Longrightarrow}\\ {}&{{}\quad\quad\quad{\operatorname{W F}_{\operatorname{s c},L^{\infty}(G)}^{*,s}}(u_{t})\cap R_{\operatorname{s g n}G}(\lambda)=\emptyset.}\\ \end{aligned}

Proof: To prove (9.11) we shall modify the argument of Proposition 9 by replacing
the cuto in x near x = r in (9.5) by

(9.13)

x=r

\phi_{3}

\Phi_{3}(x,r)=\phi_{3}(\frac{x}{r})+\frac{r^{-s-\frac{1}{2}}}{x^{-s-\frac{1}{2}}}(1-\phi_{3}(\frac{x}{r})),

(9.14)

b_{r}=b\Phi_{3}(x,r),\ b=x^{-s-\frac{1}{2}}\phi_{1}(\frac{\tau^{2}+|\mu|^{2}}{\lambda^{2}})\phi_{2}(\pm\frac{\tau}{|\mu|})\phi_{4}(x).

---

For any r > 0 the function (x; r) is smooth down to x = 0 and satises uniform estimates

@k s1 (9.15) j(x) (x; r)j Ckx2in x 1 8 k: @x

Thus bris, for r > 0; a symbol or order 0 and is bounded as r # 0 as a symbol of (negative) order s 1 2 : Moreover

@s1 1s1 xs1s1 x03x (9.16) x x23(x; r) = ( s)x23() (r2x2) () @x 2 r r r

with both terms non-positive. The identity (9.1), with t 0; gives the symbol (9.2) which becomes

c r= a2r ;1+ a2r ;2+ a2r ;3where

## a2r ;1= 2(2s 1)xj jb2r

(9.17) a2 r ;2= j j2x s+21 b2(r s12 x s12 ) x 03 3 ( x) and r r 2 + j j2 2 + j j2 a2r ;3= 2x 2s 2 1 ( 2 )() 02 ()2() 2 4

(x):
j j j j j j

Note that2; which has support in [1=; 1); can be chosen so that2 02 is the square of a smooth function and similarly3can be chosen so that 03 3is the square of a smooth function. Thus all three symbols ar;i; i = 1; 2; 3; are uniformly 1 of order s and are of order 0 for r > 0: Moreover ar;1is of the form fx2brwith f > 0: The identity (9.7) is therefore replaced by

(9.18) ImhBr2u; ( 2 )ui = kAr;1uk2 + kAr;2uk2 + kAr;3uk2 + hGru; ui

with Gruniformly of multiorder 1; 2s + 1: Using the Cauchy-Schwarz inequality as in (9.8) and iterating in s therefore leads to (9.11). In the proof of (9.12) the multiplier, B = B0; can be used directly, since no 12 approximation is needed. The assumption that u is microlocally in x2Lsc(X) on the essential support of b0 is then not needed. The extra term 2tkBuk2 appears on the right in (9.18), as in (9.10), but this can be dropped if sgn t 0; i.e. b0 has support near Rsgn G; leading to (9.12).

Remark 1. These results have been proved only for the Laplacian itself. However the proofs only depend on the properties of the normal symbol. Thus if V is conormal of any positive order:

(9.19) Dib(X)V x a L1(X); a > 0

(which includes ‘long-range’ potentials) the same results hold for + V:

---

## Section 10: Absence of embedded eigenvalues.

The microlocal absolute regularity in (9.11) is a starting point for a proof of global regularity. This reduces the proof of the absence of embedded eigenvalues to a unique continuation result proved by Hormander [6].

Proposition 11. If 0 6= 2 R and u 2 C1(X) satises

;21 (10.1) WFsc(u) \ (R+() [ R ()) = ; and

2 s M1 (10.2) ()u 2 x Hsc(X) for some s 2

then u 2 x s 1 Hsc M +2

(X):
Proof: In view of (10.1) and (10.2) the hypotheses of (9.11) are satised for both signs. Thus Proposition 10 implies that

(10.3) WFsc;s 1

(u) \ (R+() [ R ()) = ;:
The principal-type propagation result, Proposition 7, then shows that

(10.4) WFsc;s 1 \sc() = ;:

Elliptic regularity shows that WF M sc +2;s+1 sc() and together these estimates mean that u 2 x s 1 Hsc M +2

(X):
Thus as a corollary to this regularity result and [6;Theorem 17.2.8] we conclude that there are never L2 eigenfunctions corresponding to eigenvalues embedded in the continuous spectrum.

Theorem 2. If 0 6= 2 R and u 2 C1(X) satises ( 2 )u = 0 and (10.1) then u 0:

Proof: Proposition 11 shows that WFsc(u) = ;; i.e. u 2 C_ 1

(X): Now the result
of Hormander, [6;Theorem 17.2.8] applies directly in case @X = S n 1 with the induced metric h being the standard metric on the sphere. In fact the proof given in [6] makes no use of any special properties of this metric, or the sphere itself, and applies verbatim to the present situation. Thus u 0:

Following Remark 1 this same result for + V; where V satises (9.19) with a 1; also follows from [6;Theorem 17.2.8]. In the basic case of the Laplacian on functions we actually conclude:

Theorem 3. If u 2 L2(X) and ( 2 )u = 0 for some 2 C then u 0:

---

Proof: The case 2= R follows from the self-adjoitness of ; i.e. directly from the
existence of the resolvent family as discussed in x6. The case 0 6= 2 R follows from
210
Theorem 2, since L (X) x2H (X): So it only remains to show that the null
sc
space of ; acting on L2(X) is empty. This follows by integration by parts. Since
an element of the null space satises the equation (xBx)u = 0; with B 2 Di2b(X)
1
elliptic, it follows (see [7]) that u is an element of x Hb(X) for > 0 suciently
small. This, or a more direct argument, allows the integration by parts needed to
prove the identity
hu; ui = kduk2

\bigtriangleup

\lambda\not\in\mathbb{R}

0\neq\lambda\in\mathbb{R}

L^{2}(X)\subset x^{-{\frac{1}{2}}}H_{\mathrm{s c}}^{0}(X)

(x B x)u=0,

\ Delta.

L^{2}(X)

B\in\operatorname{D i f f}_{\mathrm{b}}^{2}(X)

x^{\epsilon}H_{\mathrm{b}}^{\infty}(X)

\epsilon>0

\langle\varDelta u,u\rangle=\|d u\|^{2}

to be justied. Thus u is constant and hence, being square-integarble, vanishes
identically.

The last part of this proof can be used to analyse the L2 cohomology of a scattering metric, we state the result without proof:

L^{2}

Theorem 4. For a scattering metric (1) the L2 cohomology (null space of the
Laplacian on square integrable forms) is naturally isomorphic to the relative cohok 1 k
mology space H (X; @X) for k < dim X; to the absolute cohomology H (X) for
2
1 1
k > dim X and to the image of the relative in the absolute for k = dim X:
2 2

L^{2}

H^{k}(X,\partial X)

H^{k}(X)

k<{textstyle\{\frac{1}{2}}}\dim X

k{\ \ \textstyle frac\ 12}\dim X

k={\textstyle{frac{1}{2}}}\dim X

Section 11: Sommerfeld radiation condition.

Proposition 10, in particular (9.11), shows that the one-sided estimate on the
wavefront set of u 2 C1(X) :

u\in\mathcal{C}^{-\infty}(X)

(11.1)

\operatorname{W F}_{\operatorname{s c}}^{*,-\frac{1}{2}}(u)\cap R_{+}(\lambda)=\emptyset

has signicant consequences for the global regularity of u: We shall call (11.1) the
‘weak Sommerfeld radiation condition’ and say that a distribution which saties it
is-outgoing.

Lemma 9. If 0 6= 2 R; u 2 C1(X) is-outgoing, in the sense that (11.1)
2 s M 11M +2
holds, and ()u 2 x H (X) for some s then u 2 x2H (X) for
sc 2 sc
any > 0 and

0\neq\lambda\in\mathbb{R},\,u\in\mathcal{C}^{-\infty}(X)

(l l.l)

(\varDelta-\lambda^{2})u\in x^{s}H_{\mathrm{s c}}^{M}(X)

s\,\geq\,\textstyle{\frac{1}{2}}

\delta>0

u\in x^{-\frac{1}{2}-\delta}H_{\mathrm{s c}}^{M+2}(\dot{X})

(11.2)

\operatorname{W F}_{\operatorname{s c}}^{M+2,s-1}(u)\subset R_{-}(\lambda).

Proof: The regularity arguments of the proof of Proposition 11 apply outside
R (); so (11.2) holds. Then (9.3) of Proposition 9 applies to give the additional
1M +2
regularity at R () from which it follows that u 2 x2H (X):
sc
;1

R_{-}(\lambda)

u\in x^{-\frac{1}{2}-\delta}H_{\mathrm{s c}}^{M+2}(X)

R_{-}(\lambda)

sc
;1
2 2
Thus, for a distribution with ()u 2 Hsc(X) the stronger form of the
Sommerfeld radiation condition

(\varDelta-\lambda^{2})u\,\in\,H_{\mathrm{s c}}^{*,\frac{1}{2}}(X)

(11.3)

\operatorname{W F}_{\operatorname{s c}}^{*,-\frac{1}{2}}(u)\subset R_{-}(\lambda)

---

follows from the weaker form (11.1). We now proceed to show that, with the
2
assumption of more regularity on ()u; the dierential form of the Sommerfeld
radiation condition:

(\varDelta-\lambda^{2})u

(11.4)

\operatorname{W F}_{\mathrm{s c}}^{*,-\frac{1}{2}}\left((x^{2}D_{x}+\lambda)u\right)=\emptyset

also follows from (11.3).

Lemma 10. If, in addition to the hypotheses of Lemma 9, it is assumed that
2 s M
()u 2 x Hsc(X) for some s 5=2 then the dierential form of the Sommerfeld
radiation condition:

(\var\Delta{-}\lambda^{2})u\in x^{s}H_{\mathrm{s c}}^{M}(X)

s\geq5/2

(11.5)

\mathbb{W}\mathrm{F}_{\mathrm{s c}}^{*,\frac{1}{2}-\delta}\left((x^{2}D_{x}-\lambda)u\right)=\emptyset\ \forall\ \delta>0,

and hence (11.4), also holds.

Proof: Consider v = e0u where e0 is the special extension of the boundary
Laplacian discussed before Lemma 4. From that lemma, the assumption that (
2 s M
)u 2 x Hsc(X) and the conclusion of Lemma 9 it follows that
\

v\,=\,\widetilde{\Delta}_{0}u

\widetilde{\Delta}_{0}

\ \DeltaDelta-

\bar{\lambda^{2})u\ \in x^{s}H_{\mathrm{s c}}^{M}(X)}

(11.6)

\operatorname{W F}_{\operatorname{s c}}^{M-2,s-1}\left(({var\var}}-{lambda\lambda}^{2})v\right)\subset R_{-}(\lambda),\ (\varDelta-\lambda^{2})v\in\bigcap_{\delta>0}x^{-\frac{1}{2}-\delta}H_{\operatorname{s c}}^{M-1}(X).

1 1
Since WFsc;s(u) \ R+() = ; and s 3 by assumption it follows that v itself
2
satises (11.1). From this we conclude that

\mathrm{W F}_{\mathrm{s c}}^{*,s-1}(u)\cap R_{+}(\lambda)=\emptyset

\begin{array}{r}{s-3\geq\frac{1}{2}}\end{array}

(11.7)

\widetilde{\varDelta}_{0}u\in x^{-\frac{3}{2}-\delta}H_{\operatorname{s c}}^{M+1}(X).

2
Now observe from (3.4) that = x (xDx) + i(n + 1)xDxn x + x e0x +
x Di2sc(X) so it follows from (11.7) that

\varDelta\;=\;x\:((x D_{x})^{2}+i(n+1)x D_{x}-n)\:x\:+\:x\varDelta_{0}x\ +

x\operatorname{D i f f}_{\operatorname{s c}}^{2}(X)

\left((x^{2}D_{x})^{2}-\lambda^{2}\right)u\in x^{\frac{1}{2}-\delta}H_{\mathrm{s c}}^{M+1}(X).

The factor x2Dx2 Di1sc(X) of this ordinary dierential operator is elliptic
near R () so the stronger form of (11.4), (11.5), in fact follows.

x^{2}D_{x}-\lambda\in\mathrm{D i f f}_{\mathrm{s c}}^{1}(X)

R_{-}(\lambda)

Remark 2. Lemma 9 and Lemma 10 also hold if both signs are reversed.

The rather strange number 5=2 in Lemma 10 is a gment of the method used,
since we commute a full power of e0 through the equation. If we use instead the
cusp calculus, which we do not take the time to discuss, the following more natural
result can be deduced in essentially the same way:

\tilde{\Delta}_{0}

Lemma 11. If, in addition to the hypotheses of Lemma 9, it is assumed that
2 s M 1
()u 2 x Hsc(X) for some s > then the dierential form, (11.5), of the
2
Sommerfeld radiation condition, and hence (11.4), also holds.

(\varDelta-\lambda^{2})u\in x^{s}H_{\mathrm{s c}}^{M}(X)

s\,>\,\frac{1}{2}

---

Section 12: Asymptotic expansions.

2
If we assume more regularity for ()u; with u-outgoing, then it follows
that u has a complete asymptotic expansion, which we write in the form

(\varDelta-\lambda^{2})u.

(12.1)

x^{-\frac{n-1}{2}}e^{-\frac{i\lambda}{x}}u\in\mathcal{C}^{\infty}(X).

This regularity statement can be written more conventionally in terms of an asymptotic expansion (just the Taylor series) as x # 0 with respect to a product decomposition of X near the boundary:

x\downarrow0

(12.2)

u\sim e^{\frac{i\lambda}{x}}\times\sum_{j=0}^{\infty}x^{\frac{n-1}{2}+j}a_{j}(\omega),\ a_{j}\in\mathcal{C}^{\infty}(\partial X).

Proposition 12. If 0 6= 2 R and u 2 C1(X) is-outgoing, in the sense
2 1
that (11.1) holds, and satises ()u 2 C_ (X) then u satises (12.1). Conversely, given g 2 C1(@X) there exists w 2 C1(X) with w@X= g such that
(n 1)
22 1
u = x exp(i=x)w satises ()u 2 C_ (X); moreover w is determined by
1
g up to a term in C_ (X):

0\,\neq\,\lambda\,\in\,\mathbb{R}

u\,\in\,\mathcal{C}^{-\infty}(X)

:\big(\varDelta-\lambda^{2}\big)u\in\dot{\mathcal{C}}^{\infty}(X)

g\,\in\,\mathcal{C}^{\infty}(\partial X)

w\,\in\,\mathcal{C}^{\infty}(X)

w_{\lceil\partial X\ }=\ g

u=x^{\frac{(n-1)}{2}}\exp(i\lambda/x)w

(\varDelta-\lambda^{2})u\in\dot{\mathcal C}^{\infty}(X)

{dot\mathcal{C}}^{\infty}(X)

Proof: We rst show the existence of a formal solution as in (12.1) or (12.2) with
given leading term a0 = g: Indeed, using the form (3.4) of the Laplacian a simple
computation shows that if b 2 C1(X) then

a_{0}=g

b\in{\mathcal{C}}^{\infty}(X)

(12.3) (

(\varDelta-\lambda^{2})x^{p}e^{(i\lambda/x)}b=x^{p+1}e^{(i\lambda/x)}g,\ g\in\mathcal{C}^{\infty}(X),\ g=i\lambda(2p-n+1)b+O(x).

This allows the formal series (12.2) to be constructed as a formal solution to the
eigenvalue problem. Summation of the Taylor series for u then gives a function
2 1 1
u with ()u 2 C_ (X): The uniqueness, up to a term in C_ (X) of the formal solution with a given leading coecient follows from Proposition 11, since the
dierence of two such solution lies in L2sc(X):
2 1
Conversely suppose that u satises (11.1) and f = ()u 2 C_ (X): The

(\var-Delta^{2})u\in\dot{\mathcal{C}}^{\infty}(X)

{\dot{\mathcal{C}}}^{\infty}(X)

L_{\mathrm{s c}}^{2}(X)

sc
2 1
Conversely suppose that u satises (11.1) and f = ()u 2 C_ (X): The
argument in Lemma 10 can then be iterated. From Proposition 10 it follows die02
rectly that WFsc(u) R (): Commuting through; Lemma 4 shows
1;1
3 2 2
that [ e0;] 2 Disc(X); so () e0u 2 Hsc(X) for any > 0: Then
1;3
e 2
Proposition 9 shows that0u 2 Hsc(X) for any > 0: Since we have not
developed the cusp calculus, to get the natural interpolation estimates we use the
pseudodierential operator calculus on the bres, @X; of (2.1). From this we deduce

f=(\varDelta-\lambda^{2})u\in\dot{\mathcal{C}}^{\infty}(X)

\operatorname{W F}_{\operatorname{s c}}(u)\subset\mathit R{R_-}}(\lambda)

\Delta_{0}

\varDelta-\lambda^{2}

[\widetildeDelta_{0},\varDelta]\,\in\,\mathrm{D i f f}_{\mathrm{s c}}^{3}(X),\,\mathrm{s o}\,(,\varvar--lambdalambda^{2})\widetilde A Delta_{0}u\,\in\,H_{\mathrm{s c}}^{\infty,-\frac{1}{2}-\delta}(X)

\delta\,>\,0

(12.4)

\widetilde{\varDelta}_{0}u\in H_{\operatorname{s c}}^{\infty,-\frac{3}{2}-\hat{\delta}}(X)

\delta\,>\,0

2e0
Returning to the identity ()( e0u) = [; e0]u + f it follows from (3.15)
1;1
2 2
and (12.4) that ()( e0u) Hsc(X); improving the previous estimate.

(\Delta-\lambda^{2})(\tilde{\varDelta}_{0}u)=[\varDelta,\tilde{\varDelta}_{0}]u+\tilde{\varDelta}_{0}\

(\varDelta-\lambda^{2})(\widetilde{\varDelta}_{0}u)\subset H_{\mathtt{s c}}^{\infty,\frac{1}{2}-\delta}(X)

---

1;1
e 2
Again applying Proposition 9 it now follows that0u 2 Hsc(X) and then
(12.4) is replaced by

\widetilde{\varDelta}_{0}u\,\in\,H_{\operatorname{s c}}^{\infty,-\frac{1}{2}-\delta}(X)

(12.5)

\operatorname{D i f f}_{\operatorname{c}}^{2}(X)u\subset H_{\operatorname{s c}}^{\infty,-\frac{1}{2}-\delta}(X)\;\forall\ \delta>0.

This two-step argument can be used inductively over k: Thus we can suppose
inductively that (12.5) has been improved to

(12.6)

\operatorname{D i f f}_{\operatorname{c}}^{2(k-1)}(X)u\subset H_{\operatorname{s c}}^{\infty,-\frac{1}{2}-\delta}(X)\;\forall\;\delta>0.

It follows from Lemma 4 that

(12.7)

[\widetilde varDelta\_{0}^{k},\varDelta]\in x^{2}\operatorname{D i f f}_{\operatorname{s c}}^{1}(X)\cdot\operatorname{D i f f}_{\operatorname{c}}^{2k}(X)\subset\operatorname{D i f f}_{\operatorname{s c}}^{3}(X)\cdot\operatorname{D i f f}_{\operatorname{c}}^{2(k-1)}(X).

k
For all k we know that WFsc( e0u) R () and it follows from (12.6) and (12.7)
1;1
2 k 2
that ()( e0 u) 2 Hsc(X): Thus the argument proceeds as for k = 1 to
give (12.6) for k + 1 and hence for all k:
1;1
ek

\operatorname{W F}_{\operatorname{s c}}(\widetilde{\varDelta}_{0}^{k}u)\subset R_{-}(\lambda)

(\varDelta-\lambda^{2})(\widetilde{\varDelta}_{0}^{k}u)\in H_{\mathrm{s c}}^{\infty,-\frac{1}{2}-\delta}(X)

k=1

1;1
ek 2
Thus0u 2 Hsc(X) for all k and any > 0: For a product decomposition
11(n 1) 2
(2.1) this means that u is a C function on @X with values in x2 Lb([0;));
where L2b([0;)) is the L2 space with respect to dx=x: Now (3.12) shows that, near
the boundary,
(12.8)

\widetilde{\varDelta}_{0}^{k}u\in H_{\operatorname{s c}}^{\infty,-\frac{1}{2}-\delta{}}(X)

\delta>0

\partial X

\mathcal{C}^{\infty}

x^{\frac{1}{2}(n-1)-\delta}\bar{L_{\mathrm{b}}^{2}}([0,\epsilon))

L_{\mathrm{b}}^{2}([0,\epsilon))

L^{2}

d x/x

(12.8)

x\dot{I}(Q)x u-\lambda^{2}u\in x^{2}\operatorname{D i f f}_{\operatorname{c}}^{2}(X)u+\dot{\mathcal{C}}^{\infty}(X)\subset\mathcal{C}^{\infty}\left(\partial X;x^{2+\frac{1}{2}(n-1)-\delta}L_{\operatorname{b}}^{2}([0,\epsilon))\right).

(n 1=2
Setting u = x v it follows that

u=x^{(n-1/2)}v

(x^{2}D_{x}-\lambda)(x^{2}D_{x}+\lambda)v\in\mathcal{C}^{\infty}\left(\partial X;x^{2-\delta}L_{\operatorname{b}}^{2}([0,\epsilon))\right).

The rst factor is elliptic on the wavefront set of v so can be removed. It then
follows by integration that
(12.10)

(12.10)

v=\exp(i\lambda/x)a_{0}+v^{\prime}{\mathrm{~w i t h~}}a_{0}\in\mathcal{C}^{\infty}(\partial X){\mathrm{~a n d~}}v^{\prime}\in\mathcal{C}^{\infty}\left(\partial X;x^{1+{\frac{1}{2}}(n-1)-\delta}L_{\mathrm{b}}^{2}([0,\epsilon))\right).

1;0
If u0 is the formal solution with leading coecient a0 then u00 = u u0 2 Hsc(X)
2 1 1
satises ()u00 2 C_ (X): Then Proposition 11 shows that u00 2 C_ (X); so u
has an asymptotic expansion (12.2).
The complex-conjugate of a formal solution is also a formal solution, with the

u^{\prime}

a_{0}

u^{\prime\prime}=u-u^{\prime}\in H_{\mathrm{s c}}^{\infty,0}(X)

(\varDelta-\lambda^{2})u^{\prime\prime}\in\dot{\mathcal{C}}^{\infty}(X)

u^{\prime\prime}\in\dot{\mathcal{C}}^{\infty}(X)

The complex-conjugate of a formal solution is also a formal solution, with the
sign of the phase reversed. Combining two such solutions we can produce more
general formal solutions:

(12.11)

u\sim e^{-\frac{i\lambda}{x}}\times\sum_{j=0}^{\infty}x^{\frac{n-1}{2}+j}a_{j}^{+}(\omega)+e^{\frac{i\lambda}{x}}\times\sum_{j=0}^{\infty}x^{\frac{n-1}{2}+j}a_{j}^{-}(\omega),\ a_{j}^{\pm}\in\mathcal{C}^{\infty}(\partial X)

---

where a0 may be independently prescribed; they then determine, by local formul,
all the other coecients. In particular for u as in (12.11)

a_{0}^{\pm}

(12.12)

\operatorname{W F}_{\operatorname{s c}}^{*,-\frac{1}{2}}(u)=\big(R_{-}(\lambda)\cap\pi^{*}(\operatorname{s u p p}(a_{0}^{-})\big)\cup\big(R_{+}(\lambda)\cap\pi^{*}(\operatorname{s u p p}(a_{0}^{+})\big)

sc
where : T@XX! @X is the bundle projection.

\pi\colon^{\mathrm{s c}}T_{\partial X}^{*}X\longrightarrow\partial X

Section 13: Boundary pairing.

As the ‘boundary data’ of a boundary problem the leading coecients, a0; in
the asymptotic expansion of the formal solution in (12.11) are linked by a pairing
relation.

a_{0}^{\pm}

sc k 2
Pr oposition 13. If ui2 C1(X;) for i = 1; 2 satisfy ()ui= fi2
1 sc k
C_ (X;) and have asymptotic expansions (12.2) with leading coecients bi=
sc k
a0;i2 C1(@X;) then

u_{i}\,\in\,\mathcal{C}^{\infty}(\overset{\circ}{X};\overset{\mathrm}s{s}}\ \var^^{k})

i\,=\,1,2

(\varDelta-\lambda^{2})u_{i}\,=\,f_{i}\,\in

{\dot{\mathcal{C}}}^{\infty}(X;\ !AA{}^{k})

b_{i}^{\pm}=

a_{0,i}^{\pm}\in\mathcal{C}^{\infty}(\dot{\partial}X;^\\mathrm{{s}!\\!{\Lambda}^{k}})

(13.1)

-2i\lambda\intop_{\partial X}\left(\langle b_{1}^{+},b_{2}^{+}\rangle-\langle b_{1}^{-},b_{2}^{-}\rangle\right)d h=\intop_{X}\left(\langle u_{1},f_{2}\rangle-\langle f_{1},u_{2}\rangle\right)d g.

Proof: Choose a cuto function 2 C1(R) with (t) = 0 in t < 1 and (t) = 1
in t > 2: Then

\phi\in{\mathcal{C}}^{\infty}(\mathbb{R})

\phi(t)=1

t>2

(13.2)

\begin{aligned}{}&{{}\int_limits X X\left(\langle u_{1},f_{2}\rangle-\langle f_{1},u_{2}\rangle\right)d g}\\ {=\operatorname*{l i m}_{\epsilon\downarrow0}\intop_{X}\left(\langle\phi(\frac{x}{\epsilon})u_{1},f_{2}\rangle-\langle f_{1},\phi(\frac{x}{\epsilon})u_{2}\rangle\right)d g}\\ {=}&{{}\operatorname*{l i m}_{\epsilon\downarrow0}\intop_{X}\langle[\varDelta,\phi(\frac{x}{\epsilon})]u_{1},u_{2}\rangle d g.}\\ \end{aligned}

x
From Lemma 3 it follows that the commutator [; ()] is a rst order dierential
operator of the form

\begin{array}{r}{\texttt{r}[\varDelta,\phi(\frac{x}{\epsilon})}\end{array}

(13.3)

{\frac{x}{\epsilon}}\phi^{\prime}({\frac{x}{\epsilon}})x^{2}A+{\frac{x}{\epsilon}}\phi^{\prime\prime}({\frac{x}{\epsilon}})x^{2}g,\ A\in{\mathrm{D i f f}}_{\mathrm{b}}^{1}(X){\mathrm{~a n d~}}g\in{\mathcal C}^{\infty}(X).

Thus, in terms of the product decomposition near the boundary, A = q(xDx)+V +h
where V x = 0 and q and h are smooth functions. Applying this to u1 gives

V x=0

A=q(x D_{x}){+}V{+}h

q

(13.4)

A u_{1}=q\lambda e^{-i\frac{i\lambda}{x}}x^{\frac{n-1}{2}-1}b_{1}^{+}-\lambda e^{i\frac{i\lambda}{x}}x^{\frac{n-1}{2}-1}b_{1}^{-}+O(x^{\frac{n-1}{2}}).

---

Inserting this into (13.3) shows that the error term in (13.4) disappears in the
limit # 0: From (3.4) it follows that q = 2i + O(x); where again the error term
disappears in the limit. Thus
Z

\epsilon\downarrow0

q=-2i+O(x)

\begin{array}{r c l}{}&{\displaystyle\operatorname*{l i m}_{\epsilon\downarrow0}\int_{X}\int(\ \ \varDelta,\phi(\frac{x}{\epsilon})]u_{1},u_{2}\rangle d g}\\ {(13.5)}&{\displaystyle=\operatorname*{l i m}_{\epsilon\downarrow0}-2i\lambda\displaystyle\int displaylimitslimits_X\\int displaylimits{_0}^{1}\int_display{0}^{1}\phi(\frac{x}{\epsilon})\left(e^{-i\frac{\lambda}{\epsilon}}b_{1}^{-}-\lambda e^{i\frac{\lambda}{\epsilon}}b_{1}^{-}\right)\left(e^{+i\frac{\lambda}{\epsilon}}\overline{{b_{2}^{+}}}+e^{-i\frac{\lambda}{\epsilon}}\overline{{b_{1}^{-}}}\right)\frac{d x}{\epsilon}d h}\\ {}&{}{{}}}&{{=2\mathrm{}{i}\lambda\displaystyle\int_{X}(b_{1}^{+}\overline{{b_{2}^{+}}}-b_{1}^{-}\overline{{b_{2}^{-}}})d h.}\\ \end{array}

The cross terms in (13.5) disappear since they reduce to the Fourier transform of
0
; which is rapidly decreasing. This proves (13.1).

\phi^{\prime}

Section 14: Limiting absorption principle.

Now we can easily prove a weak form of the limiting absorption principle for the
Laplacian of a scattering metric.

1
Proposition 14. If 0 6= 2 R then for each f 2 C_ (X) the limit

I\!,f\\,0\neq\lambda\in\mathbb{R}

f\in\dot{\mathcal{C}}^{\infty}(X)

(14.1)

u_{\pm}=\operatorname*{l i m}_{\pm t\downarrow0}(\varDelta-(\lambda+i t)^{2})^{-1}f

1 n 1
212
exists in x Hsc(X) for each > 0 and is such that x exp( i=x)u 2
2
C1(X) is the unique solution of ()u = f satisfying the weak Sommerfeld
radiation condition

x^{-\frac{1}{2}-\delta}H_{\mathrm{s c}}^{\infty}(X)

\delta>0

x^{-\frac{n-1}{2}}\exp(\mp i\lambda/x)u_{\pm}\ \in

{\mathcal{C}}^{\infty}(X)

(\varDelta-\lambda^{2})u=f

(14.2)

\operatorname{W F}_{\operatorname{s c}}^{*,-\frac{1}{2}}(u_{\pm})\cap R_{\pm}(\lambda)=\emptyset.

Proof: For the sake of deniteness, we shall take t 0 throughout.
We start with the uniqueness. If u 2 C1(X) satises (14.2) and (

t\geq0

Proof: For the sake of deniteness, we shall take t 0 throughout.
2
We start with the uniqueness. If u 2 C1(X) satises (14.2) and ()u = 0
then it follows from Proposition 12 that u has an asymptotic expansion as in (12.2).
Applying (13.1) with u1 = u2 = u the right side vanishes identically and the left
reduces to a non-vanishing multiple of ka0k2: Thus a0 0: The uniqueness result
in Proposition 11 therefore applies and shows that u 0:
2 1 1
To show the existence, consider u = ( ( + it)) f: Thus u 2 C_ (X) by

u\in\mathcal{C}^{-\infty}(X)

\mathrm{~d~}(\varDelta-\lambda^{2})u=

u_{1}=u_{2}=u

\|a_{0}\|^{2}

a_{0}\equiv0

reduces to a non-vanishing multiple of ka0k2: Thus a0 0: The uniqueness result
in Proposition 11 therefore applies and shows that u 0:
2 1 1
To show the existence, consider ut= ( ( + it)) f: Thus ut2 C_ (X) by
12
the results of x6. Choosing > 0; suppose that utis not bounded in x2L (X)
sc
as t # 0: Thus for some set G (0; 1); with 0 in its closure, kutk0;1! 1 as
2
12
t # 0 in G; this means vt= ut=kutk 1; is bounded in x2L (X) and satises
0;2sc
2 1
( ( + it))vt= gt= f =kutk0;1! 0 in C_ (X): The elliptic estimates of the
2

u\equiv0

u_{t}=(\varDelta-(\lambda+i t)^{2})^{-1}f

u_{t}\in\dot{\mathcal{C}}^{\infty}(X)

t\downarrow0

\delta>0

u_{t}

r^{-\frac{1}{2}-\delta}L_{\mathrm{s c}}^{2}(X)

G\subset(0,1)

\left u_{t}\right\|_{0,-\frac{1}{2}-\delta}\to\tilde{\infty}

t\downarrow0

x^{-\frac{1}{2}-\delta}L_{\mathrm{s c}}^{2}(X^

\big(\varDelta-(\lambda+i t)^{2}\big)v_{t}=g_{t}=f/\big\|u_{t}\big\|_{0,-\frac{1}{2}-\delta}\to0\;\mathrm{i n}\;\dot{\mathcal C}^{\infty}\big(X\big)

---

M;L
scattering calculus show that for any orders WF1(ut) is contained insc():
sc;L (G)
1
The estimate (9.12) applies and shows that for any s
2

\operatorname{W F}_{\operatorname{s c},L^{\infty}(G)}^{M,L}(u_{t})

\Sigma_{\mathrm{s c}}(\lambda)

s\geq-{\frac{1}{2}}

\operatorname{W F}_{\operatorname{s c},L^{\infty}(G)}^{*,s}(v_{t})\cap R_{+}(\lambda)=\emptyset.

Since a neighbourhood of R+() is disjoint from the wavefront set the uniform
propagation result in Proposition 8 shows that

R_{+}(\lambda)

\operatorname{W F}_{\operatorname{s c},L^{\infty}(G)}^{*,s}(v_{t})\subset R_{-}(\lambda)\ \forall\ s\geq-\frac{1}{2}.

Finally then the uniform estimate of Proposition 9 implies that

\operatorname{W F}_{\operatorname{s c},L^{\infty}(G)}^{*,s}(v_{t})\cap R_{-}(\lambda)=\emptyset\ \forall\ s<-\frac{1}{2}.

1M
Thus vtis bounded in x2H (X) for every M and any > 0: The compactness
sc
r M r0 M0 0 0
of the inclusion of x Hsc(X) in x Hsc(X) when r > r and M > M shows that,
as t # 0 in G; each subsequence of vtmust have strongly convergent subsequence in
12 2
x2L (X): The limit, v; of such a sequence satises ()v = 0 and (14.2), so
sc
vanishes by the uniqueness discussed above. This implies that the sequence vt! 0
as t # 0; contradicting the denition in which kvtk = 1: Thus the assumption that
kutk is unbounded along a subsequence is false.
12
Thus we conclude that for t 2 (0; 1) the family u is bounded in x L (X)

\upsilon_{t}

x^{-\frac{1}{2}-\epsilon}H_{\mathrm{s c}}^{M}(X)

\epsilon>0

x^{r}H_{\mathrm{s c}}^{M}(X)

\dot{x^{r^{\prime}}H_{\mathrm{s c}}^{M^{\prime}}(X)}

r>r^{\prime}

t\downarrow0

M>M^{\prime}

v{}t

x^{-\frac{1}{2}-\delta}L_{\mathrm{s c}}^{2}(X)

\ s,\big(\varDelta-\lambda^{2}\big)v=0

v_{t}\to0

\|v_{t}\|=1

t\downarrow0

\left u_{t}\right\|

t
12
Thus we conclude that for t 2 (0; 1) the family utis bounded in x2L (X)
sc
for any > 0: The same regularity analysis as just made now shows that any
subsequence of ut; along which t ! 0; has a subsequence strongly convergent in
12 2
x2L (X) for any > 0: The limit satises ()u+= f and (14.2) and so
sc
is unique, by the discussion above. Thus in fact ut! u+as indicated.
Although we do not take the space to do so, it is straightforward to extend this

u_{t}

t\in(0,1)

x^{-\frac{1}{2}-\delta}L_{\mathrm{s c}}^{2}(X)

\delta\,>\,0

u_{t}

t\to0

x^{-\frac{1}{2}-\bar{\epsilon}}L_{\mathrm{s c}}^{2}(X)

\epsilon>0

(\varDelta-\lambda^{2})u_{+}=f

u_{t}\to u_{+}

Although we do not take the space to do so, it is straightforward to extend this
1
result to get mapping properties of the limit ( ( i0)) on the scattering
Sobolev spaces.

(\varDelta-(\lambda\pm i0))^{-1}

Section 15: The scattering matrix.

Proposition 15. For each 0 6= 2 R and g 2 C1(@X) there is a unique solution
2
to ()u = 0 of the form (12.11) with a0 = g:

0\neq\lambda\in\mathbb{R}

g\in{\mathcal{C}}^{\infty}(\partial X)

(\varDelta-\lambda^{2})u=0

Proof: Let u0 be a formal solution, as in (12.2) with leading coecient g: Thus
2 1
()u0 = f 2 C_ (X) so by Proposition 14 there is a unique solution to (
2
)u00 = f such that u00 has an asymptotic expansion (12.2). Thus u = u0 + u00 is
an eigenfunction with an expansion (12.11), with a0 = g: Uniqueness follows from
Proposition 14.

u^{\prime}

(\varDelta-\lambda^{2})u^{\prime}=f\in\dot{\mathcal{C}}^{\infty}(X)

\ \varDelta-

\overline{{u^{\prime\prime}}}

a_{0}\ g=g

u=u^{\prime}+u^{\prime\prime}

Definition 5. The scattering matrix at any real, non-zero, energy is the operator
+ +
S() : C1(@X)! C1(@X) xed by S()g = a0where a0is the coecient in
(12.11) of the solution given by Proposition 15.

S(\lambda)g\,=\,a_{0}^{+}

a_{0}^{+}

---

The symmetry between-incoming and-outgoing solutions shows that S() is
invertible. In fact it follows by an application of Proposition 13 that S() extends
to a unitary operator on L2(@X):

S(\lambda)

\lambda.

S(\lambda)

L^{2}(\partial X)

Remark 3. These results hold, with proofs essentially unchanged, if the Laplacian
for a scattering metric, ; is replaced by + V where V 2 x2C1(X) is short-range.
The proofs also hold, with inner products inserted at some points, for the action of
on forms.

\varDelta+!V

\triangleDelta,

\flat V\in x^{2}\mathcal{C}^{\infty}(X

\bigtriangleup

In the standard, Euclidian, case the normalization of the Scatering matrix is
slightly dierent, namely S() is replaced by R S() where R is the antipodal reection in the sphere at innity. There is no trivial analogue of this reection in the
general case of a scattering metric, since @X can be quite general. We can think of
S() as dened above as the ‘absolute’ scattering matrix, whereas the traditionally
normalized version is a relative scattering matrix. The absolute scattering matrix
for + V; takes the form S() = R + A() where A() is a smoothing operator
on the sphere, i.e. has smooth kernel. In the general case we anticipate that this
statement should be replaced by the conjecture in the Introduction.

S(\lambda)

R\circ S(\lambda)

S(\lambda)

S(\lambda)=R+A(\lambda)

\varDelta+V.

A(\lambda)

Section 16: Long-range potentials.

We shall briey describe the changes that need to be made to treat the operator
+ V; where is the Laplacian of a metric (1) and V 2 xC1(X) is real-valued
and ‘long-range.’
The main eect of such a perturbation can be seen directly on the formal solu-

\varDelta+V.

\triangletriangle

V\in x\mathcal{C}^{\infty}(X)

The main eect of such a perturbation can be seen directly on the formal solutions. For 6= 0 set

\lambda\neq0

\alpha=\alpha(\lambda)=\frac{1}{2\lambda}\operatorname*{l i m}_{x\downarrow0}(V/x)\in\mathcal{C}^{\infty}(\partial X).

Using the decomposition (2.1) to extend o the boundary, (12.3) is replaced by:

\alpha

(16.1)

\begin{aligned}{(\varDelta+V-\lambda^{2})}&{{}\left((\operatorname{l o g}x)^{r}x^{i\alpha+p}e^{(i\lambda/x)}b\right)}\\ {}&{{}=x^{i\alpha+p+1}e^{(i\lambda/x)}\left(\sum_{s\leq r}(\operatorname{l o g}x)^{s}g_{s}+x\sum_{s\leq r+2}(\operatorname{l o g}x)^{s}g_{s}^{\prime}\right),}\\ {}&{{}\quad g_{r}=i\lambda(2p-n+1)b,\ g_{s},\ g_{s}^{\prime}\in\mathcal{C}^{\infty}(X).}\\ \end{aligned}

1
Taking r = 0 and p = (n 1) gives the leading term of a formal solution. Usin
2
(16.1) to solve away the error terms iteratively shows that there is an asymptotic
solution

r=0

\begin{array}{r}{p=\frac{1}{2}(n-1)}\end{array}

(16.2)

\begin{aligned}{u\sim e^{\frac{i\lambda}{x}}\times\sum_{j=0}^{\infty}}&{{}\sum_{r\leq2j}x^{\frac{n-1}{2}+i\alpha+j}(\operatorname{l o g}x)^{r}a_{j,r}(\omega),}\\ {}&{{}a_{j,r}\in\mathcal{C}^{\infty}(\partial X)}\\ \end{aligned} with a0;0prescribed. This more complicated asymptotic series can still be summed
1;1
2
asymptotically to give u 2 Hsc(X) of the form exp(i=x)v where v is conormal
2 1
to the boundary of X and such that ( + V)u 2 C_ (X):
With this minor modication on the form of the limit Proposition 14 again holds

a_{0,0}

u\in H_{\operatorname{s c}}^{\infty,-\frac{1}{2}-\delta}(X)

\exp(i\lambda/x)v

(\varDelta+V-\lambda^{2})u\in\dot{\mathcal{C}}^{\infty}(X)

With this minor modication on the form of the limit Proposition 14 again holds
and similarly for Proposition 15. That is, for each 0 6= 2 R and g 2 C1(@X)
2
there is a unique solution of ( + V)u = 0 which is of the form

0\,\neq\,\lambda\,\in\,\mathbb{R}

g\in{\mathcal{C}}^{\infty}(\partial X)

(\varDelta+V-\lambda^{2})u=\

(16.3)

u=e^{\frac{i\lambda}{x}}x^{\frac{n-1}{2}+i\alpha}g+e^{-\frac{i\lambda}{x}}x^{\frac{n-1}{2}-i\alpha+j}g^{\prime}+L_{\mathrm{s c}}^{2}(X)\mathrm{~w i t h~}g^{\prime}\in\mathcal{C}^{\infty}(\partial X)

and then S() : g 7! g0 is the (absolute) scattering matrix. It is again unitary.

S(\lambda)\colon g\longmapsto g^{\prime}

Appendix A. b-geometry

Before proceeding to describe the microlocalization of the algebra of scattering
dierential operators, Disc(X); to an algebra of pseudodierential operators we
describe, without proof, some properties of manifolds with corners and the maps
between them, these results are used in the analysis below. For a more general,
and complete, treatment of manifolds with corners see [8].

\operatorname{D i f f}_{\mathrm{s c}}^{*}(X)

Section 17: Manifolds with corners.

By a manifold with corners we mean a topological manifold with boundary which
has a C1 structure C1(X) which arises from local coordinates x1; : : :; xk; y1; : : :; yn k
where xj0; and for which the boundary is a nite union of closed, connected,
embedded hypersurfaces. Thus the boundary can be written as a union
[

\mathcal{C}^{\infty}

{\mathcal{C}}^{\infty}(X)

x_{1},\ldots,x_{k},y_{1},\ldots,y_{n-k}

x_{j}\geq0

(17.1)

\partial X=\bigcup_{H\in M_{1}(X)}H

where there exists a ‘boundary dening function,’H2 C1(X); for each boundary
hypersurface H 2 M1(X): EachH0 is such that dH6= 0 on H = fH= 0g:
Locally this is not an additional condition, since the ’s can be taken to be the
xj: Globally the existence ofHmeans that the boundary hypersurface H cannot
have self-intersections at corners. The boundary faces of X are the connected
components of the intersections of the boundary hypersurfaces. We write M0(X) =
M1 [ [ Mn(X) for the collection of all boundary faces, where Mk(X) is the set
of boundary faces of codimension k:
A map f : X! Y between manifolds with corners is smooth if f : C1(Y)!

\rho_{H}\in\mathcal{C}^{\infty}(X)

H\in M_{1}(X)

\rho_{H}\geq0

d\rho_{H}\neq(

H=\{\rho_{H}=0\}

\rho^{\prime}\mathrm{s}

x_{j}

\rho_{H}

M^{\prime}(X)=

M_{1}\cup\cdots\cup M_{n}(X)

M_{k}(X)

of boundary faces of codimension k:
A map f : X! Y between manifolds with corners is smooth if f : C1(Y)!
C1(X): It is said to be a b-map if it behaves well with respect to the bounday hy-
0G
persurfaces in the sense that if; for G 2 M1(Y); are boundary dening functions
for the boundary hypersurfaces of Y; then
Y

f\colon X\longrightarrow Y

f^{*}\colon{\mathcal{C}}^{\infty}(Y)\longrightarrow

{\mathcal{C}}^{\infty}(X)

\rho_{G}^{\prime}

G\in M_{1}(Y)

(17.2)

\begin{aligned}{f^{*}\rho_{G}^{\prime}=b_{G}\prod_{H\in M_{1}(X)}}&{{}\rho_{H}^{e(H,G)}\ {\operatorname{w i t h}}\ 0<b_{G}\in\mathcal{C}^{\infty}(X)}\\ {}&{{}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \

---

If the second case does not occur then f is said to be an interior b-map. The ‘boundary exponents’ e(H; G) of a b-map are necessarily non-negative integers (since it is
assumed to be smooth).
For manifolds with corners there is, apart from the usual tangent bundle T X;

f

e(H,G)

For manifolds with corners there is, apart from the usual tangent bundle T X;
b
a ‘b-tangent bundle’ T X: As with the standard tangent bundle this is dened
from vector elds. Thus let Vb(X) be the space of all vector elds on X which are
tangent to all boundaries. In local coordinates V 2 Vb(X) if it is of the form

T X

^{\mathrm{b}}T X

\mathcal{V}_{\mathrm{b}}(X)

V\in\mathcal{V}_{\mathrm{b}}(X)

V=a_{1}x_{1}\frac{\partial}{\partial x_{1}}+\cdots+a_{k}x_{k}\frac{\partial}{\partial x_{k}}+a_{k+1}\frac{\partial}{\partial y_{1}}+\cdots+a_{n}\frac{\partial}{\partial y_{n-k}}

with the coecients general smooth functions of x and y: This means that the
b
elements of Vb(X) form all the sections of a vector bundle, T X; over X: More
formally the bre at any point p is

x

\mathcal{V}_{\mathrm{b}}(X)

^{\mathrm{b}}T X

{}^{\mathrm{b}}T_{p}X=\mathcal{V}_{\mathrm{b}}(X)/\mathcal{I}_{p}\cdot\mathcal{V}_{\mathrm{b}}(X)

where IpC1(X) is the ideal of functions vanishing at p:

\mathcal{I}_{p}\subset\mathcal{C}^{\infty}(X)

Section 18: Blow-up.

p

A p-submanifold, S; of a manifold with corners, X; is a subset with the property that each of its points, s; has a coordinate neighbourhood with coordinates
x1; : : :; xk; y1; : : :; yn ksuch that the boundary hypersurfaces of X through s are
locally given by xi= 0 for i = 1; : : :; k and in terms of which

x_{i}=0

i=1,\ldots,k

S=\{x_{i}=0,y_{j}=0,i=1,\ldots,k^{\prime},j=1,\ldots,q\},

where either k0 or q can vanish. The ‘p’ is short for product since there is a local
decomposition of X as the product of intervals and half-intervals in terms of which
S is a product. A boundary face is always a p-submanifold.
If S X is a closed p-submanifold then ‘X blown up along S’ is a new manifold

\ \mathbf{}_{\mathbf{p}}^{\prime}

If S X is a closed p-submanifold then ‘X blown up along S’ is a new manifold
with corners obtained by introducing polar coordinates in the normal directions
to S at S: Thus X is unchanged away from S but S itself is replaced by a new
boundary hypersurface the ‘front face’ of the blow up. The blown-up manifold is
denoted [X; S] it comes with a natural (blow-down) map [X; S] : [X; S]! X
which is a dieomorphism of the complement of [X; S]; the front face, onto the
complement of S; it is a b-map. Smooth functions on [X; S] are simply (bounded)
functions of X which are smooth when expressed in terms of local polar coordinates
in the normal directions to S:
The lift, [X; S](C) of a closed subset C X under the blow up of S is dened

S\subset X

S^{()}

\ X;S]

\beta[X;S]\colon[X;S]\longrightarrow X

S{\rangle}

\beta^{*}|X;S|(C)

The lift, [X; S](C) of a closed subset C X under the blow up of S is dened
1
in case C is the closure of C n S to be the closure in [X; S] of (C n S) and in case
1
C S to be (C); otherwise it is not dened. If S1 S2 X are both closed

C\subset X

C\backslash S

[X;S]

\beta^{-1}(\tilde{C\}}\backslash S\mathcal

C\subset S

\beta^{-1}(C)

S_{1}\subset S_{2}\subset X p-submanifolds then [X; S1](S2) [X; S1] and [X; S2](S1) [X; S2] are also
p-submanifolds and there is a natural isomorphism

\beta^{*}[X;S_{1}](S_{2})\subset[X;S_{1}]

\beta^{*}[X;S_{2}](S_{1})\subset[X;S_{2}]

(18.1)

[X;S_{1};S_{2}]\equiv[X;S_{2};S_{1}]

where [X; S1; S2] = [[X; S1]; [X; S1](S2)] etc.
Two p-submanifolds are said to be p-transversal if at each point of their intersec-

Two p-submanifolds are said to be p-transversal if at each point of their intersection there is a local product decomposition, simultaneously for the manifold and for
each of the submanifolds, such that each factor appears in at least one of the submanifolds. The commutativity result (18.1) again holds for two closed p-transversal
p-submanifolds (but not more generally).

Section 19: b-brations.

For an interior b-map there is a naturally dened b-dierential

(19.1)

{}^{\mathrm}b{{}}f_{*}\colon{}^{\mathrm{b}}T_{p}X\longrightarrow{}^{\mathrm{b}}T_{f(p)}Y

and, as in the category of manifolds without boundary, we distinguish certain maps
by properties of the dierential. If the b-dierential is always surjective, as a map
(19.1), then f is said to be a b-submersion. The blow-down map for the blow up of
a boundary face is a b-submersion. At a boundary point of codimension k the span
b b
of the xi@=@xiforms a natural subspace, the b-normal space, NpX TpX: For
b b
a b-map the b-dierential always maps NpX into Nf (p)Y: If f is a b-submersion
and in addition the map

x_{i}\partial/\partial x_{i}

{}^{\mathrm{b}}N_{p}X\subset{}^{\mathrm{b}}T_{p}X

{\mathrm{b}}N_{p}X

{\mathrm{b}}^{\ }!\!N_{f(p)}Y

(19.2)

{}^{\mathrm}b{{}}f_{*}\colon{}^{\mathrm{b}}N_{p}X\longrightarrow{}^{\mathrm{b}}N_{f(p)}Y

is also always surjective then f is said to be a b-bration. Such b-brations are
important because of the properties of the push-forward map, i.e. integration over
the bres, dened by them. For a b-submersion the additional condition required
for the map to be a b-bration is combinatorial. It is equivalent to the requirement
that no boundary hypersurface of X be mapped by f into the intersection of two
(or more) boundary hypersurfaces of Y: A non-trivial blow-down map (i.e. except
in the case of the blow up of a hypersurface) is not a b-bration.
For a p-submanifold the relative b-tangent bundle is dened to be

For a p-submanifold the relative b-tangent bundle is dened to be

\begin{array}{r l}{{}}&{{{}^{\sf b}}_p(S;X)=\left\{\boldsymbol v\in{}^{\sf b}T_{p}X;\exists\ V\in\mathcal{V}_{\mathrm{b}}(X;S)\mathrm{~w i t h~}V(\boldsymbol p)=\boldsymbol v\right\}}\\ {}&{{}}&\\{}&}{{{\mathcalmathcal V V}_{\mathrm{b}}(X;S)=\left\{V\in\mathcal{V}_{\mathrm{b}}(X);V\mathrm{~i s~t a n g e n t~t o~}S\right\}.}\end{array}

(19.3)

Notice that if S is an interior p-submanifold, meaning that k0 = 0; then this is
b
just the closure in T X of the ordinary tangent space of S at its interior points.
For a boundary p-submanifold the parts lying over it of the b-normal spaces to
b
the boundary hypersurfaces which contain it are always in T (S; X): Thus its bre

k^{\prime}=0

^{\mathrm{b}}T X

^\mathrm{b}T(S;X)

---

dimension is actually larger than the dimension of S: In either case any section
b
v 2 C1(S; T (S; X)) can be extended to an element V 2 Vb(X; S) and conversely
b
an element of Vb(X) is in Vb(X; S) only if the section of C1(X; T X) it denes
b
restricts to S to be a section of T (S; X):
b
If f : X! Y is an interior b-map, with b-dierential f ; then S is said to be

v\in\mathcal{C}^{\infty}(S;{}^{\mathrm{b}}T(S;X))

V\in\mathcal{V}_{\mathrm{b}}(X;S)

\mathcal{V}_{\mathrm{b}}(X)

\mathcal{V}_{\mathrm{b}}(X;S)

{\mathcal C^^{\\infty}}(X;{}^{\mathfrak{b}}T X)

{\mathrm{b}}T(S;X)

b
If f : X! Y is an interior b-map, with b-dierential f ; then S is said to be
b-transversal to f (or f to be b-transversal to S) if

f\colon X\longrightarrow Y

f_{*}

(19.4)

^}{\mathrm{b}}T_{p}(S;X)\oplus\mathrm{n u l l}({}^{\mathrm{b}}f_{*}\mid{}^{\mathrm{b}}T_{p}X)={}^{\mathrm{b}}T_{p}X\;\;\;\forall\;p\in S.

Lemma 12. If S B where B 2 M0(X) is a boundary face of X then the transversality of an interior b-map f : X! Y to S is equivalent to the transversality of S
as a submanifold of B to fB; dened as the interior b-map give by f restricted to
B but with range space the smallest boundary face of Y containing f (B):

I\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!\!

B\in M^{\prime}(X)

f\colon X\longrightarrow Y

f_{B}

The following result involving this notion of tranversality gives a sucient condition for a b-map dened by blow up to be a b-submersion.

Lemma 13. If f : X! Y is a b-submersion between compact manifolds with
boundary and S X is a p-submanifold which is b-transversal to f then the
composite map f0 = f [X; S] is a b-submersion from [X; S] to Y:

f\colon X\longrightarrow\thinspace

S\;\subset\;X

f^{\prime}=f\circ\beta[X;S]

Similarly there is a sucient condition for a b-bration to lift under blow up to
a b-bration.

Proposition 16. If f : X! Y is a b-bration between compact manifolds
with boundary and S X is a p-submanifold which is b-transversal to f and such
that f (S) is not contained in any boundary fact of Y of codimension 2 then the
composite map f0 = f [X; S] is a b-bration from [X; S] to Y:

f\colon X\;\longrightarrow\;Y

S\subset X

f(S)

f^{\prime}=f\circ\beta[X;S]

Section 20: Distributions and operations.
In the main we are concerned with conormal distributions. Let X be a compact

In the main we are concerned with conormal distributions. Let X be a compact
manifold with corners and let a be a multi-order in the sense of a map a : M1(X)!
a
R; so a(H) 2 R for each boundary hypersurface H: Then L1(X) is the space of
(equivalence classes of) measurable functions on X such that
Y

M_{1}(X)\longrightarrow\qquad

{\mathfrak{a}}(H)\in\mathbb{R}

\rho^{\mathfrak{a}}L^{\infty}(X)

\rho^{-\mathfrak{a}}u\in L^{\infty}(X),\ \rho^{\mathfrak{a}}=\prod_{H\in M_{1}(X)}\rho_{H}^{\mathfrak{a}(H)}.

The basic space of conormal distributions (the elements are functions) with multiorder a is:

(20.1)

\mathcal{A}^{\mathfrak{a}}(X)=\{u\in\rho^{\mathfrak{a}}L^{\infty}(X);\operatorname{D i f f}_{\mathrm{b}}^{*}(X)u\subset\rho^{\mathfrak{a}}L^{\infty}(X)\}\,.

If 0 stands for the multiorder assigning 0 to all boundary hypersurfaces then
b a a+b
C1(X) A0(X): Clearly for any two multiorders A (X) = A (X): We can
a
then say u 0 at H for u 2 A (X) if
\

{\mathcal{C}}^{\infty}(X)\subset{\mathcal{A}}^{0}(X)

\rho^{\mathfrak{b}}\mathcal{A}^{\mathfrak{a}}(X)=\mathcal{A}^{\mathfrak{a}+\mathfrak{b}}(X)

u\equiv0

u\in\mathcal{A}^{\mathfrak{a}}(X)

(20.2)

u\in\bigcap_{\mathfrak{b}_{j}}\mathcal{A}^{\mathfrak{b}_{j}}(X),\ \mathfrak{b}_{j}(G)=\mathfrak{a}(G)\ \forall\ G\neq H,\ \mathfrak{b}_{j}(H)=j.

---

n
Lemma 14. Under radial compactication of R

\mathbb{R}^{n}

(20.3)

\mathbb{S P}^{*}\colon\mathcal{A}^{a}(\mathbb{S}_{+}^{n})\longrightarrow S^{-a}(\mathbb{R}^{n})

is an isomorphism.

m;a
As well as these space we also consider spaces I (X; S) of conormal distributions associated to a closed interior p-submanifold S; here m is the order of the
singularity across S and a is the multiorder at the boundary as before. These are
a direct generalization of the conormal distributions introduced by Hormander [4]
in the case of a submanifold of a manifold without boundary. Away from S an
m;a a
element of I (X) must reduce to an element of A (X): Near S but away from
m
the boundary it must reduce to an element of I (X; S) as dened in the interior
case, i.e.
Z

I^{m,\mathfrak{a}}(X,S)

S[

S

{\mathcal{A}}^{{\mathfrak{a}}}(X)

I^{m,{\mathfrak{a}}}(X)

I^{m}(X;\dot{S})

(20.4)

u=\int_{{\mathbb{R}}^{s}}e^{i y^{\prime}\cdot\eta^{\prime}}a(y^{\prime\prime},\eta^{\prime})d\eta^{\prime}

where y = (y0; y00) are local coordinates with S = fy0 = 0g locally, s is the codi-
1 1
mension of S and a is a symbol of order M = m s + n; n = dim X :
2 4

\ \ y\,\\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\\ \\

S=\{y^{\prime}=0\}

\begin{array}{r}{M=m-\frac{1}{2}s+\frac{1}{4}n\\,dot n\\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \

(20.5)

|(D_{y^{\prime\prime}})^{\gamma}(D_{\eta^{\prime}})^{\beta}a(y^{\prime\prime},\eta^{\prime})|\leq C_{\beta,\gamma}(1+|\eta^{\prime}|)^{M-|\beta|},\;\forall\;\beta\mathrm{~a n d~}\gamma.

Near a boundary point of S of codimension k in X there are (by denition) product
coordinates x; y0; y00 where xi0 locally, for i = 1; : : :; k and the y0 still dene S:
0
Then we require that (20.4) still hold with a replaced by a(x; y00;) satisfying in
place of (20.5) the estimates

x,y^{\prime},y^{\prime\prime}

x_{i}\geq0

i=1,\ldots,k

y^{\prime}

a(x,y^{\prime\prime},\eta^{\prime})

(20.6) j(xD

20.6)\;\left|(x D_{x})^{\alpha}(D_{y^{\prime\prime}})^{\gamma}(D_{\eta^{\prime}})^{\beta}a(x,y^{\prime\prime},\eta^{\prime})\right|\leq C_{\alpha,\beta,\gamma}a^{\mathfrak{x}}(1+|\eta^{\prime}|)^{M-|\beta|},\;\forall\;\alpha,\;\beta\;\mathrm{a n d}\;\gamma.

Here xDx= (x1Dx1; x2Dx2: : :; xkDxk):
Lemma 14 shows that under radial compactication in the bre,

\ D_{x}=\left(x_{1}D_{x_{1}},x_{2}D_{x_{2}}\ldots,x_{k}D_{x_{k}}\right)

x x1 x2 k xk
0
Lemma 14 shows that under radial compactication in the bre,; variables
(20.6) reduces to the conormal estimates (20.1). That is, assuming it has compact
support in x and y00; a satises (20.6) if and only if

\eta^{\prime}

y^{\prime\prime}

a=\operatorname{S P}_{\eta^{\prime}}^{*}(a^{\prime}),\;a^{\prime}\in\mathcal{A}^{\mathfrak{b}}([0,\infty)^{k}\times\mathbb{R}^{n-s-k}\times\mathbb{S}_{+}^{s})

s
where b assigns order M to the boundary of S+and the appropriate entry of a
to the boundaries xi= 0:
We refer to [9] for a treatment of the coordinate transformation and symbolic

\mathbb{S}_{+}^{s}

-M

i
We refer to [9] for a treatment of the coordinate transformation and symbolic
properties of these various space of conormal distributions and for a discussion of the
pull-back and push-forward operations on conormal distributions. The importance
of b-brations lies principally in the fact that under them integrable conormal
densities with full asymptotic expansions push forward to have the same property.

---

Appendix B. Scattering calculus

We now outline a directly global approach to the scattering calculus dened in
x4. As already noted the properties of the calculus are easily deduced from the
general Weyl calculus of Hormander. The present approach allows this calculus
to be integrated more directly with others, including both the boundary (‘b’) and
cusp (‘c’) calculi.

Section 21: Stretched spaces.

In the sense of the general approach to degenerate problems pursued in [8] the
single space for the scattering calculus is just the compact manifold with boundary,
X; itself. For simplicity of notation we shall assume that the boundary of X is
connected. To dene the double space we start with the double space for the
b-calculus:

(21.1)

X_{\mathrm{b}}^{2}=[X^{2};(\partial X)^{2}].

2
The diagonal lifts to a p-submanifoldbXbwhich meets the boundary only in
the interior of the front face for the blow up (21.1). The scattering double space is
then dened to be

\Delta_{\mathrm{b}}\subset X_{\mathrm{h}}^{2}

(21.2)

X_{\mathrm{s c}}^{2}=[X_{\mathrm{b}}^{2};\partial\Delta_{\mathrm{b}}].

2
Lemma 15. The diagonal lifts to a p-submanifoldscXscwhich meets the
boundary only at the front face for the blow up (21.2) and the stretched projections
2
sc;F: X2sc! X; F = L; R; are b-brations which are transversal to the lifted
diagonal and give a commutative diagram:

\Delta_{\mathrm{s c}}\,\subset\,X_{\mathrm{s c}}^{2}

\pi_{\mathrm{s c},F}^{2}\colon X_{\mathrm{s c}}^{2}\longrightarrow X,\,F=L,R

(21.3)

Proof: The stretched projections are obtained by composition of the blow-down
2 2
map from Xscto X2 with the projectionsF; for F = L; R: These are all b-maps,
hence so are the stretched projections.
2;R 2;L 2
It is shown in [8] that the stretched projections, and; from X to X are

X_{\mathrm{s c}}^{2}

\pi_{F}^{2}

X^{2}

F=L,R

\pi_{\mathrm{b},R}^{2}

2;R 2;L 2
It is shown in [8] that the stretched projections,bandb; from Xbto X are
both b-brations. In fact that they are b-submersions follows from Lemma 13 since
they are the composites of the blow-down map for (21.1) and the projections, from

X_{\mathrm{b}}^{2}\ .

---

2
X2 to X; which are b-submersions transversal to (@X) : Since the range space X
is a manifold with boundary it follows automatically that they are b-brations.
2 ;L 2 ;R
The same argument shows that the stretched projections and are b-

(\partial X)^{2}

X^{2}

X

2 ;L 2 ;R
The same argument shows that the stretched projectionsscandscare b-
2;L
brations. Since they are the composites of the blow-down map for (21.2) withb
2;R
andbit suces to check that these two maps are b-transversal to @b: In fact
Vb(X) lifts under either map to be transversal tob; so certainly the null space of
either b-stretched projection is b-transversal to @bin the sense of (19.4).
The commutativity of (21.3) follows directly from the denitions of the various

\pi_{\mathrm{s c},L}^{2}

\pi_{\mathrm{s c},R}^{2}

\pi_{\mathrm{b},R}^{2}

\pi_{\mathrm{b},L}^{2}

\mathcal{V}_{\mathrm{b}}(X)

\Delta_{\mathrm{b}}

\partial\Delta_{\mathrm{b}}

\partial\Delta_{\mathrm{k}}

b
The commutativity of (21.3) follows directly from the denitions of the various
maps. Similarly the fact that the diagonal lifts to a p-submanifoldscfollows from
2 ;L 2 ;R
the lifting results of [8;Chapter 5]. Thus it only remains to show thatscandsc
2
are transversal to this lifted diagonal. Consider the lift to Xscof the Lie algebra
Vsc(X); i. e. xVb(X) for any boundary dening function x: As has already been
2
noted the Lie algebra Vb(X) lifts to Xbto span a Lie algebra W which is transversal
2
tob: Sincebmeets the boundary of Xbonly in the interior of the front face
2
for the blow up (21.1) it follows that Vsc(X) lifts to span W Vb(Xb; @b) near
2 ;L 2 ;R 2
@b: Certainly then Vsc(X) lifts underscorscinto Vb(Xsc): Moreover the
transversality of W tobimplies the transversality of the lift of W to the lift of
b; i.e. tosc:

\Delta_{\mathrm{s c}}

\pi_{\mathrm{s c},L}^{2}

\mathcal{V}_{\mathrm{s c}}(X)

X_{\mathrm{s c}}^{2}

\pi_{\mathrm{s c},R}^{2}

x\mathcal{V}_{\mathrm{b}}(X)

\mathcal{V}_{\mathrm{b}}(X)

X_{\mathrm{b}}^{2}

\Delta_{\mathrm{b}}

\Delta_{\mathrm{b}}

X_{\mathrm{b}}^{2}

\mathcal{V}_{\mathrm{s c}}(X)

\rho\mathcal{W}\subset\mathcal{V}_{\mathrm{b}}(X_{\mathrm{b}}^{2};\partial\Delta_{\mathrm{b}})

\partial\Delta_{\mathrm{b}}

\mathcal{V}_{\mathrm{s c}}(X)

\pi_{\mathrm{s c},L}^{2}

\mathcal{V}_{\mathrm{b}}(X_{\mathrm{s c}}^{2})

\pi_{\mathrm{s c},R}^{2}

\Delta_{\mathrm{b}}

\Delta_{\mathrm{b}}

\Delta_{\mathrm{s c}}

\rho W

Section 22: Scattering pseudodierential operators.

Using the denitions and properties of the sc-stretched product discussed in x21
we dene the small calculus of sc-pseudodierential operators and show that it coincides with the denition by localization given in x4. To dene these operators we
rst examine the identity operator for the purposes of normalization. By the scatsc 1 n
tering density bundle we shall mean the weighted density bundle X = x X
where X is the usual density bundle and n = dim X: To reduce the number of
dierent bundles involved to a minimum we shall consider the identity operator
1 sc1
acting on the sc--density bundle2X:
2
Let (x; y) be local coordinates near the boundary of X; with x a boundary dening

^{\mathrm{s c}}{\Omega X}=x^{-1-n}{\Omega X}

n=\dim X

\ ^{{\mathrm{s c}}}\Omega^{\frac{1}{2}}X

2
Let (x; y) be local coordinates near the boundary of X; with x a boundary dening
function and the yjfor j = 1; : : :; n tangential coordinates. The Schwartz kernel of
Id is the half density

(x,y)

y_{j}

j=1,\ldots,n

(22.1)

\kappa(\operatorname{I d})=\delta(x-x^{\prime})\delta(y-y^{\prime})\frac{(x^{\prime})^{\frac{1}{2}(n+2)}|d x d y d x^{\prime}d y^{\prime}|^{\frac{1}{2}}}{x^{\frac{1}{2}(n+2)}}

where (x; y) and (x0y0) are these coordinates in the left and right factors of X: The
support of (Id) is contained in the diagonal and we wish to consider the form it
2 2
takes when lifted from X2 to Xsc: Lifting rst to Xbwe can use as coordinates
near @bthe variables s = x=x0; y; x0 and y0: In terms of these coordinates (Id)
becomes

(x,y)

(x^{\prime}y^{\prime})

\kappa(\mathrm{I d})

X^{2}

X_{\mathrm{s c}}^{2}

X_{\mathrm{b}}^{2}

\partial\Delta_{\mathrm{b}}

s=x/x^{\prime},\,y,\,x^{\prime}

y^{\prime}

(22.2)

\kappa(\operatorname{I d})=\delta(s-1)\delta(y-y^{\prime})\frac{|d s d x^{\prime}d y d y^{\prime}|^{\frac{1}{2}}}{(x^{\prime})^{\frac{1}{2}}s^{\frac{1}{2}(n+2)}}.

---

2
In a neighbourhood of @scXscthe coordinates X = (s 1)=x0; Y = (y y0)=x0;
x0 and y0 are valid and in terms of them

\partial\Delta_{\mathrm{s c}}\subset X_{\mathrm{s c}}^{2}

x^{\prime}

y^{\prime}

(22.3)

\kappa(\mathrm{I d})=\delta(X)\delta(Y)(x^{\prime})^{-{\frac{1}{2}}(n+2)}|d x^{\prime}d X d Y d y^{\prime}|^{\frac{1}{2}}.

In view of this computation we dene the kernel density bundle (for operators
on sc-half-densities) by

(22.4)

\mathrm{K D}_{\mathrm{s c}}^{\frac{1}{2}}=\rho_{\mathrm{s f}}^{-\frac{1}{2}(\dim X+1)}\Omega^{\frac{1}{2}}(X_{\mathrm{s c}}^{2})

2 2
wheresf2 C1(Xsc) is a dening function for the ‘scattering front face’ sf(Xsc)
which is the front face for the blow up (21.2).
Before dening the calculus of scattering pseudodierential operators note that

\rho_{\mathrm{s f}}\,\in\,\mathcal{C}^{\infty}(X_{\mathrm{s c}}^{2})

Before dening the calculus of scattering pseudodierential operators note that
the lifts of the basic vector elds x2@xand x@yfrom the left factor of X2 to a
2
neighbourhood of the interior of sf Xscare easily computed using the same
2
coordinates. Thus near @bin Xbthey become

\left(X_{\mathrm{s c}}^{2}\right)

x^{2}\partial_{x}

x\partial_{y}

X^{2}

\subset\ X_{\mathrm{s c}}^{2}

\partial\Delta_{\mathrm{b}}

X_{\mathrm{b}}^{2}

x^{\prime}s^{2}\partial_{s},\ x^{\prime}s\partial_{y}.

2
Lifting further to Xscgives

X_{\mathrm{s c}}^{2}

(22.5)

(1+x^{\prime}X)^{2}\partial_{X},\ \partial_{Y}

in the region of validity of the coordinates.
Using the kernel density bundle from (22.4) we now dene the small calculus,

Using the kernel density bundle from (22.4) we now dene the small calculus,
with weight l 2 R and order m 2 R as given by the space of kernels
n o

l\in\mathbb{R}

m\in\mathbb{R}

(22.6)

\Psi_{\mathrm{s c c}}^{m,l}(X;{}{{}}^{mathrm\ s s c}\Omega^{\frac{1}{2}})=\left\{\kappa\in\mathcal{A}^{m,l}(X_{\mathrm{s c}}^{2},\Delta_{\mathrm{s c}};\mathrm{K D}_{\mathrm{s c}}^{\frac{1}{2}});\kappa\equiv0\ \mathrm{a t}\ \partial X_{\mathrm{s c}}^{2}\setminus\mathrm{s f}(X_{\mathrm{s c}}^{2})\right\}.

m;l;1 2 2
Here A (Xsc;sc) is the space of conormal distributions on Xscwith respect
to the lifted diagonal, as dened in x20. We dene a smaller space by replacing
m
these conormal distributions by the subspace Ios(X; S) of 1-step polyhomogeneous
(‘classical’) conormal distributions dened as in [4] by extension across the boundk 2 k;0 2
ary (see [8]). In particular the elements of Ios(Xsc;sc) I (Xsc;sc) are C1
2
near boundary hypersurfaces of Xscother than sf : Thus the vanishing in Taylor
series at these boundary hypersurfaces, written 0 in (22.6), is well dened.
Then we dene, for l 2 Z;
n o

X_{\mathrm{s c}}^{2}

\mathcal{A}^{m,l,\infty}(X_{\mathrm{s c}}^{2},\Delta_{\mathrm{s c}})

I_{\mathrm{o s}}^{m}(X;S)

I_{\mathrm{o s}}^{k}(overset\\\ _{X_{\mathrm{s c}}^{2}},\Delta_{\mathrm{s c}})\subset I^{k,0}(X_{\mathrm{s c}}^{2},\Delta_{\mathrm{s c}})

\mathcal{C}^{\infty}

X_{\mathrm{s c}}^{2}

l\in\mathbb{Z}

\kappa\equiv0

(22.7)

\Psi_{\mathrm{s c}}^{m,l}(X;{}^{c}\Omega^{\frac{1}{2}})=\left\{\kappa\in\rho_{\mathrm{s l}}^{l l}I_{\mathrm{o s}}^{m m}(X_{\mathrm{s c}}^{2},\Delta_{\mathrm{s c}};\mathrm{K D}_{\mathrm{s c}}^{\frac{1}{2}});\kappa\equiv0\mathrm{~a t~}\partial X_{\mathrm{s c}}^{2}\setminus\mathrm{s f}(X_{\mathrm{s c}}^{2})\right\}.

2
The blow-ups involved in the denition of Xscare all of boundary p-submanifolds.
2
Thus the spaces of extendable distributions on X2 and Xscare canonically isomorphic. In particular the kernels in (22.6) can be identied as the kernels of continuous
linear operators

X_{\mathrm{s c}}^{2}

X^{2}

X_{\mathrm{s c}}^{2}

(22.8)

A\in\Psi_{\mathrm{s c c}}^{m,l}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}})\Longrightarrow A\colon\dot{\mathcal{C}}^{\infty}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}})\longrightarrow\mathcal{C}^{-\infty}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}}).

We simply have to show that these are precisely the operators dened by (4.1) and
(4.2).

---

Proposition 17. The denitions (22.6) and (22.7) give the same spaces of kernels
as dened by localization in x4.

\S4

n
Proof: First we show that the two denitions coincide for S+; i.e. under SP acting
in each factor the space of kernels xed by (22.6) is mapped precisely to the space
of kernels determined by (4.1) and (4.2). Consider an operator of this type on
n
R : The spaces of kernels are easily seen to be the same in the interior. Radial
0
compactication is represented by the change of variable to z = =x; z0 = =x0:
Moreover integration by parts shows that as x # 0 with x0 > 0; or x0 # 0 with x > 0;
0
or in 6= as both x # 0 and x0 # 0 the kernel
Z

\mathbb{S}_{\ }^{n}

\mathbb{R}^{n}

z=\theta/x,\,z^{\prime}=\theta^{\prime}/x^{\prime}

x\downarrow0

x^{\prime}>0

\theta\neq\theta^{\prime}

x^{\prime}\downarrow0

x>0

x\downarrow0

x^{\prime}\downarrow0

(22.9)

A^{\prime}=\frac{1}{(2\pi)^{n}}\int e^{i(\frac{\theta}{x}-\theta^{\prime}x^{\prime})\cdot\zeta}a_{L}(\theta/x,\zeta)d\zeta

0
is C1 and vanishes rapidly with all derivatives. Thus we may assume that is
small and consider the behaviour as x; x0 # 0:
n
We rst consider the lift of (22.9) to the space (21.1), for X = S : This just

\mathcal{C}^{\infty}

\theta-\theta^{\prime}

x,x^{\prime}\downarrow0

n
We rst consider the lift of (22.9) to the space (21.1), for X = S+: This just
amounts to the introduction of polar coordinates in x and x0 around x = x0 = 0:
The space can be covered locally by the two projective coordinate systems with
variables x0 0 and s 0; where s = x=x0 and x 0 and t 0 where t = x0=x: In
terms of the rst of these
Z

X\,=\,\mathbb{S}_{+}^{n}

x^{\prime}

x=x^{\prime}=0

x^{\prime}\geq0

s\geq0

x\geq0

\mid t\geq(

t=x^{\prime}/x

(22.10)

A^{\prime}=\frac{1}{(2\pi)^{n}}\int e^{i\frac{1}{x^{\prime}}(\frac{\theta}{s}-\theta^{\prime})\cdot\zeta}a_{L}(\theta/x,\zeta)d\zeta.

0 n 1 0 0
Since; 2 S it follows that = =s 6= 0 outside f =; s = 1g:
0
Integration by parts in again shows that A0 is C1 (in the new variables x0; s;;)
and rapidly decreasing as x0 # 0: Notice that the amplitude is conormal with respect
to x = 0 so its singularities are swamped by the rapid decrease. As similar analysis
2
holds in the coordinates x and t; so A0 is C1 on Xbaway fromb:
2 n 0
The boundary of in X; where X = S; is precisely f =; s = 1; x0 = 0g in

\{\theta\,=\,\theta^{\prime},s\,=\,1\}

\theta,\;\theta^{\prime}\,\in\,\mathbb{S}^{n-1}

\mu\,=\,\theta/s-\theta^{\prime}\,\neq\,0

A^{\prime}

\zeta

\mathcal{C}^{\infty}

x^{\prime},s,\theta,\theta^{\prime})

x^{\prime}\downarrow0

x=0

A^{\prime}

\mathcal{C}^{\infty}

\Delta_{\mathrm{b}}

\bar{X_{\mathrm{b}}^{2}}

b b
2 n 0
The boundary ofbin Xb; where X = S+; is precisely f =; s = 1; x0 = 0g in
0
these coordinates. Together with x0 the components of the n vector =s = Z
2
are local dening functions for @b; so the last blow up (21.2) to dene Xscis just
the introduction of polar coordinates in (x0; Z): The blown up manifold is locally
covered by the n + 1 coordinate systems with coordinates Zj; x0=Zjand Zk=Zjfor
j = 1; : : :; n and x0 and u = Z=x0: We concentrate on the last of these, which covers
a neighbourhood of the lifted diagonalscrepresented locally as u = 0: In terms
of these coordinates (22.10) becomes
Z

\Delta_{\mathrm{b}}

X_{\mathrm{b}}^{2}

\left\{\theta=\theta^{\prime},s=1,x^{\prime}=0\right\}

X=\mathbb{S}_{+}^{n}

x^{\prime}

\theta/s-\theta^{\prime}=Z

\partial\Delta_{\mathrm{b}}

X_{\mathrm{s c}}^{2}

(x^{\prime},Z)

Z_{k}/Z_{j}

Z_{j},\,x^{\prime}/Z_{j}

(22.11)

j=1,\ldots,n

x^{\prime}

u=Z/x^{\prime}

\Delta_{\mathrm{s c}}

u=0

A^{\prime}=\frac{1}{(2\pi)^{n}}\int e^{i u\cdot\zeta}a_{L}(\theta/x,\zeta)d\zeta.

This is the Fourier representation of a general conormal distributions with respect
to u = 0 and x = 0: When the density factors are taken into account this gives

u=0

x=0 precisely the same class of kernels as (22.6). The other coordinate patches are easier
to analyse.
n
This discussion is reversible and shows that, in the case of S; the two spaces

n
This discussion is reversible and shows that, in the case of S+; the two spaces
of operators are the same. Since the original denition is by localization, and the
denition in (22.6) is obviously coordinate independent the general result follows.
The proof for the ‘classical’ operators (22.7) is similar, except that the amplitude

\mathbb{S}_{+}^{n}

The proof for the ‘classical’ operators (22.7) is similar, except that the amplitude
is smooth down to x = 0:

x=0

2
The operator wavefront set of a kernel (22.6) is a subset of Nsc[ (Xsc) CscX
which is empty only for an operator of multiorder 1; 1:

N^{*}\Delta_{\mathrm{s c}}{\cup}\mathrm{f f}(X_{\mathrm{s c}}^{2})\equiv C_{\mathrm{s c}}X

-\infty,\infty

Section 23: Composition.

Although composition properties of the scattering calculus can be shown using
the local denition in x4 we shall briey discuss the alternate ‘global’ approach to:

Proposition 18. Each sc-pseudodierential operator denes a continuous linear
operator

(23.1)

\Psi_{\mathrm{s c c}}^{m,l}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}})\ni A\colon\dot{\mathcal{C}}^{\infty}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}})\longrightarrow\dot{\mathcal{C}}^{\infty}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}})

; sc1
and under composition (X;2) is a biltered algebra,
scc

\Psi_{\mathrm{s c c}}^{*,*}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}})

(23.2)

\Psi_{\mathrm{s c c}}^{m,l}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}})\circ\Psi_{\mathrm{s c c}}^{m^{\prime},l^{\prime}}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}})\subset\Psi_{\mathrm{s c c}}^{m+m^{\prime},l+l^{\prime}}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}}),

with

(23.3)

\Psi_{\mathrm{s c c}}^{m,l}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}})=x^{l}\Psi_{\mathrm{s c c}}^{m,0}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}})\;\forall\;l,m\in\mathbb{R}.

The composition result can be proved by constructing an approriate stretched
triple space, the denition of which is similar to that of the double space but more
involved. The triple product for the b-calculus is

(23.4)

X_{\mathrm{i}}^{3}=[X^{3};(\partial X)^{3};(\partial X)^{2}\times X;\partial X\times X\times\partial X;X\times(\partial X)^{2}].

2
The three partial diagonals, lifted from Xbby the stretched projections, are p-
2
submanifolds which are each isomorphic to Xband which intersect in pairs only in
the lift of the triple diagonal. Let K be the boundary of the lifted triple diagonal;
it is therefore the intersection of the boundary and any two of the lifted partial
diagonals. The three boundary hypersurfaces (assuming for simplicity that X itself
only has one boundary hypersurface) of each of the lifted partial diagonals are
3
boundary p-submanifolds of Xb; the part in the front face of the rst blow up in
(23.4) will be denoted GO; for O = F; S; C: Of the other two boundary hypersurfaces
the one which is in the front face for the corresponding one of the last three blowups in (23.4) will be denoted JO: Thus the intersection of any two of the GOis just

X_{\mathrm{b}}^{2}

X_{\mathrm{b}}^{2}

X_{\mathrm{b}}^{3}

G_{O}

G_{O}

J_{O}

---

K: The JOdo not meet each other, but do meet the corresponding GObut do so
away from K:
With this notation for the lifts of the partial diagonals the triple space can be

G_{O}

J_{O}

With this notation for the lifts of the partial diagonals the triple space can be
dened by

(23.5)

X_{\mathrm{s c}}^{3}=[X_{\mathrm{b}}^{3};K;\mathcal{G};\mathcal{J}]\,[=,\ X_{\mathrm{b}}^{3};\mathcal{K}]

where G = fGF; GS; GCg; J = fJF; JS; JCg and K = G [ J [ fKg has an appropriate order. This iterated blow-up is well dened since on blowing up K the
elements of G become non-intersecting p-submanifolds and the elements of J lift
to non-intersecting p-submanifolds after the rst two blow ups. To prove the composition formula for sc-pseudodierential operators we need the following analogue
of Lemma 15:

\mathcal{G}\:=\:\left\{G_{F},G_{S},G_{C}\right\},\:\mathcal{J}\:=\:\left\{J_{F},J_{S},J_{C}\right\}

\mathcal{K}=\mathcal{G}\cup\mathcal{J}\cup\{K\}

\mathcal{G}

Lemma 16. There are unique maps, which are b-brations, such that the diagram

(23.6)

commutes.

3;O
Proof: In [8;Chapter 6] it is shown that the b-stretched projectionsb; for
O = F; S; C; are b-brations such that the diagram underlying (23.6):

\pi_{\mathrm{b},O}^{3}

O=F,S,C.

(23.7)

is commutative. Then we can proceed much as in the proof of Lemma 15.
The rst task is to dene the sc-stretched projections so that (23.6) is commu-

The rst task is to dene the sc-stretched projections so that (23.6) is commu-
3 ;F
tative. From the inherent symmetry it suces to dene one of the maps, saysc

\pi_{\mathrm{s c},F}^{3} and then show that it is a b-bration. To do so results on the commutativity of
blow up, as in x18, will also be used.
Writing out all the blow ups in (23.5) gives:

Writing out all the blow ups in (23.5) gives:

(23.8)

X_{\operatorname{s c}}^{3}=[mathit X{}_{\operatorname{b}}^{3};\mathit{K};\mathit{G}_{F};\mathit{G}_{S};\mathit{G}_{S};\mathit{G}_{C};\mathit{J}_{F};\mathit{J}_{S};\mathit{J}_{C}].

Here the G’s and J ’s can be freely commuted, amongst themselves, since they lift
to be disjoint in the space in which they are blown up. In fact JFdoes not meet
GSor GCso we also have:

J_{F}

G S_{

G_{C}

(23.9)

X_{\operatorname{s c}}^{3}=[X_{\operatorname{b}}^{3};K;G_{F};J_{F};G_{S};G_{C};J_{S};J_{C}].

Now K is a submanifold of GFso, using the main commutation result, the order
of blow up can be exchanged giving

G\!F\!

(23.10)

X_{\operatorname{s c}}^{3}=[X{}_{\operatorname{b}}^{3};{}G_{F};{}K;{}{}_J_{F};{}_{G};{}G_{S};}\\ \end{matrix{{G}}_{C};{}}J{{}}_S;{}J_C].

3
Recall from (23.4) the denition of Xb; which can be written in the form

X_{\mathrm{b}}^{3}

(23.11)

X_{\mathrm{b}}^{3}=\left X X^{3};I;B_{F};B_{S};B_{C}\right]

3 2
where I = (@X) and BO; for O = F; S; C; are the boundary faces (@X) X; X
2
(@X) and @X X @X respectively. The rst two blow ups can be interchanged
to give

I=(\partial X)^{3}

B_{O}

O=F,S,C.

(\partial X)^{2}\times X,\,X\times

(\partial X)^{2}

\partial X\times X\times\partial X

(23.12)

X_{\mathrm{b}}^{3}=[X^{3};B_{F};I;B_{S};B_{C}]=[X_{\mathrm{b}}^{2}\times X;I;B_{S};B_{C}].

2
Inside XbX; GFmeets the lift of I and but does not meet the lift of BSor BC:
Thus combining (23.12) and (23.10) gives

X_{\mathrm{b}}^{2}\times X,\,G_{F}

B_{S}

B_{C}

\begin{aligned}{X&{{}_{\mathrm{s c}}^{3}=\left[X_{\mathrm{b}}^{2}\times X;G_{F};I;B_{S};B_{C};K;J_{F};G_{S};G_{C};J_{S};J_{C}\right]}\\ {}&{{}\quad=\left[X_{\mathrm{b}}^{2}\times X;G_{F};I;J_{F};B_{S};B_{C};K;G_{S};G_{C};J_{S};J_{C}\right]}\\ \end{aligned}

where the fact that JFdoes not meet the other BO’s or K has been used. Now in
2 2
the space XbX; I is the product of the front face of Xband @X; JFis the product
2
of the boundary of the lifted diagonal in Xband X and GFis the intersection of
these two manifolds. Thus the order of blow up can be changed to give

B_{O}

J_{F}

X_{\mathrm{b}}^{2}\!X\!\

X_{\mathrm{b}}^{2}

J_{F}

X_{\mathrm{b}}^{2}

{\mathcal{G}}_{F}

X_{\mathrm{s c}}^{3}=[X_{\mathrm{b}}^{2}\times X;J_{F};G_{F};I;B_{S};B_{C};K;G_{S};G_{C};J_{S};J_{C}].

2
Finally then we can use the fact that JFis just the lift from XbX of the product
@bX to write

J_{F}

X_{\mathrm{b}}^{2}\times X

\partial\Delta_{\mathrm{b}}\times X

(23.13)

X_{\mathrm{s c}}^{3}=[X_{\mathrm{s c}}^{2}\times X;G_{F};I;B_{S};B_{C};K;G_{S};G_{C};J_{S};J_{C}].

---

3 ;F
Thus (23.13) allows the sc-stretched projectionscto be dened as the product
2 2
of the projection from XscX onto Xscwith the iterated blow-down map from
3 2
Xscto XscX given by (23.13). The commutativity of (23.6) follows immediately
from this denition.
3 ;F
Proposition 16 can be used show that is a b-bration. It suces to show

\pi_{\mathrm{s c},F}^{3}

X_{\mathrm{s c}}^{2}\times X

X_{\mathrm{s c}}^{2}

X_{\mathrm{s c}}^{3}\,\mathrm{t o}\,\dot{X_{\mathrm{s c}}^{2}}\times X

3 ;F
Proposition 16 can be used show thatscis a b-bration. It suces to show
that at each stage of the sequence of blow-ups in (23.13) the composite of the
2
projection to Xscwith the composite blow-down map at that stage is a b-bration
which is b-transversal to the next submanifold to be blown up with the image
2
of this submanifold meeting the interior of Xscor the interior of some boundary
2
hypersurface of Xsc:
Using the sc-stretched projections in (23.6) the composition formula follows from

\pi_{\mathrm{s c},F}^{3}

X_{\mathrm{s c}}^{2}

X_{\mathrm{s c}}^{2}

X_{\mathrm{s c}}^{2}

sc
Using the sc-stretched projections in (23.6) the composition formula follows from
the pull-back and push-forward results of [9] since the composite kernel of C = A B
is given by

C=A\circ B

(23.14)

C=(\pi_{\mathrm{s c},C}^{3})_{*}\left((\pi_{\mathrm{s c},F}^{3})^{*}A\cdot(\pi_{\mathrm{s c},S}^{3})^{*}B\right).

Section 24: Symbol map and normal operator.
The symbol mapping is dened directly from the symbol map for conormal dis-

The symbol mapping is dened directly from the symbol map for conormal distributions dened by Hormander in [4], it is also simply the smooth extension of
the symbol mapping, in the usual sense, in the interior.

Proposition 19. The symbol mapping for conormal distributions, applied to
(22.8) for l = 0; gives a short exact sequence

l=0

(24.1)

0\longrightarrow\Psi_{\mathrm{s c}}^{m-1,0}(X,{}^{\mathrm{s c}}\Omega^{\frac{1}{2}})\longrightarrow\Psi_{\mathrm{s c}}^{m,0}(X,{}^{\mathrm{s c}}\Omega^{\frac{1}{2}})\stackrel{\sigma_{m}}{\longrightarrow}S^{[m]}({}^{\mathrm{s c}}T^{*}X)\longrightarrow0

which is multiplicative:

(24.2)

4begin.array}{r}{{4.2)\,\,\sigma_{m+m^{\prime}}(A{!B})=\sigma_{m}(A){\cdot}\sigma_{m^{\prime}}(B),\,A\in\Psi_{\mathrm{s c}}^{m,0}(X;{{}^{s c}}\Omega^{\frac{1}{2}}),\,B\in\Psi_{\mathrm{s c}}^{m^{\prime},0}(X;{{}^{s c}}\Omega^{\frac{1}{2}}).}\end{array}

The symbol is principally related to regularity. The normal operator is related
to growth near the boundary. On any Euclidian space consider

(24.3)

I^{m}\mathcal{S}(\mathbb{R}^{n})=I_{c}^{m-\frac{1}{4}n}(\mathbb{R}^{n};\{0\})+\mathcal{S}(\mathbb{R}^{n})

where the rst term is the space of conormal distributions of compact support
associated to f0g: This is obviously invariant under linear transformations so can
be extended to a similar space on the bres of a vector bundle U over a manifold
with boundary X by setting
m+1(N n)
m 4
(24.4) I S(U) = Ic(U; O) + S(U)

I^{m}\mathcal{S}(U)=I_{c}^{m+\frac{1}{4}(N-n)}(U;O)+\mathcal{S}(U)

where N and n are the base and bre dimensions of U; O is the zero section of
U and S(U) C1(U) is the space of smooth functions which decrease rapidly at
innity, with all derivatives. This is always a ltered algebra, with the product
given by convolution on the bres.

(24.4)

{\mathcal{S}}(U)\subset{\mathcal{C}}^{\infty}(U)

---

Proposition 20. There is a well-dened normal operator, Nsc; on the small
calculus which gives a short exact sequence for each m; l
(24.5)
1 1 N

N_{\mathrm{s c}}

0\longrightarrow\Psi_{\operatorname{s c}}^{m,l+1}(X;{}^{\operatorname{s c}}\Omega^{\frac{1}{2}})\longrightarrow\Psi_{\operatorname{s c}}^{m,l}(X;{}^{\operatorname{s c}}\Omega^{\frac{1}{2}})\xrightarrow{N_{\operatorname{s c}}}I^{m}\mathcal{S}^{(\operatorname{s c}}T_{\partial X}X;|N^{*}\partial X|^{l})\longrightarrow0

and which is a ltered algebra homomorphism.

From the fact that both the symbol map and normal operator are dened by
commutative homomorphism the commutator of two operators is of lower order in
both senses:

(24.6)

\begin{array}{r l}&{A\in\Psi_{\mathrm{s c}}^{m,k}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}})\mathrm{~a n d~}B\in\Psi_{\mathrm{s c}}^{m^{\prime},l}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}})}\\ &{\qquad\Longrightarrow[A,B]\in\Psi_{\mathrm{s c}}^{m+m^{\prime}-1,k+l+1}(X;{}^{\mathrm{s c}}\Omega^{\frac{1}{2}}).}\end{array}

For application to the limiting absorption principle it is important to nd a formula
for the normal operator of such a commutator. The symbol of the commutator is
given directly in terms of the Poisson bracket of the symbols and a similar result
holds for the normal operator.

Proposition 21. For the commutator in (24.6)

(24.7)

\widehat{N}_{\operatorname{s c}}([A,B])=\frac{1}{i}\{\widehat{N}_{\operatorname{s c}}(A),\widehat{N}_{\operatorname{s c}}(B)\}_{\operatorname{s c}}

where the Poisson bracket extends by continuity from the interior to dene a bilinear
form
k sc l sc k+l+1 sc
x C1( T X) x C1( T X)! x C1( T X)

x^{k}\mathcal{C}^{\infty}({}^{\operatorname{s c}}T^{*}X){}\times{}\ x^{l ell}\mathcal{C}^{\infty}({}^{\operatorname{s c}}T^{*}X){}\longrightarrow x^{k+l+1}\mathcal{C}^{\infty}({}^{\operatorname{s c}}T^{*}X)

and hence restricts to the boundary to give
(24.8)

(24.8)
sc
C1(

Bibliography

\mathcal{C}^{\infty}(^{c c}T_{\partial X}^{*}X;\vert N^{*}\partial X\vert^{})\ times mathcal C{{}}^^{{inftyinfty}}(^{c c}T_{\partial X}^{*}X;\vert N^{*}\partial X\vert^{t})\longrightarrow\mathcal{C}^{\infty}(^{c c}T_{\partial X}^{*}X;\vert N^{*}\partial X\vert^{k+t}).

1. J.J. Kohn and L. Nirenberg, On the algebra of pseudo-dierential operators, Comm. Pure
Appl. Math. 18 (1965), 269-305.
2. L. Hormander, Pseudo-dierential operators, Comm. Pure Appl. Math. 18 (1965), 501-517.
3. L. Hormander, On the existence and the regularity of solutions of linear pseudo-dierential
equations, Ens. Math. 17 (1971), 99-163.
4. L. Hormander, Fourier integral operators, I, Acta Math. 127 (1971), 79-183.
5. L. Hormander, The Weyl calculus of pseudo-dierential operators, Comm. Pure Appl. Math.
32 (1979), 359-443.
6. L. Hormander, The analysis of linear partial dierential operators III, Springer Verlag, 1985.
7. R.B. Melrose, The Atiyah-Patodi-Singer index theorem, A. K. Peters, Boston, 1993.
8., Dierential analysis on manifolds with corners, In preparation.
9., Calculus of conormal distributions on manifolds with corners, International Mathematics Research Notices (1992 No.3), 51-61.

---

10. R.B. Melrose and G.A. Mendoza, Elliptic operators of totally characteristic type, MSRI
Preprint (1983).
11. E. Mourre, Absebce of singular spectrum for certain self-adjoing operators, Comm. Math.
Phys 78 (1981), 391-400.
12. D. Robert, Relative time-delay fore perturbations of elliptic operators and semiclassical
asymptotics, Preprint.
13. D. Yafaev, Resolvent estimates and scattering matrix for N-particle hamiltonians, Preprint
1993.