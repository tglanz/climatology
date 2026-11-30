# Instructor solutions

Arguments and problems use the original chapter, teaching-object, and equation identifiers. Results are restated where needed; conventions and primary-source locators follow the companion. Implementation observations retain their original inspection date.

# Kinematics and mathematical language

::: {#obj-1-3 .tb-result}
**Result 1.3 - Eulerian formula for the material derivative**

For a differentiable field and a parcel moving with $d\mathbf{X}/dt=\mathbf{v}$, the two rates are related by

[]{#law-material}
$$
\frac{Db}{Dt}=\partial_t b+\mathbf{v}\cdot\nabla b.
\tag{1.1}
$$
:::

::: {.tb-proof}
**Proof of Result 1.3**

For a scalar field $b(\mathbf{x},t)$, the chain rule gives

$$
\frac{d}{dt}b(\mathbf{X}(t),t)
=\frac{\partial b}{\partial t}
 +\frac{dX_x}{dt}\frac{\partial b}{\partial x}
 +\frac{dX_y}{dt}\frac{\partial b}{\partial y}
 +\frac{dX_z}{dt}\frac{\partial b}{\partial z}.
$$

Here $\partial_t$ means the partial derivative with respect to time; $\nabla$ is the spatial gradient in companion Definition 1.5. The term $\mathbf{v}\cdot\nabla b$ is **advection**, the change caused by transport through a spatial gradient. In Cartesian components, $D\mathbf{v}/Dt=\partial_t\mathbf{v}+(\mathbf{v}\cdot\nabla)\mathbf{v}$ is parcel acceleration. A steady field ($\partial_t b=0$) need not be materially constant ($Db/Dt=0$). $\square$
:::

::: {#obj-1-7 .tb-result}
**Result 1.7 - Divergence and Stokes integral identities**

For smooth fields on volumes or oriented surfaces with piecewise smooth boundaries, the following flux and circulation identities hold [@ArfkenWeber2005, secs. 1.11-1.12].

Let $V$ be a volume bounded by the surface $\partial V$, $\mathbf{n}$ its outward unit normal, and $dV,dA$ volume and area elements. The **divergence theorem** states

$$
\int_V\nabla\cdot\mathbf{a}\,dV=\int_{\partial V}\mathbf{a}\cdot\mathbf{n}\,dA.
$$

For an oriented surface $\Sigma$ with boundary curve $C=\partial\Sigma$, the **Stokes theorem** is

$$
\int_\Sigma (\nabla\times\mathbf{a})\cdot\mathbf{n}\,dA
=\oint_C\mathbf{a}\cdot d\boldsymbol{\ell}.
$$

The line element $d\boldsymbol{\ell}$ points along $C$ in the right-hand direction relative to $\mathbf{n}$. These formulas explain why divergence is net outward flux per unit volume and normal curl is circulation per unit area. They have intrinsic surface counterparts on the sphere.
:::

::: {.tb-proof}
**Proof of Result 1.7**

The idea is to establish each identity on a small cell and then cancel its internal boundaries when cells are joined. For a Cartesian box of volume $\delta V$, the difference of the two face fluxes normal to coordinate $x_i$ is $\partial_i a_i\,\delta V$ to leading order in the side lengths. Adding the three pairs gives $(\nabla\cdot\mathbf{a})\delta V$. When boxes tile a volume, each internal face occurs twice with opposite normal; only the outer flux remains. The smooth-field limit gives the divergence theorem.

For Stokes' theorem, first take a small rectangle in a plane with normal $\hat{\mathbf{z}}$ and counterclockwise boundary. Adding its four edge integrals gives $(\partial_xa_y-\partial_ya_x)\delta A=(\nabla\times\mathbf{a})\cdot\hat{\mathbf{z}}\,\delta A$ to leading order. On joining oriented surface patches, internal edges are traversed twice in opposite directions and cancel. Approximating a smooth curved surface by such tangent patches and taking the limit gives the surface integral of normal curl, with only the exterior boundary left. The stated smoothness and boundary conditions justify these limits. $\square$
:::

::: {#obj-1-8 .tb-result}
**Result 1.8 - Product and rotation identities**

For smooth scalar $b$ and vector fields $\mathbf{a},\mathbf{v}$, mixed derivatives commute, so $\nabla\times\nabla b=0$ and $\nabla\cdot(\nabla\times\mathbf{a})=0$. The product identities needed below are

[]{#law-identities}
$$
\begin{aligned}
\nabla\cdot(b\mathbf{a})&=\mathbf{a}\cdot\nabla b+b\nabla\cdot\mathbf{a},\\
(\mathbf{v}\cdot\nabla)\mathbf{v}
&=\nabla\left(\tfrac12|\mathbf{v}|^2\right)
-\mathbf{v}\times(\nabla\times\mathbf{v}).
\end{aligned}\tag{1.3}
$$
:::

::: {.tb-proof}
**Proof of Result 1.8**

Both follow by expanding Cartesian components. The second separates acceleration into a gradient and a rotational contribution. For example, the first identity follows by summing the Cartesian product rules $\partial_i(ba_i)=a_i\partial_i b+b\partial_i a_i$ over the three directions. $\square$
:::

::: {#obj-1-9 .tb-result}
**Result 1.9 - Transport through a material volume**

Let $b$ be a smooth density per unit volume and $V(t)$ a smooth volume transported by $\mathbf{v}$. Its integral obeys

[]{#law-transport}
$$
\frac{d}{dt}\int_{V(t)}b\,dV
=\int_{V(t)}\left(\frac{Db}{Dt}+b\nabla\cdot\mathbf{v}\right)dV
=\int_{V(t)}\left(\partial_tb+\nabla\cdot(b\mathbf{v})\right)dV.
\tag{1.4}
$$
:::

::: {.tb-derivation}
**Derivation of Result 1.9**

Track both the value of $b$ and the volume carrying it. Let $V(t)$ move with the fluid. An infinitesimal material volume $\delta V$ changes at the rate $D\delta V/Dt=(\nabla\cdot\mathbf{v})\delta V$: differences between velocities on opposite faces give the three normal expansion rates in (1.2). Summing the resulting product rule over all material elements gives (1.4). The last equality uses the divergence product identity.
:::

## Exercises and solutions

::: {#exercise-1-1 .tb-exercise}
**Exercise 1.1 - A steady gradient (straightforward)**

Let $b=b_0+Gx$ and $\mathbf{v}=U\hat{\mathbf{x}}$, with constants as in the worked example. Find $b(\mathbf{X}(t))$ for $X_x(0)=x_0$. Can a steady field be materially conserved when $UG\ne0$?
:::

## Solution to Exercise 1.1 - A steady gradient (straightforward)

The trajectory is $X_x=x_0+Ut$, so $b(\mathbf{X}(t))=b_0+Gx_0+GUt$ and $Db/Dt=GU$. Steadiness sets only the local derivative to zero; material conservation fails when $GU\ne0$.

::: {#exercise-1-2 .tb-exercise}
**Exercise 1.2 - Flux through a cube (intermediate)**

Let $\mathbf{a}=c(x,y,z)$, where $c$ is a constant rate, and let $V$ be the cube $[-L/2,L/2]^3$ with $L>0$. Compute $\nabla\cdot\mathbf{a}$ and its volume integral. Verify the same total outward flux by adding the six face fluxes.
:::

## Solution to Exercise 1.2 - Flux through a cube (intermediate)

Divergence is $3c$, so its volume integral is $3cL^3$. Each outward face has normal component $cL/2$ and area $L^2$. Adding all six face fluxes gives $6(cL/2)L^2=3cL^3$, confirming the divergence theorem. If $\mathbf{a}$ has velocity units, both sides have units $\mathrm{m^3\,s^{-1}}$.

::: {#exercise-1-3 .tb-exercise}
**Exercise 1.3 - Uniform expansion (intermediate)**

Let $\mathbf{v}=c(x,y,z)$ on a local three-dimensional domain, where $c$ is constant. Solve for the volume of a material parcel initially of volume $V_0$.
:::

## Solution to Exercise 1.3 - Uniform expansion (intermediate)

Divergence is $3c$. The transport rule gives $dV/dt=3cV$, hence $V(t)=V_0e^{3ct}$. This agrees with each linear dimension increasing as $e^{ct}$.

# Mass, forces, and the momentum equation

::: {#obj-2-3 .tb-result}
**Result 2.3 - Continuity equation**

For smooth positive density and velocity satisfying material mass conservation,

[]{#law-continuity}
$$
\partial_t\rho+\nabla\cdot(\rho\mathbf{v})=0,
\qquad \frac{D\rho}{Dt}=-\rho\nabla\cdot\mathbf{v}.
\tag{2.1}
$$
:::

::: {.tb-derivation}
**Derivation of Result 2.3**

Set $b=\rho$ in (1.4). The integral of $\partial_t\rho+\nabla\cdot(\rho\mathbf{v})$ is zero over every material volume, so its continuous integrand is zero at each point. Expanding the divergence gives the material form in (2.1).
:::

::: {#obj-2-9 .tb-result}
**Result 2.9 - Local momentum balance**

For smooth density, velocity, and stress satisfying material mass conservation and Newton's law, the local momentum equation is

[]{#law-cauchy}
$$
\rho\frac{D\mathbf{v}}{Dt}=-\nabla p+\nabla\cdot\boldsymbol{\tau}+\rho\mathbf{b}.
\tag{2.2}
$$
:::

::: {.tb-derivation}
**Derivation of Result 2.9**

Apply (1.4), cancel terms using (2.1), and apply the divergence theorem component by component to the stress. Because the volume is arbitrary, the integrands agree pointwise, giving (2.2).

In Cartesian components, $(\nabla\cdot\boldsymbol{\tau})_i=\sum_j\partial_j\tau_{ij}$. The indices $i,j$ run over three coordinate directions. Every term has units of force per volume. Pressure accelerates fluid toward lower pressure; a uniform pressure has no bulk acceleration because forces on opposite faces cancel.
:::

::: {#obj-2-12 .tb-result}
**Result 2.12 - Pressure as an incompressibility constraint**

In the unrotating, constant-density system (2.3), with constant viscosity, $\nabla\cdot\mathbf{v}=0$, and conservative body acceleration, define $\Pi=p/\rho_0+\Phi$. Then pressure is constrained by

$$
\nabla^2\Pi=-\nabla\cdot[(\mathbf{v}\cdot\nabla)\mathbf{v}].
$$
:::

::: {.tb-derivation}
**Derivation of Result 2.12**

Take the divergence of (2.3). Time differentiation and the Laplacian commute with divergence, so $\nabla\cdot\partial_t\mathbf{v}=0$ and $\nabla\cdot\nabla^2\mathbf{v}=0$. The remaining terms give the displayed Poisson equation, supplemented by the physical boundary conditions.
:::

::: {#obj-2-15 .tb-result}
**Result 2.15 - Viscous kinetic-energy sink**

For the preceding constant-density system on a periodic volume with no external energy input, $\nu\geq0$ implies

[]{#law-ke3d}
$$
\frac{d}{dt}\int_V K\,dV
=-\nu\int_V\sum_{i,j}(\partial_jv_i)^2\,dV\leq0.
\tag{2.4}
$$
:::

::: {.tb-derivation}
**Derivation of Result 2.15**

Dot (2.3) with $\mathbf{v}$. Use $\mathbf{v}\cdot\nabla\Pi=\nabla\cdot(\Pi\mathbf{v})$ and
$\mathbf{v}\cdot\nabla^2\mathbf{v}=\nabla^2K-\sum_{i,j}(\partial_jv_i)^2$. Integrating over the periodic volume gives (2.4).

Flux terms integrate to zero by periodicity. The same conclusion holds with suitable stationary no-slip walls. Locally, pressure can do work; its net contribution vanishes under these boundary conditions. Molecular viscosity removes kinetic energy into internal energy; neglecting heat in the reduced equations does not change the sign of this kinetic-energy sink.
:::

## Exercises and solutions

::: {#exercise-2-1 .tb-exercise}
**Exercise 2.1 - Advected nonuniform density (conceptual)**

Can an incompressible flow contain spatially nonuniform density? State the conservation equation that decides the answer.
:::

## Solution to Exercise 2.1 - Advected nonuniform density (conceptual)

Yes. Continuity and $\nabla\cdot\mathbf{v}=0$ give $D\rho/Dt=0$, allowing different parcels to retain different densities. Spatial homogeneity is an additional condition.

::: {#exercise-2-2 .tb-exercise}
**Exercise 2.2 - Linear pressure gradient (straightforward)**

In a local nonrotating constant-density fluid patch initially at rest, neglect viscosity and body forces. Without imposing periodicity on the prescribed pressure, set $p=p_0+G_px$, with constant pressure gradient $G_p$. Find the initial acceleration and its units.
:::

## Solution to Exercise 2.2 - Linear pressure gradient (straightforward)

The initial acceleration is $-(G_p/\rho_0)\hat{\mathbf{x}}$. Since $[G_p]=\mathrm{Pa\,m^{-1}}=\mathrm{kg\,m^{-2}\,s^{-2}}$, division by $\mathrm{kg\,m^{-3}}$ gives $\mathrm{m\,s^{-2}}$.

::: {#exercise-2-3 .tb-exercise}
**Exercise 2.3 - What boundary terms were removed? (model evaluation)**

Explain why the integrated pressure-work and viscous-flux terms vanish on the periodic volume used in (2.4). Would the same cancellation follow at an open boundary?
:::

## Solution to Exercise 2.3 - What boundary terms were removed? (model evaluation)

Periodic opposite faces have identical fields and opposite normals, so their surface fluxes cancel. An open boundary can transport pressure work and kinetic energy; the cancellations need not hold there.

# Rotation and large-scale balances

::: {#obj-3-2 .tb-result}
**Result 3.2 - Velocity and acceleration transformation**

For a fixed origin and constant frame angular velocity $\boldsymbol{\Omega}$, the inertial and rotating velocities and accelerations satisfy

[]{#law-rotation}
$$
\begin{aligned}
\mathbf{v}_I&=\mathbf{v}_R+\boldsymbol{\Omega}\times\mathbf{r},\\
\mathbf{a}_I&=\frac{D\mathbf{v}_R}{Dt}
+2\boldsymbol{\Omega}\times\mathbf{v}_R
+\boldsymbol{\Omega}\times(\boldsymbol{\Omega}\times\mathbf{r}).
\end{aligned}\tag{3.1}
$$
:::

::: {.tb-derivation}
**Derivation of Result 3.2**

Differentiate both vector components and their rotating basis. The basis-vector relation in companion Assumption 3.1 gives

$$
\left(\frac{d\mathbf{a}}{dt}\right)_I
=\left(\frac{d\mathbf{a}}{dt}\right)_R+\boldsymbol{\Omega}\times\mathbf{a}.
$$

Apply this to $\mathbf{r}$ and then its velocity: Because $\boldsymbol{\Omega}$ is constant, applying this rule twice gives (3.1), with two equal cross terms that produce the factor 2.
:::

::: {#obj-3-4 .tb-result}
**Result 3.4 - Momentum in the rotating frame**

Let $\mathbf{F}$ collect non-conservative acceleration, including viscosity if retained. Expressing the local momentum balance in this uniformly rotating frame gives

[]{#law-rotating-momentum}
$$
\frac{D\mathbf{v}}{Dt}+2\boldsymbol{\Omega}\times\mathbf{v}
=-\frac{1}{\rho}\nabla p-\nabla\Phi+\mathbf{F}.
\tag{3.2}
$$
:::

::: {.tb-derivation}
**Derivation of Result 3.4**

Substitute (3.1) for inertial acceleration, transfer the Coriolis term to the left, and absorb the centrifugal term in the effective geopotential. Here $\mathbf{F}$ collects non-conservative accelerations, including viscosity if retained. Coriolis acceleration on the right-hand side is $-2\boldsymbol{\Omega}\times\mathbf{v}$. Because $\mathbf{v}\cdot(\boldsymbol{\Omega}\times\mathbf{v})=0$, it contributes no kinetic-energy work. Rotation nevertheless changes which velocity fields solve the equation.
:::

::: {#obj-3-8 .tb-result}
**Result 3.8 - Local planetary-vorticity gradient**

For meridional distances small compared with $a$, Taylor expansion at $\phi_0$ gives

[]{#law-beta}
$$
f=f_0+\beta y+O\!\left(\Omega y^2/a^2\right),\quad
f_0=2\Omega\sin\phi_0,\quad
\beta=\frac{2\Omega\cos\phi_0}{a}.
\tag{3.4}
$$
:::

::: {.tb-derivation}
**Derivation of Result 3.8**

Insert $\phi=\phi_0+y/a$ in $f=2\Omega\sin\phi$ and retain the constant and linear terms. The linear coefficient is $df/dy=(2\Omega/a)\cos\phi_0$; the next term has scale $\Omega y^2/a^2$.
:::

::: {#obj-3-15 .tb-model}
**Model 3.15 - Boussinesq balanced density departures**

To see the connection under balanced conditions, use a local Boussinesq model: density departures $\rho'$ from constant $\rho_0$ are retained in the vertical buoyancy acceleration $b=-g\rho'/\rho_0$ but omitted from inertia. Buoyancy is the acceleration caused by a parcel's density difference from its hydrostatic surroundings; a denser parcel has $b<0$. Let $p'$ be pressure relative to a hydrostatic reference state. Combine $f_0\hat{\mathbf{k}}\times\mathbf{u}_g=-\nabla_hp'/\rho_0$ with $\partial_zp'=-g\rho'$.
:::

::: {#obj-3-16 .tb-result}
**Result 3.16 - Thermal-wind relation**

For constant $f_0\ne0$ and $\rho_0$, if geostrophic and hydrostatic perturbation balances hold in the stated Boussinesq model, then

[]{#law-thermalwind}
$$
f_0\hat{\mathbf{k}}\times\partial_z\mathbf{u}_g
=\frac{g}{\rho_0}\nabla_h\rho'.
\tag{3.8}
$$
:::

::: {.tb-derivation}
**Derivation of Result 3.16**

Differentiate $f_0\hat{\mathbf{k}}\times\mathbf{u}_g=-\nabla_hp'/\rho_0$ with respect to height. Commuting $\partial_z$ with $\nabla_h$ and inserting $\partial_zp'=-g\rho'$ gives (3.8).
:::

::: {#obj-3-17 .tb-remark}
**Remark 3.17 - What thermal wind does and does not imply**

It relates vertical shear of geostrophic velocity to horizontal density gradients; it is not an extra wind component. In this approximation, no horizontal density gradient implies no vertical geostrophic shear. Arbitrary unbalanced motions need not obey this inference.
:::

::: {#obj-3-18 .tb-result}
**Result 3.18 - Buoyancy frequency in a resting Boussinesq fluid**

Consider a density-conserving parcel initially matching its hydrostatic surroundings at reference height $z_0$. For a small displacement $\eta$ from that height in the resting Boussinesq reference density $\bar\rho(z)$, with the gradient evaluated at $z_0$, acceleration is $\ddot\eta=-N^2\eta$, with

$$
N^2=-\frac{g}{\rho_0}\frac{d\bar\rho}{dz}.
$$
:::

::: {.tb-derivation}
**Derivation of Result 3.18**

For a resting Boussinesq reference density $\bar\rho(z)$, a small upward parcel displacement $\eta$ leaves the parcel with density excess $-\eta\,d\bar\rho/dz$. The parcel keeps its initial density while its surroundings change by $\eta\,d\bar\rho/dz$; the resulting buoyancy acceleration is $g\eta(d\bar\rho/dz)/\rho_0=-N^2\eta$.
:::

::: {#obj-3-19 .tb-definition}
**Definition 3.19 - Stable stratification and dry-air potential temperature**

$N$ is the **buoyancy frequency** when $N^2>0$: the stratification is stable and resists displacement. Negative $N^2$ indicates instability in this simple parcel model. For dry ideal-gas air, define **potential temperature** $\theta_T=T(p_{\mathrm{ref}}/p)^{R/c_p}$, where $T$ is absolute temperature, $R$ the specific gas constant, $p_{\mathrm{ref}}>0$ a fixed reference pressure, and $c_p$ constant specific heat at constant pressure ($\mathrm{J\,kg^{-1}\,K^{-1}}$). It is the temperature a parcel would have after compression or expansion to $p_{\mathrm{ref}}$ without heat exchange; it is conserved in dry reversible adiabatic motion. In compressible air, the corresponding stability criterion uses potential temperature, not the raw vertical density gradient; we do not apply this Boussinesq formula to a compressible atmospheric profile. Stratification and thermal wind allow three-dimensional baroclinic dynamics that a homogeneous single-layer BVE omits. Random stirring can parameterize some eddy input from such omitted motions without reproducing their thermodynamics.
:::

## Exercises and solutions

::: {#exercise-3-1 .tb-exercise}
**Exercise 3.1 - Inertial deflection (straightforward)**

In the inertial-oscillation example take $f_0<0$. Starting eastward, which way does the velocity first turn, and what happens to its speed?
:::

## Solution to Exercise 3.1 - Inertial deflection (straightforward)

Initially $\dot v=-f_0U>0$, so it turns northward. The identity $u^2+v^2=U^2$ keeps its speed fixed in either hemisphere.

::: {#exercise-3-2 .tb-exercise}
**Exercise 3.2 - When geostrophy fails as an ordering (intermediate)**

For fixed nonzero speed $U$ and length $L$, what happens to $\mathrm{Ro}$ as the reference latitude approaches the equator? Which division in the geostrophic formulas becomes invalid at the equator?
:::

## Solution to Exercise 3.2 - When geostrophy fails as an ordering (intermediate)

Because $f_0=2\Omega\sin\phi_0\to0$, $\mathrm{Ro}=U/(|f_0|L)$ diverges rather than remaining small. Recovering $u_g,v_g$ requires division by $f_0$ and is invalid at $f_0=0$.

::: {#exercise-3-3 .tb-exercise}
**Exercise 3.3 - A linear Boussinesq profile (intermediate)**

Let $\bar\rho(z)=\rho_0-\gamma z$ over a range where density stays positive, with constant $\gamma>0$. Find $N^2$ and the period of the small parcel oscillation when $g$ is constant.
:::

## Solution to Exercise 3.3 - A linear Boussinesq profile (intermediate)

Here $d\bar\rho/dz=-\gamma$, so $N^2=g\gamma/\rho_0>0$. The displacement equation is $\ddot\eta+N^2\eta=0$ and its period is $2\pi/N$.

# Vorticity and circulation

::: {#obj-4-5 .tb-result}
**Result 4.5 - Three-dimensional absolute-vorticity budget**

For smooth positive density, constant rotation, conservative geopotential, and non-conservative acceleration $\mathbf{F}$ as in (3.2),

[]{#law-vorticity3d}
$$
\frac{D\boldsymbol{\omega}_a}{Dt}
=(\boldsymbol{\omega}_a\cdot\nabla)\mathbf{v}
-\boldsymbol{\omega}_a\nabla\cdot\mathbf{v}
+\frac{\nabla\rho\times\nabla p}{\rho^2}
+\nabla\times\mathbf{F}.
\tag{4.2}
$$
:::

::: {.tb-derivation}
**Derivation of Result 4.5**

Use the rotation identity (1.3) to separate gradient accelerations before taking the curl of (3.2). This gives the vector-invariant momentum equation

$$
\partial_t\mathbf{v}+\boldsymbol{\omega}_a\times\mathbf{v}
=-\nabla\left(\Phi+\tfrac12|\mathbf{v}|^2\right)
-\rho^{-1}\nabla p+\mathbf{F}.
$$

The curl of the gradient vanishes. The pressure term gives

$$
\nabla\times(-\rho^{-1}\nabla p)
=-\nabla(\rho^{-1})\times\nabla p
=\rho^{-2}\nabla\rho\times\nabla p.
$$

For vector fields $\mathbf{a},\mathbf{b}$, the product identity

$$
\nabla\times(\mathbf{a}\times\mathbf{b})
=\mathbf{a}\nabla\cdot\mathbf{b}-\mathbf{b}\nabla\cdot\mathbf{a}
+(\mathbf{b}\cdot\nabla)\mathbf{a}-(\mathbf{a}\cdot\nabla)\mathbf{b}
$$

follows componentwise. Apply it with $\mathbf{a}=\boldsymbol{\omega}_a$, $\mathbf{b}=\mathbf{v}$. Since $\nabla\cdot\boldsymbol{\omega}_a=0$ and $\boldsymbol{\Omega}$ is a constant vector in rotating Cartesian coordinates, obtain (4.2)
:::

::: {#obj-4-7 .tb-result}
**Result 4.7 - Vorticity per unit density**

Under the same conditions, mass continuity absorbs the volume-dilatation term into the material derivative:

$$
\frac{D}{Dt}\left(\frac{\boldsymbol{\omega}_a}{\rho}\right)
=\left(\frac{\boldsymbol{\omega}_a}{\rho}\cdot\nabla\right)\mathbf{v}
+\frac{\nabla\rho\times\nabla p}{\rho^3}
+\frac{\nabla\times\mathbf{F}}{\rho}.
$$
:::

::: {.tb-derivation}
**Derivation of Result 4.7**

Apply the quotient rule to $\boldsymbol{\omega}_a/\rho$ and use $D\rho/Dt=-\rho\nabla\cdot\mathbf{v}$. The two terms proportional to $\boldsymbol{\omega}_a\nabla\cdot\mathbf{v}$ cancel.
:::

::: {#obj-4-8 .tb-remark}
**Remark 4.8 - A vector equation is not yet layer potential vorticity**

This is still a vector stretching equation, not the shallow-water potential-vorticity conservation law derived next. In spherical coordinates the local basis varies with position; one must not discard that variation by treating (4.2) as three unrelated scalar equations.
:::

::: {#obj-4-9 .tb-result}
**Result 4.9 - Kelvin's material-circulation theorem**

For an inviscid barotropic fluid with conservative body forces, circulation around every smooth material loop in an inertial frame is constant. The same conclusion holds for a homogeneous fluid. In particular, $d\Gamma/dt=0$ in (4.3).
:::

::: {.tb-derivation}
**Derivation of Result 4.9**

Differentiate both the velocity and the moving line element; treating the loop as fixed would miss the second integral.

First use an inertial frame, with material loop $C(t)$. Parametrize it by $s$ and position $\mathbf{X}(s,t)$. Differentiating its line element gives $D(d\boldsymbol{\ell})/Dt=d\mathbf{v}$. Therefore

$$
\frac{d\Gamma}{dt}
=\oint_{C(t)}\frac{D\mathbf{v}}{Dt}\cdot d\boldsymbol{\ell}
+\oint_{C(t)}\mathbf{v}\cdot d\mathbf{v}.
$$

The second integral is $\oint d(|\mathbf{v}|^2/2)=0$. In a barotropic fluid define the pressure potential $\mathcal{H}(p)=\int^p dp'/\rho(p')$. Here $p'$ is an integration variable, not a pressure perturbation. Then $\rho^{-1}\nabla p=\nabla\mathcal{H}$. Euler's equation with $\mathbf{b}=-\nabla\Phi_g$ gives

[]{#law-kelvin}
$$
\frac{d\Gamma}{dt}=-\oint_{C(t)}\nabla(\mathcal{H}+\Phi_g)\cdot d\boldsymbol{\ell}=0.
\tag{4.3}
$$

The same result follows for homogeneous density. It requires a material loop, conservative body forces, and no non-conservative stress contribution to the circulation budget.
:::

## Exercises and solutions

::: {#exercise-4-1 .tb-exercise}
**Exercise 4.1 - A square in uniform shear (intermediate)**

In $u=cy$, $v=0$, compute the counterclockwise circulation around a square of side $L$ in the horizontal plane. Compare it with the vorticity-area formula.
:::

## Solution to Exercise 4.1 - A square in uniform shear (intermediate)

The vertical vorticity is $-c$, so Stokes gives $\Gamma=-cL^2$. Directly, the two horizontal sides differ in eastward velocity by $cL$, and their opposite traversal directions give the same $-cL^2$.

::: {#exercise-4-2 .tb-exercise}
**Exercise 4.2 - Which Kelvin hypothesis fails? (model evaluation)**

For a fluid with $\nabla\rho\times\nabla p\ne0$, can the barotropic pressure-potential step in the Kelvin derivation be used? Identify the obstruction.
:::

## Solution to Exercise 4.2 - Which Kelvin hypothesis fails? (model evaluation)

No. The pressure acceleration has curl $\rho^{-2}\nabla\rho\times\nabla p\ne0$ and cannot generally be written as one scalar gradient. This invalidates the closed-loop gradient cancellation used in (4.3).

::: {#exercise-4-3 .tb-exercise}
**Exercise 4.3 - A northward material patch (intermediate)**

A small horizontal material patch preserves its area while moving by $\Delta y$ on a beta-plane. In inviscid unforced motion, find its relative-vorticity change.
:::

## Solution to Exercise 4.3 - A northward material patch (intermediate)

Absolute circulation and fixed area conserve $\zeta+f$. Since $\Delta f=\beta\Delta y$, the relative change is $\Delta\zeta=-\beta\Delta y$.

# A shallow layer and the barotropic reduction

::: {#obj-5-4 .tb-result}
**Result 5.4 - Layer stretching of absolute vorticity**

For the inviscid homogeneous shallow-water equations (5.1) with $f=f(y)$ independent of time,

[]{#law-layer-vorticity}
$$
\frac{D_h(\zeta+f)}{Dt}=-(\zeta+f)\delta.
\tag{5.2}
$$
:::

::: {.tb-derivation}
**Derivation of Result 5.4**

Take $\partial_x$ of the northward momentum equation minus $\partial_y$ of the eastward equation. Mixed pressure derivatives cancel. Differentiating the advective terms gives

$$
\partial_x(D_hv/Dt)-\partial_y(D_hu/Dt)
=\frac{D_h\zeta}{Dt}+\zeta\delta.
$$

For $f=f(y)$ the Coriolis derivatives give $f\delta+v\partial_yf$. Since $\partial_tf=0$, collecting these terms gives (5.2).
:::

::: {#obj-5-6 .tb-result}
**Result 5.6 - Conservation of layer potential vorticity**

Under the preceding inviscid shallow-water assumptions, $q$ is conserved along each horizontal column trajectory:

[]{#law-pv}
$$
\frac{D_hq}{Dt}
=\frac{1}{h}\frac{D_h(\zeta+f)}{Dt}
-\frac{\zeta+f}{h^2}\frac{D_hh}{Dt}=0.
\tag{5.3}
$$
:::

::: {.tb-derivation}
**Derivation of Result 5.6**

Use the quotient rule displayed in (5.3), then substitute $D_h(\zeta+f)/Dt=-(\zeta+f)\delta$ and $D_hh/Dt=-h\delta$. The two terms cancel exactly.
:::

::: {#obj-5-11 .tb-result}
**Result 5.11 - Non-divergent barotropic vorticity equation**

For the shallow layer of Model 5.1, with depth-independent two-dimensional tangent velocity, homogeneous density, fixed planetary rotation, fixed thickness, a flat bottom, rigid lid, and no viscosity or non-conservative force,

[]{#law-bve-advection}
$$
\partial_t\zeta+\mathbf{u}\cdot\nabla_h(\zeta+f)=0,
\qquad \nabla_h\cdot\mathbf{u}=0.
\tag{5.4}
$$
:::

::: {.tb-derivation}
**Derivation of Result 5.11**

It follows equally from (5.2) with $\delta=0$, or from circulation conservation on an area-preserving surface. There is no need to assume geostrophic balance in (5.4).
:::

## Exercises and solutions

::: {#exercise-5-1 .tb-exercise}
**Exercise 5.1 - Thickness and latitude change together (intermediate)**

A parcel column initially has $(h_1,\zeta_1,f_1)$ and later $(h_2,\zeta_2,f_2)$. Assuming layer potential vorticity is conserved and both thicknesses are positive, solve for $\zeta_2$.
:::

## Solution to Exercise 5.1 - Thickness and latitude change together (intermediate)

Equating $(\zeta_1+f_1)/h_1=(\zeta_2+f_2)/h_2$ gives $\zeta_2=(h_2/h_1)(\zeta_1+f_1)-f_2$. Thickness change and latitude change therefore contribute separately.

::: {#exercise-5-2 .tb-exercise}
**Exercise 5.2 - A rigid lid above topography (model evaluation)**

A fixed upper boundary lies above a stationary uneven bottom. Does a rigid lid alone imply constant thickness or horizontal non-divergence?
:::

## Solution to Exercise 5.2 - A rigid lid above topography (model evaluation)

No. Thickness varies with horizontal position, and a column moving over topography can change $h$. Continuity gives $D_hh/Dt=-h\nabla_h\cdot\mathbf{u}$, so a rigid lid does not by itself force horizontal divergence to zero.

::: {#exercise-5-3 .tb-exercise}
**Exercise 5.3 - Relative vorticity on a beta-plane (straightforward)**

For the unforced non-divergent BVE with northward velocity $v$, find $D_h\zeta/Dt$ and explain why $\partial_tf=0$ is insufficient to set it to zero.
:::

## Solution to Exercise 5.3 - Relative vorticity on a beta-plane (straightforward)

The BVE gives $D_h\zeta/Dt=-D_hf/Dt=-\beta v$. The local time derivative of the fixed planetary field vanishes, but the parcel crosses its spatial gradient.

# The BVE on a rotating sphere

::: {#obj-6-2 .tb-result}
**Result 6.2 - Physical surface derivatives**

For smooth scalar $b$ and tangent velocity $\mathbf{u}$ on the radius-$a$ sphere, the gradient, divergence, normal curl, and surface Laplacian are

[]{#law-surface-operators}
$$
\begin{aligned}
\nabla_hb&=\hat{\mathbf{e}}_\lambda\frac{\partial_\lambda b}{a\cos\phi}
+\hat{\mathbf{e}}_\phi\frac{\partial_\phi b}{a},\\
\nabla_h\cdot\mathbf{u}&=\frac{\partial_\lambda u+\partial_\phi(v\cos\phi)}{a\cos\phi},\\
\zeta&=\frac{\partial_\lambda v-\partial_\phi(u\cos\phi)}{a\cos\phi},\\
\nabla_h^2b&=\frac{\partial_\lambda^2b}{a^2\cos^2\phi}
+\frac{1}{a^2\cos\phi}\partial_\phi(\cos\phi\,\partial_\phi b).
\end{aligned}\tag{6.2}
$$
:::

::: {.tb-derivation}
**Derivation of Result 6.2**



The divergence follows from fluxes through the sides of a small latitude-longitude cell divided by its area. The curl follows from circulation around the same cell. Inserting the gradient into divergence gives the last formula, the **surface Laplacian** or **Laplace-Beltrami operator**. Its units are inverse length squared. The apparent singularities at $\cos\phi=0$ are coordinate singularities: physical fields must be smooth at the poles, rather than assigning arbitrary, longitude-dependent values there.
:::

::: {#obj-6-4 .tb-result}
**Result 6.4 - Non-divergence and vorticity inversion**

Conversely, every smooth non-divergent tangent velocity on the sphere admits a global single-valued streamfunction, up to an additive constant, as shown below. A smooth streamfunction defines a tangent velocity with $\nabla_h\cdot\mathbf{u}=0$ and

[]{#law-inversion}
$$
\zeta=\nabla_h^2\psi.\tag{6.4}
$$
:::

::: {.tb-proof}
**Proof of Result 6.4**

Substitution into (6.2) cancels the mixed derivatives in divergence and gives (6.4).

The velocity is tangent to contours of $\psi$, since $\mathbf{u}\cdot\nabla_h\psi=0$. These contours are instantaneous **streamlines**; they are parcel trajectories only in steady flow. For completeness, prescribe $d\psi=a\cos\phi\,v\,d\lambda-a u\,d\phi$. Non-divergence makes its integral around an infinitesimal cell zero, because $\partial_\phi(a\cos\phi\,v)+\partial_\lambda(au)=0$. By the surface Stokes theorem the integral vanishes around every closed loop bounding a surface; every closed loop on the sphere can be contracted without meeting a hole. Thus path integrals from a fixed point define a global single-valued $\psi$ up to a constant. Pole smoothness joins the coordinate charts without a physical singularity. Other domains need boundary and possible circulation information. In particular, constant mean velocity on a periodic plane is not recovered from periodic vorticity alone; here spherical topology avoids that undetermined harmonic flow. $\square$
:::

::: {#obj-6-5 .tb-result}
**Result 6.5 - Compatibility and gauge on a sphere**

For a smooth globally defined non-divergent tangent velocity, the inversion $\nabla_h^2\psi=\zeta$ requires zero spherical-mean relative vorticity. When this condition holds, a streamfunction is unique after imposing a zero-mean gauge:

[]{#law-gauge}
$$
\int_{S_a^2}\zeta\,dA=0,\qquad \int_{S_a^2}\psi\,dA=0.
\tag{6.5}
$$
:::

::: {.tb-proof}
**Proof of Result 6.5**

Equation (6.4) is a **Poisson equation**. Integrating over the closed sphere gives the necessary compatibility condition $\int_{S_a^2}\zeta\,dA=0$. A smooth globally defined tangent velocity satisfies this by Stokes' theorem. The Laplacian annihilates constants, so $\psi$ is unique only after fixing a **gauge**, as written in (6.5). To see uniqueness, subtract two zero-mean solutions. Their difference $d$ satisfies $\nabla_h^2d=0$, so integration by parts gives $\int|\nabla_hd|^2dA=0$. Thus $d$ is constant, and its zero mean makes it zero. Existence can be constructed by the harmonic expansion in Chapter 8. $\square$
:::

::: {#obj-6-7 .tb-result}
**Result 6.7 - Closed spherical BVE**

For the inviscid, unforced, constant-depth model on a rotating sphere, with $f=2\Omega\sin\phi$ and the zero-mean inversion constraints,

[]{#law-spherical-bve}
$$
\partial_t\zeta+J(\psi,\zeta+f)=0,
\qquad \nabla_h^2\psi=\zeta.\tag{6.7}
$$
:::

::: {.tb-derivation}
**Derivation of Result 6.7**

Combining (5.4) and (6.4)-(6.6), with $f=2\Omega\sin\phi$, gives (6.7).

Indeed $\partial_\phi f=2\Omega\cos\phi$ and $\partial_\lambda f=0$, so

$$
J(\psi,f)=\frac{2\Omega}{a^2}\partial_\lambda\psi,
\qquad
\partial_t\nabla_h^2\psi+J(\psi,\nabla_h^2\psi)
+\frac{2\Omega}{a^2}\partial_\lambda\psi=0.
$$
:::

::: {#obj-6-13 .tb-result}
**Result 6.13 - Barotropic Rossby-wave dispersion**

For the linearized, inviscid beta-plane model with uniform mean current $U$ and $K^2=k_x^2+k_y^2>0$,

[]{#law-rossby}
$$
\sigma=Uk_x-\frac{\beta k_x}{k_x^2+k_y^2},
\qquad c_x=\frac{\sigma}{k_x}=U-\frac{\beta}{K^2}\quad(k_x\ne0).
\tag{6.8}
$$
:::

::: {.tb-derivation}
**Derivation of Result 6.13**

Since $\nabla_h^2(-Uy)=0$, substitute $\psi=-Uy+\psi'$ into the beta-plane BVE and discard products of disturbance amplitudes. This gives

$$
(\partial_t+U\partial_x)\nabla_h^2\psi'+\beta\partial_x\psi'=0.
$$

For the plane wave, $\partial_t$ acts as $-i\sigma$, $\partial_x$ as $ik_x$, and $\nabla_h^2$ as $-K^2$. Inserting these into the linear disturbance equation gives $iK^2(\sigma-Uk_x)+i\beta k_x=0$. Dividing by $iK^2$ yields (6.8).
:::

## Exercises and solutions

::: {#exercise-6-1 .tb-exercise}
**Exercise 6.1 - Why a constant cannot be relative vorticity (conceptual)**

Could a nonzero constant $c$ be the relative vorticity of a smooth globally defined tangent velocity on the sphere? Could a constant be added to streamfunction?
:::

## Solution to Exercise 6.1 - Why a constant cannot be relative vorticity (conceptual)

No for vorticity: its integral would be $4\pi a^2c\ne0$, violating (6.5). Yes for streamfunction: a constant has zero gradient and Laplacian and only changes its gauge.

::: {#exercise-6-2 .tb-exercise}
**Exercise 6.2 - Axisymmetric streamfunction (intermediate)**

Given $\psi=-aU_s\sin\phi$, recover $u,v,\zeta$ directly from (6.2)-(6.3).
:::

## Solution to Exercise 6.2 - Axisymmetric streamfunction (intermediate)

Differentiation gives $u=U_s\cos\phi$ and $v=0$. The spherical curl is $\zeta=-(a\cos\phi)^{-1}\partial_\phi(U_s\cos^2\phi)=2U_s\sin\phi/a$.

::: {#exercise-6-3 .tb-exercise}
**Exercise 6.3 - Rotation, mean current, and wave phase (intermediate)**

For a wave with $k_x\ne0$ and $\beta>0$, find the uniform eastward current that makes its zonal phase stationary. What happens to the intrinsic phase speed if both wavenumbers double?
:::

## Solution to Exercise 6.3 - Rotation, mean current, and wave phase (intermediate)

Stationary phase requires $U=\beta/(k_x^2+k_y^2)$. Doubling both wavenumbers multiplies $K^2$ by four, so the intrinsic zonal phase speed $-\beta/K^2$ becomes one quarter of its previous value.

# Invariants, turbulence, and eddy-driven flow

::: {#obj-7-2 .tb-result}
**Result 7.2 - Conserved absolute-vorticity distributions**

For every differentiable function $G$ of the materially conserved $Q$, the ideal dynamics preserve its area integral. In particular, absolute enstrophy $Z_a$ is conserved:

[]{#law-casimirs}
$$
\frac{d}{dt}\int_{S_a^2}G(Q)\,dA=0,
\qquad Z_a=\frac12\int_{S_a^2}Q^2\,dA=\text{constant}.
\tag{7.1}
$$
:::

::: {.tb-proof}
**Proof of Result 7.2**

Apply the chain rule to $G(Q)$ and use non-divergence to express advection as a flux:

$$
\partial_tG(Q)+\nabla_h\cdot[\mathbf{u}G(Q)]=0.
$$

Integrating a surface divergence over the sphere gives zero. This proves (7.1). $\square$
:::

::: {#obj-7-5 .tb-result}
**Result 7.5 - Ideal energy and relative-enstrophy conservation**

For the smooth unforced non-divergent spherical BVE with $f=2\Omega\sin\phi$, both $E$ and $Z$ defined in (7.2) satisfy $\dot E=\dot Z=0$. A dot denotes the ordinary time derivative of an integral quantity.
:::

::: {.tb-proof}
**Proof of Result 7.5**

The strategy is to remove advection by integration by parts, then check separately that the latitude-dependent planetary term cannot change these two quadratic integrals.

For smooth scalars $A,B,C$, integration by parts yields the cyclic Jacobian identity

$$
\int A J(B,C)\,dA=\int B J(C,A)\,dA=\int C J(A,B)\,dA.
$$

For example, integrate $A(\partial_\lambda B\,\partial_\phi C-\partial_\phi B\,\partial_\lambda C)$ by parts; the metric factor in $dA$ cancels the denominator in (6.6), mixed second derivatives cancel, longitude is periodic, and pole terms vanish for smooth fields. Since $J(\psi,\psi)=0$, this gives $\int\psi J(\psi,Q)\,dA=0$. Integration by parts also gives $\int A\nabla_h^2B\,dA=\int B\nabla_h^2A\,dA=-\int\nabla_hA\cdot\nabla_hB\,dA$. The symmetry under exchanging $A$ and $B$ is called **self-adjointness**. In particular, differentiating $\zeta=\nabla_h^2\psi$ lets the two terms in $d(\int\psi\zeta\,dA)/dt$ be made equal, so

$$
\dot E=-\int\psi\,\partial_t\zeta\,dA
=\int\psi J(\psi,Q)\,dA=0.
$$

The overdot means ordinary time derivative of a global quantity. Thus the pressure-free vorticity formulation still conserves kinetic energy.

Relative enstrophy has $\dot Z=-\int\zeta J(\psi,\zeta)\,dA-\int\zeta J(\psi,f)\,dA$. The first term vanishes by the cyclic identity. For the second, use $J(\psi,f)=2\Omega\partial_\lambda\psi/a^2$. If $I=\int(\nabla_h^2\psi)\partial_\lambda\psi\,dA$, self-adjointness and commutation of $\nabla_h^2$ with $\partial_\lambda$ give

$$
I=\int\psi\,\partial_\lambda\nabla_h^2\psi\,dA
=-\int(\partial_\lambda\psi)\nabla_h^2\psi\,dA=-I.
$$

Therefore $I=0$ and $\dot Z=0$ as well. This additional quadratic conservation uses the spherical planetary-vorticity profile. The general parcel invariants in (7.1) involve $Q$, not $\zeta$: higher relative-vorticity moments are not generally conserved when parcels cross latitude. This qualifies the statement about higher moments on p. 3 of the supplied notes. $\square$
:::

::: {#obj-7-8 .tb-result}
**Result 7.8 - Three-scale transfer constraint**

If $0<\kappa_1<\kappa_2<\kappa_3$, the middle scale loses energy $\Delta>0$, and the exchange conserves both energy and enstrophy, the receiving energy increments are

[]{#law-transfer}
$$
\delta E_1=\frac{\kappa_3^2-\kappa_2^2}{\kappa_3^2-\kappa_1^2}\Delta,
\qquad
\delta E_3=\frac{\kappa_2^2-\kappa_1^2}{\kappa_3^2-\kappa_1^2}\Delta.
\tag{7.3}
$$
:::

::: {.tb-derivation}
**Derivation of Result 7.8**

Eliminate $\delta E_3=\Delta-\delta E_1$ from the two conservation equations. This gives $(\kappa_3^2-\kappa_1^2)\delta E_1=(\kappa_3^2-\kappa_2^2)\Delta$, and the second increment follows by subtraction.
:::

::: {#obj-7-12 .tb-result}
**Result 7.12 - Eddy momentum-flux acceleration**

For horizontally non-divergent flow on the periodic plane, with time-independent $f=f(y)$, $\overline v=0$, linear drag $r\geq0$, and applied acceleration $\mathbf{F}$, the mean eastward current obeys

[]{#law-meanjet}
$$
\partial_tU=-\partial_y\overline{u'v'}-rU+\overline{F_x}.
\tag{7.4}
$$
:::

::: {.tb-derivation}
**Derivation of Result 7.12**

Here $r\geq0$ is the drag rate ($\mathrm{s^{-1}}$), and $\overline{u'v'}$ is the northward flux of eastward momentum per unit mass. To derive the flux term, use non-divergence to write $u\partial_xu+v\partial_yu=\partial_x(u^2)+\partial_y(uv)$. The $x$ derivative and mean pressure gradient average to zero; $f\overline v=0$. Decomposing $uv$ then leaves $\overline{u'v'}$.
:::

## Exercises and solutions

::: {#exercise-7-1 .tb-exercise}
**Exercise 7.1 - Why absolute-vorticity moments? (conceptual)**

Why does the general functional invariant use $G(\zeta+f)$ rather than $G(\zeta)$ when $f$ varies with latitude?
:::

## Solution to Exercise 7.1 - Why absolute-vorticity moments? (conceptual)

The advected scalar is $Q=\zeta+f$, so $D_hG(Q)/Dt=G'(Q)D_hQ/Dt=0$. Relative vorticity changes when parcels cross $f$ gradients, and an arbitrary function of it need not satisfy that transport law.

::: {#exercise-7-2 .tb-exercise}
**Exercise 7.2 - A different three-scale exchange (intermediate)**

In the exchange model, take $\kappa_1=\kappa_0$, $\kappa_2=2\kappa_0$, $\kappa_3=4\kappa_0$, and $\delta E_2=-\Delta$. Find both energy gains and verify the enstrophy balance.
:::

## Solution to Exercise 7.2 - A different three-scale exchange (intermediate)

Equation (7.3) gives $\delta E_1=4\Delta/5$ and $\delta E_3=\Delta/5$. Enstrophy gains are $(4/5)\kappa_0^2\Delta$ and $(16/5)\kappa_0^2\Delta$, adding to $4\kappa_0^2\Delta$, the middle-scale loss.

::: {#exercise-7-3 .tb-exercise}
**Exercise 7.3 - Momentum-flux convergence (straightforward)**

On a local interval let $\overline{u'v'}=F_0-Cy$, with constants $F_0$ and $C>0$. With no drag or mean applied acceleration, what is the eddy contribution to $\partial_tU$?
:::

## Solution to Exercise 7.3 - Momentum-flux convergence (straightforward)

Its northward derivative is $-C$, so the convergence is $-\partial_y\overline{u'v'}=C>0$. The mean eastward current accelerates at rate $C$, whose units are $\mathrm{m\,s^{-2}}$.

# Spherical harmonics, inversion, and dissipation

::: {#obj-8-2 .tb-result}
**Result 8.2 - Separation selects the spherical spectrum**

Smoothness at both poles and periodicity in longitude select eigenvalues $-\ell(\ell+1)/a^2$ with integer $\ell\geq0$ and $|m|\leq\ell$, as used in (8.1).
:::

::: {.tb-derivation}
**Derivation of Result 8.2**

The nonnegative integer $\ell$ is **degree** or total wavenumber; the integer $m$ is **order** or zonal wavenumber. To obtain this structure, separate an angular eigenfunction as $Y=\Theta(\phi)e^{im\lambda}$. Periodicity in longitude forces integer $m$. Substitution into (6.2), followed by $\mu=\sin\phi$, gives

$$
\frac{d}{d\mu}\left[(1-\mu^2)\frac{d\Theta}{d\mu}\right]
+\left[a^2\kappa^2-\frac{m^2}{1-\mu^2}\right]\Theta=0.
$$

Regularity at both poles selects $a^2\kappa^2=\ell(\ell+1)$ and associated Legendre functions $P_\ell^m(\mu)$. This is an eigenvalue problem: allowed smooth functions occur only for particular eigenvalues. The associated Legendre functions in companion Definition 8.3 give the regular solutions.
:::

::: {#obj-8-6 .tb-result}
**Result 8.6 - Coefficientwise vorticity inversion**

For a zero-mean field expanded in (8.2), fixing the zero-mean streamfunction gauge gives

[]{#law-spectral-inversion}
$$
\widehat\psi_\ell^m=-\frac{a^2}{\ell(\ell+1)}\widehat\zeta_\ell^m
\quad(\ell\geq1),\qquad
\widehat\zeta_0^0=0,\qquad\widehat\psi_0^0=0.
\tag{8.3}
$$
:::

::: {.tb-derivation}
**Derivation of Result 8.6**

Insert the expansion (8.2) into $\nabla_h^2\psi=\zeta$ and match orthogonal coefficients. Each nonconstant coefficient satisfies $-\kappa_\ell^2\widehat\psi_\ell^m=\widehat\zeta_\ell^m$; division is valid only for $\ell\geq1$.
:::

::: {#obj-8-8 .tb-result}
**Result 8.8 - Spectral energy and enstrophy**

With the orthonormal angular convention and physical area element $dA=a^2d\omega$, the quadratic integrals (7.2) are

[]{#law-spectral-budgets}
$$
E=\frac{a^4}{2}\sum_{\ell\geq1,m}
\frac{|\widehat\zeta_\ell^m|^2}{\ell(\ell+1)},
\qquad
Z=\frac{a^2}{2}\sum_{\ell\geq1,m}|\widehat\zeta_\ell^m|^2.
\tag{8.4}
$$
:::

::: {.tb-derivation}
**Derivation of Result 8.8**

Orthogonality gives **Parseval's identity**, $\int|\zeta|^2d\omega=\sum_{\ell,m}|\widehat\zeta_\ell^m|^2$. Since $dA=a^2d\omega$, (7.2) gives (8.4). Cross-mode products integrate to zero. The streamfunction inversion supplies the factor $a^2/[\ell(\ell+1)]$ in energy.
:::

::: {#obj-8-11 .tb-model}
**Model 8.11 - Triangular spectral projection**

**Triangular truncation** at degree $N$ retains $0\leq\ell\leq N$ and all $|m|\leq\ell$, often denoted T$N$. There are $(N+1)^2$ real degrees of freedom for a real scalar before imposing its mean constraint. Define $\mathcal{P}_N$ to be orthogonal projection onto these retained modes. The ideal projected equation is

$$
\partial_t\zeta_N=-\mathcal{P}_NJ(\psi_N,\zeta_N+f),
\qquad \nabla_h^2\psi_N=\zeta_N.
$$

The subscript $N$ denotes a truncated field. The nonlinear product produces degrees outside the retained set. One must compute its projection, rather than assume that the product is itself truncated.
:::

::: {#obj-8-12 .tb-definition}
**Definition 8.12 - Spectral transforms and aliasing**

A **pseudospectral** or spectral-transform method inverts vorticity in harmonic space, transforms to a longitude-latitude grid, forms velocity-vorticity products there, and transforms the resulting tendency back. Sampling too coarsely causes **aliasing**: unresolved product modes masquerade as retained modes. For the triangular spherical transform model in the notes, the quadratic de-aliasing requirements are
:::

::: {#obj-8-13 .tb-result}
**Result 8.13 - Quadratic de-aliasing grid**

For the triangular spherical spectral-transform construction in the supplied notes, exact projection of the quadratic products requires at least

[]{#law-dealias}
$$
N_\lambda\geq3N+1,\qquad
N_\phi\geq\left\lceil\frac{3N+1}{2}\right\rceil.
\tag{8.5}
$$
:::

::: {.tb-derivation}
**Derivation of Result 8.13**

Here $N_\lambda$ is the number of equally spaced longitudes, $N_\phi$ the number of Gaussian latitudes, and $\lceil x\rceil$ the smallest integer at least $x$. **Gaussian latitudes** are $\phi_j=\arcsin\mu_j$, where $\mu_j$ are roots of the Legendre polynomial $P_{N_\phi}$. Their weights $w_j>0$ give $\int_{-1}^{1}g(\mu)d\mu=\sum_jw_jg(\mu_j)$ for polynomial $g$ of degree at most $2N_\phi-1$. Since $d\omega=d\lambda\,d\mu$, this quadrature is adapted to the spherical transform.

In longitude, two factors with wavenumbers at most $N$ have product modes up to $2N$. Projecting onto a mode up to $N$ involves integration of a trigonometric polynomial with wavenumbers up to $3N$; more than $3N$ equally spaced points avoid spurious nonzero discrete averages. The latitude requirement in (8.5) is the spherical-transform counterpart derived in the supplied notes. T85 therefore admits $N_\lambda=256$, $N_\phi=128$. These conditions concern quadratic products; they do not guarantee that arbitrary localized functions, higher nonlinearities, or time integration are exact.
:::

::: {#obj-8-15 .tb-result}
**Result 8.15 - Nonnegative modal damping**

For $r\geq0$, $\nu_p\geq0$, and positive integer $p$, each nonconstant harmonic has tendency

[]{#law-modal-damping}
$$
\partial_t\widehat\zeta_\ell^m\big|_{\mathcal D}
=-\gamma_\ell\widehat\zeta_\ell^m,
\qquad \gamma_\ell=r+\nu_p\kappa_\ell^{2p}\geq0.
\tag{8.7}
$$
:::

::: {.tb-derivation}
**Derivation of Result 8.15**

Apply (8.1) repeatedly: $(-\nabla_h^2)^pY_\ell^m=\kappa_\ell^{2p}Y_\ell^m$. Inserting this in (8.6) gives the rate in (8.7), whose two contributions are nonnegative.
:::

## Exercises and solutions

::: {#exercise-8-1 .tb-exercise}
**Exercise 8.1 - A degree-one coefficient (straightforward)**

If the only nonzero coefficient is $\widehat\zeta_1^0=A_\zeta$, with real $A_\zeta\ne0$, find the streamfunction coefficient and the ratio $Z/E$.
:::

## Solution to Exercise 8.1 - A degree-one coefficient (straightforward)

Equation (8.3) gives $\widehat\psi_1^0=-a^2A_\zeta/2$. Equation (8.4) gives $E=a^4A_\zeta^2/4$ and $Z=a^2A_\zeta^2/2$, so $Z/E=2/a^2$.

::: {#exercise-8-2 .tb-exercise}
**Exercise 8.2 - A smaller transform grid (intermediate)**

For triangular truncation T21, find the minimum longitude and Gaussian-latitude counts from (8.5). Is a 64 by 32 grid sufficient for the stated quadratic transform construction?
:::

## Solution to Exercise 8.2 - A smaller transform grid (intermediate)

The inequalities give $N_\lambda\geq3(21)+1=64$ and $N_\phi\geq\lceil64/2\rceil=32$. Thus 64 longitudes and 32 Gaussian latitudes meet those specific quadratic conditions; they do not guarantee temporal stability or arbitrary nonlinear accuracy.

::: {#exercise-8-3 .tb-exercise}
**Exercise 8.3 - Amplitude versus enstrophy decay (intermediate)**

A single mode has damping rate $\gamma>0$ and no advection or forcing. Find the time for its amplitude to halve and the time for its enstrophy to halve.
:::

## Solution to Exercise 8.3 - Amplitude versus enstrophy decay (intermediate)

The amplitude follows $e^{-\gamma t}$, giving $t_A=\log2/\gamma$. Enstrophy is proportional to its squared amplitude and follows $e^{-2\gamma t}$, giving $t_Z=\log2/(2\gamma)$.

# Stochastic stirring and the closed forced model

::: {#obj-9-5 .tb-result}
**Result 9.5 - Stationary variance and lag covariance**

For independent unit-variance, zero-mean innovations, independent of the past, and $0<\alpha<1$, the variance approaches $\sigma_s^2$. In its second-order stationary state the covariance is

[]{#law-ar-covariance}
$$
\operatorname{Cov}(s^{n+k},s^n)
=\sigma_s^2\alpha^{|k|}
=\sigma_s^2e^{-|k|\Delta t/\tau}.
\tag{9.3}
$$
:::

::: {.tb-proof}
**Proof of Result 9.5**

Taking expectations gives $\mathbb{E}s^n=\alpha^n\mathbb{E}s^0$. Independence makes the cross term in the variance vanish, so if $V_n=\operatorname{Var}(s^n)$,

$$
V_{n+1}=\alpha^2V_n+\sigma_s^2(1-\alpha^2),\qquad
V_n=\alpha^{2n}V_0+\sigma_s^2(1-\alpha^{2n}).
$$

At stationarity $V_n=\sigma_s^2$. Iterating (9.2) over $k$ steps, future innovations have zero covariance with $s^n$, as follows. More explicitly, $s^{n+k}=\alpha^ks^n+\sigma_s\sqrt{1-\alpha^2}\sum_{j=0}^{k-1}\alpha^{k-1-j}\xi^{n+j}$. Every term in the sum has zero covariance with $s^n$, leaving $\alpha^k\operatorname{Var}(s^n)$. At stationarity this is (9.3). $\square$
:::

::: {#obj-9-7 .tb-example}
**Example 9.7 - Checking the innovation normalization**

As a concrete variance check, choose $\alpha=1/2$. The innovation coefficient is $\sqrt{3}/2$ times $\sigma_s$, so one step preserves variance because $1/4+3/4=1$. Dropping the square root factor would instead give stationary variance $\sigma_s^2/(1-\alpha^2)$, changing the forcing when $\Delta t$ changes.
:::

::: {#obj-9-9 .tb-result}
**Result 9.9 - Exact sampled OU recurrence**

For the OU process (9.4), the update over $\Delta t$ is exactly (9.2) with independent standard Gaussian innovations. Its innovation conditional on the old state has mean zero and variance $\sigma_s^2(1-e^{-2\Delta t/\tau})$.
:::

::: {.tb-derivation}
**Derivation of Result 9.9**

The integrating factor removes the linear decay; independent Wiener increments then determine the innovation variance.

Multiply (9.4) by $e^{t/\tau}$ and integrate from $t$ to $t+\Delta t$:

$$
s(t+\Delta t)=e^{-\Delta t/\tau}s(t)
+\sigma_s\sqrt{\frac{2}{\tau}}
\int_t^{t+\Delta t}e^{-(t+\Delta t-u)/\tau}\,dW_u.
$$

The last term is Gaussian, independent of the past, and has variance

$$
\frac{2\sigma_s^2}{\tau}\int_t^{t+\Delta t}
e^{-2(t+\Delta t-u)/\tau}du
=\sigma_s^2(1-e^{-2\Delta t/\tau}).
$$

This recovers (9.2) with Gaussian $\xi^n$. It derives the exact sampled OU law, rather than a forward-Euler approximation to it.
:::

::: {#obj-9-13 .tb-result}
**Result 9.13 - Covariance after masking and localization**

Let $A$ be a vorticity-tendency coefficient amplitude ($\mathrm{s^{-2}}$), $\mathbf{s}^n$ the retained real forcing-coefficient vector, and $\mathbf{C}_s$ its stationary covariance. For $0<\alpha<1$, a fixed real map $\mathcal{L}$, and zero-mean innovations with finite covariance $\mathbf{C}_b$, independent across steps and of the past, the recurrence and covariance are

[]{#law-spatial-ar}
$$
\mathbf{s}^{n+1}=\alpha\mathbf{s}^n
+A\sqrt{1-\alpha^2}\,\mathcal{L}\mathbf{b}^n,
\qquad
\mathbf{C}_s=A^2\mathcal{L}\mathbf{C}_b\mathcal{L}^{T}
\quad\text{at stationarity}.
\tag{9.5}
$$
:::

::: {.tb-derivation}
**Derivation of Result 9.13**

All vectors in (9.5) use the retained real coefficient representation. Independence eliminates the mixed covariance terms, giving

$$
\mathbf{C}_{n+1}=\alpha^2\mathbf{C}_n+A^2(1-\alpha^2)\mathcal{L}\mathbf{C}_b\mathcal{L}^{T}.
$$

Setting $\mathbf{C}_{n+1}=\mathbf{C}_n$ and dividing by $1-\alpha^2>0$ gives (9.5). Here $\mathbf{s}^n$ is the real vector of retained forcing coefficient components, $\mathbf{C}_s$ its covariance, and $\mathcal{L}^T$ the transpose in this real component representation.
:::

::: {#obj-9-17 .tb-result}
**Result 9.17 - Forced energy and enstrophy balances**

For smooth spatial solutions of Model 9.1 on the closed sphere, driven by the finite-memory forcing of this chapter, with the drag and hyperdiffusion model (8.6), the integral budgets are

[]{#law-forced-budgets}
$$
\begin{aligned}
\dot E&=-\int\psi S\,dA-2rE
-\nu_pa^2\sum_{\ell\geq1,m}\kappa_\ell^{2p-2}|\widehat\zeta_\ell^m|^2,\\
\dot Z&=\int\zeta S\,dA-2rZ
-\nu_pa^2\sum_{\ell\geq1,m}\kappa_\ell^{2p}|\widehat\zeta_\ell^m|^2.
\end{aligned}\tag{9.6}
$$
:::

::: {.tb-derivation}
**Derivation of Result 9.17**

For the colored-in-time forcing above, the forcing state is an ordinary time-dependent input to the vorticity equation; ordinary product-rule energy budgets apply. Set $\mathcal{D}$ as in (8.6). The ideal transport terms cancel as in Chapter 7, giving (9.6). For the damping terms, multiply the degree-$\ell$ energy and enstrophy contributions (8.4) by $-2\nu_p\kappa_\ell^{2p}$.

The energy forcing sign comes from $\dot E=-\int\psi\partial_t\zeta\,dA$; the enstrophy sign comes from $\dot Z=\int\zeta\partial_t\zeta\,dA$. The energy forcing integral has units $\mathrm{m^4\,s^{-3}}$. The coefficient amplitude $A$ instead has units $\mathrm{s^{-2}}$, so they cannot be identified. Zero ensemble-mean $S$ does not make the energy input zero: $\psi$ responds to $S$ and can correlate with it. An instantaneous realization need not inject positive energy at every time.
:::

## Exercises and solutions

::: {#exercise-9-1 .tb-exercise}
**Exercise 9.1 - Forcing spinup from zero (intermediate)**

With $s^0=0$, $\sigma_s>0$, and recurrence (9.2), express $V_n/\sigma_s^2$ in elapsed time $t=n\Delta t$. Find the first sampled step $n$ at which the normalized variance is at least $1-e^{-2}$, and the corresponding elapsed time.
:::

## Solution to Exercise 9.1 - Forcing spinup from zero (intermediate)

The variance formula gives $V_n/\sigma_s^2=1-\alpha^{2n}=1-e^{-2t/\tau}$. The threshold is reached or exceeded when $n\Delta t\geq\tau$. Thus the first step is $n_*=\lceil\tau/\Delta t\rceil$, at time $t_*=\Delta t\lceil\tau/\Delta t\rceil$. The exponential curve reaches the threshold at $t=\tau$, but that is a sampled time only when $\tau/\Delta t$ is an integer.

::: {#exercise-9-2 .tb-exercise}
**Exercise 9.2 - Uniform versus unit-variance noise (straightforward)**

If $\eta^n$ is uniform on $[-1,1]$, replace $\xi^n$ in (9.2) by $\eta^n$ without rescaling. What stationary variance results? What rescaling restores $\sigma_s^2$?
:::

## Solution to Exercise 9.2 - Uniform versus unit-variance noise (straightforward)

The innovation variance is reduced by $1/3$, so stationary variance is $\sigma_s^2/3$. Replacing $\eta^n$ by $\sqrt3\eta^n$ restores unit innovation variance and stationary variance $\sigma_s^2$.

::: {#exercise-9-3 .tb-exercise}
**Exercise 9.3 - An unobserved stirring state (model evaluation)**

Two realizations have the same $\zeta$ at one instant but forcing states $S_1\ne S_2$, with the same fixed parameters. Compare their immediate vorticity tendencies and explain why a vorticity-only deterministic forecast need not be unique.
:::

## Solution to Exercise 9.3 - An unobserved stirring state (model evaluation)

The same vorticity gives the same inversion, velocity, advection, and dissipation. Subtracting the two copies of (9.1) gives $\partial_t\zeta_1-\partial_t\zeta_2=S_1-S_2$. The current stirring state is information needed for the conditional future law.

# Relating the theory to this repository

Which pieces of the idealized physical model are present in the local implementation? We map its diagnostics, damping parameters, and random forcing to the definitions already derived. This distinguishes a continuous equation, a discrete update, and the configuration or restart needed to identify one numerical experiment.

## Reading the implemented equation

The repository evolves relative vorticity on a sphere, reconstructs a non-divergent wind, and adds localized, finite-memory stirring. Runtime configuration determines the numerical experiment; the equations do not determine one universal parameter set.

::: {#obj-10-1 .tb-remark}
**Remark 10.1 - Scope of the implementation evidence**

The evidence below is the local source inspected on 21 November 2026. Repository-specific facts in this chapter come from code, rather than the textbooks. The submodule has local changes, so its commit identifier alone is not a complete provenance record. Source file hashes are recorded in the accompanying build record.
:::

::: {#obj-10-2 .tb-definition}
**Definition 10.2 - Prognostic and diagnostic fields**

A **prognostic** field is advanced in time; a **diagnostic** field is computed from the current state. In the vorticity formulation, $\zeta$ is prognostic and $\psi,u,v$ are diagnostic. The stirring has its own evolving state. The main call path is `sim/barotropic_stirring.py`, then Isca's `barotropic_dynamics.F90`, `stirring.F90`, and `spectral_damping.F90`. These files are linked in the directory README. The diagnostic called `vor` is $\zeta$. The internal diagnostic called `pv` is $\zeta+f$, not thickness-normalized shallow-water $q$ with variable $h$. Velocity and `stream` correspond to (6.3)-(6.4).
:::

::: {#obj-10-3 .tb-model}
**Model 10.3 - Default spectral and damping configuration**

The wrapper requests T85 by default, with 128 Gaussian latitudes and 256 longitudes, and sets a 600 s atmospheric step. It sets diffusion order $p=2$, cutoff damping rate $1.157\times10^{-4}\ \mathrm{s^{-1}}$, and linear drag $r=1.929\times10^{-6}\ \mathrm{s^{-1}}$. These are source defaults in this wrapper, not a claim about every saved run. The associated drag time is $1/r\simeq6.00$ days and the cutoff hyperdiffusion time is about 2.40 hours. The configured `resolution_dependent` option implements the cutoff-rate form following (8.7); its `damping_coeff` is not a dimensional $\nu_2$.
:::

::: {#obj-10-4 .tb-example}
**Example 10.4 - Converting rates into physical times**

For the stated wrapper defaults, the drag e-folding time is $r^{-1}=(1.929\times10^{-6}\,\mathrm{s^{-1}})^{-1}=5.184\times10^5\,\mathrm{s}\simeq6.00$ days. The cutoff hyperdiffusion time is $(1.157\times10^{-4}\,\mathrm{s^{-1}})^{-1}=8.643\times10^3\,\mathrm{s}\simeq2.40$ hours. These are amplitude decay times for the separate sinks. Squared modal amplitudes decay twice as fast, and their combined sink rates add.
:::

::: {#obj-10-5 .tb-remark}
**Remark 10.5 - Continuous tendencies and the discrete update**

The notes describe leapfrog stepping: $\zeta^{n+1}-\zeta^{n-1}=2\Delta t\,\mathcal{R}^n$ for an undamped tendency $\mathcal{R}^n$. That recurrence supports both a physical solution and an odd-even computational mode. A Robert-Asselin time filter suppresses the latter; implicit spectral damping controls fast decaying modes. In the inspected code, damping modifies the preexisting tendency before `stirring` adds its increment. Therefore the continuous equation (9.1) identifies modeled terms, but is not a complete algebraic description of the time-discrete update. No stability guarantee follows from a quoted default time step.
:::

## Reading the stirring implementation

The code implements the AR(1) covariance structure with bounded uniform innovations, followed by spatial localization and projection. Its amplitude is not a prescribed energy injection or pointwise standard deviation.

::: {#obj-10-6 .tb-model}
**Model 10.6 - Bounded localized spectral innovations**

In `stirring.F90`, the factors `bstir` and `astir` are $\alpha=e^{-\Delta t/\tau}$ and $\sqrt{1-\alpha^2}$. The innovations are complex numbers whose real and imaginary parts are each drawn uniformly from $[-1,1]$ and multiplied by the configured amplitude. The default initial spectral mask uses stored indices $(m,n)$ with total degree $\ell=m+n$, requiring $m>3$ and $9<\ell<15$. It initially selects degrees 10 through 14 and positive orders 4 or greater. Reality is handled by the transform's coefficient storage convention.

The code transforms this innovation to grid space, multiplies by the fixed latitude-longitude envelope, transforms back, and sets the $(0,0)$ component to zero. It then updates `s_stir = bstir*s_stir + new_stirring`. This is the map order described by (9.5), with the actual finite transforms providing the projection. The spectral mask acts before localization. The final forcing can contain other degrees and orders, including $m=0$ when longitudinal modulation is used. The global mean remains removed.
:::

::: {#obj-10-7 .tb-model}
**Model 10.7 - Default forcing parameters and angular units**

The wrapper defaults are amplitude $A=10^{-10}\ \mathrm{s^{-2}}$, memory time $\tau=172800\ \mathrm{s}=2$ days, latitude center $45$ degrees, latitude width $12$ degrees, longitude center $180$ degrees, longitude width $45$ degrees, and enhancement $B=0.4$. The code evaluates envelope ratios in degrees; ratios agree with the radian expression when all centers and widths are converted consistently. The unlocalized coefficient variance per real component tends to $A^2/3$. Localization and transforms determine physical-space variance, so the wrapper amplitude cannot be read as a gridpoint root-mean-square forcing.
:::

::: {#obj-10-8 .tb-remark}
**Remark 10.8 - Restart provenance and time-averaged diagnostics**

Fresh stirring starts with zero forcing state unless a restart is loaded. A restart stores the current forcing coefficients and random-generator state. Reproduction therefore needs the realized namelist, initial fields, forcing state or reproducible generator initialization, time stepping, code revision and patches, and transform convention. Matching only nominal amplitude and correlation time does not reproduce an individual trajectory. A daily time average of a diagnostic is also not an instantaneous BVE state: averaging and nonlinear advection do not commute.
:::

## Chapter summary

- The local model matches the non-divergent spherical vorticity framework. `pv` denotes absolute vorticity in this implementation.
- The wrapper sets defaults, while saved configuration and restarts identify an experiment. The cutoff damping coefficient is a rate.
- Stirring uses uniform complex-component innovations, pre-localization spectral selection, grid-space localization, mean removal, and AR(1) memory.
- Continuous equations, the discrete update, instantaneous fields, and time-averaged diagnostics are different objects. Preserving these distinctions is necessary when interpreting simulations.

## Exercises and solutions

::: {#exercise-10-1 .tb-exercise}
**Exercise 10.1 - Comparing two drag settings (straightforward)**

If the wrapper drag rate were doubled with every other setting fixed, how would its amplitude and energy e-folding times change?
:::

## Solution to Exercise 10.1 - Comparing two drag settings (straightforward)

Both times halve: amplitude decay has time $1/r$, while energy decay from drag alone has time $1/(2r)$. This statement concerns the sink alone, not the response times of the coupled forced flow.

::: {#exercise-10-2 .tb-exercise}
**Exercise 10.2 - The diagnostic called pv (conceptual)**

Can the diagnostic named `pv` in the inspected code be interpreted as variable-thickness shallow-water $q$? State its actual mathematical meaning.
:::

## Solution to Exercise 10.2 - The diagnostic called pv (conceptual)

In this code it is $\zeta+f$, normal absolute vorticity. It is proportional to layer potential vorticity only when thickness is a fixed constant; the diagnostic does not carry a variable layer thickness.

::: {#exercise-10-3 .tb-exercise}
**Exercise 10.3 - Daily averages as dynamical states (model evaluation)**

Why do a daily mean vorticity field and matching nominal stirring amplitude not determine a reproducible next-day instantaneous field?
:::

## Solution to Exercise 10.3 - Daily averages as dynamical states (model evaluation)

A daily mean omits within-day structure, and nonlinear advection does not commute with averaging. The present stirring state and random-generator state are also omitted. Reproduction additionally requires the actual configuration, instantaneous initial state, code and patches, and the discrete time-step state.
