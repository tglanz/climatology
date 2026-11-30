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
