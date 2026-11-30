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
