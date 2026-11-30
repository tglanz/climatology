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
