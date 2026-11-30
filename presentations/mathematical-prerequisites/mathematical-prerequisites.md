---
title: "Mathematical prerequisites"
subtitle: "Mathematics for the barotropic vorticity equation and stochastic stirring"
date: "30 November 2026"
lang: en-US
documentclass: report
classoption: [oneside, openany]
fontsize: 11pt
papersize: a4
geometry: [left=23mm, right=23mm, top=26mm, bottom=24mm]
mainfont: texgyrepagella-regular.otf
mainfontoptions: [BoldFont=texgyrepagella-bold.otf, ItalicFont=texgyrepagella-italic.otf, BoldItalicFont=texgyrepagella-bolditalic.otf]
mathfont: texgyrepagella-math.otf
monofont: texgyrecursor-regular.otf
colorlinks: true
linkcolor: MidnightBlue
urlcolor: MidnightBlue
citecolor: MidnightBlue
toc-depth: 2
numbersections: true
bibliography: ../../book/references.bib
link-citations: true
header-includes:
  - \usepackage[dvipsnames]{xcolor}
---

<nav aria-label="Contents">
<ul>
<li><a href="#ch-language">Mathematical language and linear algebra</a></li>
<li><a href="#ch-calculus">Calculus, fluxes, and conservation</a></li>
<li><a href="#ch-sphere">Geometry and calculus on the sphere</a></li>
<li><a href="#ch-spaces">Function spaces and orthogonal approximation</a></li>
<li><a href="#ch-odes">Differential equations and eigenfunction theory</a></li>
<li><a href="#ch-pdes">Partial differential equations and physical models</a></li>
<li><a href="#ch-fourier">Fourier analysis</a></li>
<li><a href="#ch-harmonics">Legendre polynomials and spherical harmonics</a></li>
<li><a href="#ch-numerics">Spectral discretization, quadrature, and stability</a></li>
<li><a href="#ch-fluids">Rotating fluids, vorticity, and spectra</a></li>
<li><a href="#ch-statistics">Random forcing, averages, and correlation</a></li>
<li><a href="#references">References</a></li>
</ul>
</nav>

# Scope and source conventions {.unnumbered #scope}

This graduate guide covers the mathematics needed for the barotropic vorticity equation (BVE), stochastic stirring, and spherical spectral calculations. It develops fields and calculus, spherical geometry, function spaces, ordinary and partial differential equations (ODEs and PDEs), Fourier modes, spherical harmonics, projection, and correlated random forcing. Elementary algebra is assumed; each new symbol and convention is defined before use.

The principal source is George B. Arfken and Hans J. Weber, *Mathematical Methods for Physicists*, sixth edition (2005), abbreviated **AW** [@ArfkenWeber2005], [local PDF](../../papers/methods-of-mathemacial-for-physicists.pdf). Section locators refer to this edition. Printed Arabic page $p$ is one-based PDF page $p+13$.

| Guide chapters | Principal AW sections |
|:--|:--|
| 1. Language and linear algebra | 1.1-1.5; 3.2-3.6; 6.1 |
| 2-3. Calculus and spherical geometry | 1.6-1.12, 1.16; 2.1-2.2, 2.5 |
| 4-6. Spaces and differential equations | 5.5-5.7; 9.1-9.8; 10.1-10.4; 17.4 |
| 7. Periodic Fourier analysis | 14.1-14.6; 15.5 |
| 8-9. Harmonics and discretization | 12.1-12.6, 12.8, 12.11; 14.6; 17.8 |
| 10. BVE, waves, and spectra | Vector and harmonic identities above |
| 11. Random forcing and averages | 19.1-19.2, 19.5-19.6 |

Physical models use Vallis's 2006 first edition [@Vallis2006], [local PDF](../../papers/atmospheric-and-oceanic-fluid-dymamics.pdf). The stirring law uses Vallis et al. (2004), especially Appendix A [@VallisEtAl2004], [local PDF](../../papers/vallis-etal-2024.pdf). NIST supplies the explicit Gaussian quadrature rule [@NISTDLMFQuadrature]; Hunter supplies the completeness statement for integral function spaces [@HunterPDE, Section 1.4]. These supplementary results are identified at use.

Read Chapters 1-8 in order, then spectral numerics (9), BVE applications (10), and random forcing (11). Definitions have a left rule, results a frame, and examples a top rule. Each chapter ends with its main terms and results.

# Mathematical language and linear algebra {#ch-language}

What information must accompany a field before we can calculate with it? Domains and units tell us which operations are meaningful; a basis tells us what its stored coefficients represent. We develop these ideas first for finite vectors, where projection and inversion can be seen directly, before applying them to functions in Chapter 4.

## Scalars, functions, and dimensions

A field assigns a value to each position and time. Its domain, units, and type determine which equations and averages are meaningful. This is the starting point for interpreting either a PDE or an array of samples. Sources: [@ArfkenWeber2005, Sections 1.1-1.4, 2.6, 6.1].

::: {.tb-definition #obj-1-1}
**Definition 1.1 - Fields, domains, and number systems**

The sets $\mathbb R$, $\mathbb C$, $\mathbb Z$, and $\mathbb N_0$ denote real numbers, complex numbers, integers, and nonnegative integers. The notation $x\in D$ means that $x$ belongs to the set $D$; $f:D\to V$ assigns a unique element of $V$ to every element of $D$. The image $f(x)$ is the value at $x$. A domain is the region on which a field is defined. A scalar field takes real or complex values; a vector field takes values in a vector space. A component is a scalar coordinate in a chosen basis.

Write position as $\mathbf x=(x_1,x_2,x_3)$, time as $t$, and a real scalar field as $q(\mathbf x,t)$. A sampled array $q_{ij}$ stores values at specified positions; its indices are not physical coordinates. A continuous field and its finite sample array are different mathematical objects.
:::

::: {.tb-definition #obj-1-2}
**Definition 1.2 - Complex numbers and oscillatory notation**

The imaginary unit $i$ satisfies $i^2=-1$. For real $a,b$, define $z=a+ib$, conjugate $\overline z=a-ib$, real part $\operatorname{Re}z=a$, and modulus $|z|=(a^2+b^2)^{1/2}$.

Here $\alpha$ is a dimensionless angle in radians. The exponential can be defined by $e^z=\sum_{n=0}^{\infty}z^n/n!$, where $n!=1\cdot2\cdots n$ and $0!=1$. A sum means repeated addition; an infinite sum denotes the limit of its finite partial sums. The sine and cosine are the imaginary and real parts of $e^{i\alpha}$.
:::

::: {.tb-result #obj-1-3}
**Result 1.3 - Euler's identity and unit-modulus phase**

For every real dimensionless angle $\alpha$, the complex exponential satisfies the following identities [@ArfkenWeber2005, Section 6.1].

$$
e^{i\alpha}=\cos\alpha+i\sin\alpha,\qquad
\overline{e^{i\alpha}}=e^{-i\alpha},\qquad |e^{i\alpha}|=1.
\tag{1.1}
$$
:::

::: {.tb-definition #obj-1-4}
**Definition 1.4 - Physical dimensions and admissible operations**

Use $[q]$ for the physical dimensions of $q$. An equation can add only quantities with the same dimensions. If length and time have units $\mathrm m$ and $\mathrm s$, velocity has $[u]=\mathrm m\,\mathrm s^{-1}$, vorticity has $[\zeta]=\mathrm s^{-1}$, and a diffusivity has $[\kappa]=\mathrm m^2\,\mathrm s^{-1}$. Derivatives divide by the units of the independent variable. A logarithm or an exponential requires a dimensionless argument. For example, $\exp(-\kappa k^2t)$ is admissible when $k$ has units $\mathrm m^{-1}$.
:::

## Vectors, bases, and linear maps

A basis separates a mathematical object from the coefficients used to store it. Changing basis changes coefficients, while the underlying vector or field stays the same. Sources: [@ArfkenWeber2005, Sections 1.2-1.5, 3.2-3.4].

::: {.tb-definition #obj-1-5}
**Definition 1.5 - Vector spaces, independence, and bases**

A vector space is a set closed under addition and multiplication by scalars, with associative and commutative addition, a zero vector, additive inverses, and the distributive rules. Vectors $\mathbf e_1,\ldots,\mathbf e_n$ are linearly independent if $\sum_jc_j\mathbf e_j=0$ implies every $c_j=0$. Their span is the set of all such linear combinations. They form a basis of a space if they are independent and span it. The number $n$ of basis vectors is its dimension.
:::

::: {.tb-definition #obj-1-6}
**Definition 1.6 - Euclidean products and orientation**

In a real orthonormal Cartesian basis, the dot product and length are

$$
\mathbf u\cdot\mathbf v=\sum_{j=1}^{n}u_jv_j,
\qquad |\mathbf u|^2=\mathbf u\cdot\mathbf u.
\tag{1.2}
$$

Orthonormal means $\mathbf e_j\cdot\mathbf e_k=\delta_{jk}$, where the Kronecker symbol $\delta_{jk}$ is one for $j=k$ and zero otherwise. In three dimensions the cross product is the vector perpendicular to its arguments with components $(\mathbf u\times\mathbf v)_i=\sum_{j,k}\epsilon_{ijk}u_jv_k$. The permutation symbol $\epsilon_{ijk}$ is zero if an index repeats, $+1$ for an even permutation of $(1,2,3)$, and $-1$ for an odd permutation. Its sign fixes a right-handed orientation.
:::

::: {.tb-definition #obj-1-7}
**Definition 1.7 - Linear maps, matrices, and nullspaces**

A map $A$ is linear if $A(\alpha\mathbf u+\beta\mathbf v)=\alpha A\mathbf u+\beta A\mathbf v$. A matrix represents that map in chosen input and output bases: $(A\mathbf u)_i=\sum_jA_{ij}u_j$. Matrix multiplication represents composition. The identity matrix $I$ leaves vectors unchanged. The nullspace is $\ker A=\{\mathbf u:A\mathbf u=0\}$; the range is the set of outputs.
:::

::: {.tb-result #obj-1-8}
**Result 1.8 - Invertibility in finite dimensions**

For a linear map between two $n$-dimensional spaces, an inverse exists if and only if its kernel is zero, equivalently its range is the whole target. For a square representing matrix, this is also equivalent to a nonzero determinant, its signed volume factor [@ArfkenWeber2005, Section 3.2].
:::

::: {.tb-definition #obj-1-9}
**Definition 1.9 - Complex inner products and adjoint matrices**

For complex vectors use the inner product $\langle\mathbf u,\mathbf v\rangle=\sum_j u_j\overline{v_j}$, linear in its first argument throughout this guide. The adjoint matrix $A^*=\overline A^{\mathsf T}$ is the conjugate transpose. A Hermitian matrix has $A=A^*$; a unitary matrix has $A^*A=I$. Unitary changes of coordinates preserve inner products and norms. A real unitary matrix is called orthogonal.
:::

## Eigenvectors, projection, and conditioning

Hermitian operators admit orthogonal modes. In those modes differentiation, diffusion, and elliptic inversion become scalar calculations. Small eigenvalues also expose unstable inversions. Sources: [@ArfkenWeber2005, Sections 3.5-3.6, 10.2-10.3].

::: {.tb-definition #obj-1-10}
**Definition 1.10 - Eigenvectors and eigenvalues**

An eigenvector is a nonzero vector $\mathbf v$ such that $A\mathbf v=\lambda\mathbf v$; $\lambda$ is its eigenvalue.
:::

::: {.tb-result #obj-1-11}
**Result 1.11 - Hermitian eigenvalues and orthogonality**

If $A=A^*$ in the complex Euclidean inner product, every eigenvalue is real and eigenvectors with distinct eigenvalues are orthogonal.
:::

::: {.tb-result #obj-1-12}
**Result 1.12 - Finite-dimensional spectral theorem**

Every Hermitian matrix has an orthonormal eigenbasis: $A=Q\Lambda Q^*$, where $Q$ is unitary and $\Lambda$ is a real diagonal matrix [@ArfkenWeber2005, Sections 3.5-3.6]. The differential analogue will need boundary conditions in Chapter 5.
:::

::: {.tb-definition #obj-1-13}
**Definition 1.13 - Orthogonal projection**

For orthonormal $\mathbf e_j$, the projection onto their span is $P\mathbf u=\sum_j\langle\mathbf u,\mathbf e_j\rangle\mathbf e_j$.
:::

::: {.tb-result #obj-1-14}
**Result 1.14 - Projection gives the best squared-error approximation**

For an orthonormal family $\mathbf e_j$, let $P$ project onto its span. For every $\mathbf u$ and every $\mathbf v$ in that span,

$$
\|\mathbf u-\mathbf v\|^2
=\|\mathbf u-P\mathbf u\|^2+\|P\mathbf u-\mathbf v\|^2.
\tag{1.4}
$$

Consequently $P\mathbf u$ minimizes the error over that span.
:::

::: {.tb-definition #obj-1-15}
**Definition 1.15 - Induced norm and condition number**

For invertible $A$, define $\sup$ as the least upper bound of a set of real numbers. Its induced norm is $\|A\|=\sup_{\mathbf v\ne0}\|A\mathbf v\|/\|\mathbf v\|$ and condition number $\operatorname{cond}(A)=\|A\|\|A^{-1}\|$.
:::

::: {.tb-result #obj-1-16}
**Result 1.16 - Sensitivity to right-hand-side errors**

Let $A$ be invertible, $A\mathbf u=\mathbf b$ with $\mathbf b\ne0$, and let $A(\mathbf u+\delta\mathbf u)=\mathbf b+\delta\mathbf b$. Then

$$
\frac{\|\delta\mathbf u\|}{\|\mathbf u\|}
\le\operatorname{cond}(A)\frac{\|\delta\mathbf b\|}{\|\mathbf b\|}.
\tag{1.5}
$$
:::

::: {.tb-example #obj-1-17}
**Example 1.17 - A small eigenvalue amplifies noise**

For $A=\operatorname{diag}(1,\varepsilon)$ with $0<\varepsilon\ll1$, noise in the second component is amplified by $1/\varepsilon$. A zero eigenvalue requires a compatibility condition and an additional choice fixing the nullspace component; division by zero is not an inversion method.
:::

## Chapter summary

A field has a domain, value type, and units. A basis defines coefficients; a linear map acts on vectors; its nullspace controls uniqueness. Complex conjugation defines a positive inner product. Hermitian matrices have real eigenvalues and orthonormal eigenbases. Orthogonal projection minimizes squared error by (1.4). Conditioning measures sensitivity through (1.5).

# Calculus, fluxes, and conservation {#ch-calculus}

How does a local rate become a conservation equation? The derivative describes change along a direction or a trajectory; integration identifies what crosses the boundary of a region. This chapter connects those two descriptions, providing the transport and energy identities used throughout the PDE chapters.

## Derivatives, local linearization, and transport

A derivative is a local linear approximation. Following a moving parcel introduces advection through the chain rule. Sources: [@ArfkenWeber2005, Sections 1.6, 5.5-5.7, 9.2].

::: {.tb-definition #obj-2-1}
**Definition 2.1 - Derivatives and local remainder estimates**

For a scalar function $f(x)$, $f'(x)=\lim_{h\to0}[f(x+h)-f(x)]/h$ when this limit exists. A partial derivative $\partial_jf=\partial f/\partial x_j$ holds all other variables fixed. Write $f\in C^k$ if its derivatives through order $k$ exist and are continuous. The notation $r(h)=O(h^p)$ means $|r(h)|\le C|h|^p$ for a constant $C$ and sufficiently small $|h|$; $r(h)=o(h)$ means $r(h)/h\to0$.
:::

::: {.tb-definition #obj-2-2}
**Definition 2.2 - Jacobian, gradient, and Hessian**

A differentiable map $\mathbf F:\mathbb R^n\to\mathbb R^m$ has a Jacobian matrix $(D\mathbf F)_{ij}=\partial_jF_i$ satisfying $\mathbf F(\mathbf x+\mathbf h)=\mathbf F(\mathbf x)+D\mathbf F(\mathbf x)\mathbf h+o(|\mathbf h|)$. A scalar's gradient is the vector $\nabla f=(\partial_1f,\ldots,\partial_nf)$. Its Hessian $H_f$ is the matrix $(\partial_i\partial_jf)$.
:::

::: {.tb-result #obj-2-3}
**Result 2.3 - Second-order Taylor expansion**

For a $C^3$ scalar field near $\mathbf x$, with its derivatives evaluated at $\mathbf x$,

$$
f(\mathbf x+\mathbf h)=f(\mathbf x)+\nabla f\cdot\mathbf h
+\tfrac12\mathbf h^{\mathsf T}H_f\mathbf h+O(|\mathbf h|^3).
\tag{2.1}
$$

The remainder bound is local [@ArfkenWeber2005, Section 5.6].
:::

::: {.tb-definition #obj-2-5}
**Definition 2.5 - Composition and definite integration**

For differentiable one-variable functions, the product rule is $(fg)'=f'g+fg'$ and the chain rule is $(f\circ g)'(x)=f'(g(x))g'(x)$, where $f\circ g$ means composition. The familiar derivatives $(e^x)'=e^x$, $(\sin x)'=\cos x$, and $(\cos x)'=-\sin x$ follow from their defining series. A definite integral $\int_a^b f(x)dx$ is the limit of sums $\sum_j f(\xi_j)\Delta x_j$ as the largest partition width tends to zero, for continuous $f$; $\xi_j$ is a point in the $j$th subinterval. The fundamental theorem of calculus and the product rule give
:::

::: {.tb-result #obj-2-6}
**Result 2.6 - Fundamental theorem and integration by parts**

Let $f$ be continuous with antiderivative $F$, and let $f,g$ be $C^1$ for the second identity. With $[h]_a^b=h(b)-h(a)$,

$$
F'(x)=f(x)\ \Longrightarrow\ \int_a^b f(x)dx=F(b)-F(a),
\qquad
\int_a^b f g'\,dx=[fg]_a^b-\int_a^b f'g\,dx.
\tag{2.2}
$$

The fundamental theorem is quoted as a basic calculus result; the second identity follows from it.
:::

::: {.tb-definition #obj-2-8}
**Definition 2.8 - Parcel path and material derivative**

A parcel path $\mathbf X(t)$ satisfies $\mathbf X\prime(t)=\mathbf u(\mathbf X(t),t)$. The material derivative $Dq/Dt$ is the rate of $q(\mathbf X(t),t)$ along this path. The symbol $:=$ means "is defined as."
:::

::: {.tb-result #obj-2-9}
**Result 2.9 - Transport is a chain-rule term**

For a differentiable scalar $q(\mathbf x,t)$ and a differentiable parcel path following $\mathbf u$,

$$
\frac{Dq}{Dt}:=\frac{d}{dt}q(\mathbf X(t),t)
=\partial_tq+\mathbf u\cdot\nabla q.
\tag{2.3}
$$
:::

::: {.tb-example #obj-2-10}
**Example 2.10 - A translating profile**

Local change $\partial_tq$ is measured at a fixed location; advection $\mathbf u\cdot\nabla q$ measures motion across spatial gradients. For constant speed $c$, $q(x,t)=q_0(x-ct)$ satisfies $\partial_tq+c\partial_xq=0$ even while a fixed sensor sees a changing signal.
:::

## Gradient, divergence, curl, and Laplacian

Gradient measures directional change, divergence measures outward flux density, and curl measures circulation density. The scalar Laplacian is the divergence of a gradient. Sources: [@ArfkenWeber2005, Sections 1.6-1.9].

::: {.tb-definition #obj-2-11}
**Definition 2.11 - Cartesian differential operators**

In right-handed Cartesian coordinates and for a $C^1$ vector field $\mathbf F=(F_1,F_2,F_3)$, define

$$
\nabla\cdot\mathbf F=\sum_i\partial_iF_i,
\qquad (\nabla\times\mathbf F)_i=\sum_{j,k}\epsilon_{ijk}\partial_jF_k,
\qquad \Delta q=\nabla\cdot\nabla q=\sum_i\partial_i^2q.
\tag{2.4}
$$
:::

::: {.tb-example #obj-2-12}
**Example 2.12 - Local expansion and rigid rotation**

For a unit direction $\mathbf n$, $\mathbf n\cdot\nabla q$ is change per unit distance along $\mathbf n$. For velocity, $\nabla\cdot\mathbf u>0$ means a small parcel expands. The vorticity $\boldsymbol\omega=\nabla\times\mathbf u$ measures twice the local rigid rotation rate. Solid-body planar rotation $\mathbf u=(-\Omega y,\Omega x,0)$ has $\nabla\cdot\mathbf u=0$ and $\boldsymbol\omega=(0,0,2\Omega)$; circulation is not the same as speed.
:::

::: {.tb-result #obj-2-13}
**Result 2.13 - Product and commuting-derivative identities**

For $C^2$ fields in Cartesian coordinates,

$$
\begin{aligned}
\nabla\cdot(q\mathbf F)&=\nabla q\cdot\mathbf F+q\nabla\cdot\mathbf F,\\
\nabla\times\nabla q&=0,\qquad \nabla\cdot(\nabla\times\mathbf F)=0,\\
\nabla\times(\nabla\times\mathbf F)&=\nabla(\nabla\cdot\mathbf F)-\Delta\mathbf F.
\end{aligned}
\tag{2.5}
$$
:::

::: {.tb-remark #obj-2-14}
**Remark 2.14 - Components in a moving basis**

The vector Laplacian in the last line acts on Cartesian components. These identities assume enough continuous derivatives. Curvilinear components require basis-variation terms; differentiating each spherical component as a Cartesian scalar is generally incorrect.
:::

## Integration, Jacobians, and integral theorems

Conservation laws relate what crosses a boundary to what changes inside. Correct integration also fixes the weights in global means. Sources: [@ArfkenWeber2005, Sections 1.10-1.12, 2.1-2.2].

::: {.tb-definition #obj-2-15}
**Definition 2.15 - Measures and oriented boundaries**

An integral sums a density over lengths, areas, or volumes. Write $dV$ for volume, $dA$ for surface area, and $d\mathbf l$ for an oriented tangent line element. Let $V\subset\mathbb R^3$ have a piecewise smooth closed boundary $\partial V$ with outward unit normal $\mathbf n$.
:::

::: {.tb-result #obj-2-16}
**Result 2.16 - Divergence theorem**

For a $C^1$ field on a region $V$ and its piecewise smooth closed boundary with outward normal $\mathbf n$,

$$
\int_V\nabla\cdot\mathbf F\,dV
=\int_{\partial V}\mathbf F\cdot\mathbf n\,dA.
\tag{2.6}
$$

This is the divergence theorem [@ArfkenWeber2005, Section 1.11].
:::

::: {.tb-result #obj-2-17}
**Result 2.17 - Stokes' theorem**

For an oriented smooth surface $S$ with boundary curve $\partial S$, oriented by the right-hand rule, Stokes' theorem is

$$
\int_S(\nabla\times\mathbf F)\cdot\mathbf n\,dA
=\oint_{\partial S}\mathbf F\cdot d\mathbf l.
\tag{2.7}
$$

The circle on $\oint$ denotes integration around a closed curve. These identities require fields regular on the integration region; a singular vortex cannot be ignored inside it.
:::

::: {.tb-result #obj-2-18}
**Result 2.18 - Jacobian change of volume**

A smooth invertible coordinate map $\mathbf x=\mathbf X(\mathbf q)$ changes volume by

$$
dV=\left|\det D\mathbf X(\mathbf q)\right|\,dq_1dq_2dq_3.
\tag{2.8}
$$
:::

::: {.tb-definition #obj-2-19}
**Definition 2.19 - Area of a parametrized surface**

For a smooth surface $\mathbf X(a,b)$, the area factor is $|\partial_a\mathbf X\times\partial_b\mathbf X|$. Coordinate labels become physical measures through these factors.
:::

::: {.tb-result #obj-2-20}
**Result 2.20 - Green's first identity**

For real $C^2$ functions $f,g$ on a regular region $V$, with $\partial_ng=\mathbf n\cdot\nabla g$,

$$
\int_V f\Delta g\,dV
=\int_{\partial V}f\partial_ng\,dA-\int_V\nabla f\cdot\nabla g\,dV,
\qquad \partial_ng=\mathbf n\cdot\nabla g.
\tag{2.9}
$$
:::

::: {.tb-remark #obj-2-21}
**Remark 2.21 - Boundary terms and complex fields**

This is multidimensional integration by parts. For complex $f$, replace $f$ by $\overline f$ when constructing energy or adjoint identities. A boundary condition determines whether the boundary term vanishes.
:::

## From a balance law to a PDE

A local conservation PDE is the differential form of a balance for every fixed control volume. It distinguishes transport from sources. Sources: [@ArfkenWeber2005, Sections 1.7, 1.11, 9.8]; fluid interpretation: [@Vallis2006, Sections 1.2, 1.7].

::: {.tb-model #obj-2-22}
**Model 2.22 - A transported amount with sources**

Let $q$ be amount per unit volume, $\mathbf J$ its flux (amount per area per time), and $s$ its production per volume per time.
:::

::: {.tb-law #obj-2-23}
**Law 2.23 - Integral conservation balance**

For every fixed control volume, rate of accumulation equals inward net flux plus production. This physical balance supplies the left statement in (2.10); smoothness will permit its localization.
:::

::: {.tb-result #obj-2-24}
**Result 2.24 - Local conservation from every control volume**

Suppose $q,\mathbf J,s$ are sufficiently smooth and the integral balance holds for every regular fixed volume $V$. Then the local PDE follows:

$$
\frac{d}{dt}\int_Vq\,dV=-\int_{\partial V}\mathbf J\cdot\mathbf n\,dA+\int_Vs\,dV
\quad\Longrightarrow\quad
\partial_tq+\nabla\cdot\mathbf J=s.
\tag{2.10}
$$
:::

::: {.tb-model #obj-2-25}
**Model 2.25 - Advective transport with Fickian diffusion**

For an advected concentration with constant diffusivity $\kappa>0$, choose the constitutive flux $\mathbf J=q\mathbf u-\kappa\nabla q$. Diffusion is directed down the concentration gradient.
:::

::: {.tb-result #obj-2-26}
**Result 2.26 - Advection, compression, diffusion, and production**

Under the preceding flux model, (2.10) expands to

$$
\partial_tq+\mathbf u\cdot\nabla q+q\nabla\cdot\mathbf u
=\kappa\Delta q+s.
\tag{2.11}
$$
:::

::: {.tb-remark #obj-2-27}
**Remark 2.27 - Concentration and mixing ratio**

When $\nabla\cdot\mathbf u=0$, conservative and advective forms agree. Otherwise the compression term matters. A concentration per volume differs from a mixing ratio per unit mass; the latter uses mass continuity in its transport equation.
:::

## Chapter summary

The Jacobian is the local derivative map and its determinant changes volume. The gradient, divergence, curl, and Laplacian have the meanings in (2.4). The material derivative (2.3) follows parcels. Divergence and Stokes' theorems convert volume or surface integrals to boundary flux or circulation. Green's identity (2.9) controls energy and adjoints. Equation (2.10) connects integral conservation with a local PDE.

# Geometry and calculus on the sphere {#ch-sphere}

Why do uniform latitude weights and Cartesian derivative formulas fail on a sphere? Coordinate increments correspond to different physical lengths at different latitudes. Metric factors fix physical lengths, integration weights, surface operators, and the streamfunction convention.

## Coordinates, metric factors, and area

Spherical coordinates have unequal physical scale factors. The area measure becomes uniform in sine of latitude, which explains Gaussian latitude weights. Sources: [@ArfkenWeber2005, Sections 2.1-2.2, 2.5].

::: {.tb-definition #obj-3-1}
**Definition 3.1 - Spherical and geographic coordinates**

Let $r>0$ be radius, $\theta\in[0,\pi]$ colatitude measured from the north pole, and $\lambda\in[0,2\pi)$ east longitude. Latitude is $\varphi=\pi/2-\theta$. Write

$$
\mathbf x=r(\sin\theta\cos\lambda,\sin\theta\sin\lambda,\cos\theta),
\qquad \mu=\cos\theta=\sin\varphi.
\tag{3.1}
$$
:::

::: {.tb-definition #obj-3-2}
**Definition 3.2 - Scale factors and orthonormal directions**

The unit vectors $\mathbf e_r,\mathbf e_\theta,\mathbf e_\lambda$ point toward increasing coordinates. The scale factor is $h_i=|\partial_{q_i}\mathbf x|$.
:::

::: {.tb-result #obj-3-3}
**Result 3.3 - Spherical distance and volume**

For the coordinate map (3.1), away from its coordinate singularities, the scale factors are $1,r,r\sin\theta$. Thus

$$
ds^2=dr^2+r^2d\theta^2+r^2\sin^2\theta\,d\lambda^2,
\qquad dV=r^2\sin\theta\,dr\,d\theta\,d\lambda.
\tag{3.2}
$$
:::

::: {.tb-definition #obj-3-4}
**Definition 3.4 - Sphere and solid-angle measure**

On the radius-$R$ sphere $S_R^2=\{\mathbf x:|\mathbf x|=R\}$, use solid angle $d\Omega=dA/R^2$.
:::

::: {.tb-result #obj-3-5}
**Result 3.5 - Surface area becomes uniform in sine of latitude**

For an integrable scalar $q$ on the radius-$R$ sphere,

$$
dA=R^2\sin\theta\,d\theta\,d\lambda
=R^2\cos\varphi\,d\varphi\,d\lambda,
\qquad
\int_{S_R^2}q\,dA=R^2\int_{-1}^1\int_0^{2\pi}q(\mu,\lambda)\,d\lambda\,d\mu.
\tag{3.3}
$$
:::

::: {.tb-example #obj-3-6}
**Example 3.6 - Mean of sine-squared latitude**

The total area is $4\pi R^2$. For $q=\mu^2$, its global area mean is $\frac12\int_{-1}^1\mu^2\,d\mu=1/3$; equal weights on equally spaced latitudes would give a different average.
:::

## Tangent differential operators

Physical derivatives divide coordinate derivatives by arc lengths. These scale factors determine the spherical Laplacian and the correct signs of wind and vorticity. Sources: [@ArfkenWeber2005, Sections 2.2, 2.5].

::: {.tb-definition #obj-3-7}
**Definition 3.7 - Tangent gradient and physical components**

The surface gradient $\nabla_s q$ is tangent to the sphere and satisfies $dq=\nabla_s q\cdot d\mathbf x$ for tangent displacements. For $\mathbf F=F_\theta\mathbf e_\theta+F_\lambda\mathbf e_\lambda$, $F_\theta,F_\lambda$ are its physical components along the two tangent unit directions.
:::

::: {.tb-result #obj-3-8}
**Result 3.8 - Surface gradient, divergence, and radial curl**

For smooth scalars and tangent vector fields on $S_R^2$, with the physical components just defined,

$$
\begin{aligned}
\nabla_s q&=\frac{\mathbf e_\theta}{R}\partial_\theta q
+\frac{\mathbf e_\lambda}{R\sin\theta}\partial_\lambda q,\\
\nabla_s\cdot\mathbf F&=\frac{1}{R\sin\theta}
\left[\partial_\theta(\sin\theta F_\theta)+\partial_\lambda F_\lambda\right],\\
(\nabla\times\mathbf F)\cdot\mathbf e_r&=\frac{1}{R\sin\theta}
\left[\partial_\theta(\sin\theta F_\lambda)-\partial_\lambda F_\theta\right].
\end{aligned}
\tag{3.4}
$$
:::

::: {.tb-definition #obj-3-9}
**Definition 3.9 - Laplace-Beltrami and angular operators**

The Laplace-Beltrami operator is the surface divergence of the surface gradient. Define $\Delta_\Omega=R^2\Delta_s$.
:::

::: {.tb-result #obj-3-10}
**Result 3.10 - Spherical scalar Laplacian**

For a smooth scalar $q$, the surface operator is

$$
\Delta_s q:=\nabla_s\cdot\nabla_s q
=\frac1{R^2}\left[\frac1{\sin\theta}\partial_\theta(\sin\theta\partial_\theta q)
+\frac1{\sin^2\theta}\partial_\lambda^2q\right].
\tag{3.5}
$$

In latitude or $\mu=\sin\varphi$,

$$
\Delta_s q=\frac1{R^2\cos\varphi}\partial_\varphi(\cos\varphi\partial_\varphi q)
+\frac1{R^2\cos^2\varphi}\partial_\lambda^2q
=\frac1{R^2}\left[\partial_\mu((1-\mu^2)\partial_\mu q)
+\frac{\partial_\lambda^2q}{1-\mu^2}\right].
\tag{3.6}
$$
:::

::: {.tb-remark #obj-3-11}
**Remark 3.11 - Intrinsic surface derivatives and physical radius**

In three-dimensional space, the full scalar Laplacian is $\Delta q=r^{-2}\partial_r(r^2\partial_rq)+r^{-2}\Delta_\Omega q$. Restricting to a surface and assuming radial independence are distinct operations; (3.5) is intrinsic to the surface. Its units are field units divided by $\mathrm m^2$.
:::

## Regularity, streamfunction, and the closed surface

Poles are coordinate singularities, not physical edges. A smooth nondivergent tangent velocity on the sphere has a streamfunction whose mean is arbitrary. Sources: [@ArfkenWeber2005, Sections 1.16, 2.5, 12.11]; fluid application: [@Vallis2006, Sections 2.2, 4.5].

::: {.tb-remark #obj-3-12}
**Remark 3.12 - Pole regularity is geometric**

All longitudes at a pole describe one point. A smooth scalar has a unique value there; nonzero longitude Fourier orders must vanish at the poles with the behavior specified in Chapter 8. The local tangent basis itself depends on longitude, so smooth vector components need not be longitude-independent at a pole. Smoothness is a geometric condition, not a command to set all derivatives to zero.
:::

::: {.tb-definition #obj-3-13}
**Definition 3.13 - Streamfunction velocity**

For a smooth real streamfunction $\psi$ with units $\mathrm m^2\,\mathrm s^{-1}$, set $\mathbf u=\mathbf e_r\times\nabla_s\psi$. Let $u$ be eastward speed and $v$ northward speed, so $F_\lambda=u$ and $F_\theta=-v$.
:::

::: {.tb-result #obj-3-14}
**Result 3.14 - A streamfunction gives nondivergent flow**

For a smooth real streamfunction with velocity $\mathbf u=\mathbf e_r\times\nabla_s\psi$, the eastward and northward components and radial vorticity satisfy

$$
u=-\frac1R\partial_\varphi\psi,
\qquad v=\frac1{R\cos\varphi}\partial_\lambda\psi,
\qquad \nabla_s\cdot\mathbf u=0,
\qquad \zeta:=(\nabla\times\mathbf u)\cdot\mathbf e_r=\Delta_s\psi.
\tag{3.7}
$$
:::

::: {.tb-remark #obj-3-15}
**Remark 3.15 - The undetermined mean and global representation**

Adding a spatial constant to $\psi$ changes neither speed nor vorticity. The converse for every smooth divergence-free tangent field on the whole sphere is justified by the potential decomposition in Section 8.4. Until then, (3.7) defines the velocity class considered. Domains with holes can require additional circulation modes.
:::

::: {.tb-result #obj-3-16}
**Result 3.16 - Integration by parts on a closed sphere**

For smooth real scalars $f,g$ on $S_R^2$,

$$
\int_{S_R^2}f\Delta_sg\,dA=-\int_{S_R^2}\nabla_sf\cdot\nabla_sg\,dA,
\qquad \int_{S_R^2}\Delta_sg\,dA=0.
\tag{3.8}
$$
:::

::: {.tb-remark #obj-3-17}
**Remark 3.17 - Poisson compatibility and coordinate cuts**

Here $f,g$ are smooth real scalars. The second identity uses $f=1$. Thus $\Delta_sg=h$ requires zero area integral of $h$. The coordinate cuts at longitude $0$ and the poles are not physical boundaries; periodicity and regularity cancel their apparent terms.
:::

## Chapter summary

Colatitude $\theta$, latitude $\varphi$, and longitude $\lambda$ follow (3.1); $\mu=\sin\varphi$. Scale factors define distance, area, and differential operators. Area is uniform in $(\mu,\lambda)$, not $(\varphi,\lambda)$. The physical Laplace-Beltrami operator is $\Delta_s=R^{-2}\Delta_\Omega$. With the convention $\mathbf u=\mathbf e_r\times\nabla_s\psi$, vorticity is $\zeta=\Delta_s\psi$. The Laplacian has zero integral and a constant nullspace.

# Function spaces and orthogonal approximation {#ch-spaces}

In what sense does an approximate field approach the desired field? Measures and norms define error; completeness makes an orthogonal expansion represent every finite-energy field.

## Norms, inner products, and convergence

A function expansion is meaningful only after specifying the measure and the kind of convergence. Mean-square accuracy does not imply accuracy at every point or of every derivative. Sources: [@ArfkenWeber2005, Sections 5.5, 10.2-10.4, 14.1, 14.4].

::: {.tb-definition #obj-4-1}
**Definition 4.1 - Norms, measures, and integral function spaces**

Let $D$ be an interval, a spatial region, or a sphere, with positive integration measure $d\nu$ (for example $dx$, $dV$, or $d\Omega$). A norm $\|\cdot\|$ is nonnegative, zero only on the zero element, homogeneous ($\|af\|=|a|\|f\|$), and obeys the triangle inequality. For $1\le p<\infty$, define

$$
L^p(D,d\nu)=\left\{f:\int_D|f|^p\,d\nu<\infty\right\},
\qquad \|f\|_p=\left(\int_D|f|^p\,d\nu\right)^{1/p}.
\tag{4.1}
$$

Functions here are measurable, meaning their level sets can be assigned the chosen measure. Functions that differ only on a set of measure zero are identified. "Almost everywhere" means except on such a set. For $L^\infty$, the norm is the essential supremum: the smallest bound valid almost everywhere. These identifications make the integral norms genuine norms.
:::

::: {.tb-definition #obj-4-2}
**Definition 4.2 - Complex function inner product**

For complex functions in $L^2(D,d\nu)$, set $\langle f,g\rangle=\int_Df\overline g\,d\nu$, linear in the first argument. Its norm is $\|f\|_2^2=\langle f,f\rangle$.
:::

::: {.tb-result #obj-4-3}
**Result 4.3 - Cauchy-Schwarz inequality**

For $f,g\in L^2(D,d\nu)$, the inner product and norm satisfy

$$
\langle f,g\rangle=\int_D f\overline g\,d\nu,
\qquad \|f\|_2^2=\langle f,f\rangle,
\qquad |\langle f,g\rangle|\le\|f\|_2\|g\|_2.
\tag{4.2}
$$
:::

::: {.tb-definition #obj-4-4}
**Definition 4.4 - Weighted measure and three notions of convergence**

A positive weight $w(x)$ defines $d\nu=w(x)dx$ and therefore changes orthogonality, projections, and errors. A sequence $f_n$ converges in $L^2$ to $f$ if $\|f_n-f\|_2\to0$. It converges pointwise if $f_n(x)\to f(x)$ at each $x$, and uniformly if $\sup_x|f_n(x)-f(x)|\to0$.
:::

::: {.tb-result #obj-4-5}
**Result 4.5 - Uniform convergence controls mean square on finite measure**

Let $f_n,f\in L^2(D,d\nu)$, choose their representatives, and suppose $\nu(D)<\infty$. If these representatives converge uniformly, then $f_n\to f$ in $L^2$.
:::

::: {.tb-counterexample #obj-4-6}
**Counterexample 4.6 - Small integral error with fixed peak error**

A triangular pulse of height one and width $1/n$ has vanishing $L^2$ norm but maximum one. Thus norm convergence does not imply uniform convergence.
:::

::: {.tb-definition #obj-4-7}
**Definition 4.7 - Cauchy sequences, completeness, and Hilbert spaces**

A sequence is Cauchy if $\|f_n-f_m\|\to0$ as both indices grow. A space is complete when every Cauchy sequence has a limit in it. A Hilbert space is a complete inner product space.
:::

::: {.tb-result #obj-4-8}
**Result 4.8 - Completeness of the energy space**

$L^2(D,d\nu)$ is a Hilbert space. Continuous functions equipped only with the $L^2$ norm need not form a complete space: continuous transitions can converge in that norm to a step. We use completeness as a standard function-space theorem [@ArfkenWeber2005, Sections 10.2-10.4; @HunterPDE, Section 1.4].
:::

## Orthogonal expansions and approximation

An orthonormal basis converts squared function error into a sum of squared coefficient errors. Truncation is the best approximation in the chosen norm, rather than a claim of pointwise exactness. Sources: [@ArfkenWeber2005, Sections 10.3-10.4].

::: {.tb-definition #obj-4-9}
**Definition 4.9 - Complete orthonormal systems and finite projection**

Functions $e_j$ are orthonormal if $\langle e_j,e_k\rangle=\delta_{jk}$. A complete orthonormal system has no nonzero function orthogonal to all its members. For such a system in a Hilbert space, define coefficients $c_j=\langle f,e_j\rangle$ and projection $P_Nf=\sum_{j=1}^Nc_je_j$.
:::

::: {.tb-result #obj-4-10}
**Result 4.10 - Projection identity, Bessel inequality, and Parseval**

Let $e_j$ be orthonormal in a Hilbert space and $c_j=\langle f,e_j\rangle$. The first identity below holds for each finite $N$. If the system is complete, the second holds and $P_Nf\to f$ in norm.

$$
\|f-P_Nf\|_2^2=\|f\|_2^2-\sum_{j=1}^N|c_j|^2,
\qquad \|f\|_2^2=\sum_{j=1}^{\infty}|c_j|^2.
\tag{4.3}
$$
:::

::: {.tb-definition #obj-4-11}
**Definition 4.11 - Gram-Schmidt construction**

For independent functions $f_j$, Gram-Schmidt constructs an orthonormal system by

$$
g_n=f_n-\sum_{j<n}\langle f_n,e_j\rangle e_j,
\qquad e_n=g_n/\|g_n\|_2.
\tag{4.4}
$$
:::

::: {.tb-example #obj-4-12}
**Example 4.12 - A latitude basis in normalized measure**

With normalized measure $d\mu/2$ on $[-1,1]$, the functions $1$, $\sqrt3\mu$, and $\frac{\sqrt5}{2}(3\mu^2-1)$ are orthonormal. In particular, $\tfrac12\int_{-1}^1 1\cdot\sqrt3\mu\,d\mu=0$ by oddness, and $\tfrac12\int_{-1}^1(\sqrt3\mu)^2d\mu=(3/2)(2/3)=1$. Their normalization differs from that under $d\mu$. This distinction explains factors of $2$ and $4\pi$ in latitude and spherical expansions.
:::

::: {.tb-counterexample #obj-4-17}
**Counterexample 4.17 - Converging fields with nonconverging gradients**

On the dimensionless $2\pi$-periodic coordinate $x$, $f_n(x)=\sin(nx)/n$ tends uniformly to zero, but $f_n'(x)=\cos(nx)$ does not tend to zero in $L^2$. An $L^2$ approximation to a field does not by itself control gradients, wind inferred from a streamfunction, or vorticity inferred from wind.
:::

## Chapter summary

The measure defines an $L^p$ norm. A Hilbert space is a complete inner product space. Pointwise, uniform, and norm convergence differ. Orthogonal projection minimizes squared error; completeness gives Parseval's identity (4.3). Small field error alone does not control gradients, wind, or vorticity.

# Differential equations and eigenfunction theory {#ch-odes}

How does a differential equation become independent modal equations? An integrating factor solves each linear time equation; self-adjoint spatial eigenproblems select orthogonal modes. This is the basis of spectral diffusion and spherical vorticity inversion.

## Initial-value equations and integrating factors

Linear evolution balances forcing against modal decay or phase rotation. The same integrating-factor formula solves a single spectral mode of a PDE. Sources: [@ArfkenWeber2005, Sections 9.2, 9.7].

::: {.tb-definition #obj-5-1}
**Definition 5.1 - ODE, initial condition, order, and linearity**

An ordinary differential equation (ODE) relates an unknown function of one independent variable to its derivatives. Its order is the highest derivative present. An initial condition specifies its state at an initial time. A linear equation has the unknown and its derivatives only to the first power, with coefficients independent of that unknown. "Homogeneous" means zero forcing.
:::

::: {.tb-result #obj-5-2}
**Result 5.2 - Integrating-factor solution**

Let $\gamma,b$ be continuous functions of time, let $a(0)=a_0$, and define $I(t)=\exp(\int_0^t\gamma(s)ds)$. Then the unique solution of $a\prime+\gamma a=b$ is

$$
a(t)=I(t)^{-1}\left[a_0+\int_0^t I(s)b(s)ds\right].
\tag{5.1}
$$
:::

::: {.tb-example #obj-5-3}
**Example 5.3 - Constant decay and sustained forcing**

For constant $\gamma$, (5.1) is $a(t)=a_0e^{-\gamma t}+\int_0^t e^{-\gamma(t-s)}b(s)ds$. Positive real $\gamma$ damps an initial perturbation; purely imaginary $\gamma$ changes phase; negative real $\gamma$ amplifies it. These statements concern the homogeneous response. For constant forcing $b(t)=b_0$ and real $\gamma>0$, the response is $a(t)=a_0e^{-\gamma t}+(b_0/\gamma)(1-e^{-\gamma t})$. Thus $a(t)\to b_0/\gamma$: forcing sustains a nonzero equilibrium when $b_0\ne0$.
:::

## Boundary conditions and Sturm-Liouville operators

An operator includes its domain and boundary conditions. Self-adjoint boundary conditions produce real eigenvalues and orthogonal eigenfunctions. Sources: [@ArfkenWeber2005, Sections 9.3, 10.1-10.2].

::: {.tb-definition #obj-5-6}
**Definition 5.6 - Regular weighted Sturm-Liouville expression**

On a finite interval $[a,b]$, let real $p,p',q,w$ be continuous with $p>0$ and $w>0$. Define

$$
\mathcal Ly=\frac1w\left[-(py')'+qy\right],
\qquad \mathcal Ly=\lambda y,
\qquad \langle f,g\rangle_w=\int_a^bf\overline g\,w\,dx.
\tag{5.2}
$$
:::

::: {.tb-definition #obj-5-7}
**Definition 5.7 - Operator domains and boundary conditions**

The functions admitted by an operator, including their boundary conditions, form its domain. Dirichlet conditions specify $y$ at an endpoint; Neumann conditions specify its normal derivative; Robin conditions specify a linear combination. For homogeneous separated conditions use $\alpha_ay(a)+\beta_ap(a)y'(a)=0$ and $\alpha_by(b)+\beta_bp(b)y'(b)=0$, with real coefficient pairs not both zero.
:::

::: {.tb-result #obj-5-8}
**Result 5.8 - Boundary form and symmetry**

Let $p,p\prime,q,w$ satisfy the regular hypotheses above. For sufficiently smooth functions $f,g$ obeying the same homogeneous separated real boundary conditions,

$$
\langle\mathcal Lf,g\rangle_w-\langle f,\mathcal Lg\rangle_w
=\left[p(f\overline{g'}-f'\overline g)\right]_a^b=0.
\tag{5.3}
$$
:::

::: {.tb-remark #obj-5-9}
**Remark 5.9 - Symmetric expression and self-adjoint realization**

Here $[h]_a^b=h(b)-h(a)$. The separated boundary conditions make each endpoint bracket zero. Matching periodic $y$ and $py'$ also cancels it. This states symmetry; the regular Sturm-Liouville realization with these conditions is self-adjoint (its operator domain equals that of its adjoint). For a general unbounded differential operator, formal symmetry alone would not establish this stronger statement.
:::

::: {.tb-result #obj-5-10}
**Result 5.10 - Weighted eigenfunction orthogonality**

For the regular self-adjoint realization of (5.2), eigenvalues are real. Eigenfunctions $y_j,y_k$ satisfy

$$
(\lambda_j-\lambda_k)\int_a^b y_j\overline{y_k}w\,dx=0.
\tag{5.4}
$$

Thus distinct eigenvalues are orthogonal in the weighted inner product.
:::

::: {.tb-result #obj-5-11}
**Result 5.11 - Regular Sturm-Liouville spectral theorem**

The regular Sturm-Liouville theorem further gives a complete orthonormal eigenbasis in $L^2([a,b],w\,dx)$, a discrete spectrum bounded below, and eigenvalues tending to $+\infty$. Source: [@ArfkenWeber2005, Chapter 10].
:::

::: {.tb-remark #obj-5-12}
**Remark 5.12 - Singular endpoints require another condition**

Singular endpoints, such as $p=1-x^2=0$ at $x=\pm1$, require separate endpoint regularity conditions and cannot be covered by pretending $p>0$ on the closed interval.
:::

## Separation of variables and spectral solution

Separation turns a linear PDE with compatible geometry into a spatial eigenproblem and scalar time equations. The spatial boundary conditions select the allowed modes. Sources: [@ArfkenWeber2005, Sections 9.3, 9.8, 10.4].

::: {.tb-model #obj-5-13}
**Model 5.13 - Diffusion on a finite interval**

Consider diffusion on $0<x<d$, where $d>0$ is the interval length, $\kappa>0$, $u(0,t)=u(d,t)=0$, and $u(x,0)=u_0(x)$ with $u_0\in L^2(0,d)$. The governing equation is $u_t=\kappa u_{xx}$.
:::

::: {.tb-result #obj-5-14}
**Result 5.14 - Separated diffusion modes**

In this constant-diffusivity zero-Dirichlet model, a nonzero separated solution $u=XT$ obeys

$$
-X''=\lambda X,\quad X(0)=X(d)=0,
\qquad T'=-\kappa\lambda T.
\tag{5.5}
$$
:::

::: {.tb-result #obj-5-15}
**Result 5.15 - Dirichlet eigenmodes and evolution**

For $u_0\in L^2(0,d)$, let $\lambda_n=(n\pi/d)^2$ and $X_n=\sqrt{2/d}\sin(n\pi x/d)$, $n\ge1$. The diffusion solution is

$$
u(x,t)=\sum_{n=1}^{\infty}a_n e^{-\kappa\lambda_nt}X_n(x),
\qquad a_n=\int_0^d u_0(x)X_n(x)dx.
\tag{5.6}
$$

Convergence is in $L^2$ at zero time and the solution is smooth in the interior for positive time.
:::

::: {.tb-remark #obj-5-16}
**Remark 5.16 - Decay and the Neumann mean**

High modes decay faster. Neumann endpoints instead admit a constant mode with eigenvalue zero, so the spatial mean persists.
:::

## Chapter summary

The integrating factor gives forced modal evolution (5.1). Boundary conditions belong to an operator's domain. A regular self-adjoint Sturm-Liouville problem has real eigenvalues and a complete weighted orthonormal eigenbasis. Separation gives the diffusion modes and decay rates (5.5)-(5.6). A zero eigenvalue requires compatibility and leaves a nullspace component undetermined.

# Partial differential equations and physical models {#ch-pdes}

Which data specify a PDE problem? Elliptic inversion, transport, diffusion, and waves require different data and have different modal behavior. Energy bounds and dimensionless ratios describe stability and competing physical scales.

## Order, classification, and well-posedness

A PDE is defined by its differential equation together with its domain and data. Elliptic, parabolic, and hyperbolic equations ask different kinds of physical questions. Sources: [@ArfkenWeber2005, Sections 9.1, 9.3, 9.8].

::: {.tb-definition #obj-6-1}
**Definition 6.1 - PDE order, linearity, and superposition**

A partial differential equation (PDE) relates a field of several independent variables to its partial derivatives. Its order is the highest derivative order. A PDE is linear if it has the form $Lu=f$ with $L$ linear and $f$ prescribed. A nonlinear term such as $u\partial_xu$ makes superposition invalid: the sum of solutions need not be a solution.
:::

::: {.tb-definition #obj-6-2}
**Definition 6.2 - Second-order type and principal symbol**

For a real second-order scalar equation in two variables whose highest-order part is $A u_{xx}+2B u_{xy}+C u_{yy}$, the sign of $B^2-AC$ classifies that part as elliptic if negative, parabolic if zero, or hyperbolic if positive. Coefficients can depend on position; the classification can change with position. More general systems use their principal symbol, the polynomial formed from the highest-order derivatives by replacing derivatives with frequency components. The two-variable discriminant is not a universal classification rule for all evolution equations.
:::

::: {.tb-model #obj-6-3}
**Model 6.3 - Three prototype equations**

The prototypes are

$$
-\Delta u=f\quad\text{(Poisson)},\qquad
\partial_tu=\kappa\Delta u\quad\text{(diffusion)},\qquad
\partial_t^2u=c^2\Delta u\quad\text{(wave)}.
\tag{6.1}
$$

Here $\kappa>0$ is diffusivity and $c>0$ wave speed. Poisson's equation determines a spatial balance from boundary data. Diffusion takes one initial field. The wave equation takes both initial displacement and initial velocity. Advection $\partial_tu+\mathbf v\cdot\nabla u=0$ is first-order transport along trajectories; inflow boundaries specify arriving values, not arbitrary data on all boundaries.
:::

::: {.tb-definition #obj-6-4}
**Definition 6.4 - Well-posedness and its norm**

A problem is well posed in a chosen norm if a solution exists, is unique, and depends continuously on its data. This is a property of the full initial/boundary-value problem. A formula alone does not guarantee it.
:::

::: {.tb-counterexample #obj-6-5}
**Counterexample 6.5 - Backward diffusion amplifies unresolved scales**

For backward diffusion, a Fourier mode grows as $e^{\kappa k^2t}$; arbitrarily small high-frequency errors can grow without bound, so this inverse-time problem is not continuously stable in $L^2$.
:::

## Energy decay, uniqueness, and Poisson compatibility

Diffusion reduces squared amplitude. Poisson inversion instead requires compatible data and a choice of the undetermined constant. Sources: [@ArfkenWeber2005, Sections 1.13-1.14, 9.8, 10.2, 17.4].

::: {.tb-assumption #obj-6-6}
**Assumption 6.6 - Regularity and nontransmitting boundaries**

On a bounded smooth domain $D$, take real diffusion with zero Dirichlet data, homogeneous Neumann data, or matching periodic data, so boundary terms vanish.
:::

::: {.tb-definition #obj-6-7}
**Definition 6.7 - Squared-amplitude energy**

Set $E(t)=\frac12\int_Du^2dV$ for the real diffusion field.
:::

::: {.tb-result #obj-6-8}
**Result 6.8 - Diffusion dissipates squared amplitude**

Let $\kappa>0$ and let $u$ solve $u_t=\kappa\Delta u$ with enough regularity for integration by parts and one of the homogeneous or periodic boundary conditions just stated. Then

$$
\frac{dE}{dt}=-\kappa\int_D|\nabla u|^2dV\le0.
\tag{6.2}
$$
:::

::: {.tb-result #obj-6-9}
**Result 6.9 - Diffusion uniqueness and contraction**

Let $u,v$ be sufficiently regular solutions with the same positive constant diffusivity, forcing, and homogeneous Dirichlet, homogeneous Neumann, or periodic boundary conditions of Result 6.8. Then $\|u(t)-v(t)\|_2\le\|u(0)-v(0)\|_2$. In particular, the same initial field gives a unique solution. This mathematical energy has units determined by the field.
:::

::: {.tb-result #obj-6-12}
**Result 6.12 - Neumann compatibility and an arbitrary constant**

If a $C^2$ function $u$ solves $-\Delta u=f$ on a bounded regular region $D$ with $\partial_nu=g$, the data necessarily satisfy $\int_Df\,dV=-\int_{\partial D}g\,dA$. Adding a spatial constant to a solution preserves its equation and boundary data. On a closed sphere the corresponding compatibility condition is zero integral of $f$.
:::

## Characteristics, waves, and dispersion

Characteristics track transport; dispersion describes the frequency-dependent phase of waves. These notions explain why diffusion smooths while advection moves patterns. Sources: [@ArfkenWeber2005, Sections 9.1-9.3, 15.4, 15.7].

::: {.tb-example #obj-6-13}
**Example 6.13 - Transport along characteristics**

For $\partial_tu+c\partial_xu=0$ with constant real $c$, the curves $x(t)=x_0+ct$ have $du(x(t),t)/dt=0$, so $u(x,t)=u_0(x-ct)$. These curves are characteristics.
:::

::: {.tb-definition #obj-6-15}
**Definition 6.15 - Plane waves and dispersion**

A plane wave has the form $u=Ae^{i(kx-\omega t)}$, where $A$ is amplitude, $k$ angular wavenumber, and $\omega$ angular frequency. A dispersion relation specifies the allowed $\omega$ as a function of wavenumber.
:::

::: {.tb-result #obj-6-16}
**Result 6.16 - Wave frequency, phase speed, and group speed**

For the one-dimensional wave equation with constant $c>0$, a nonzero plane wave has $\omega^2=c^2k^2$. For $k\ne0$, phase speed is $\omega/k$; a smooth branch has group speed $d\omega/dk$:

$$
\omega^2=c^2k^2,\qquad c_{\rm phase}=\omega/k,
\qquad c_{\rm group}=d\omega/dk.
\tag{6.4}
$$
:::

::: {.tb-remark #obj-6-17}
**Remark 6.17 - Propagation versus amplitude change**

The phase speed moves constant-phase crests; the group speed moves the envelope of a narrow packet when the dispersion relation is smooth. For the one-dimensional wave equation the right- and left-traveling branches have constant speeds $\pm c$. Other equations have $\omega(k)$ nonlinear in $k$, so different scales travel at different phase speeds. A complex $\omega$ also encodes decay or growth through $e^{\operatorname{Im}\omega\,t}$.
:::

## Nondimensionalization and competing scales

Dimensionless ratios identify which terms can compete. Neglecting a term is a scale-dependent physical assumption. Sources: [@ArfkenWeber2005, Section 9.1, dimensional structure of the prototype equations]; fluid scaling: [@Vallis2006, Sections 1.11, 2.7-2.8].

::: {.tb-assumption #obj-6-19}
**Assumption 6.19 - Reference scales and dimensionless variables**

For advection-diffusion $q_t+\mathbf u\cdot\nabla q=\kappa\Delta q$, take length $L_*>0$, speed $U_*>0$, amplitude $Q_*>0$, and advective time $T_*=L_*/U_*$. Write $\mathbf x=L_*\widetilde{\mathbf x}$, $t=T_*\widetilde t$, $q=Q_*\widetilde q$, and $\mathbf u=U_*\widetilde{\mathbf u}$. All quantities with a tilde are dimensionless.
:::

::: {.tb-result #obj-6-20}
**Result 6.20 - Peclet number in advection-diffusion**

For constant $\kappa>0$ and the positive reference scales just chosen, advection-diffusion takes the dimensionless form

$$
\partial_{\widetilde t}\widetilde q+
\widetilde{\mathbf u}\cdot\widetilde\nabla\widetilde q
=\mathrm{Pe}^{-1}\widetilde\Delta\widetilde q,
\qquad \mathrm{Pe}=\frac{U_*L_*}{\kappa}.
\tag{6.5}
$$
:::

::: {.tb-definition #obj-6-21}
**Definition 6.21 - Peclet, Reynolds, and Rossby numbers**

The Peclet number $\mathrm{Pe}$ is the ratio of diffusion time $L_*^2/\kappa$ to advection time. In momentum dynamics, the Reynolds number is $\mathrm{Re}=U_*L_*/\nu$ with kinematic viscosity $\nu$, and the Rossby number is $\mathrm{Ro}=U_*/(|f_*|L_*)$ with a nonzero reference Coriolis parameter $f_*$.
:::

::: {.tb-remark #obj-6-22}
**Remark 6.22 - A scale-dependent approximation**

Large $\mathrm{Pe}$ does not make diffusion negligible at all scales: diffusion at length $\ell$ scales as $\kappa/\ell^2$. Small scales or thin boundary layers can retain it.
:::

## Chapter summary

A PDE problem includes its domain, data, and norm. Poisson inversion, diffusion, waves, and transport have distinct data requirements. Well-posedness means existence, uniqueness, and continuous dependence. Characteristics carry information; dispersion sets phase and group speeds. Energy decay bounds diffusion errors. Peclet, Reynolds, and Rossby numbers compare terms at specified scales.

# Fourier analysis {#ch-fourier}

Why decompose a field into oscillations? Periodic exponentials turn differentiation into multiplication and expose how nonlinear products couple modes. The discrete transform adds a separate sampling requirement; an exact round trip alone does not establish resolution.

## Periodic modes and coefficient recovery

Fourier modes diagonalize translation-invariant differentiation on a periodic domain. Orthogonality determines the coefficients and normalization. Sources: [@ArfkenWeber2005, Sections 14.1-14.4].

::: {.tb-definition #obj-7-1}
**Definition 7.1 - Periodic coordinate and Fourier coefficients**

Let $x$ be a length coordinate with period $d>0$: values at $x$ and $x+d$ are identified. The integer mode index is $n\in\mathbb Z$ and angular wavenumber is $k_n=2\pi n/d$. Define $c_n$ by

$$
f(x)=\sum_{n\in\mathbb Z}c_ne^{ik_nx},
\qquad c_n=\frac1d\int_0^df(x)e^{-ik_nx}dx,
\qquad \frac1d\int_0^de^{i(k_n-k_m)x}dx=\delta_{nm}.
\tag{7.1}
$$
:::

::: {.tb-result #obj-7-2}
**Result 7.2 - Periodic orthogonality and coefficient selection**

The exponentials $e^{ik_nx}$, $k_n=2\pi n/d$, are orthonormal under $dx/d$. For an expansion whose convergence permits integration term by term, its coefficients are those in (7.1).
:::

::: {.tb-result #obj-7-3}
**Result 7.3 - Fourier completeness, Parseval, and derivatives**

The periodic exponentials form a complete orthonormal system in $L^2([0,d],dx/d)$. Parseval holds for every such field; if $f$ is continuously differentiable with matching periodic values, its derivative coefficients satisfy

$$
\frac1d\int_0^d|f|^2dx=\sum_n|c_n|^2,
\qquad \widehat{\partial_xf}_n=ik_nc_n.
\tag{7.2}
$$
:::

::: {.tb-remark #obj-7-4}
**Remark 7.4 - Reality and the mean**

For a real field $c_{-n}=\overline{c_n}$; the pair $n,-n$ is $2\operatorname{Re}(c_ne^{ik_nx})$. The zero mode $c_0$ is the spatial mean. Taking real and imaginary parts gives the equivalent sine-cosine series.
:::

::: {.tb-example #obj-7-5}
**Example 7.5 - A sine-cosine pair and its mean square**

For $f=A\cos(k_px)+B\sin(k_px)$, with positive integer $p$ and real amplitudes $A,B$, the only nonzero coefficients are $c_p=(A-iB)/2$ and $c_{-p}=(A+iB)/2$. Equation (7.2) gives mean square $(A^2+B^2)/2$, checking both the conjugation and the factor two.
:::

## Convergence, smoothness, and Gibbs oscillations

Smoothness controls coefficient decay, but a truncated expansion near a jump retains an overshoot. Spectral accuracy requires appropriate regularity and periodic matching. Sources: [@ArfkenWeber2005, Sections 5.5, 14.4-14.5].

::: {.tb-result #obj-7-6}
**Result 7.6 - Smooth periodic data have decaying coefficients**

Let $p\ge1$ be an integer and $f\in C^p([0,d])$, with matching periodic derivatives through order $p-1$. Then, for $n\ne0$,

$$
c_n=\frac{\widehat{f^{(p)}}_n}{(ik_n)^p},
\qquad |c_n|\le\frac{1}{d|k_n|^p}\int_0^d|f^{(p)}(x)|dx.
\tag{7.3}
$$
:::

::: {.tb-counterexample #obj-7-7}
**Counterexample 7.7 - Smooth inside an interval is not smooth periodically**

The endpoint requirements remove boundary terms. Smoothness on the open interval alone is insufficient: the periodic extension of $f(x)=x$ on $(-\pi,\pi)$ has a jump at the identified endpoints and coefficients of order $1/|n|$.
:::

::: {.tb-result #obj-7-8}
**Result 7.8 - Pointwise convergence and Gibbs behavior**

For a piecewise smooth periodic $f$, its Fourier sum at a jump tends to the midpoint of its one-sided limits. Partial sums overshoot near a jump; increasing the cutoff narrows this region without making its limiting relative height vanish (Gibbs phenomenon). [@ArfkenWeber2005, Sections 14.4-14.5].
:::

::: {.tb-example #obj-7-9}
**Example 7.9 - A discontinuous square wave**

For the square wave $f(x)=1$ on $(0,\pi)$ and $f(x)=-1$ on $(-\pi,0)$,

$$
b_n=\frac2\pi\int_0^\pi\sin(nx)dx
=\frac{2[1-(-1)^n]}{\pi n},
\qquad f(x)\sim\frac4\pi\sum_{j=0}^{\infty}\frac{\sin((2j+1)x)}{2j+1}.
\tag{7.4}
$$

Here $\sim$ denotes the Fourier representation with the convergence just specified, rather than equality at every assigned point value. Damping high modes can suppress ringing but changes the approximated function. Parseval still permits good mean-square approximation when a uniform approximation near a jump is impossible.
:::

## The discrete transform and aliasing

A discrete Fourier transform (DFT) exactly represents a finite vector. Its coefficients equal continuous Fourier coefficients only with adequate sampling assumptions. Sources: [@ArfkenWeber2005, Section 14.6].

::: {.tb-definition #obj-7-20}
**Definition 7.20 - Normalized DFT and synthesis**

For $N$ samples $f_j=f(jd/N)$, $j=0,\ldots,N-1$, use normalized discrete coefficients

$$
\widetilde c_n=\frac1N\sum_{j=0}^{N-1}f_je^{-2\pi inj/N},
\qquad f_j=\sum_{n=0}^{N-1}\widetilde c_ne^{2\pi inj/N}.
\tag{7.9}
$$
:::

::: {.tb-result #obj-7-21}
**Result 7.21 - Discrete orthogonality and finite inversion**

For any complex vector of length $N$, the DFT pair (7.9) is an exact inverse pair. Its frequencies are equivalent modulo $N$.
:::

::: {.tb-result #obj-7-22}
**Result 7.22 - Aliasing and discrete Parseval**

Let $f$ be a continuous periodic function with absolutely summable Fourier coefficients, $\sum_n|c_n|<\infty$. Sampling this continuous representative on $N$ equally spaced nodes gives the first identity below. The second holds for every finite sample vector.

$$
\widetilde c_n=\sum_{r\in\mathbb Z}c_{n+rN},
\qquad \frac1N\sum_j|f_j|^2=\sum_{n=0}^{N-1}|\widetilde c_n|^2.
\tag{7.10}
$$
:::

::: {.tb-example #obj-7-23}
**Example 7.23 - An exact round trip can conceal an aliased wave**

The first formula is aliasing: unresolved modes contaminate the same sampled coefficient. A field bandlimited to $|n|\le K$ (all higher coefficients zero) is recovered uniquely if $N\ge2K+1$. With $N=8$, mode $6$ samples exactly as mode $-2$. A correct forward-inverse round trip cannot detect that loss of continuous information. The fast Fourier transform (FFT) computes the same DFT in $O(N\log N)$ work; it is an algorithm, not a different transform. Discrete convolution is circular (indices wrap modulo $N$); linear convolution requires padding.
:::

## Products and spectral coupling

Multiplication in space couples Fourier modes. This is the source of nonlinear spectral transfer and of aliasing when a product exceeds the sampled bandwidth. Source: [@ArfkenWeber2005, Sections 14.6, 15.5].

::: {.tb-result #obj-7-24}
**Result 7.24 - Fourier coefficients of a product**

For two trigonometric polynomials $f=\sum_nc_ne^{ik_nx}$ and $g=\sum_nd_ne^{ik_nx}$ with common period $d$,

$$
(fg)_n=\sum_{p\in\mathbb Z}c_p d_{n-p}.
\tag{7.11}
$$

The sum is finite. Two fields supported on $|n|\le K$ can produce modes through $|n|=2K$.
:::

## Chapter summary

Periodic orthogonality fixes coefficients and normalization (7.1). Differentiation multiplies by $ik_n$; Parseval equates mean square with coefficient power (7.2). Periodic smoothness controls coefficient decay; jumps produce Gibbs oscillations. A DFT is exact for samples, while aliasing limits continuous recovery (7.10). Products couple modes by (7.11), requiring more bandwidth than either input.

# Legendre polynomials and spherical harmonics {#ch-harmonics}

What replaces periodic plane waves on a sphere? Separation in longitude produces integer orders, while regularity at the poles selects discrete degrees. We use that eigenproblem to fix the Legendre normalization, construct spherical harmonics, and distinguish scalar profiles from tangent vector fields.

## Angular separation and Legendre's equation

Spherical harmonics are the globally regular eigenfunctions of the spherical Laplacian. Longitude periodicity and pole regularity quantize their two indices. Sources: [@ArfkenWeber2005, Sections 9.3-9.5, 12.1-12.6].

::: {.tb-assumption #obj-8-1}
**Assumption 8.1 - A globally regular angular eigenfunction**

Seek $\Delta_\Omega Y=-\Lambda Y$ on the unit sphere, where $\Lambda$ is dimensionless and $Y(\theta,\lambda)=\Theta(\theta)\Phi(\lambda)$.
:::

::: {.tb-result #obj-8-2}
**Result 8.2 - Angular separation produces an associated Legendre equation**

Choose the $2\pi$-periodic complex longitude basis factor $\Phi(\lambda)=e^{im\lambda}$ with integer order $m$. Its separated latitude factor obeys

$$
\frac{d}{d\mu}\left[(1-\mu^2)\frac{d\Theta}{d\mu}\right]
+\left[\Lambda-\frac{m^2}{1-\mu^2}\right]\Theta=0.
\tag{8.1}
$$
:::

::: {.tb-result #obj-8-4}
**Result 8.4 - Regular degrees and polynomial solutions**

Global regularity of (8.1) selects $\Lambda=\ell(\ell+1)$ with $\ell\in\mathbb N_0$ and $|m|\le\ell$. At $m=0$, the solution normalized by $P_\ell(1)=1$ is the degree-$\ell$ Legendre polynomial $P_\ell$. The other independent solution is singular at an endpoint. [@ArfkenWeber2005, Sections 9.5, 12.5-12.6].
:::

::: {.tb-remark #obj-8-5}
**Remark 8.5 - Pole conditions are endpoint regularity**

For $m=0$ the Legendre equation has singular Sturm-Liouville endpoints because $p=1-\mu^2$ vanishes at $\pm1$. The boundary condition is regularity of the scalar on the sphere, rather than arbitrary Dirichlet data at coordinate poles.
:::

## Polynomial normalization and associated functions

Explicit normalization and phase conventions make coefficients comparable. Associated Legendre functions supply the latitude dependence for nonzero longitude order. Sources: [@ArfkenWeber2005, Sections 12.2-12.5].

::: {.tb-result #obj-8-6}
**Result 8.6 - Rodrigues representation and Legendre orthogonality**

For the regular degree-$\ell$ solution normalized by $P_\ell(1)=1$, Rodrigues' representation and orthogonality are

$$
\begin{aligned}
P_\ell(\mu)&=\frac1{2^\ell\ell!}\frac{d^\ell}{d\mu^\ell}(\mu^2-1)^\ell,\\
P_0&=1,\quad P_1=\mu,\quad P_2=\tfrac12(3\mu^2-1),\\
\int_{-1}^1P_\ell(\mu)P_j(\mu)d\mu&=\frac2{2\ell+1}\delta_{\ell j}.
\end{aligned}
\tag{8.3}
$$

Source: [@ArfkenWeber2005, Sections 12.3-12.4].
:::

::: {.tb-definition #obj-8-7}
**Definition 8.7 - Associated functions and the Condon-Shortley phase**

For integer $0\le m\le\ell$, choose the Condon-Shortley phase by defining

$$
P_\ell^m(\mu)=(-1)^m(1-\mu^2)^{m/2}\frac{d^mP_\ell}{d\mu^m},
\qquad
\int_{-1}^1(P_\ell^m)^2d\mu
=\frac2{2\ell+1}\frac{(\ell+m)!}{(\ell-m)!}.
\tag{8.4}
$$

The second identity is a quoted normalization result [@ArfkenWeber2005, Section 12.5].
:::

::: {.tb-remark #obj-8-8}
**Remark 8.8 - Pole factors and latitude regularity**

The factor $(1-\mu^2)^{m/2}=\sin^m\theta$ gives the pole behavior of a regular scalar's nonzero longitude order. Odd-$m$ associated functions are not polynomials in $\mu$.
:::

::: {.tb-result #obj-8-9}
**Result 8.9 - Degree recurrence**

The degree recurrence is
$(\ell+1)P_{\ell+1}=(2\ell+1)\mu P_\ell-\ell P_{\ell-1}$. It constructs all degrees from $P_0,P_1$; high-degree numerical algorithms still need controlled normalization to avoid overflow. [@ArfkenWeber2005, Section 12.2].
:::

## Spherical harmonic expansion and Parseval

The spherical harmonic transform is longitude Fourier analysis coupled to weighted latitude analysis. Degree measures total angular scale; order measures longitude variation. Sources: [@ArfkenWeber2005, Sections 12.5-12.6].

::: {.tb-definition #obj-8-10}
**Definition 8.10 - Normalized complex spherical harmonics**

For $m\ge0$, define

$$
Y_\ell^m(\theta,\lambda)=N_{\ell m}P_\ell^m(\cos\theta)e^{im\lambda},
\qquad N_{\ell m}=\left[\frac{2\ell+1}{4\pi}\frac{(\ell-m)!}{(\ell+m)!}\right]^{1/2},
\qquad Y_\ell^{-m}=(-1)^m\overline{Y_\ell^m}.
\tag{8.5}
$$

Degree $\ell$ is nonnegative, and order satisfies $-\ell\le m\le\ell$.
:::

::: {.tb-result #obj-8-11}
**Result 8.11 - Angular orthonormality and the physical eigenvalue**

For the convention (8.5),

$$
\int_{S^2}Y_\ell^m\overline{Y_j^n}d\Omega=\delta_{\ell j}\delta_{mn},
\qquad \Delta_sY_\ell^m=-\frac{\ell(\ell+1)}{R^2}Y_\ell^m.
\tag{8.6}
$$
:::

::: {.tb-remark #obj-8-12}
**Remark 8.12 - The measure belongs to the normalization**

The symbol $S^2$ denotes the unit sphere; these angular functions are also evaluated on $S_R^2$. They are normalized under $d\Omega$, not physical area $dA$. In particular $Y_0^0=1/\sqrt{4\pi}$ and $Y_1^0=\sqrt{3/(4\pi)}\cos\theta$.
:::

::: {.tb-result #obj-8-13}
**Result 8.13 - Spherical harmonic expansion and Parseval**

The harmonics form a complete orthonormal system in $L^2(S^2,d\Omega)$. For any $f$ in that space,

$$
\begin{aligned}
f&=\sum_{\ell=0}^{\infty}\sum_{m=-\ell}^{\ell}f_\ell^mY_\ell^m,
& f_\ell^m&=\int_{S^2}f\overline{Y_\ell^m}d\Omega,\\
\int_{S^2}|f|^2d\Omega&=\sum_{\ell,m}|f_\ell^m|^2,
& \langle f\rangle_A&=f_0^0/\sqrt{4\pi}.
\end{aligned}
\tag{8.7}
$$

The expansion converges in norm; completeness is quoted from AW, Section 12.6. Parseval follows from Chapter 4.
:::

::: {.tb-remark #obj-8-14}
**Remark 8.14 - Real fields and a degree cutoff**

The expansion converges in $L^2$; smooth fields admit stronger convergence. Real $f$ obeys $f_\ell^{-m}=(-1)^m\overline{f_\ell^m}$. A cutoff $0\le\ell\le L$ retains $(L+1)^2$ basis functions, or the same number of independent real coefficients for a real field. The physical inverse length is approximately $\sqrt{\ell(\ell+1)}/R$; degree zero is the mean, not a finite wavelength.
:::

::: {.tb-example #obj-8-15}
**Example 8.15 - Expanding squared sine of latitude**

For $f=\mu^2$, equation (8.3) gives $\mu^2=P_0/3+2P_2/3$. Hence $f_0^0=\sqrt{4\pi}/3$, $f_2^0=(2/3)\sqrt{4\pi/5}$, and all other coefficients vanish. The area mean is $1/3$. Parseval gives $\int\mu^4d\Omega=4\pi/5$, agreeing with direct integration.
:::

## Zonal means, tangent vectors, and isotropy

Longitude averaging keeps only order zero. Tangent vectors need geometric basis functions, while rotationally invariant scalar filters must act identically on all orders of a degree. Sources: [@ArfkenWeber2005, Sections 12.6, 12.8, 12.11].

::: {.tb-definition #obj-8-16}
**Definition 8.16 - Zonal mean and normalized latitude basis**

The zonal mean is $\overline f(\mu)=(2\pi)^{-1}\int_0^{2\pi}f(\mu,\lambda)d\lambda$. Because the average of $e^{im\lambda}$ is zero for $m\ne0$, only $m=0$ survives. For a profile use $b_\ell(\mu)=\sqrt{2\ell+1}P_\ell(\mu)$, orthonormal under $d\mu/2$. Then $\overline f=\sum_\ell a_\ell b_\ell$ with $a_\ell=\frac12\int_{-1}^1\overline f b_\ell d\mu$. A scalar profile and an eastward velocity component have different pole regularity: an arbitrary scalar Legendre expansion of speed does not by itself define a smooth tangent vector field.
:::

::: {.tb-definition #obj-8-17}
**Definition 8.17 - Tangent gradient and rotated-gradient harmonics**

For $\ell\ge1$, dimensionless tangent vector harmonics are

$$
\mathbf E_\ell^m=\frac{R\nabla_sY_\ell^m}{\sqrt{\ell(\ell+1)}},
\qquad
\mathbf B_\ell^m=\mathbf e_r\times\mathbf E_\ell^m.
\tag{8.8}
$$
:::

::: {.tb-result #obj-8-18}
**Result 8.18 - Tangent harmonic normalization and differential type**

For each $\ell\ge1$ and $|m|\le\ell$, the tangent harmonics (8.8) both have unit norm under $d\Omega$. The gradient family is surface-curl-free; the rotated-gradient family is divergence-free. The convention here is the tangent gradient/rotated-gradient convention, whereas AW also uses coupled vector harmonics with radial components.
:::

::: {.tb-result #obj-8-20}
**Result 8.20 - Smooth tangent decomposition on the sphere**

Every smooth tangent field on the whole sphere can be written $\mathbf v=\nabla_s\chi+\mathbf e_r\times\nabla_s\psi$, with scalar potentials unique up to constants. Here $\chi$ is the velocity potential and $\psi$ the streamfunction, both with units $\mathrm m^2\,\mathrm s^{-1}$ for a velocity field. A smooth divergence-free field has constant $\chi$ and uses only the rotated-gradient family.
:::

::: {.tb-result #obj-8-21}
**Result 8.21 - Spherical addition theorem**

For unit vectors $\mathbf n,\mathbf n'$ separated by angle $\gamma$, with $\cos\gamma=\mathbf n\cdot\mathbf n'$, the addition theorem is

$$
P_\ell(\mathbf n\cdot\mathbf n')
=\frac{4\pi}{2\ell+1}\sum_{m=-\ell}^{\ell}Y_\ell^m(\mathbf n)\overline{Y_\ell^m(\mathbf n')}.
\tag{8.9}
$$

This theorem uses the normalization (8.5) [@ArfkenWeber2005, Section 12.8].
:::

::: {.tb-remark #obj-8-22}
**Remark 8.22 - Why all orders of a degree belong together**

An isotropic scalar filter depends only on angular separation and multiplies every order at a fixed degree by the same scalar. Keeping all orders $|m|\le\ell\le L$ gives a rotation-invariant subspace, called triangular truncation. Selecting unrelated orders can break that property.
:::

## Chapter summary

Longitude periodicity selects integer order $m$; global regularity selects integer degree $\ell\ge|m|$. Rodrigues' formula defines $P_\ell$, and the Condon-Shortley choice fixes the phase of $P_\ell^m$. Equations (8.5)-(8.7) define the normalized spherical harmonic transform, eigenvalues, and Parseval identity. Zonal means keep $m=0$. Vector harmonics separate gradient and nondivergent tangent fields. The addition theorem underlies isotropic spherical kernels.

# Spectral discretization, quadrature, and stability {#ch-numerics}

When does a finite spectral calculation approximate the continuum problem it is intended to solve? Choosing a finite basis, integrating its coefficients, and advancing them in time are separate decisions. Sampling bounds control scalar-product projection; modal amplification controls time integration.

## Projection and the method of weighted residuals

A spectral method approximates a field in a finite basis and imposes equations on its coefficients. Spatial truncation and time integration introduce different errors. Sources: [@ArfkenWeber2005, Sections 10.4, 12.3, 14.6, 17.8]; numerical bounds apply to the stated finite spaces.

::: {.tb-definition #obj-9-1}
**Definition 9.1 - Finite expansion and Galerkin residual**

For an evolution equation $u_t=\mathcal Lu+\mathcal N(u)+f$, let $\mathcal L$ be a linear spatial operator, $\mathcal N$ a nonlinear term, and $f$ forcing. Choose orthonormal basis functions $e_1,\ldots,e_K$ satisfying the spatial conditions, and approximate $u_K=\sum_{j=1}^Ka_j(t)e_j$. The residual is $r_K=\partial_tu_K-\mathcal Lu_K-\mathcal N(u_K)-f$.
:::

::: {.tb-result #obj-9-2}
**Result 9.2 - Galerkin coefficient equations**

For an orthonormal basis satisfying the spatial conditions and enough regularity to form the displayed inner products, requiring $\langle r_K,e_i\rangle=0$ gives

$$
a_i'=\sum_jL_{ij}a_j+\langle\mathcal N(u_K),e_i\rangle+f_i,
\quad L_{ij}=\langle\mathcal Le_j,e_i\rangle,
\quad f_i=\langle f,e_i\rangle.
\tag{9.1}
$$
:::

::: {.tb-definition #obj-9-3}
**Definition 9.3 - Mass matrix, collocation, and pseudospectral evaluation**

If $\mathcal Le_j=\lambda_je_j$, $L_{ij}=\lambda_j\delta_{ij}$. A nonorthonormal basis instead gives a mass matrix $M_{ij}=\langle e_j,e_i\rangle$ multiplying $a_j'$. Collocation requires the PDE residual to vanish at selected nodes. A pseudospectral method evaluates products at grid points and transforms them back; with sufficiently accurate quadrature this reproduces Galerkin projection for those products.
:::

::: {.tb-remark #obj-9-4}
**Remark 9.4 - Three independent approximation choices**

Three separate approximations are present: truncating the function space, approximating its integrals, and integrating its coefficient ODEs in time. Increasing the grid alone does not increase the retained degree; decreasing the time step does not remove spatial aliasing.
:::

## Gauss-Legendre quadrature and a spherical grid

Gaussian quadrature integrates polynomials up to degree $2n-1$ using $n$ carefully chosen latitude nodes. It accounts for spherical area through $\mu=\sin\varphi$. Sources: Legendre orthogonality [@ArfkenWeber2005, Section 12.3]; explicit quadrature rule [@NISTDLMFQuadrature].

::: {.tb-definition #obj-9-5}
**Definition 9.5 - Gaussian nodes and polynomial degree**

For $n\ge1$, let $\mu_i$ be the distinct roots of $P_n$ in $(-1,1)$. The notation $\deg p$ means the degree of polynomial $p$.
:::

::: {.tb-result #obj-9-6}
**Result 9.6 - Gauss-Legendre weights and exactness**

The weights below integrate every polynomial of degree at most $2n-1$ exactly:

$$
\int_{-1}^1p(\mu)d\mu=\sum_{i=1}^nw_ip(\mu_i)
\quad (\deg p\le2n-1),\qquad
w_i=\frac{2}{(1-\mu_i^2)[P_n'(\mu_i)]^2},\quad \sum_iw_i=2.
\tag{9.2}
$$

The explicit weight formula is the NIST Gauss-Legendre formula [@NISTDLMFQuadrature].
:::

::: {.tb-definition #obj-9-7}
**Definition 9.7 - Full Gaussian grid**

A full Gaussian grid combines latitudes $\varphi_i=\arcsin\mu_i$ with $M$ equally spaced longitudes $\lambda_j=2\pi j/M$. No latitude node is at a pole.
:::

::: {.tb-result #obj-9-8}
**Result 9.8 - Quadrature for the area integral and mean**

On this full grid, applying the longitude trapezoidal rule and the Gaussian latitude rule gives

$$
\int_{S^2}f\,d\Omega\approx\frac{2\pi}{M}\sum_{i,j}w_if_{ij},
\qquad \langle f\rangle_A\approx\frac1{2M}\sum_{i,j}w_if_{ij}.
\tag{9.3}
$$

The equality is exact for functions in the respective quadrature exactness classes; for general fields it is an approximation.
:::

::: {.tb-example #obj-9-9}
**Example 9.9 - Area weights and their polynomial limit**

For a zonal profile the normalized latitude weights are $w_i/2$. Multiplying by another $\cos\varphi_i$ would count the area Jacobian twice. With $n=2$, nodes $\pm1/\sqrt3$ and weights one give the exact mean $1/3$ for $\mu^2$, but $1/9$ for $\mu^4$ instead of $1/5$; degree four exceeds the exactness guarantee.
:::

## Exact harmonic recovery and nonlinear aliasing

Recovering a degree-$L$ field needs fewer nodes than exactly projecting a quadratic product back to that degree. Dealiasing addresses this second requirement. Sources: [@ArfkenWeber2005, Sections 12.5-12.6, 14.6]; the bounds below concern scalar products, not arbitrary vector-derivative nonlinearities.

::: {.tb-definition #obj-9-10}
**Definition 9.10 - Separated spherical analysis**

For a scalar field bandlimited to degree $L$, longitude analysis forms $F_m(\mu_i)=M^{-1}\sum_jf_{ij}e^{-im\lambda_j}$. The normalization $N_{\ell m}$ is defined by (8.5).
:::

::: {.tb-result #obj-9-11}
**Result 9.11 - Exact recovery of a degree-limited scalar field**

For a scalar field bandlimited to degrees through $L$, exact arithmetic and a full Gaussian grid satisfying the displayed bounds recover its nonnegative-order coefficients, $0\le m\le\ell\le L$:

$$
f_\ell^m=2\pi N_{\ell m}\sum_iw_iF_m(\mu_i)P_\ell^m(\mu_i),
\qquad n\ge L+1,\quad M\ge2L+1.
\tag{9.4}
$$

For a real field, negative orders follow from $f_\ell^{-m}=(-1)^m\overline{f_\ell^m}$. For a complex field, analyze negative orders using the conjugate basis defined in (8.5).
:::

::: {.tb-result #obj-9-12}
**Result 9.12 - Exact low-degree projection of a quadratic scalar product**

For the product of two scalar fields bandlimited to degree $L$, sufficient full Gaussian grid bounds for exact projection back through degree $L$ are

$$
M>3L,\qquad 2n-1\ge3L.
\tag{9.5}
$$
:::

::: {.tb-example #obj-9-13}
**Example 9.13 - Linear recovery is weaker than nonlinear projection**

For $L=2$, linear recovery needs $n\ge3$, $M\ge5$; quadratic projection needs $n\ge4$, $M\ge7$. A solver may use larger integer-friendly sizes. A Fourier example makes the danger explicit: on eight longitude points, multiplying mode $3$ by mode $3$ produces mode $6$, which aliases to $-2$. Truncating after this aliased transform cannot identify which $-2$ contribution was physical. Filtering damps modes; dealiasing prevents an incorrect projection. They are different operations.
:::

## Time stepping and numerical stability

Exact spatial modes do not guarantee stable time stepping. Each modal growth factor must fit the time integrator's stability region. Source: [@ArfkenWeber2005, Section 9.8, modal diffusion]; the bounds below apply to the stated scalar modal equations.

::: {.tb-definition #obj-9-14}
**Definition 9.14 - Forward-Euler modal amplification**

For $a'=-\gamma a$ with $\gamma\ge0$, forward Euler with step $\Delta t>0$ gives $a^{r+1}=(1-\gamma\Delta t)a^r$, where $r$ is the integer time index.
:::

::: {.tb-result #obj-9-15}
**Result 9.15 - Forward-Euler bound for spherical diffusion**

For $a\prime=-\gamma a$, $\gamma\ge0$, forward Euler is nonamplifying if $0\le\gamma\Delta t\le2$. For spherical diffusion through degree $L\ge1$,

$$
\gamma_\ell=\frac{\kappa\ell(\ell+1)}{R^2},
\qquad \Delta t\le\frac{2R^2}{\kappa L(L+1)}.
\tag{9.6}
$$
:::

::: {.tb-counterexample #obj-9-16}
**Counterexample 9.16 - A small Euler step does not stabilize pure advection**

For pure advection $a'=-i\omega a$ with real nonzero $\omega$, forward Euler instead has squared amplification $|1-i\omega\Delta t|^2=1+\omega^2\Delta t^2>1$. A small step reduces growth but does not make this scheme linearly stable for these modes. Backward Euler uses $a^{r+1}=a^r/(1+\gamma\Delta t)$ for diffusion and is stable for every positive step, while remaining inaccurate for unresolved decay times. An exact exponential update solves a constant linear modal term exactly; forcing and nonlinear coupling still require time approximation.
:::

::: {.tb-definition #obj-9-17}
**Definition 9.17 - Courant number, consistency, stability, and convergence**

The Courant number $C=U\Delta t/\Delta x$ compares motion in one step with a grid spacing. A Courant bound is scheme-dependent, not a universal theorem that $C\le1$ suffices for every method. Consistency means local discretization error vanishes as resolution increases; stability controls error amplification; convergence means the numerical solution approaches the desired continuum solution. Each is a separate claim.
:::

## Weighted errors and verification

A numerical norm approximates a specified continuum norm. Coordinates and weights belong to the scientific definition of an error. Sources: [@ArfkenWeber2005, Sections 10.3-10.4, 12.3]; formulas follow from (9.3).

::: {.tb-definition #obj-9-18}
**Definition 9.18 - Gaussian-weighted error measures**

Let $a_i=w_i/2$ for a zonal profile, reference $y_i$, approximation $\widehat y_i$, and error $e_i=\widehat y_i-y_i$. Then

$$
\operatorname{RMSE}_A=\left(\sum_ia_ie_i^2\right)^{1/2},
\qquad \operatorname{rel}L_A^2=\frac{(\sum_ia_ie_i^2)^{1/2}}{(\sum_ia_iy_i^2)^{1/2}}.
\tag{9.7}
$$
:::

::: {.tb-remark #obj-9-19}
**Remark 9.19 - Units, zero targets, and multiple variables**

RMSE means root-mean-square error and has the field's units; relative $L^2$ is dimensionless and undefined for a zero-norm reference. An arbitrary positive denominator floor defines a different score. For a full field use weights $w_i/(2M)$. Errors of variables with different units need separate reporting or explicit scales before aggregation.
:::

::: {.tb-remark #obj-9-20}
**Remark 9.20 - A verification sequence with distinct failure modes**

Useful independent checks are a constant's area, one harmonic's coefficients, a transform round trip, discrete Parseval, and an analytic diffusion mode. The first two test normalization and phase; the round trip alone does not test continuous sampling. Convergence studies vary retained degree, quadrature density, and time step separately. Reversing latitude requires reversing both data and weights; a changed longitude origin changes Fourier phases.
:::

## A spherical diffusion check

A single harmonic provides an exact check of normalization, the Laplacian eigenvalue, and time integration. Sources: [@ArfkenWeber2005, Sections 9.8, 12.6].

::: {.tb-example #obj-9-21}
**Example 9.21 - A decaying degree-two field**

For $u_t=\kappa\Delta_su$ with $\kappa>0$, take $u(\mu,0)=\mu^2-1/3=(2/3)P_2(\mu)$, where $\mu=\sin\varphi$. The exact field and area mean square are

$$
u(\mu,t)=e^{-6\kappa t/R^2}(\mu^2-1/3),
\qquad \langle u^2\rangle_A=\frac4{45}e^{-12\kappa t/R^2}.
\tag{9.8}
$$

The mean remains zero. The field decay rate is $6\kappa/R^2$; its squared norm decays twice as fast.
:::

## Chapter summary

Galerkin methods enforce residual orthogonality. Gaussian quadrature uses Legendre roots and integrates through degree $2n-1$. Spherical integration weights already include the latitude Jacobian. Linear transform recovery needs (9.4), while exact scalar quadratic projection needs (9.5). Aliasing, filtering, and truncation are distinct. Modal amplification yields the diffusion time-step bound (9.6). Weighted errors approximate a chosen physical-area norm.

# Rotating fluids, vorticity, and spectra {#ch-fluids}

How do the mathematical operators become a model of rotating horizontal flow? We identify the physical assumptions that reduce momentum dynamics to vorticity transport, then state Rossby-wave frequencies and quadratic conservation laws. The model determines which deductions apply; the spherical geometry fixes their signs and scale factors.

## Mass, momentum, and rotating frames

In a rotating frame the apparent Coriolis acceleration turns motion without doing work. Conservation and scale assumptions reduce the fluid equations to the horizontal models used in idealized geophysical dynamics. Sources: [@Vallis2006, Sections 1.2-1.3, 1.9-1.11, 2.1-2.3]; vector identities: [@ArfkenWeber2005, Sections 1.8-1.9].

::: {.tb-definition #obj-10-1}
**Definition 10.1 - Fluid variables and rotating coordinates**

Let $\rho$ be mass density, $p$ pressure, $\mathbf u$ velocity relative to a frame rotating at constant vector angular velocity $\boldsymbol\Omega$, and $\Phi$ effective gravitational potential per unit mass, including the centrifugal potential.
:::

::: {.tb-model #obj-10-2}
**Model 10.2 - Constant-density incompressible Newtonian fluid**

Assume constant density $\rho>0$, constant kinematic viscosity $\nu$, and a frame rotating with constant $\boldsymbol\Omega$. A Newtonian constitutive relation makes viscous stress proportional to strain rate; under these assumptions its acceleration is $\nu\Delta\mathbf u$. Other prescribed acceleration is $\mathbf F$.
:::

::: {.tb-law #obj-10-3}
**Law 10.3 - Mass conservation and Newton's second law**

A material parcel conserves mass, and its inertial acceleration equals the total applied force per unit mass. Pressure and gravity supply their respective force densities. The Newtonian viscous relation is an adopted constitutive model, rather than a theorem of vector calculus [@Vallis2006, Sections 1.2-1.3].
:::

::: {.tb-result #obj-10-4}
**Result 10.4 - Momentum in a uniformly rotating frame**

For the preceding model, with centrifugal acceleration absorbed into the effective potential $\Phi$, the governing equations are

$$
\nabla\cdot\mathbf u=0,\qquad
\frac{D\mathbf u}{Dt}+2\boldsymbol\Omega\times\mathbf u
=-\frac1\rho\nabla p-\nabla\Phi+\nu\Delta\mathbf u+\mathbf F.
\tag{10.1}
$$
:::

::: {.tb-model #obj-10-5}
**Model 10.5 - Traditional Coriolis parameter and tangent-plane limits**

For a shallow horizontal layer, the traditional horizontal Coriolis term uses the local vertical component $f=2\Omega\sin\varphi$, where $\Omega=|\boldsymbol\Omega|$. This approximation and the shallow geometry have physical limits; they do not follow from vector algebra alone. Near reference latitude $\varphi_0$, a tangent plane with east coordinate $x$ and north coordinate $y$ gives $f\approx f_0+\beta y$, where $f_0=2\Omega\sin\varphi_0$ and $\beta=2\Omega\cos\varphi_0/R$. This is the beta-plane approximation. An $f$-plane keeps only $f_0$.
:::

## Streamfunction and the barotropic vorticity equation

In a constant-depth nondivergent layer, absolute vertical vorticity is materially conserved in the inviscid unforced limit. Streamfunction converts the velocity-vorticity relation into a Poisson inversion. Sources: [@Vallis2006, Sections 4.1-4.6, 5.1]; geometry follows Chapter 3.

::: {.tb-definition #obj-10-6}
**Definition 10.6 - Barotropic pressure relation**

Following Vallis, a barotropic fluid has density determined by pressure alone, $\rho=\rho(p)$, including the special case $\rho=\mathrm{constant}$ [@Vallis2006, Section 1.3, p. 15]. For differentiable relations this makes $\nabla\rho\times\nabla p=0$. An invertible relation can also be written $p=p(\rho)$; constant density removes the baroclinic source even when pressure varies in space.
:::

::: {.tb-model #obj-10-7}
**Model 10.7 - Shallow constant-depth nondivergent layer**

A constant-density, constant-depth nondivergent layer is a particular model reduction; the word alone does not imply every one of those assumptions. In three dimensions the inviscid vorticity equation includes stretching of absolute vorticity. In a shallow layer its vertical component is
$D(\zeta+f)/Dt=-(\zeta+f)\nabla_s\cdot\mathbf u$, subject to the horizontal-model assumptions. If depth changes, stretching matters and potential vorticity $(\zeta+f)/h$ is conserved instead, with $h$ layer thickness. We now take constant $h$ and zero divergence.
:::

::: {.tb-definition #obj-10-8}
**Definition 10.8 - Absolute vorticity and its sources**

Define absolute vorticity $q=\zeta+f$, forcing $F$ and dissipation $D$ in vorticity units per time ($\mathrm s^{-2}$).
:::

::: {.tb-result #obj-10-9}
**Result 10.9 - Forced and dissipative barotropic vorticity equation**

In the shallow constant-depth model, with the streamfunction convention (3.7) and a stationary planetary $f$,

$$
\partial_t\zeta+J_s(\psi,\zeta+f)=F+D,
\qquad \zeta=\Delta_s\psi,
\qquad
J_s(a,b)=\frac{\partial_\lambda a\,\partial_\varphi b-
\partial_\varphi a\,\partial_\lambda b}{R^2\cos\varphi}.
\tag{10.2}
$$
:::

::: {.tb-result #obj-10-10}
**Result 10.10 - Recovering streamfunction from relative vorticity**

For a smooth relative-vorticity field with zero area mean, choose $\psi_0^0=0$. Harmonic inversion gives

$$
\psi_\ell^m=-\frac{R^2}{\ell(\ell+1)}\zeta_\ell^m,\quad\ell\ge1.
\tag{10.3}
$$
:::

::: {.tb-example #obj-10-11}
**Example 10.11 - The beta-plane form and dimensional check**

On a beta-plane, $u=-\psi_y$, $v=\psi_x$, $\zeta=\Delta\psi$, and $J(a,b)=a_xb_y-a_yb_x$. Equation (10.2) becomes $\zeta_t+J(\psi,\zeta)+\beta\psi_x=F+D$. Units check: $[J_s(\psi,q)]=[\psi][q]/R^2=\mathrm s^{-2}$.
:::

## Rossby waves and physical propagation

A parcel displaced across a planetary-vorticity gradient changes relative vorticity. This coupling supports dispersive Rossby waves. Sources: [@Vallis2006, Sections 5.7-5.8].

::: {.tb-model #obj-10-12}
**Model 10.12 - Small barotropic waves about rest**

Set both forcing and dissipation to zero, $F=D=0$, and linearize the beta-plane equation about rest by neglecting the quadratic term $J(\psi,\Delta\psi)$. The omitted term is quadratic in disturbance amplitude.
:::

::: {.tb-definition #obj-10-13}
**Definition 10.13 - Planar wave parameters**

Write $\psi=Ae^{i(kx+ly-\omega t)}$, where $k,l$ are eastward and northward angular wavenumbers and $\omega$ is angular frequency.
:::

::: {.tb-result #obj-10-14}
**Result 10.14 - Beta-plane Rossby dispersion**

For a nonzero wave with $k^2+l^2>0$ in the linear beta-plane model about rest with $F=D=0$,

$$
\partial_t\Delta\psi+\beta\partial_x\psi=0
\quad\Longrightarrow\quad
\omega=-\frac{\beta k}{k^2+l^2}.
\tag{10.4}
$$
:::

::: {.tb-result #obj-10-15}
**Result 10.15 - Spherical barotropic Rossby frequencies**

For the corresponding linearization about rest on the whole sphere, with $F=D=0$ and $f=2\Omega\sin\varphi$, the mode $\psi=A Y_\ell^m e^{-i\omega t}$ has

$$
\omega=-\frac{2\Omega m}{\ell(\ell+1)},\qquad \ell\ge1.
\tag{10.5}
$$
:::

::: {.tb-remark #obj-10-16}
**Remark 10.16 - The scope of linear modal propagation**

These are global barotropic Rossby modes about rest. The spherical eigenvalue replaces the planar squared wavenumber. The linear calculation neglects finite-amplitude interactions; it does not assert that every forced turbulent field is a superposition of independently evolving waves.
:::

## Energy, enstrophy, and scale spectra

Conservation identities provide physical diagnostics, while spherical Parseval identities locate variance and kinetic energy by angular scale. Sources: [@Vallis2006, Sections 4.5, 8.1-8.3]; spectral formulas use [@ArfkenWeber2005, Sections 12.6, 12.11].

::: {.tb-assumption #obj-10-17}
**Assumption 10.17 - Closed, inviscid, unforced nondivergent flow**

Take smooth flow on a closed sphere, zero forcing and dissipation, zero horizontal divergence, and time-independent planetary $f$.
:::

::: {.tb-definition #obj-10-18}
**Definition 10.18 - Area-mean energy and absolute enstrophy**

Use $\langle a\rangle_A=(4\pi R^2)^{-1}\int a\,dA$. Define $K=\tfrac12\langle|\mathbf u|^2\rangle_A$ and $Q=\tfrac12\langle q^2\rangle_A$. Enstrophy means half the mean squared vorticity; specify relative or absolute vorticity.
:::

::: {.tb-result #obj-10-19}
**Result 10.19 - Material invariants and kinetic-energy conservation**

Under the preceding assumptions, every differentiable $C(q)$ with finite integral obeys

$$
\frac{d}{dt}\langle C(q)\rangle_A
=-\langle\mathbf u\cdot\nabla_s C(q)\rangle_A=0
\tag{10.6}
$$

In particular $Q$ is constant. Kinetic energy $K$ is also constant. With forcing and dissipation restored, $dK/dt=-\langle\psi(F+D)\rangle_A$; forcing amplitude alone does not specify energy input.
:::

::: {.tb-definition #obj-10-20}
**Definition 10.20 - Relative-enstrophy and kinetic-energy spectra**

Expand $\psi$ using (8.7). Define relative enstrophy $Z=\frac12\langle\zeta^2\rangle_A$ and its degree spectrum $Z_\ell$, and define $K_\ell$ analogously. The spectra group coefficients by degree.
:::

::: {.tb-result #obj-10-21}
**Result 10.21 - Spectral weighting by angular scale**

For a smooth real streamfunction expanded in the convention (8.7), the area-mean spectra are

$$
\begin{aligned}
K&=\sum_{\ell\ge1}K_\ell,&
K_\ell&=\frac{\ell(\ell+1)}{8\pi R^2}\sum_{m=-\ell}^{\ell}|\psi_\ell^m|^2,\\
Z&=\sum_{\ell\ge1}Z_\ell,&
Z_\ell&=\frac{[\ell(\ell+1)]^2}{8\pi R^4}\sum_m|\psi_\ell^m|^2
=\frac{\ell(\ell+1)}{R^2}K_\ell.
\end{aligned}
\tag{10.7}
$$
:::

::: {.tb-remark #obj-10-22}
**Remark 10.22 - Units, normalization, and order multiplicities**

Thus $[K]=\mathrm m^2\,\mathrm s^{-2}$ and $[Z]=\mathrm s^{-2}$. These are global means; area-integrated quantities have another factor $4\pi R^2$. A coefficient sum for a real field includes both positive and negative orders, or equivalent multiplicity weights if only nonnegative orders are stored. Missing those weights changes the spectrum. These spectra use relative vorticity, whereas (10.6) is stated for absolute vorticity.
:::

::: {.tb-remark #obj-10-23}
**Remark 10.23 - A spectrum is not a transfer budget**

Spectra describe how a quadratic quantity is distributed, not the direction of its transfer. A cascade claim requires a scale-transfer budget or other evidence. Likewise, no conservation law alone fixes a turbulent spectral slope or a jet count. Zonal averaging splits a field into its mean and departure, $a=\overline a+a'$ with $\overline{a'}=0$. Then $\overline{uv}=\overline u\,\overline v+\overline{u'v'}$; the covariance term represents transport by correlated departures and cannot generally be reconstructed from the two means alone.
:::

## Drag and scale-selective dissipation

Linear drag damps all vorticity modes at the same rate. Higher powers of the negative Laplacian preferentially remove small-scale variance. Source: [@Vallis2006, Section 8.3; @VallisEtAl2004, Section 3].

::: {.tb-model #obj-10-24}
**Model 10.24 - Drag and hyperdiffusion**

Choose drag rate $r\ge0$, integer order $p\ge1$, and coefficient $\nu_p\ge0$ with units $\mathrm m^{2p}\,\mathrm s^{-1}$. Define the dissipative vorticity tendency by

$$
D=-r\zeta-\nu_p(-\Delta_s)^p\zeta,
\qquad D_\ell^m=-\gamma_\ell\zeta_\ell^m,
\qquad \gamma_\ell=r+\nu_p\left[\frac{\ell(\ell+1)}{R^2}\right]^p.
\tag{10.8}
$$

The power denotes repeated operator composition. At $p=1$ the second term is ordinary diffusion; $p>1$ is hyperdiffusion. For an isolated linear mode, $\zeta_\ell^m(t)=e^{-\gamma_\ell t}\zeta_\ell^m(0)$. This term removes kinetic energy $K$ and relative enstrophy $Z$; it need not decrease absolute enstrophy $Q$. Nonlinear advection redistributes spectral energy and relative enstrophy. Numerical damping is a model choice whose rate must be stated.
:::

::: {.tb-remark #obj-10-25}
**Remark 10.25 - Compatibility and forcing input**

Smooth spherical vorticity must have zero area mean. Therefore initial vorticity and the total tendency $F+D$ must satisfy the same condition. The model (10.8) preserves a zero vorticity mean; a directly prescribed stirring field must remove its constant harmonic. Its energy input is $-\langle\psi F\rangle_A$ and its relative-enstrophy input is $\langle\zeta F\rangle_A$. Neither is fixed by the forcing variance alone.
:::

## Chapter summary

Coriolis acceleration follows from rotating-frame differentiation and does no work. A shallow constant-depth nondivergent model materially conserves absolute vorticity. Streamfunction and vorticity are linked by spherical Poisson inversion. The beta effect produces the dispersions (10.4)-(10.5); phase and group velocities differ. Smooth inviscid unforced flow conserves kinetic energy and absolute-vorticity functionals. Parseval yields degree spectra with explicit radius and area normalization. Spectral shape alone does not establish a cascade. Drag and hyperdiffusion have modal rates (10.8); stirring must preserve zero-mean compatibility.

# Random forcing, averages, and correlation {#ch-statistics}

What does an average estimated from a simulation mean? Spatial integration, time averaging, and ensemble expectation are distinct operations. We specify forcing variance and memory, then state how serial dependence limits the precision of an estimated mean.

## Random variables, expectation, and covariance

Probability distinguishes an ensemble average from one observed realization. Covariance measures the dependence that determines uncertainty in averages. Sources: [@ArfkenWeber2005, Sections 19.1-19.2, 19.5-19.6].

::: {.tb-definition #obj-11-1}
**Definition 11.1 - Probability space and a random variable**

A probability space consists of possible outcomes, a collection of events, and a probability measure $P$ assigning nonnegative probabilities, total probability one, and countably additive probabilities for disjoint events (the probability of a countable disjoint union is the sum of the probabilities). A real random variable $X$ is a measurable function of an outcome. A realization is one observed value. If $X$ has density $p_X(x)$, probabilities and expectations satisfy

$$
P(X\in A)=\int_Ap_X(x)dx,\quad \int_{\mathbb R}p_Xdx=1,
\qquad \mathbb E[g(X)]=\int_{\mathbb R}g(x)p_X(x)dx.
\tag{11.1}
$$
:::

::: {.tb-definition #obj-11-2}
**Definition 11.2 - Mean, variance, covariance, and correlation**

For a discrete variable, replace the integral by a sum over values weighted by their probabilities. Expectations require the stated moment to exist. Define mean $m_X=\mathbb E X$, variance $\sigma_X^2=\mathbb E[(X-m_X)^2]$, and covariance $\operatorname{Cov}(X,Y)=\mathbb E[(X-m_X)(Y-m_Y)]$. Variance has squared units; standard deviation $\sigma_X$ has the variable's units. For nonzero standard deviations, correlation is $\operatorname{Corr}(X,Y)=\operatorname{Cov}(X,Y)/(\sigma_X\sigma_Y)$ and lies in $[-1,1]$ by Cauchy-Schwarz.
:::

::: {.tb-definition #obj-11-3}
**Definition 11.3 - Independence**

Independence means the joint probabilities factor for all events concerning the two variables. It implies zero covariance when second moments exist, but the reverse is false.
:::

::: {.tb-counterexample #obj-11-4}
**Counterexample 11.4 - Uncorrelated variables can be dependent**

For a variable $X$ uniform on $[-1,1]$, let $Y=X^2$. Symmetry gives $\operatorname{Cov}(X,Y)=\mathbb E X^3-\mathbb E X\mathbb E X^2=0$, yet $Y$ is determined by $X$.
:::

::: {.tb-definition #obj-11-5}
**Definition 11.5 - Gaussian distribution and its extra assumption**

A Gaussian (normal) variable has density $p_X(x)=(2\pi\sigma_X^2)^{-1/2}\exp[-(x-m_X)^2/(2\sigma_X^2)]$ when $\sigma_X>0$. Normality is an additional distributional assumption, not a consequence of having a mean and variance.
:::

::: {.tb-result #obj-11-6}
**Result 11.6 - Independent means and the central limit theorem**

For independent identically distributed samples with variance $0<\sigma_X^2<\infty$, the sample mean has variance $\sigma_X^2/N$. The central limit theorem gives an asymptotically Gaussian standardized mean under these assumptions; correlated time samples need additional hypotheses. [@ArfkenWeber2005, Sections 19.5-19.6].
:::

## Spatial, temporal, and ensemble means

The integration measure and sampling mechanism define an average. Spatial, temporal, and ensemble means answer different questions. Sources: [@ArfkenWeber2005, Sections 19.2, 19.6]; fluid averaging and correlation: [@Vallis2006, Sections 8.1, 10.2].

::: {.tb-definition #obj-11-7}
**Definition 11.7 - Ensemble, time, and area means**

For a field $q(\mathbf x,t,\omega)$, $\omega$ labels a random outcome, not wave frequency in this chapter. An ensemble mean is $\mathbb E[q(\mathbf x,t,\omega)]$ at fixed position and time. A time mean of one realization over duration $T$ is $\overline q_T(\mathbf x)=T^{-1}\int_0^Tq(\mathbf x,t,\omega)dt$. A global spatial mean is $\langle q\rangle_A$ from Chapter 10. None equals the others by definition.
:::

::: {.tb-definition #obj-11-8}
**Definition 11.8 - Stationarity and observable ergodicity**

A time series is weakly stationary if its mean is time-independent, its variance is finite and constant, and its covariance depends only on lag. Strict stationarity means all finite joint distributions are invariant under a common time shift. Ergodicity, for an observable, means its long-time average equals the corresponding ensemble expectation almost surely (with probability one), under an invariant distribution. Stationarity alone does not guarantee this property.
:::

::: {.tb-counterexample #obj-11-9}
**Counterexample 11.9 - A stationary trajectory with a random time mean**

For example, $X(t)=B$ with one random constant $B$ for an entire trajectory is stationary, but its time mean is the realized $B$, not generally $\mathbb EB$.
:::

::: {.tb-remark #obj-11-10}
**Remark 11.10 - Finite-time climate estimates and spin-up**

A finite-time climatological estimate can retain initial-state transients, sampling variability, and slow fluctuations. Excluding an initial adjustment interval (spin-up) is a modeling decision whose adequacy requires diagnostics; it is not a theorem that any fixed exclusion time yields equilibrium. Independent simulations and adjacent windows of one simulation are not interchangeable sampling units.
:::

## Autocorrelation and uncertainty of a mean

Positive serial correlation reduces the information in a fixed number of time samples. The variance of a mean follows from all pairwise covariances. Sources: [@ArfkenWeber2005, Section 19.6]; time-correlation interpretation: [@Vallis2006, Section 10.2].

::: {.tb-assumption #obj-11-11}
**Assumption 11.11 - Equally spaced stationary samples**

Let $X_1,\ldots,X_N$ be equally spaced weakly stationary samples with variance $\sigma^2>0$. Define autocorrelation at integer lag $k$ by $\rho_k=\operatorname{Cov}(X_j,X_{j+k})/\sigma^2$, independent of $j$.
:::

::: {.tb-result #obj-11-12}
**Result 11.12 - Variance of a correlated sample mean**

For $\overline X=N^{-1}\sum_{j=1}^NX_j$ under the preceding assumptions,

$$
\begin{aligned}
\operatorname{Var}(\overline X)
&=\frac1{N^2}\sum_{i,j}\operatorname{Cov}(X_i,X_j)\\
&=\frac{\sigma^2}{N}\left[1+2\sum_{k=1}^{N-1}\left(1-\frac{k}{N}\right)\rho_k\right].
\end{aligned}
\tag{11.2}
$$
:::

::: {.tb-definition #obj-11-13}
**Definition 11.13 - Variance-equivalent effective sample count**

Define $N_{\rm eff}=N/[1+2\sum_{k=1}^{N-1}(1-k/N)\rho_k]$ when the denominator is positive; then $\operatorname{Var}(\overline X)=\sigma^2/N_{\rm eff}$. This is a variance-equivalent sample count, not literally a count of independent observations. Negative correlation can make it exceed $N$.
:::

::: {.tb-example #obj-11-14}
**Example 11.14 - Geometric serial correlation**

For $\rho_k=r^k$, $|r|<1$, and $N$ long relative to the correlation decay, the bracket approaches $(1+r)/(1-r)$. With $r=0.8$, $N_{\rm eff}\approx N/9$. If correlations are estimated from a short series, the estimated effective count is itself uncertain. A decorrelation formula does not establish stationarity or supply independent replicas.
:::

## Finite-memory stirring

An autoregressive recurrence specifies forcing memory independently of the fluid response. A spectral mask sets the initial forcing scales; spatial localization mixes them. Source: [@VallisEtAl2004, Section 3 and Appendix A].

::: {.tb-model #obj-11-18}
**Model 11.18 - Autoregressive forcing with prescribed variance**

Let $s^n$ be one real forcing component at $t_n=n\Delta t$, where $\Delta t>0$. Choose memory time $\tau>0$ and stationary standard deviation $\sigma_s>0$. Innovations $\xi^n$ are independent of each other and of the past, with mean zero and variance one. The autoregressive process of order one, AR(1), is

$$
s^{n+1}=\alpha s^n+\sigma_s\sqrt{1-\alpha^2}\,\xi^n,
\qquad \alpha=e^{-\Delta t/\tau}.
\tag{11.4}
$$

Here $[s^n]=[\sigma_s]=\mathrm s^{-2}$; $\alpha$ and $\xi^n$ are dimensionless. The initial state must also be specified. Gaussian innovations give a Gaussian stationary process; centered uniform innovations give different higher moments even at the same variance.
:::

::: {.tb-result #obj-11-19}
**Result 11.19 - Stationary forcing covariance**

For (11.4), finite initial second moment gives mean tending to zero and variance tending to $\sigma_s^2$. In the second-order stationary state,

$$
\operatorname{Cov}(s^{n+k},s^n)=\sigma_s^2\alpha^{|k|}
=\sigma_s^2e^{-|k|\Delta t/\tau}.
\tag{11.5}
$$

Thus $\tau$ is an e-folding time: the correlation at that elapsed lag is $e^{-1}$. It is the imposed forcing memory, not necessarily the fluid's correlation time.
:::

::: {.tb-example #obj-11-20}
**Example 11.20 - Uniform innovations and the variance scale**

If $U$ is uniform on $[-1,1]$, its variance is $1/3$, so $\xi=\sqrt3U$ has unit variance. Using $U$ directly with prefactor $A\sqrt{1-\alpha^2}$ gives stationary component variance $A^2/3$, rather than $A^2$. A stated amplitude requires a stated innovation normalization.
:::

::: {.tb-model #obj-11-21}
**Model 11.21 - Spectral selection, localization, and mean removal**

For a degree cutoff $L$, let $\mathcal P_L$ be harmonic projection through degree $L$, let $\mathcal P_0$ retain only the constant harmonic, and let $\mathcal M$ multiply each harmonic coefficient by a specified zero-or-one mask $M_\ell^m$. Require $M_\ell^{-m}=M_\ell^m$. Choose random coefficients with $\eta_\ell^{-m}=(-1)^m\overline{\eta_\ell^m}$ and real $\eta_\ell^0$, so masking preserves a real field. Let $A(\lambda,\varphi)$ be a real dimensionless envelope. A spatial forcing innovation can be defined by

$$
F_{\rm new}=(I-\mathcal P_0)\mathcal P_L
\left[A(\lambda,\varphi)\sum_{\ell=0}^{L}\sum_{m=-\ell}^{\ell}
M_\ell^m\eta_\ell^mY_\ell^m\right].
\tag{11.6}
$$

Here $I$ is the identity map and $[\eta_\ell^m]=\mathrm s^{-2}$. The mask selects scales before localization. Multiplication by a nonconstant envelope couples harmonic degrees and orders, so the final field need not remain in the original forcing band. Removing its constant harmonic preserves the zero-mean compatibility of vorticity inversion. The covariance after localization is generally spatially nonuniform.
:::

## Chapter summary

Expectation averages over outcomes; variance and covariance require a probability law. Ensemble, time, zonal, and area means are different operations. Stationarity alone does not imply ergodicity. Autocorrelation sets the sample-mean variance (11.2). AR(1) forcing specifies a memory time and innovation variance separately (11.4)-(11.5). Spectral masking precedes localization in (11.6); localization mixes modes, and zero-mode removal preserves Poisson compatibility.

# Repository reading map {.unnumbered #repository-map}

This map locates applications of the general theory. Paths identify source locations, not additional mathematical assumptions. It identifies theory used by the source tree; no simulation results are inferred from these paths.

| Read in the repository | Mathematical prerequisites |
|:--|:--|
| [Simulation overview](../../sim/README.md); [model methods](../../docs/isca-barotropic-stirring.md) | Conservation and rotating vorticity: Chapters 2, 3, 6, 10 |
| [Grid conventions](../../docs/grids.md); [grid diagnostics](../../ml/src/ml/diagnostics/grid.py) | Surface measure and Gaussian quadrature: Chapters 3, 8, 9 |
| [Spectra](../../ml/src/ml/diagnostics/spectra.py); [enstrophy](../../ml/src/ml/diagnostics/enstrophy.py) | Parseval, vorticity inversion, spectra: Chapters 7-10 |
| [Norm conventions](../../docs/norms.md); [error diagnostics](../../ml/src/ml/diagnostics/errors.py) | Weighted norms and error measures: Chapters 4, 9, 11 |
| [Stirring source](../../submodules/isca/src/atmos_spectral_barotropic/stirring.F90) | Random innovations, forcing memory, masking, localization: Chapters 7-11 |
| [Climatological targets](../../ml/src/ml/data/climatology.py); [convergence](../../ml/src/ml/diagnostics/convergence.py) | Time means and serial dependence: Chapter 11 |

The general theory is also rendered in `book/` from the same chapter sources. Project-specific settings, data schemas, and implementation behavior belong in `docs/`, `sim/`, and `ml/`.

# References {.unnumbered #references}

::: {#refs}
:::
