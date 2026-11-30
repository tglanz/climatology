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
