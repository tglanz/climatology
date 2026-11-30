---
title: "Physical prerequisites for barotropic dynamics"
subtitle: "From continuum mechanics to the stochastically stirred vorticity equation"
date: "30 November 2026"
lang: en-US
---

<!-- markdown-toc:start -->

**Contents**

1. [Kinematics and mathematical language](#kinematics-and-mathematical-language)
2. [Mass, forces, and the momentum equation](#mass-forces-and-the-momentum-equation)
3. [Rotation and large-scale balances](#rotation-and-large-scale-balances)
4. [Vorticity and circulation](#vorticity-and-circulation)
5. [A shallow layer and the barotropic reduction](#a-shallow-layer-and-the-barotropic-reduction)
6. [The BVE on a rotating sphere](#the-bve-on-a-rotating-sphere)
7. [Invariants, turbulence, and eddy-driven flow](#invariants-turbulence-and-eddy-driven-flow)
8. [Spherical harmonics, inversion, and dissipation](#spherical-harmonics-inversion-and-dissipation)
9. [Stochastic stirring and the closed forced model](#stochastic-stirring-and-the-closed-forced-model)

<!-- markdown-toc:end -->

# Reading map {.unnumbered}

The target is to interpret and close the forced barotropic vorticity equation (BVE) on a rotating sphere. The path is conservation of mass and momentum, rotating frames, vorticity and circulation, a constant-depth layer, spherical geometry, invariants, spectral inversion, and stochastic forcing. Basic differentiation, integration, linear algebra, and Newton's second law are assumed. The fluid mechanics, differential operators, and probability used below are defined where needed.

The main sources are the **2006 first edition** of Vallis [@Vallis2006], the supplied unsigned notes *The barotropic vorticity equation* [@BarotropicNotes], and **Arfken and Weber, sixth edition (2005)** [@ArfkenWeber2005]. Section and page locators refer to printed numbering, not PDF viewer indices. The final forcing construction also uses the locally supplied Vallis et al. **2004** paper [@VallisEtAl2004]; its filename contains `2024`, but its title page and journal volume identify 2004. The three main sources alone do not specify that stirring process.

All fields are smooth enough for the differentiations and integrations stated, except where stochastic forcing is explicitly discussed. Ideal conservation results concern continuous equations. Discretization, forcing, and damping can change those budgets. A sphere has no lateral boundary; planar examples use periodic boundaries unless otherwise stated. Coordinates have SI units, angles in differential formulas are radians, and time is in seconds. A superscript on a time-indexed random variable is an index, not a power. A hat on a field coefficient denotes a spectral coefficient; a hat on a basis vector denotes unit length. Symbols are defined locally and collected at the end. Models and Assumptions state idealizations; Laws state physical principles; Definitions fix terminology; Results give conclusions. Teaching objects and milestone equations have separate identifiers.

# Kinematics and mathematical language

How can Newton's law describe a fluid when different parcels continually pass the same point? The first task is to distinguish a field from a moving parcel. Material derivatives and transport rules connect parcel conservation to local field equations.

## Fields, parcels, and the material derivative

A derivative at a fixed location differs from the rate experienced by a moving fluid parcel by an advection term. This distinction turns Newton's law into a field equation. [@Vallis2006, secs. 1.1-1.2]

::: {#obj-1-1 .tb-model}
**Model 1.1 - Continuum fields and material parcels**

A **continuum** replaces molecular positions with smoothly varying averages on scales large compared with molecular spacing. Let $\mathbf{x}=(x,y,z)$ be Cartesian position, $t$ time, and $\mathbf{v}(\mathbf{x},t)$ the velocity field, with units $\mathrm{m\,s^{-1}}$. A **parcel** is a small collection of fluid that moves with the velocity. Its trajectory $\mathbf{X}(t)$ satisfies $d\mathbf{X}/dt=\mathbf{v}(\mathbf{X}(t),t)$. The Eulerian description uses fields at fixed $\mathbf{x}$; the Lagrangian description follows $\mathbf{X}(t)$.
:::

::: {#obj-1-2 .tb-definition}
**Definition 1.2 - Material rate of change**

For a differentiable scalar field $b(\mathbf{x},t)$, its material derivative $Db/Dt$ is the derivative of $b(\mathbf{X}(t),t)$ along a parcel trajectory. The local derivative $\partial_t b$ instead holds position fixed.
:::

::: {#obj-1-3 .tb-result}
**Result 1.3 - Eulerian formula for the material derivative**

For a differentiable field and a parcel moving with $d\mathbf{X}/dt=\mathbf{v}$, the two rates are related by

[]{#law-material}
$$
\frac{Db}{Dt}=\partial_t b+\mathbf{v}\cdot\nabla b.
\tag{1.1}
$$

The gradient $\nabla b$ measures spatial variation. The term $\mathbf{v}\cdot\nabla b$ is **advection**, change caused by motion through that variation. In Cartesian components, parcel acceleration is $D\mathbf{v}/Dt=\partial_t\mathbf{v}+(\mathbf{v}\cdot\nabla)\mathbf{v}$.
:::

::: {#obj-1-4 .tb-example}
**Example 1.4 - A steady field can change along a trajectory**

Take $b=b_0+Gx$ and a uniform velocity $\mathbf{v}=U\hat{\mathbf{x}}$. Here $b_0$ is a constant, $G$ a constant spatial gradient, $U$ a speed, and $\hat{\mathbf{x}}$ the eastward Cartesian unit vector. Then $\partial_t b=0$, but $Db/Dt=UG$. This will matter when a parcel moves across latitude-dependent planetary vorticity.
:::

## Gradient, divergence, curl, and Laplacian

Gradients describe spatial differences, divergence describes local expansion and flux outflow, and curl describes local circulation. Their integral identities convert conservation laws into differential equations. [@ArfkenWeber2005, secs. 1.6-1.12]

::: {#obj-1-5 .tb-definition}
**Definition 1.5 - Cartesian differential operators**

For a scalar $b$ and vector $\mathbf{a}=(a_x,a_y,a_z)$, define

[]{#law-operators}
$$
\begin{aligned}
\nabla b&=(\partial_x b,\partial_y b,\partial_z b),\\
\nabla\cdot\mathbf{a}&=\partial_x a_x+\partial_y a_y+\partial_z a_z,\\
\nabla\times\mathbf{a}&=(\partial_y a_z-\partial_z a_y,
\partial_z a_x-\partial_x a_z,\partial_x a_y-\partial_y a_x),\\
\nabla^2b&=\nabla\cdot\nabla b=\partial_x^2b+\partial_y^2b+\partial_z^2b.
\end{aligned}\tag{1.2}
$$

The dot denotes the Euclidean inner product; $|\mathbf{a}|^2=\mathbf{a}\cdot\mathbf{a}$. The cross product $\mathbf{a}\times\mathbf{b}$ is perpendicular to both factors with right-hand orientation. A gradient, divergence, or curl adds one inverse-length factor to the units of its input; a Laplacian adds two.
:::

::: {#obj-1-6 .tb-example}
**Example 1.6 - Laplacian of a Fourier mode**

Let $b=e^{ikx}$, where $i^2=-1$ and $k$ is a wavenumber ($\mathrm{m^{-1}}$). Differentiation gives $\partial_x b=ikb$ and $\partial_x^2b=-k^2b$. Since there is no $y$ or $z$ dependence, $\nabla^2b=-k^2b$. The negative eigenvalue is the sign that later makes positive viscosity damp this mode.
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

## Material volumes and transport

The integral of a field over a moving volume changes both because the field changes and because the volume expands. This is the bridge from parcel conservation to local balance laws. [@Vallis2006, sec. 1.2]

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

::: {#obj-1-10 .tb-remark}
**Remark 1.10 - Volume and surface area preservation**

Here $b$ is a density per unit volume of whatever is being integrated. It need not be mass density. For a material area $A(t)$ transported by a tangent velocity $\mathbf{u}$ on a surface, the analogous area change is $D\delta A/Dt=(\nabla_h\cdot\mathbf{u})\delta A$. The subscript $h$ denotes operators within the horizontal surface. Thus non-divergent surface motion preserves area.
:::

## Chapter summary

- A field is an Eulerian quantity; a trajectory follows a Lagrangian parcel. Parcel acceleration is $\partial_t\mathbf{v}+\mathbf{v}\cdot\nabla\mathbf{v}$.
- The material derivative (1.1) combines local change and advection.
- Gradient, divergence, curl, and Laplacian are defined by (1.2). Divergence and Stokes theorems connect local derivatives with flux and circulation.
- The transport theorem (1.4) includes material volume expansion. Non-divergent motion preserves the relevant volume or area.

# Mass, forces, and the momentum equation

Which forces change parcel momentum, and what does incompressibility actually constrain? Mass and momentum balances distinguish pressure constraints from dissipative forces.

## Mass conservation and incompressibility

Conservation of parcel mass gives the continuity equation. Incompressibility constrains volume change; it does not by itself make density spatially uniform. [@Vallis2006, secs. 1.2, 1.9]

::: {#obj-2-1 .tb-definition}
**Definition 2.1 - Mass density**

Mass density $\rho(\mathbf{x},t)>0$ is mass per unit volume, measured in $\mathrm{kg\,m^{-3}}$. The mass in a material volume is $\int_{V(t)}\rho\,dV$.
:::

::: {#obj-2-2 .tb-law}
**Law 2.2 - Conservation of material mass**

In the absence of mass sources, $d[\int_{V(t)}\rho\,dV]/dt=0$ for every material volume $V(t)$.
:::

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

::: {#obj-2-4 .tb-definition}
**Definition 2.4 - Incompressible flow and homogeneous density**

An **incompressible flow** preserves parcel volume: $\nabla\cdot\mathbf{v}=0$. Then $D\rho/Dt=0$, although different parcels can retain different densities. A **homogeneous fluid** has spatially uniform density. The constant-density, incompressible model uses one fixed density $\rho_0$. These distinctions prevent the incorrect inference that incompressibility alone removes buoyancy (acceleration due to density contrasts in gravity) or density gradients. **Stratification** is vertical density structure that affects buoyant displacement.
:::

::: {#obj-2-5 .tb-remark}
**Remark 2.5 - Horizontal and three-dimensional divergence differ**

Three-dimensional incompressibility gives $\partial_xu+\partial_yv=-\partial_zw$, where $(u,v,w)$ are velocity components. Thus horizontal divergence need not vanish in an incompressible three-dimensional fluid. The later BVE imposes the stronger, separate restriction $\nabla_h\cdot\mathbf{u}=0$ on the horizontal velocity $\mathbf{u}=(u,v)$.
:::

::: {#obj-2-6 .tb-example}
**Example 2.6 - An incompressible flow with horizontal convergence**

On a local Cartesian domain, let $u=-cx$, $v=0$, and $w=cz$, where $c>0$ is a constant rate ($\mathrm{s^{-1}}$). Then $\partial_xu+\partial_yv+\partial_zw=-c+0+c=0$, while horizontal divergence is $-c$. A parcel contracts horizontally and extends vertically without changing volume. The two-dimensional non-divergence restriction used later therefore adds information to three-dimensional incompressibility.
:::

## Pressure, stress, and body forces

Newton's law balances parcel acceleration against pressure forces, viscous stress, and body forces. The constant-viscosity Laplacian is a special case of the stress divergence. [@Vallis2006, sec. 1.3]

::: {#obj-2-7 .tb-definition}
**Definition 2.7 - Pressure, stress, and body acceleration**

**Pressure** $p$ is the compressive normal force per unit area ($\mathrm{Pa}=\mathrm{kg\,m^{-1}\,s^{-2}}$). A surface with outward normal $\mathbf{n}$ experiences traction $\boldsymbol{\sigma}\mathbf{n}$, where the **stress tensor** $\boldsymbol{\sigma}$ maps a surface orientation to force per area. Write $\boldsymbol{\sigma}=-p\mathbf{I}+\boldsymbol{\tau}$, where $\mathbf{I}$ is the identity tensor and $\boldsymbol{\tau}$ the viscous stress. Let $\mathbf{b}$ be body force per unit mass ($\mathrm{m\,s^{-2}}$), such as gravity.
:::

::: {#obj-2-8 .tb-law}
**Law 2.8 - Newton's second law for a material volume**

In an inertial frame, Newton's law on a material volume is

$$
\frac{d}{dt}\int_{V(t)}\rho\mathbf{v}\,dV
=\int_{\partial V(t)}\boldsymbol{\sigma}\mathbf{n}\,dA
+\int_{V(t)}\rho\mathbf{b}\,dV.
$$
:::

::: {#obj-2-9 .tb-result}
**Result 2.9 - Local momentum balance**

For smooth density, velocity, and stress satisfying material mass conservation and Newton's law, the local momentum equation is

[]{#law-cauchy}
$$
\rho\frac{D\mathbf{v}}{Dt}=-\nabla p+\nabla\cdot\boldsymbol{\tau}+\rho\mathbf{b}.
\tag{2.2}
$$

Here $(\nabla\cdot\boldsymbol{\tau})_i=\sum_j\partial_j\tau_{ij}$; $i,j$ index the three Cartesian directions. Each term has units of force per volume. Pressure accelerates fluid toward lower pressure.
:::

::: {#obj-2-10 .tb-model}
**Model 2.10 - Constant-density Newtonian fluid**

For a constant-density, incompressible **Newtonian fluid** with constant dynamic viscosity $\mu\geq0$ ($\mathrm{Pa\,s}$), the viscous force density is $\nabla\cdot\boldsymbol{\tau}=\mu\nabla^2\mathbf{v}$. Newtonian means local viscous shear stress is proportional to local shear rate. This is a constitutive assumption about the material, not a consequence of Newton's second law. With $\nu=\mu/\rho_0$ the kinematic viscosity ($\mathrm{m^2\,s^{-1}}$), (2.2) becomes the incompressible **Navier-Stokes equation**

[]{#law-ns}
$$
\frac{D\mathbf{v}}{Dt}=-\frac{1}{\rho_0}\nabla p+\nu\nabla^2\mathbf{v}+\mathbf{b},
\qquad \nabla\cdot\mathbf{v}=0.
\tag{2.3}
$$
:::

::: {#obj-2-11 .tb-definition}
**Definition 2.11 - Euler dynamics and conservative body forces**

Dropping viscous stress gives the **Euler equation**. A force is **conservative** if it is minus a potential gradient: $\mathbf{b}=-\nabla\Phi$, where $\Phi$ has units $\mathrm{m^2\,s^{-2}}$. Its curl vanishes. This property, rather than the mere absence of friction, is needed for circulation conservation.
:::

## Pressure closure and kinetic energy

Incompressible pressure enforces the divergence constraint. Viscosity dissipates kinetic energy, whereas pressure redistributes it in a closed constant-density domain. [@Vallis2006, secs. 1.4, 1.10]

::: {#obj-2-12 .tb-result}
**Result 2.12 - Pressure as an incompressibility constraint**

In the unrotating, constant-density system (2.3), with constant viscosity, $\nabla\cdot\mathbf{v}=0$, and conservative body acceleration, define $\Pi=p/\rho_0+\Phi$. Then pressure is constrained by

$$
\nabla^2\Pi=-\nabla\cdot[(\mathbf{v}\cdot\nabla)\mathbf{v}].
$$
:::

::: {#obj-2-13 .tb-remark}
**Remark 2.13 - Diagnostic pressure and thermodynamic closure**

Pressure is **diagnostic**: a spatial boundary-value problem determines it at each time, rather than an independent evolution law. Its additive constant does not affect motion. This incompressible closure omits the thermodynamic evolution required for a compressible atmosphere.
:::

::: {#obj-2-14 .tb-definition}
**Definition 2.14 - Kinetic energy per unit mass**

Let $K=|\mathbf{v}|^2/2$, with units $\mathrm{m^2\,s^{-2}}$.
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

Pressure redistributes kinetic energy but contributes no net work in this periodic domain. Molecular viscosity converts kinetic energy into internal energy.
:::

## Chapter summary

- Density $\rho$, pressure $p$, stress $\boldsymbol{\sigma}$, and body acceleration $\mathbf{b}$ enter mass conservation (2.1) and momentum conservation (2.2).
- Incompressibility means volume preservation; homogeneity means spatially uniform density. Horizontal non-divergence is an additional restriction.
- The viscous term $\nu\nabla^2\mathbf{v}$ requires constant viscosity and incompressibility. The inviscid counterpart is Euler's equation.
- Incompressible pressure enforces the velocity constraint. Conservative forces are potential gradients. Viscosity is a kinetic-energy sink under the stated boundary conditions.

# Rotation and large-scale balances

How does a rotating observer change the equations, and which balances describe large-scale motion? Exact frame effects must be distinguished from hydrostatic, geostrophic, and single-layer approximations.

## Transforming Newton's law to a rotating frame

Uniform rotation adds Coriolis and centrifugal accelerations. Coriolis changes velocity direction without doing work. [@Vallis2006, secs. 2.1-2.2]

::: {#obj-3-1 .tb-assumption}
**Assumption 3.1 - Uniformly rotating reference frame**

Let $\boldsymbol{\Omega}$ be the constant angular velocity of the reference frame, $\Omega=|\boldsymbol{\Omega}|$, and $\mathbf{r}$ position relative to its fixed origin. Let subscripts $I$ and $R$ denote inertial and rotating observers. Rotating basis vectors obey $d\hat{\mathbf{e}}/dt=\boldsymbol{\Omega}\times\hat{\mathbf{e}}$. We differentiate vectors in these two frames by differentiating their components and their basis vectors.
:::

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

::: {#obj-3-3 .tb-definition}
**Definition 3.3 - Effective geopotential**

There is no angular-acceleration term because $\boldsymbol{\Omega}$ is constant. From now on $\mathbf{v}$ means velocity relative to the rotating frame. With gravitational potential $\Phi_g$, define the **effective geopotential**
$\Phi=\Phi_g-|\boldsymbol{\Omega}\times\mathbf{r}|^2/2$. Centrifugal acceleration is included in $-\nabla\Phi$.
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

Coriolis acceleration $-2\boldsymbol{\Omega}\times\mathbf{v}$ is perpendicular to velocity and therefore does no work.
:::

## The Coriolis parameter and local planes

The radial projection of planetary vorticity varies with latitude. Its northward gradient provides the restoring mechanism of Rossby waves. [@Vallis2006, sec. 2.3]

::: {#obj-3-5 .tb-definition}
**Definition 3.5 - Radial planetary vorticity**

Let $a$ be planetary radius, $\phi$ latitude, $\lambda$ longitude, and $\hat{\mathbf{k}}$ the local outward radial unit vector. Define $\hat{\mathbf{e}}_\lambda$ eastward and $\hat{\mathbf{e}}_\phi$ northward; $\hat{\mathbf{e}}_\lambda\times\hat{\mathbf{e}}_\phi=\hat{\mathbf{k}}$. The **Coriolis parameter** is

[]{#law-coriolis}
$$
f=2\boldsymbol{\Omega}\cdot\hat{\mathbf{k}}=2\Omega\sin\phi.
\tag{3.3}
$$
:::

::: {#obj-3-6 .tb-model}
**Model 3.6 - Traditional rotation approximation**

It has units $\mathrm{s^{-1}}$. Retaining only this component of rotation in horizontal momentum is the **traditional approximation**. For horizontal speed $U$ and vertical speed magnitude $|w|$, the neglected horizontal coupling is small relative to $|f|U$ when $(|w|/U)|\cot\phi|\ll1$. Neglecting the corresponding vertical Coriolis contribution also requires a consistent vertical momentum scaling, such as the shallow, stratified large-scale regime discussed by Vallis. It is an approximation, not a statement that the full rotation vector is vertical. On a strictly two-dimensional constrained spherical shell, the tangent Coriolis acceleration from tangent velocity is exactly $-f\hat{\mathbf{k}}\times\mathbf{u}$.
:::

::: {#obj-3-7 .tb-model}
**Model 3.7 - Local tangent-plane coordinates**

In a small neighborhood of latitude $\phi_0$, let $x=a\cos\phi_0(\lambda-\lambda_0)$ and $y=a(\phi-\phi_0)$ be local eastward and northward distances; $\lambda_0$ is a reference longitude. The local planetary-vorticity expansion follows from these coordinates.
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

::: {#obj-3-9 .tb-definition}
**Definition 3.9 - $f$-plane and $\beta$-plane**

$O(\cdot)$ denotes the scale of omitted terms. An **$f$-plane** uses constant $f_0$; a **$\beta$-plane** retains $\beta y$ but otherwise uses flat geometry. Here $\beta$ has units $\mathrm{m^{-1}\,s^{-1}}$. This expansion needs distances small compared with $a$. The sphere later retains the full sine and metric factors. A constant-$f$ homogeneous layer has no planetary-vorticity-gradient Rossby waves, although other potential-vorticity gradients can support analogous waves.
:::

::: {#obj-3-10 .tb-example}
**Example 3.10 - Coriolis deflection without work**

On an $f$-plane with no horizontal pressure gradient or friction, take $u(0)=U>0$ and $v(0)=0$. With a dot denoting a time derivative, the momentum components are $\dot u=f_0v$ and $\dot v=-f_0u$. Direct differentiation verifies $u=U\cos(f_0t)$ and $v=-U\sin(f_0t)$, with $u^2+v^2=U^2$. Thus an initially eastward velocity turns southward when $f_0>0$, while its speed stays fixed. This motion is an inertial oscillation, with period $2\pi/|f_0|$ for $f_0\ne0$.
:::

## Scaling, hydrostatic balance, and geostrophy

Small aspect ratio and small Rossby number justify useful leading balances, but neither alone derives the non-divergent BVE. [@Vallis2006, secs. 1.11, 2.7-2.8]

::: {#obj-3-11 .tb-definition}
**Definition 3.11 - Aspect ratio, Rossby number, and Reynolds number**

Choose positive representative horizontal speed $U$, horizontal length $L$, depth $H$, and advective time $L/U$. The **aspect ratio** is $H/L$. The **Rossby number** and **Reynolds number** are

[]{#law-scales}
$$
\mathrm{Ro}=\frac{U}{|f_0|L},\qquad
\mathrm{Re}=\frac{UL}{\nu}.
\tag{3.5}
$$

For $f_0\ne0$ and $\nu>0$, they compare advective acceleration with Coriolis acceleration, and advection with molecular viscosity. The inviscid limit corresponds to $\mathrm{Re}\to\infty$. Both are dimensionless. If the evolution time differs substantially from $L/U$, also compare its inverse with $|f_0|$. Large $\mathrm{Re}$ does not mean all dissipation can be omitted at unresolved small scales. Small $\mathrm{Ro}$ is not required by the full BVE; it is used for geostrophic interpretation. Formula (3.5) does not define a useful geostrophic ordering at $f_0=0$.
:::

::: {#obj-3-12 .tb-model}
**Model 3.12 - Hydrostatic balance and its scaling limits**

For incompressible large-scale flow, continuity suggests vertical speed of order $UH/L$. Vertical acceleration then scales as $U^2H/L^2$. A **hydrostatic approximation** drops this acceleration relative to the vertical pressure and gravity balance:

[]{#law-hydrostatic}
$$
\partial_zp=-\rho g,
\tag{3.6}
$$

where $z$ increases upward and $g>0$ is effective gravitational acceleration. A necessary smallness estimate is $U^2H/(gL^2)\ll1$; accurate horizontal pressure gradients can require a stronger ordering based on pressure departures and stratification, as emphasized by Vallis, sec. 2.7. Hydrostatic balance does not set vertical velocity to zero and does not remove horizontal density variation.
:::

::: {#obj-3-13 .tb-model}
**Model 3.13 - Geostrophic leading balance**

For constant reference density $\rho_0$ and $\mathrm{Ro}\ll1$, the leading horizontal balance on an $f$-plane is **geostrophy**:

[]{#law-geostrophy}
$$
f_0\hat{\mathbf{k}}\times\mathbf{u}_g=-\frac{1}{\rho_0}\nabla_hp,
\qquad
u_g=-\frac{1}{\rho_0f_0}\partial_yp,\quad
v_g=\frac{1}{\rho_0f_0}\partial_xp.
\tag{3.7}
$$

Here $\mathbf{u}_g=(u_g,v_g)$ is geostrophic velocity. Opposing pressure-gradient and Coriolis forces give flow along pressure contours, rather than direct flow toward low pressure. Defining $\psi_g=p/(\rho_0f_0)$ gives $\mathbf{u}_g=\hat{\mathbf{k}}\times\nabla_h\psi_g$. Its divergence vanishes for constant $f_0$. With latitude-dependent $f$, this pressure-based velocity is not exactly non-divergent. The BVE streamfunction below is defined kinematically, without imposing geostrophy.
:::

## Barotropic and baroclinic structure

A barotropic equation of state eliminates baroclinic vorticity production; a one-layer, depth-independent velocity is a further modeling restriction. Stochastic stirring can represent eddy input from omitted three-dimensional dynamics. [@Vallis2006, secs. 2.4, 4.2]

::: {#obj-3-14 .tb-definition}
**Definition 3.14 - Barotropic and baroclinic density-pressure structure**

A **barotropic fluid** satisfies $p=p(\rho)$, or locally $\rho=\rho(p)$ where invertible. Pressure and density gradients are parallel, so $\nabla\rho\times\nabla p=0$. **Baroclinicity** means these gradients are not parallel. A constant-density fluid also makes this cross product zero. The thermodynamic definition alone does not force every possible velocity field to be independent of height.
:::

## Chapter summary

- A rotating frame adds Coriolis acceleration and centrifugal acceleration. The latter enters effective geopotential; Coriolis does no work.
- $f=2\Omega\sin\phi$ is planetary vorticity normal to the surface; $\beta=2\Omega\cos\phi_0/a$ is its local northward gradient.
- Rossby number, Reynolds number, and aspect ratio describe distinct approximations. Hydrostatic balance is vertical; geostrophic balance is horizontal.
- Barotropy removes the density-pressure cross product; it does not by itself impose depth-independent velocity.
- The two-dimensional constant-depth BVE requires explicit restrictions beyond hydrostasy, geostrophy, or thermodynamic barotropy.

# Vorticity and circulation

Which part of fluid rotation can be transported, stretched, or generated by forces? Curl removes conservative gradient forces from momentum and exposes the vorticity mechanisms. Circulation then connects that local equation with the motion of an entire material loop.

## Local spin and integrated circulation

Vorticity is local circulation per unit area. Its magnitude is twice the local rigid-rotation rate, not the angular momentum of a parcel about the planet's axis. [@Vallis2006, sec. 4.1]

::: {#obj-4-1 .tb-definition}
**Definition 4.1 - Relative vorticity and circulation**

Define **relative vorticity** $\boldsymbol{\omega}=\nabla\times\mathbf{v}$, with units $\mathrm{s^{-1}}$. For a closed curve $C$ bounding $\Sigma$, define **circulation** $\Gamma$ by

[]{#law-circulation}
$$
\Gamma=\oint_C\mathbf{v}\cdot d\boldsymbol{\ell}
=\int_\Sigma\boldsymbol{\omega}\cdot\mathbf{n}\,dA.
\tag{4.1}
$$

Circulation has units $\mathrm{m^2\,s^{-1}}$. For a sufficiently small planar loop, its normal vorticity is $\Gamma/\delta A$. The antisymmetric part of the local velocity gradient describes rigid rotation at angular velocity $\boldsymbol{\omega}/2$; the symmetric part deforms the parcel.
:::

::: {#obj-4-2 .tb-example}
**Example 4.2 - Rigid rotation has twice the angular velocity as vorticity**

Consider solid rotation in a horizontal plane: $u=-\Omega_s y$, $v=\Omega_s x$, with rotation rate $\Omega_s$. The vertical vorticity is $\zeta=\partial_xv-\partial_yu=2\Omega_s$.
:::

::: {#obj-4-3 .tb-example}
**Example 4.3 - Straight streamlines can have vorticity**

In contrast, a shear flow $u=U(y)$, $v=0$ has $\zeta=-dU/dy$ even though its streamlines (curves everywhere tangent to instantaneous velocity) are straight. Curved trajectories and local spin are different concepts.
:::

## The vorticity budget

Vorticity changes through stretching and tilting, divergence, baroclinicity, and the curl of non-conservative forces. A scalar conservation law emerges only after these terms are controlled. [@Vallis2006, secs. 4.2, 4.4]

::: {#obj-4-4 .tb-definition}
**Definition 4.4 - Absolute vorticity**

For velocity relative to a frame rotating with constant $\boldsymbol{\Omega}$, define $\boldsymbol{\omega}_a=\boldsymbol{\omega}+2\boldsymbol{\Omega}$. It includes the relative curl and the vorticity of solid-body planetary rotation.
:::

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

::: {#obj-4-6 .tb-remark}
**Remark 4.6 - Stretching, divergence, baroclinicity, and forcing**

The first term differentiates velocity along the vorticity direction. It stretches a vortex when neighboring points separate along it, and tilts it when that separation changes direction. The second accounts for volume expansion. The third is **baroclinic production**, present when density and pressure surfaces are misaligned. The last represents friction or applied torque. For constant viscosity and homogeneous incompressible flow, molecular viscosity contributes $\nu\nabla^2\boldsymbol{\omega}$.
:::

## Kelvin's theorem and rotation

Inviscid barotropic motion under conservative body forces conserves circulation around a moving material loop. In a rotating frame the conserved quantity is absolute circulation. [@Vallis2006, sec. 4.3]

::: {#obj-4-9 .tb-result}
**Result 4.9 - Kelvin's material-circulation theorem**

For an inviscid barotropic fluid with conservative body forces, circulation around every smooth material loop in an inertial frame is constant. The same conclusion holds for a homogeneous fluid.

[]{#law-kelvin}
$$
\frac{d\Gamma}{dt}=0.\tag{4.3}
$$
:::

::: {#obj-4-10 .tb-definition}
**Definition 4.10 - Absolute circulation in a rotating frame**

For rotating velocity $\mathbf{v}$, inertial velocity is $\mathbf{v}+\boldsymbol{\Omega}\times\mathbf{r}$. Stokes' theorem gives

[]{#law-absolute-circulation}
$$
\Gamma_a
=\oint_{C(t)}(\mathbf{v}+\boldsymbol{\Omega}\times\mathbf{r})\cdot d\boldsymbol{\ell}
=\int_{\Sigma(t)}(\boldsymbol{\omega}+2\boldsymbol{\Omega})\cdot\mathbf{n}\,dA.
\tag{4.4}
$$
:::

::: {#obj-4-11 .tb-remark}
**Remark 4.11 - Area-preserving loops and the beta effect**

$\Gamma_a$ denotes absolute circulation. The factor 2 comes from the curl of solid-body rotational velocity. For a small horizontal loop on the sphere, $\Gamma_a\simeq(\zeta+f)\delta A$, where $\zeta=\hat{\mathbf{k}}\cdot\boldsymbol{\omega}$. If the loop preserves area, Kelvin's theorem implies $D(\zeta+f)/Dt=0$. A poleward-moving loop in the Northern Hemisphere encounters larger $f$ and develops smaller relative vorticity. This is the $\beta$ effect, even though planetary rotation rate is constant.
:::

## Chapter summary

- Relative vorticity $\boldsymbol{\omega}$ is curl of relative velocity; circulation $\Gamma$ is its surface integral. Local rigid spin is $\boldsymbol{\omega}/2$.
- Absolute vorticity $\boldsymbol{\omega}_a=\boldsymbol{\omega}+2\boldsymbol{\Omega}$ obeys (4.2), with stretching, divergence, baroclinic, and non-conservative-force terms.
- Kelvin's theorem conserves circulation only under its stated dynamical and material-loop assumptions. In a rotating frame, absolute circulation (4.4) is the conserved quantity.
- Normal absolute vorticity is conserved on an area-preserving spherical material patch. Relative vorticity alone generally is not.

# A shallow layer and the barotropic reduction

Why is absolute vorticity conserved in the BVE but not in every incompressible layer? A column can conserve volume while changing horizontal area and thickness. Thickness-normalized vorticity is the layer invariant; fixed depth gives the barotropic equation.

## Layer momentum and thickness conservation

A homogeneous shallow layer can still stretch vertically. Its conserved scalar includes layer thickness, which must become constant before absolute vorticity itself is materially conserved. [@Vallis2006, secs. 3.1, 3.6]

::: {#obj-5-1 .tb-model}
**Model 5.1 - Homogeneous shallow-water layer**

Consider a constant-density layer on a local rotating plane. A stationary flat bottom is at $z=0$ and a free surface at $z=h(x,y,t)>0$. The **layer thickness** is $h$ ($\mathrm{m}$). Assume hydrostatic pressure, small depth-to-horizontal-scale ratio, and horizontal velocity $\mathbf{u}(x,y,t)=(u,v)$ independent of depth to leading order. Pressure at the surface is a spatial constant $p_s$, so integration of (3.6) gives $p=p_s+\rho_0g(h-z)$ and $\nabla_hp/\rho_0=g\nabla_hh$ at fixed $z$.

Define the horizontal material derivative $D_h/Dt=\partial_t+u\partial_x+v\partial_y$. In the absence of forcing and friction, the **shallow-water equations** are

[]{#law-shallow-water}
$$
\begin{aligned}
\frac{D_hu}{Dt}-fv&=-g\partial_xh,\\
\frac{D_hv}{Dt}+fu&=-g\partial_yh,\\
\partial_th+\nabla_h\cdot(h\mathbf{u})&=0,
\quad\text{or}\quad \frac{D_hh}{Dt}=-h\nabla_h\cdot\mathbf{u}.
\end{aligned}\tag{5.1}
$$
:::

::: {#obj-5-2 .tb-remark}
**Remark 5.2 - Column conservation permits horizontal convergence**

The third equation follows by conserving the volume $h\delta A$ of each moving column. The surface is material, so its upward motion is compatible with horizontal convergence. Even though the three-dimensional fluid is incompressible, the depth-independent horizontal velocity may have nonzero divergence because thickness changes.
:::

## Potential vorticity and vortex stretching

The shallow-water **potential vorticity** is normal absolute vorticity divided by thickness. Stretching a column amplifies its absolute vorticity. [@Vallis2006, sec. 3.6.1, eqs. 3.77-3.78]

::: {#obj-5-3 .tb-definition}
**Definition 5.3 - Layer divergence and relative vorticity**

Define horizontal divergence $\delta=\partial_xu+\partial_yv$ and vertical relative vorticity $\zeta=\partial_xv-\partial_yu$.
:::

::: {#obj-5-4 .tb-result}
**Result 5.4 - Layer stretching of absolute vorticity**

For the inviscid homogeneous shallow-water equations (5.1) with $f=f(y)$ independent of time,

[]{#law-layer-vorticity}
$$
\frac{D_h(\zeta+f)}{Dt}=-(\zeta+f)\delta.
\tag{5.2}
$$
:::

::: {#obj-5-5 .tb-definition}
**Definition 5.5 - Shallow-water potential vorticity**

Define $q=(\zeta+f)/h$, with units $\mathrm{m^{-1}\,s^{-1}}$, for positive layer thickness $h$.
:::

::: {#obj-5-6 .tb-result}
**Result 5.6 - Conservation of layer potential vorticity**

Under the preceding inviscid shallow-water assumptions, $q$ is conserved along each horizontal column trajectory:

[]{#law-pv}
$$
\frac{D_hq}{Dt}=0.
\tag{5.3}
$$
:::

::: {#obj-5-7 .tb-remark}
**Remark 5.7 - Stretching, circulation, and bottom topography**

A converging column has $\delta<0$, grows thicker, and increases its absolute vorticity in the same ratio, leaving $q$ unchanged. With a stationary uneven bottom, thickness is surface elevation minus bottom elevation, so topography can affect $q$ even beneath a rigid upper boundary. That case is excluded from the constant-depth model below. This layer $q$ is not the general three-dimensional potential vorticity of a stratified compressible atmosphere.
:::

::: {#obj-5-8 .tb-example}
**Example 5.8 - A thickening column on an f-plane**

Initially let $h=H>0$ and $\zeta=0$ at constant $f=f_0$. If horizontal convergence increases thickness to $5H/4$ without forcing or friction, potential-vorticity conservation gives $(\zeta+f_0)/(5H/4)=f_0/H$. Hence $\zeta=f_0/4$. A Northern Hemisphere column becomes cyclonic (its relative vorticity has the same sign as $f_0$) despite three-dimensional incompressibility: its absolute vorticity, rather than its density, increases during the stretching.
:::

## Constant depth and the non-divergent BVE

With constant layer thickness, potential-vorticity conservation reduces to advection of absolute vorticity. Pressure remains a constraint force under a rigid lid. [@Vallis2006, secs. 3.1.3, 4.4.2; @BarotropicNotes, pp. 1-2]

::: {#obj-5-9 .tb-model}
**Model 5.9 - Rigid-lid layer of fixed depth**

Impose a rigid lid, flat bottom, and a fixed thickness $h=H$ everywhere, with $H>0$ constant. Then (5.1) gives $\nabla_h\cdot\mathbf{u}=0$. The pressure under a rigid lid adjusts to maintain that constraint; it is not the constant surface pressure of the free-surface example. It would be inconsistent to put $h=H$ directly into every free-surface pressure term in (5.1) and conclude that all horizontal pressure gradients vanish.
:::

::: {#obj-5-10 .tb-definition}
**Definition 5.10 - Normal absolute vorticity**

Let $Q=\zeta+f$ be **normal absolute vorticity** ($\mathrm{s^{-1}}$). It differs by the constant factor $H$ from the layer potential vorticity $q$. It will be the parcel invariant of the constant-depth model.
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

::: {#obj-5-12 .tb-remark}
**Remark 5.12 - Scope of the barotropic reduction**

The restrictions used are a homogeneous fluid, two-dimensional tangent velocity, no thickness variation or topographic stretching, constant planetary rotation, no non-conservative forces, and horizontal non-divergence. They remove density-pressure production, vertical shear and tilting dynamics of a stratified layer, and vortex stretching associated with thickness changes. The resulting model supports horizontal eddy dynamics and Rossby waves. It does not prognose temperature, stratification, acoustic waves, or free-surface gravity waves.
:::

::: {#obj-5-13 .tb-remark}
**Remark 5.13 - Steady planetary rotation is not a zero parcel derivative**

Because $f$ varies in space, $D_hQ/Dt=0$ means

$$
\frac{D_h\zeta}{Dt}=-\mathbf{u}\cdot\nabla_h f.
$$

Time independence gives $\partial_tf=0$, not $D_hf/Dt=0$. This distinction corrects a misleading sentence on p. 2 of the supplied notes; their subsequent BVE retains the correct planetary-advection term.
:::

## Chapter summary

- Layer thickness $h$ satisfies volume conservation (5.1). Horizontal convergence can coexist with three-dimensional incompressibility.
- Absolute vorticity obeys the stretching law (5.2). Layer potential vorticity $q=(\zeta+f)/h$ is materially conserved.
- A rigid lid, flat bottom, and fixed thickness enforce horizontal non-divergence. The pressure adjusts to impose that constraint.
- The non-divergent BVE (5.4) conserves $Q=\zeta+f$ on parcels. It is a two-dimensional dynamical model, not a complete thermodynamic atmosphere.

# The BVE on a rotating sphere

How can one scalar field determine a non-divergent velocity everywhere on the sphere? We construct the surface operators and streamfunction, state the compatibility needed for inversion, and close the vorticity equation. Its local small-amplitude limit will then predict the direction and speed of Rossby-wave phase propagation.

## Surface geometry and differential operators

Longitude and latitude are angles, so physical derivatives need radius and cosine factors. The spherical BVE cannot be obtained by relabeling Cartesian coordinates. [@ArfkenWeber2005, secs. 2.1-2.5; @BarotropicNotes, sec. 1]

::: {#obj-6-1 .tb-definition}
**Definition 6.1 - Spherical coordinates, distance, and area**

Let $S_a^2$ denote the sphere of radius $a$, with $0\leq\lambda<2\pi$ and $-\pi/2\leq\phi\leq\pi/2$. The tangent velocity is $\mathbf{u}=u\hat{\mathbf{e}}_\lambda+v\hat{\mathbf{e}}_\phi$. At fixed latitude, arc length is $a\cos\phi\,d\lambda$; meridional arc length is $a\,d\phi$. Therefore

[]{#law-metric}
$$
ds^2=a^2\cos^2\phi\,d\lambda^2+a^2d\phi^2,
\qquad dA=a^2\cos\phi\,d\phi\,d\lambda.
\tag{6.1}
$$

Here $ds$ is infinitesimal surface distance and $dA$ is physical area.
:::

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

The last operator is the **surface Laplacian**, also called the **Laplace-Beltrami operator**. Polar singularities in these coordinates are not physical singularities: fields must be smooth at the poles.
:::

## Streamfunction, vorticity inversion, and the Jacobian

A smooth non-divergent tangent field on the sphere is specified by one streamfunction, up to a constant. Recovering that streamfunction from vorticity closes the evolution. [@Vallis2006, sec. 4.2.1; @BarotropicNotes, pp. 1-2, 7-8]

::: {#obj-6-3 .tb-definition}
**Definition 6.3 - Streamfunction sign convention**

Define the **streamfunction** $\psi$ ($\mathrm{m^2\,s^{-1}}$) by

[]{#law-streamfunction}
$$
\mathbf{u}=\hat{\mathbf{k}}\times\nabla_h\psi,
\qquad u=-\frac{1}{a}\partial_\phi\psi,
\qquad v=\frac{1}{a\cos\phi}\partial_\lambda\psi.
\tag{6.3}
$$

Velocity follows contours of $\psi$, the instantaneous **streamlines**. These coincide with parcel trajectories only in steady flow.
:::

::: {#obj-6-4 .tb-result}
**Result 6.4 - Non-divergence and vorticity inversion**

Every smooth non-divergent tangent velocity on the sphere admits a global single-valued streamfunction, up to an additive constant. A smooth streamfunction defines a tangent velocity with $\nabla_h\cdot\mathbf{u}=0$ and

[]{#law-inversion}
$$
\zeta=\nabla_h^2\psi.\tag{6.4}
$$
:::

::: {#obj-6-5 .tb-result}
**Result 6.5 - Compatibility and gauge on a sphere**

For a smooth globally defined non-divergent tangent velocity, the inversion $\nabla_h^2\psi=\zeta$ requires zero spherical-mean relative vorticity. When this condition holds, a streamfunction is unique after imposing a zero-mean gauge:

[]{#law-gauge}
$$
\int_{S_a^2}\zeta\,dA=0,\qquad \int_{S_a^2}\psi\,dA=0.
\tag{6.5}
$$

The inversion is a **Poisson equation** (a Laplacian equation with a specified source). A **gauge** fixes an otherwise arbitrary constant without changing velocity.
:::

::: {#obj-6-6 .tb-definition}
**Definition 6.6 - Spherical Jacobian**

For two scalars $A,B$, define their spherical **Jacobian**

[]{#law-jacobian}
$$
J(A,B)=\frac{\partial_\lambda A\,\partial_\phi B
-\partial_\phi A\,\partial_\lambda B}{a^2\cos\phi}.
\tag{6.6}
$$

Inserting (6.3) into $\mathbf{u}\cdot\nabla_hB$ gives exactly $J(\psi,B)$. The sign convention is fixed by eastward $u$ and northward $v$; reversing the streamfunction convention would change multiple signs together.
:::

## Closed spherical equation and a sign check

The BVE is nonlinear vorticity advection coupled to a Poisson inversion. Planetary rotation contributes an exact linear longitude derivative on the sphere. [@BarotropicNotes, eq. 11; @Vallis2006, sec. 4.4.2]

::: {#obj-6-7 .tb-result}
**Result 6.7 - Closed spherical BVE**

For the inviscid, unforced, constant-depth model on a rotating sphere, with $f=2\Omega\sin\phi$ and the zero-mean inversion constraints,

[]{#law-spherical-bve}
$$
\partial_t\zeta+J(\psi,\zeta+f)=0,
\qquad \nabla_h^2\psi=\zeta.\tag{6.7}
$$

For the planetary term, $J(\psi,f)=2\Omega\,\partial_\lambda\psi/a^2$.
:::

::: {#obj-6-8 .tb-remark}
**Remark 6.8 - Units and nonlinear closure**

Every term in the vorticity equation has units $\mathrm{s^{-2}}$. Although $\psi$ appears, the nonlinearity is not a prescribed transport velocity: vorticity determines $\psi$, and $\psi$ determines the velocity advecting that same vorticity.
:::

::: {#obj-6-9 .tb-example}
**Example 6.9 - Solid rotation checks the spherical metric and sign**

As a metric and sign check, choose a zonal solid rotation relative to the planet, $u=U_s\cos\phi$, $v=0$, with speed scale $U_s$. Then

$$
\psi=-aU_s\sin\phi,\qquad \zeta=\frac{2U_s}{a}\sin\phi.
$$

Both are smooth and have zero spherical mean. All fields are independent of longitude, so both Jacobians in (6.7) vanish: this is an inviscid steady solution. Omitting the cosine term in the curl would fail this check.
:::

## Rossby waves from absolute-vorticity conservation

A meridional displacement changes planetary vorticity; compensating relative spin produces propagating Rossby waves. Their phase propagates westward relative to a resting background. [@Vallis2006, sec. 5.7]

::: {#obj-6-10 .tb-model}
**Model 6.10 - Local beta-plane BVE**

Use the local $\beta$-plane, where $u=-\partial_y\psi$, $v=\partial_x\psi$, $\zeta=\nabla_h^2\psi$, and $J(A,B)=A_xB_y-A_yB_x$. The BVE is

$$
\partial_t\nabla_h^2\psi+J(\psi,\nabla_h^2\psi)+\beta\partial_x\psi=0.
$$
:::

::: {#obj-6-11 .tb-assumption}
**Assumption 6.11 - Uniform current and small disturbance**

Let a constant mean eastward velocity be $U$, and write $\psi=-Uy+\psi'$, where $\psi'$ is a small disturbance. The prime denotes a perturbation.
:::

::: {#obj-6-12 .tb-definition}
**Definition 6.12 - Plane-wave amplitude, phase, and frequency**

Seek a mode $\psi'=\operatorname{Re}\{\Psi e^{i(k_xx+k_yy-\sigma t)}\}$, where $\Psi$ is constant complex amplitude, $k_x,k_y$ are wavenumbers, $\sigma$ angular frequency, and $\operatorname{Re}$ takes the real part. Put $K^2=k_x^2+k_y^2>0$.  The zonal phase speed is $c_x=\sigma/k_x$ for $k_x\ne0$.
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

::: {#obj-6-14 .tb-remark}
**Remark 6.14 - Phase propagation and limits**

Here $c_x$ is zonal phase speed. For $\beta>0$, its intrinsic value $c_x-U$ is negative. Phase speed describes constant-phase lines, not the velocity of a parcel or necessarily the propagation of a localized wave packet. Shorter waves have smaller intrinsic zonal phase speed in magnitude. At $\beta=0$ and no background potential-vorticity gradient, the restoring term disappears. This result is a small-amplitude local-plane limit, not a replacement for the full spherical nonlinear equation.
:::

## Chapter summary

- Sphere geometry sets the area element and all metric factors in (6.1)-(6.2). Pole smoothness replaces arbitrary polar grid values.
- The streamfunction convention (6.3) makes velocity non-divergent and gives $\zeta=\nabla_h^2\psi$. Zero-mean compatibility and a gauge are necessary for inversion.
- The spherical Jacobian is exactly non-divergent advection. The closed BVE is (6.7).
- Planetary advection is $2\Omega\partial_\lambda\psi/a^2$. The local linear limit gives the Rossby-wave dispersion relation (6.8).

# Invariants, turbulence, and eddy-driven flow

What constrains the rearrangement of vorticity after the forcing is removed? The ideal invariants and their different spectral weights constrain transfer between scales. Eddy momentum flux then explains how fluctuating motion can change a coherent mean jet.

## Conserved vorticity distributions and kinetic energy

Inviscid non-divergent advection preserves the distribution of absolute vorticity and the total kinetic energy. These are practical sign and geometry checks for any model. [@Vallis2006, secs. 3.6, 8.3; @BarotropicNotes, p. 3]

::: {#obj-7-1 .tb-assumption}
**Assumption 7.1 - Closed-sphere ideal dynamics**

All integrals in this chapter are over the closed sphere unless stated otherwise. The flow is smooth, non-divergent, inviscid, and unforced, and $Q=\zeta+f$ is conserved on parcels.
:::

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

::: {#obj-7-3 .tb-definition}
**Definition 7.3 - Casimir invariants and absolute enstrophy**

The integrals for arbitrary $G$ are often called **Casimir invariants**; here this term means conserved functionals of the advected scalar. $Z_a$ is absolute enstrophy, the integrated squared absolute vorticity divided by two. These are area-weighted integrals, not equally weighted latitude-longitude sums.
:::

::: {#obj-7-4 .tb-definition}
**Definition 7.4 - Kinetic energy and relative enstrophy**

Define integrated kinetic energy per unit constant areal mass and **relative enstrophy** by

[]{#law-energy-enstrophy}
$$
E=\frac12\int_{S_a^2}|\mathbf{u}|^2\,dA
=-\frac12\int_{S_a^2}\psi\zeta\,dA,
\qquad Z=\frac12\int_{S_a^2}\zeta^2\,dA.
\tag{7.2}
$$

The equality for $E$ uses $|\mathbf{u}|=|\nabla_h\psi|$ and integration by parts. $E$ has units $\mathrm{m^4\,s^{-2}}$ and $Z$ has units $\mathrm{m^2\,s^{-2}}$. Dividing by $4\pi a^2$ gives surface-mean quantities; multiplying by the constant areal mass $\rho_0H$ gives physical total energy.
:::

::: {#obj-7-5 .tb-result}
**Result 7.5 - Ideal energy and relative-enstrophy conservation**

For the smooth unforced non-divergent spherical BVE with $f=2\Omega\sin\phi$, both $E$ and $Z$ defined in (7.2) satisfy $\dot E=\dot Z=0$. A dot denotes the ordinary time derivative of an integral quantity.

Higher moments of relative vorticity are generally not conserved: the parcel invariant is $Q$, not $\zeta$.
:::

## Scale transfer and why two sinks are useful

Simultaneous energy and enstrophy conservation constrains nonlinear transfer between spatial scales. It motivates removing energy at large scales and enstrophy near the resolution limit, without making either transfer direction a theorem for every flow. [@Vallis2006, sec. 8.3; @BarotropicNotes, pp. 3-4]

::: {#obj-7-6 .tb-result}
**Result 7.6 - Energy and enstrophy weight a mode differently**

For a Laplacian eigenmode with $-\nabla_h^2\psi=\kappa^2\psi$, $\kappa>0$ is an inverse length. Since vorticity adds two spatial derivatives while velocity adds one, the mode contributions satisfy $Z_\kappa=\kappa^2E_\kappa$. The harmonic construction in the next chapter makes this precise on the sphere. Enstrophy thus weights short scales more strongly than energy.
:::

::: {#obj-7-7 .tb-model}
**Model 7.7 - Conservative exchange among three scales**

A simple three-scale exchange illustrates the constraint. Let $\kappa_1<\kappa_2<\kappa_3$, and suppose the middle scale loses energy $\Delta>0$, so $\delta E_2=-\Delta$. If the exchange conserves $E$ and $Z$,

$$
\delta E_1+\delta E_3=\Delta,
\qquad \kappa_1^2\delta E_1+\kappa_3^2\delta E_3=\kappa_2^2\Delta.
$$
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

::: {#obj-7-9 .tb-example}
**Example 7.9 - A transfer with unequal spectral weights**

Take $\kappa_1=\kappa_0$, $\kappa_2=2\kappa_0$, and $\kappa_3=3\kappa_0$, with $\kappa_0>0$. Equation (7.3) gives $\delta E_1=5\Delta/8$ and $\delta E_3=3\Delta/8$. Their enstrophy gains are $5\kappa_0^2\Delta/8$ and $27\kappa_0^2\Delta/8$, adding to the lost $4\kappa_0^2\Delta$. The smaller energy gain at high wavenumber carries the larger enstrophy gain. This is a constraint on an assumed exchange, not evidence that this exchange must occur.
:::

::: {#obj-7-10 .tb-remark}
**Remark 7.10 - Cascade interpretation and finite-resolution sinks**

Both receivers gain energy. This calculation alone neither proves a cascade nor says which receiver gains more for arbitrary scale spacing. In forced, approximately homogeneous two-dimensional turbulence with separated forcing and dissipation scales, the standard statistical picture is a net **inverse energy transfer** toward larger scales and a **direct enstrophy transfer** toward smaller scales. A **cascade** means sustained transfer through a range of scales, not just one interaction. Rotation, boundaries, finite domains, and anisotropic forcing can modify this picture.

At finite resolution, unresolved enstrophy transfer motivates a short-scale sink. A large-scale sink prevents accumulation of transferred energy in the largest available modes during sustained forcing. Linear drag and hyperdiffusion serve these different purposes. Their use is a closure choice, not a derivation of molecular friction from the inviscid BVE.
:::

## Eddy fluxes and mean jets

Eddies can accelerate a mean current through momentum-flux convergence even when forcing has no imposed zonal-mean component. Random forcing need not produce a random-looking time mean. [@Vallis2006, sec. 12.1; @VallisEtAl2004, sec. 2]

::: {#obj-7-11 .tb-definition}
**Definition 7.11 - Zonal means, eddies, and mean-flow conditions**

Use a local plane periodic in $x$ with zonal period $L_x$. Define the **zonal mean** $\overline{b}(y,t)=L_x^{-1}\int_0^{L_x}b(x,y,t)\,dx$ and **eddy** departure $b'=b-\overline b$. Let $U=\overline u$. Mean continuity gives $\partial_y\overline v=0$; assume zero net meridional transport, so $\overline v=0$. For the inviscid momentum equation with linear drag $-r\mathbf{u}$ and applied horizontal acceleration $\mathbf{F}$, the zonal mean obeys the following budget.
:::

::: {#obj-7-12 .tb-result}
**Result 7.12 - Eddy momentum-flux acceleration**

For horizontally non-divergent flow on the periodic plane, with time-independent $f=f(y)$, $\overline v=0$, linear drag $r\geq0$, and applied acceleration $\mathbf{F}$, the mean eastward current obeys

[]{#law-meanjet}
$$
\partial_tU=-\partial_y\overline{u'v'}-rU+\overline{F_x}.
\tag{7.4}
$$

The drag rate $r$ has units $\mathrm{s^{-1}}$; $\overline{u'v'}$ is the northward flux of eastward momentum per unit mass.
:::

::: {#obj-7-13 .tb-remark}
**Remark 7.13 - Flux convergence and spherical geometry**

Where the eddy momentum flux decreases northward, its convergence accelerates the mean eastward current. Eddies exchange momentum with the mean; they do not create net momentum through the nonlinear term in a closed periodic channel. Equation (7.4) is a planar teaching example. On the sphere, the corresponding eddy flux convergence includes $-(a\cos^2\phi)^{-1}\partial_\phi(\cos^2\phi\,\overline{u'v'})$; replacing $y$ with $a\phi$ alone misses the metric factor.
:::

::: {#obj-7-14 .tb-result}
**Result 7.14 - Rhines crossover estimate**

The competition between nonlinear transport and Rossby-wave propagation also suggests a scale [@Vallis2006, sec. 9.1.1]. For eddy speed $U_e$ and $\beta>0$, the **Rhines scale** is $L_\beta\sim\sqrt{U_e/\beta}$. Near this scale, nonlinear turnover and Rossby-wave frequencies are comparable. The symbol $\sim$ here means an order-of-magnitude balance. It suggests when wave effects can organize turbulence into anisotropic structures and jets; it does not uniquely predict jet spacing for the localized, damped spherical model.
:::

## Chapter summary

- Area integrals of functions of absolute vorticity are ideal invariants. Absolute enstrophy is quadratic in $Q$.
- Kinetic energy $E=-\tfrac12\int\psi\zeta\,dA$ and relative enstrophy $Z=\tfrac12\int\zeta^2\,dA$ are also conserved by the ideal spherical BVE.
- $Z_\kappa=\kappa^2E_\kappa$ constrains transfers. The three-scale calculation (7.3) motivates, but does not prove, dual cascade behavior.
- Eddy momentum-flux convergence accelerates a mean jet. The Rhines scale estimates competition between advection and planetary Rossby waves.

# Spherical harmonics, inversion, and dissipation

How is the velocity recovered from vorticity, and which resolved structures does dissipation remove? Laplacian eigenfunctions turn both questions into algebra on spherical harmonic coefficients. Finite spectral resolution sets the smallest retained scales.

## Harmonics as Laplacian eigenfunctions

Spherical harmonics diagonalize the surface Laplacian. They make streamfunction inversion and scale-selective damping algebraic operations. [@ArfkenWeber2005, secs. 9.3, 12.3-12.6; @BarotropicNotes, sec. 3]

::: {#obj-8-1 .tb-definition}
**Definition 8.1 - Spherical harmonic degree and order**

Define solid angle $d\omega=dA/a^2=\cos\phi\,d\phi\,d\lambda$; the lower-case $\omega$ in this measure is not the vorticity vector. A **spherical harmonic** $Y_\ell^m$ is a smooth angular function satisfying

[]{#law-harmonic-eigenvalue}
$$
\nabla_h^2Y_\ell^m=-\kappa_\ell^2Y_\ell^m,
\qquad \kappa_\ell^2=\frac{\ell(\ell+1)}{a^2},
\quad \ell=0,1,\ldots,\quad -\ell\leq m\leq\ell.
\tag{8.1}
$$ The integers $\ell$ and $m$ are respectively degree (total wavenumber) and order (zonal wavenumber).
:::

::: {#obj-8-3 .tb-definition .keep-first-display}
**Definition 8.3 - Orthonormal harmonics and phase convention**

Let $\mu=\sin\phi\in[-1,1]$. For integers $\ell\geq0$ and $0\leq m\leq\ell$, define

$$
\begin{aligned}
P_\ell(\mu)&=\frac{1}{2^\ell\ell!}\frac{d^\ell}{d\mu^\ell}(\mu^2-1)^\ell,\\
P_\ell^m(\mu)&=(-1)^m(1-\mu^2)^{m/2}\frac{d^mP_\ell}{d\mu^m},\\
Y_\ell^m&=\left[\frac{2\ell+1}{4\pi}\frac{(\ell-m)!}{(\ell+m)!}\right]^{1/2}
P_\ell^m(\sin\phi)e^{im\lambda}.
\end{aligned}
$$

Here $n!$ denotes the product of integers from 1 to $n$, with $0!=1$. Negative orders are defined by $Y_\ell^{-m}=(-1)^m\overline{Y_\ell^m}$; an overbar on a complex quantity means complex conjugation, whereas an overbar on a flow field in Chapter 7 meant zonal averaging. These formulas fix the orthonormal, Condon-Shortley phase convention.
:::

::: {#obj-8-4 .tb-result}
**Result 8.4 - Orthogonality and harmonic expansion**

In this normalization, the smooth harmonics form an orthonormal complete basis for square-integrable angular fields. In particular,

[]{#law-harmonic-expansion}
$$
\begin{aligned}
\int Y_\ell^m\overline{Y_{\ell'}^{m'}}\,d\omega&=\delta_{\ell\ell'}\delta_{mm'},\\
\zeta&=\sum_{\ell=0}^{\infty}\sum_{m=-\ell}^{\ell}\widehat\zeta_\ell^mY_\ell^m,
\qquad \widehat\zeta_\ell^m=\int\zeta\overline{Y_\ell^m}\,d\omega.
\end{aligned}\tag{8.2}
$$ Here square integrability means $\int|\zeta|^2d\omega<\infty$; completeness means finite harmonic sums approximate every such field with arbitrarily small integrated squared error. The orthogonality and completeness theorem, including the normalization integrals, is the mathematical basis used from Arfken and Weber, secs. 12.3-12.6; it is not an additional fluid approximation.
:::

::: {#obj-8-5 .tb-remark}
**Remark 8.5 - Reality and source normalization conventions**

The Kronecker deltas are 1 when their indices agree and 0 otherwise. A real field requires $\widehat\zeta_\ell^{-m}=(-1)^m\overline{\widehat\zeta_\ell^m}$. The supplied barotropic notes use a different normalization and phase pairing (their eqs. 15-17). Their coefficient values and conjugacy rule must be interpreted in their own convention; the physical field and eigenvalues are unchanged. In particular, the notes' constant harmonic is $1/\sqrt2$, whereas (8.2) uses $1/\sqrt{4\pi}$.
:::

## Inversion and the spectral energy weights

Nonconstant vorticity modes determine streamfunction modes uniquely. The constant mode cannot be inverted and must be absent from relative vorticity. [@BarotropicNotes, pp. 1, 7-8; @ArfkenWeber2005, secs. 10.4-10.5]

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

::: {#obj-8-7 .tb-remark}
**Remark 8.7 - Compatibility is different from gauge freedom**

The last equality fixes the gauge, while the preceding zero is a compatibility condition. They are logically different. A constant added to $\psi$ changes no velocity. A constant added to relative vorticity cannot be the curl of a smooth globally defined tangent flow on the sphere.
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

::: {#obj-8-9 .tb-definition}
**Definition 8.9 - Degree spectra and inverse-wavenumber length**

Define $E_\ell,Z_\ell$ by the corresponding sums over $m$ at fixed $\ell$. Then $Z_\ell=\kappa_\ell^2E_\ell$, as used in (7.3). Larger $\ell$ means smaller horizontal structure; $a/\sqrt{\ell(\ell+1)}$ is an inverse-wavenumber length, not a unique wavelength or grid spacing.
:::

::: {#obj-8-10 .tb-example}
**Example 8.10 - Inverting a single real mode**

Let the only nonzero vorticity coefficient be $\widehat\zeta_2^0=A_\zeta$, where $A_\zeta\ne0$ is real and has units $\mathrm{s^{-1}}$. Then $\widehat\psi_2^0=-a^2A_\zeta/6$, $E=a^4A_\zeta^2/12$, and $Z=a^2A_\zeta^2/2$. Their ratio is $Z/E=6/a^2=\kappa_2^2$, checking the inversion sign, radius factors, and spectral weights together.
:::

## Finite spectral resolution

A finite harmonic expansion restricts the represented scales. [@BarotropicNotes, pp. 4-8]

::: {#obj-8-11 .tb-model}
**Model 8.11 - Triangular spectral projection**

**Triangular truncation** at degree $N$ retains $0\leq\ell\leq N$ and all $|m|\leq\ell$, denoted T$N$. The orthogonal projection $\mathcal{P}_N$ retains these modes and discards the rest. Nonlinear products and localized forcing can contain discarded modes, so projection is part of a finite-resolution model.
:::

## Drag, hyperdiffusion, and their signs

Dissipation should damp every retained nonconstant mode. Writing it with the nonnegative operator $-\nabla_h^2$ makes this sign transparent. [@BarotropicNotes, eq. 12 and pp. 3-4, 11]

::: {#obj-8-14 .tb-model}
**Model 8.14 - Linear drag and hyperdiffusive closure**

Let $r\geq0$ be a linear drag rate, $p$ a positive integer diffusion order, and $\nu_p\geq0$ a hyperdiffusion coefficient ($\mathrm{m^{2p}\,s^{-1}}$). Define the vorticity dissipation operator

[]{#law-dissipation}
$$
\mathcal{D}(\zeta)=-r\zeta-\nu_p(-\nabla_h^2)^p\zeta.
\tag{8.6}
$$

For $p=1$, the second term is ordinary diffusion $+\nu_1\nabla_h^2\zeta$. For $p=2$, it is $-\nu_2\nabla_h^4\zeta$, called biharmonic diffusion. Its origin here is a small-scale model closure; it is not an exact substitute for unresolved three-dimensional turbulence. On each mode,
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

::: {#obj-8-16 .tb-remark}
**Remark 8.16 - Decay times and resolution-dependent coefficients**

A pure damped mode decays as $e^{-\gamma_\ell t}$, and its squared amplitude decays as $e^{-2\gamma_\ell t}$. Both energy and relative enstrophy decrease under this operator. Increasing $p$ concentrates damping near the high-degree end. An alternative specifies a cutoff damping rate $\gamma_*>0$ and sets $\nu_p=\gamma_*/\kappa_N^{2p}$, so the hyperdiffusive damping rate is $\gamma_*[\ell(\ell+1)/(N(N+1))]^p$. A cutoff damping rate has units $\mathrm{s^{-1}}$ and must not be confused with the dimensional $\nu_p$.
:::

::: {#obj-8-17 .tb-example}
**Example 8.17 - A cutoff rate is not a dimensional diffusivity**

With no drag and $p=2$, choose the cutoff-rate form $\nu_2=\gamma_*/\kappa_N^4$. A mode for which $\kappa_\ell^2=\kappa_N^2/2$ has rate $\gamma_*/4$, so its amplitude e-folding time is $4/\gamma_*$ rather than $1/\gamma_*$. The rate $\gamma_*$ has units $\mathrm{s^{-1}}$, while $\nu_2$ has units $\mathrm{m^4\,s^{-1}}$.
:::

## Chapter summary

- Harmonics $Y_\ell^m$ are smooth Laplacian eigenfunctions with eigenvalues $-\ell(\ell+1)/a^2$. Normalization and phase conventions affect coefficients.
- Inversion is division by those eigenvalues for $\ell\geq1$. The zero vorticity mode is excluded; the zero streamfunction mode is a gauge.
- Spectral energy gives more weight to large spatial scales than enstrophy. Their exact weights are (8.4).
- T$N$ truncation retains harmonic degrees through $N$; projection discards finer structure.
- Linear drag and hyperdiffusion give nonnegative modal damping rates (8.7). Their coefficients have different units and scale dependence.

# Stochastic stirring and the closed forced model

What must be specified before a random vorticity tendency becomes a closed physical model? The forcing law specifies variance, memory, and spatial covariance after localization. The final energy budget will show why a forcing amplitude is neither an energy-input rate nor a complete dynamical state.

## What a random forcing specifies

Stochastic stirring is a statistical model for omitted eddy input, not a new conservation law. Its distribution, covariance, spatial structure, and memory must be specified separately. [@VallisEtAl2004, sec. 3 and appendix; @ArfkenWeber2005, secs. 19.1-19.2]

::: {#obj-9-1 .tb-model}
**Model 9.1 - Stochastically stirred and damped spherical BVE**

Let $S(\lambda,\phi,t)$ be an additive vorticity tendency, with units $\mathrm{s^{-2}}$. The **stochastically stirred, damped BVE** is

[]{#law-forced-bve}
$$
\begin{aligned}
\partial_t\zeta+J(\psi,\zeta+2\Omega\sin\phi)
&=S-r\zeta-\nu_p(-\nabla_h^2)^p\zeta,\\
\nabla_h^2\psi&=\zeta,\qquad \int\zeta\,dA=\int\psi\,dA=0.
\end{aligned}\tag{9.1}
$$

Initial vorticity, compatible forcing, the radius and rotation rate, drag and diffusion parameters, and a law for $S$ complete the model. Spatial smoothness and zero global-mean relative vorticity remain necessary. In particular, $\int S\,dA=0$ prevents the forcing from driving a noninvertible constant vorticity mode. A curl of a smooth globally defined horizontal force automatically has this property; a directly prescribed scalar forcing must enforce it.
:::

::: {#obj-9-2 .tb-definition}
**Definition 9.2 - Random variables and ensemble moments**

A **random variable** takes values according to a specified probability law. $\mathbb{E}[X]$ denotes its ensemble mean, averaging over possible realizations. For real $X,Y$, define

$$
\operatorname{Var}(X)=\mathbb{E}[(X-\mathbb{E}X)^2],\qquad
\operatorname{Cov}(X,Y)=\mathbb{E}[(X-\mathbb{E}X)(Y-\mathbb{E}Y)].
$$
:::

::: {#obj-9-3 .tb-definition}
**Definition 9.3 - Stationarity, independence, and correlation time**

The square root of variance is standard deviation. Independence implies zero covariance when moments exist, but zero covariance does not generally imply independence. A realization is one sampled forcing history. A **stationary** process has statistics unchanged by shifting all times together; second-order stationarity requires only constant mean and covariance that depends on time lag. The **autocorrelation** is covariance divided by variance for a nonzero-variance stationary scalar process. A finite correlation time describes memory in the imposed forcing, not necessarily the memory of the fluid response.
:::

## A finite-memory recurrence and its variance

An autoregressive recurrence produces exponentially decaying time correlations. The innovation amplitude must include $\sqrt{1-\alpha^2}$ to keep the stationary variance fixed as the time step changes. [@VallisEtAl2004, appendix, eqs. A.6-A.8]

::: {#obj-9-4 .tb-model}
**Model 9.4 - Finite-memory AR(1) forcing component**

Assume the initial state has finite second moment, $\mathbb{E}[(s^0)^2]<\infty$. Consider one real forcing component $s^n$ at times $t_n=n\Delta t$, with time step $\Delta t>0$. Let $\tau>0$ be the desired memory time, $\sigma_s$ a specified stationary standard deviation, and $\xi^n$ independent identically distributed random variables, independent of the past, with mean zero and variance one. Define

[]{#law-ar1}
$$
s^{n+1}=\alpha s^n+\sigma_s\sqrt{1-\alpha^2}\,\xi^n,
\qquad \alpha=e^{-\Delta t/\tau}.
\tag{9.2}
$$

This is an **autoregressive process of order one**, abbreviated AR(1): the next value uses only the previous value and a fresh **innovation** $\xi^n$. The coefficient $\alpha$ is dimensionless and between zero and one. Here $s^n$ and $\sigma_s$ have units $\mathrm{s^{-2}}$, while $\xi^n$ is dimensionless.
:::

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

::: {#obj-9-6 .tb-remark}
**Remark 9.6 - E-folding time and forcing spinup**

The nonnegative integer $k$ counts lag steps; the absolute value extends the covariance symmetrically to negative lag. The exponential correlation has value $e^{-1}$ at lag $\tau$: $\tau$ is an **e-folding time**. Starting at $s^0=0$ produces a forcing spinup in its variance. For Gaussian innovations, drawing $s^0$ from the Gaussian law with mean zero and variance $\sigma_s^2$ gives stationary forcing immediately. A uniform-innovation recurrence has a different stationary distribution; matching initial variance alone does not make its full distribution stationary.
:::

## Gaussian OU forcing and bounded innovations

Gaussian innovations make (9.2) an exact sample of an Ornstein-Uhlenbeck process. Bounded uniform innovations can preserve the same mean and covariance while changing higher statistics. [@VallisEtAl2004, appendix; @ArfkenWeber2005, secs. 19.2, 19.5]

::: {#obj-9-8 .tb-definition}
**Definition 9.8 - Gaussian law, Wiener increments, and OU forcing**

A Gaussian or normal law with mean zero and variance one has density $(2\pi)^{-1/2}e^{-x^2/2}$. A **Wiener process** $W_t$ has independent Gaussian increments with mean zero and variance equal to elapsed time. It has units $\mathrm{s^{1/2}}$ when $t$ is dimensional. Define the **Ornstein-Uhlenbeck (OU) process** through

[]{#law-ou}
$$
ds=-\frac{s}{\tau}\,dt+\sigma_s\sqrt{\frac{2}{\tau}}\,dW_t.
\tag{9.4}
$$

This notation is interpreted through a stochastic integral, not an ordinary time derivative of $W_t$. For a deterministic integrand, it is the mean-square limit of sums of that integrand times Wiener increments.
:::

::: {#obj-9-9 .tb-result}
**Result 9.9 - Exact sampled OU recurrence**

For the OU process (9.4), the update over $\Delta t$ is exactly (9.2) with independent standard Gaussian innovations. Its innovation conditional on the old state has mean zero and variance $\sigma_s^2(1-e^{-2\Delta t/\tau})$.
:::

::: {#obj-9-10 .tb-example}
**Example 9.10 - Uniform innovations have a different variance**

For a uniformly distributed $\eta$ on $[-1,1]$, its density is $1/2$ there and zero elsewhere. Direct integration gives $\mathbb{E}\eta=0$, $\mathbb{E}\eta^2=\tfrac12\int_{-1}^{1}x^2dx=1/3$. Thus $\xi=\sqrt3\eta$ has unit variance. If the recurrence instead uses $A\sqrt{1-\alpha^2}\eta^n$, its stationary variance is $A^2/3$, not $A^2$. For independent real and imaginary components of a complex innovation, each uniform on $[-1,1]$, the pre-localization stationary mean square complex amplitude is $2A^2/3$. That statement concerns coefficient components, not the variance at a physical grid point after transforms and localization.
:::

::: {#obj-9-11 .tb-remark}
**Remark 9.11 - White noise and the short-memory limit**

Ideal temporal **white noise** is the formal derivative $dW_t/dt$: it has no ordinary pointwise value and is defined by its time integrals, which are independent Wiener increments over disjoint intervals. Its intensity specifies increment variance per unit time. Small $\tau/\Delta t$ makes successive sampled forcing values nearly independent. That does **not** by itself define a finite-strength continuous white-noise forcing in the BVE. At fixed $\sigma_s^2$, OU covariance is $\sigma_s^2e^{-|t|/\tau}$, whose integral over all lags is $2\sigma_s^2\tau\to0$ as $\tau\to0$. Holding white-noise intensity fixed would require scaling $\sigma_s^2\tau$ to a nonzero constant. The distinction matters when comparing forcing amplitudes across correlation times.
:::

## Spatial masks, localization, and covariance

Spectral selection sets initial forcing scales, while multiplication by a spatial envelope localizes forcing and mixes those scales. Removing the global mean preserves vorticity invertibility. [@VallisEtAl2004, sec. 3; @BarotropicNotes, sec. 3]

::: {#obj-9-12 .tb-definition}
**Definition 9.12 - Finite-dimensional spatial forcing map**

Let $\mathbf{b}^n$ be a real vector collecting independent random coefficient components at step $n$, with zero mean and covariance matrix $\mathbf{C}_b=\mathbb{E}[\mathbf{b}^n(\mathbf{b}^n)^T]$. The superscript $T$ denotes matrix transpose. Complex coefficients can always be represented by their real and imaginary components in this vector. Let $\mathcal{M}$ select a prescribed band of harmonic modes, $\mathcal{T}$ synthesize a grid field from coefficients, and $L(\lambda,\phi)$ be a fixed dimensionless envelope. Let $\mathcal{P}_0$ remove the spherical mean. Let $\mathcal{A}$ analyze a grid field back into a real vector of retained spectral coefficient components. The combined linear map $\mathcal{L}$ therefore produces a coefficient-vector innovation proportional to

$$
\mathcal{L}\mathbf{b}^n
=\mathcal{A}\mathcal{P}_0\mathcal{P}_N\big[L\,\mathcal{T}\mathcal{M}\mathbf{b}^n\big].
$$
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

::: {#obj-9-14 .tb-model}
**Model 9.14 - Latitude localization and longitude enhancement**

A Gaussian-shaped envelope in latitude and a localized enhancement in longitude can be written

$$
L(\lambda,\phi)=\exp\left[-\frac{(\phi-\phi_c)^2}{2w_\phi^2}\right]
\left\{1+B\exp\left[-\frac{d_{2\pi}(\lambda-\lambda_c)^2}{2w_\lambda^2}\right]\right\}.
$$

The centers are $\phi_c,\lambda_c$, the positive angular widths are $w_\phi,w_\lambda$, $B$ controls the longitudinal enhancement, and $d_{2\pi}$ wraps an angular difference into $[-\pi,\pi]$. All angles in this expression must use the same units. $B=0$ is zonally uniform in its envelope; it is not globally uniform because latitude dependence remains.
:::

::: {#obj-9-15 .tb-remark}
**Remark 9.15 - Localization changes the final mode content**

Multiplication by $L$ convolves harmonic coefficients, so the final forcing is not confined to the initially selected band. Nor does excluding initial $m=0$ coefficients guarantee a final zero zonal-mean component after a longitude-dependent envelope. Removing $\ell=0$ enforces zero *global* mean, a different condition. A sharply or imperfectly smooth envelope also adds high-degree content; finite spectral projection defines what the numerical model actually retains.
:::

::: {#obj-9-16 .tb-example}
**Example 9.16 - Multiplication creates modes outside the forcing mask**

On a fixed latitude circle, for a longitude Fourier mode $\cos(m\lambda)$ with positive integer $m$, choose the illustrative envelope $1+B\cos(m\lambda)$, with $|B|\leq1$. Their product is $\cos(m\lambda)+B/2+(B/2)\cos(2m\lambda)$. Thus a field with no zonal mean can acquire a constant term and a doubled wavenumber through multiplication alone. The Gaussian envelope above has a different spectrum, but the same product mechanism. Projection and global-mean removal must therefore be specified after localization.
:::

## Forced budgets, stationarity, and state information

The stirring enters energy and enstrophy through correlations with the flow. Its amplitude is not an energy-input rate. Finite-memory forcing also carries information beyond the instantaneous vorticity field. [@VallisEtAl2004, secs. 2-3 and appendix; @Vallis2006, sec. 8.3]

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

Energy input is $-\int\psi S\,dA$, a flow-forcing correlation, not the coefficient amplitude $A$. Even if $\mathbb{E}S=0$, that correlation can be nonzero; instantaneous input need not be positive.
:::

::: {#obj-9-18 .tb-definition}
**Definition 9.18 - Statistical steady state**

A **statistical steady state** has time-independent statistics after transient adjustment, even while individual fields continue evolving. If such a state exists with finite moments, ensemble averaging (9.6) balances mean forcing input against mean dissipation. These identities do not prove existence, uniqueness, or an adequate spinup duration.
:::

::: {#obj-9-19 .tb-definition}
**Definition 9.19 - Markov state with finite-memory stirring**

A process is **Markov** when its future probability law, conditional on its present state, does not need earlier states. The pair $(\zeta,\mathbf{s})$, together with fixed parameters, provides the physical state for a finite-memory stirring model; a time-discrete integrator may additionally need previous time levels. Vorticity alone generally does not: two equal vorticity fields accompanied by different stirring states have different immediate tendencies. Thus even perfect observations of $\zeta(t)$ alone need not specify a unique deterministic $\zeta(t+\Delta t)$. This is a consequence of the forcing model, separate from numerical error or chaotic sensitivity.
:::

## Chapter summary

- The closed forced BVE is (9.1), with zero-mean vorticity, a streamfunction gauge, and a specified stirring law. The forcing units are vorticity per time.
- The AR(1) process (9.2) has stationary covariance (9.3). Its innovation normalization fixes variance as the time step changes.
- Gaussian innovations give exact OU samples. Uniform innovations have different higher moments and require explicit variance normalization.
- Spectral masks, localization, transform normalization, and global-mean removal determine the final forcing covariance (9.5).
- Energy and enstrophy budgets (9.6) involve flow-forcing correlations. Budget balance does not establish stationarity. Finite-memory stirring is part of the dynamical state.

# Notation and source guide {.unnumbered}

## Core notation {.unnumbered}

The same conventions apply throughout; source-specific alternatives require conversion.

| Symbol | Meaning and units |
|:---|:---|
| $t,\Delta t$ | Time and time step, $\mathrm{s}$ |
| $\mathbf{x},\mathbf{v}$ | Three-dimensional position, $\mathrm{m}$, and velocity, $\mathrm{m\,s^{-1}}$ |
| $\mathbf{u},u,v$ | Tangent velocity and its eastward and northward components, $\mathrm{m\,s^{-1}}$ |
| $\rho,p,\Phi$ | Density, $\mathrm{kg\,m^{-3}}$; pressure, $\mathrm{Pa}$; effective geopotential, $\mathrm{m^2\,s^{-2}}$ |
| $\boldsymbol{\Omega},f,\beta$ | Rotation vector, $\mathrm{s^{-1}}$; normal planetary vorticity, $\mathrm{s^{-1}}$; its local northward gradient, $\mathrm{m^{-1}\,s^{-1}}$ |
| $a,\lambda,\phi$ | Radius, $\mathrm{m}$; longitude and latitude, radians |
| $h,H$ | Layer thickness and fixed reference thickness, $\mathrm{m}$ |
| $\boldsymbol{\omega},\boldsymbol{\omega}_a$ | Relative and absolute vorticity vectors, $\mathrm{s^{-1}}$ |
| $\zeta,Q,q$ | Normal relative vorticity; normal absolute vorticity, both $\mathrm{s^{-1}}$; layer PV $Q/h$, $\mathrm{m^{-1}\,s^{-1}}$ |
| $\psi,J$ | Streamfunction, $\mathrm{m^2\,s^{-1}}$; spherical Jacobian (6.6) |
| $\ell,m,N$ | Harmonic degree, order, and truncation degree; dimensionless integers |
| $\kappa_\ell$ | Inverse-length wavenumber $\sqrt{\ell(\ell+1)}/a$, $\mathrm{m^{-1}}$ |
| $r,\nu_p,p$ | Drag rate, $\mathrm{s^{-1}}$; hyperdiffusivity, $\mathrm{m^{2p}\,s^{-1}}$; diffusion order (the symbol $p$ also denotes pressure outside diffusion formulas) |
| $S,A,\tau,\alpha$ | Vorticity forcing and its coefficient amplitude, $\mathrm{s^{-2}}$; correlation time, $\mathrm{s}$; AR persistence, dimensionless |
| $E,Z,Z_a$ | Area-integrated kinetic energy, relative enstrophy, and absolute enstrophy as in (7.1)-(7.2) |

## Source locations and limits {.unnumbered}

Section citations use the following source locations.

| Material | Primary source locations |
|:---|:---|
| Derivatives, operators, integral theorems | Arfken and Weber, secs. 1.6-1.12, 2.1-2.5 |
| Continuity, forces, incompressibility, energy | Vallis, secs. 1.1-1.4, 1.9-1.11 |
| Rotation, scaling, hydrostasy, geostrophy | Vallis, secs. 2.1-2.4, 2.7-2.9 |
| Layer thickness and potential vorticity | Vallis, secs. 3.1 and 3.6 |
| Vorticity, circulation, barotropic limit | Vallis, secs. 4.1-4.4; barotropic notes, pp. 1-3 |
| Rossby waves and turbulent transfer | Vallis, secs. 5.7, 8.3, 12.1 |
| Harmonics, inversion, transform model | Arfken and Weber, secs. 12.3-12.6; barotropic notes, pp. 4-8 |
| Hyperdiffusion | Barotropic notes, pp. 3-4, 11 |
| Random variables and normal law | Arfken and Weber, secs. 19.1-19.2, 19.5 |
| Finite-memory stirring and OU distinction | Vallis et al. (2004), sec. 3 and appendix, pp. 279-280 |

# References {.unnumbered}

::: {#refs}
:::
