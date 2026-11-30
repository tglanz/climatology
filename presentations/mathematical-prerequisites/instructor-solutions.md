# Mathematical prerequisites - instructor solutions

This instructor edition contains proofs, derivations, exercises with checked solutions, and supplementary background. It accompanies the concise BVE and spherical-analysis student text. Original identifiers are preserved; the supplementary material supplies statements removed from the shorter edition. References use the shared `book/references.bib`.

# Proofs and derivations

## Chapter 1

::: {.tb-proof}
**Proof of Result 1.3**

Separate the even and odd terms of the exponential series. The even terms sum to $\cos\alpha$, and the odd terms sum to $i\sin\alpha$. Conjugating changes $i$ to $-i$; multiplying the two conjugate exponentials gives $e^{i\alpha}e^{-i\alpha}=1$. $\square$
:::


::: {.tb-proof}
**Proof of Result 1.11**

Use the adjoint identity to compare the scalar with its conjugate. For $A\mathbf v=\lambda\mathbf v$ and $\mathbf v\ne0$,

$$
\lambda\|\mathbf v\|^2
=\langle A\mathbf v,\mathbf v\rangle
=\langle\mathbf v,A\mathbf v\rangle
=\overline\lambda\|\mathbf v\|^2.
\tag{1.3}
$$

Thus $\lambda$ is real. Applying the same identity to eigenvectors with eigenvalues $\lambda$ and $\eta$ gives $(\lambda-\eta)\langle\mathbf v,\mathbf w\rangle=0$; distinct eigenvalues have orthogonal eigenvectors. $\square$
:::


::: {.tb-proof}
**Proof of Result 1.14**

The residual $\mathbf u-P\mathbf u$ is orthogonal to each $\mathbf e_j$, hence to $P\mathbf u-\mathbf v$. Expand the squared norm of their sum; both cross terms vanish. This proves (1.4), and its second term is nonnegative. $\square$
:::


::: {.tb-proof}
**Proof of Result 1.16**

Subtract the equations to get $\delta\mathbf u=A^{-1}\delta\mathbf b$. The induced norm gives $\|\delta\mathbf u\|\le\|A^{-1}\|\|\delta\mathbf b\|$ and $\|\mathbf b\|\le\|A\|\|\mathbf u\|$. Combine these bounds and divide by the nonzero norms. $\square$
:::



## Chapter 2

::: {.tb-proof}
**Proof of Result 2.6**

For the integration-by-parts identity, integrate the product rule $(fg)\prime=f\prime g+fg\prime$ over $[a,b]$ and use the fundamental theorem on the left. Rearrange the resulting equality. This proves the second assertion; the first is the quoted fundamental theorem. $\square$
:::


::: {.tb-proof}
**Proof of Result 2.9**

Differentiate $q(\mathbf X(t),t)$ by the multivariable chain rule: the spatial contribution is $\sum_j(\partial_jq)X_j\prime$. Substitute $X_j\prime=u_j$ and collect the dot product. $\square$
:::


::: {.tb-proof}
**Proof of Result 2.13**

Expand the product derivative componentwise. In the curl of a gradient, the terms $\partial_j\partial_kq$ cancel in antisymmetric pairs. The divergence of a curl cancels the same way. For the double curl, contraction of the two permutation symbols leaves $\partial_i\sum_j\partial_jF_j-\sum_j\partial_j^2F_i$. $\square$
:::


::: {.tb-proof}
**Proof of Result 2.18**

The determinant is the Jacobian factor: a small coordinate box maps to a parallelepiped spanned by $\partial_{q_i}\mathbf X\,dq_i$. $\square$
:::


::: {.tb-proof}
**Proof of Result 2.20**

Apply the divergence theorem to $\mathbf F=f\nabla g$. The product rule gives $\nabla\cdot(f\nabla g)=\nabla f\cdot\nabla g+f\Delta g$; rearrange the integrated identity. $\square$
:::


::: {.tb-proof}
**Proof of Result 2.24**

The implication uses (2.6) and the fact that the integral of a continuous function over every small volume vanishes only if that function is zero. $\square$
:::


::: {.tb-proof}
**Proof of Result 2.26**

Use $\nabla\cdot(q\mathbf u)=\mathbf u\cdot\nabla q+q\nabla\cdot\mathbf u$ and constant $\kappa$, so $\nabla\cdot(\kappa\nabla q)=\kappa\Delta q$. $\square$
:::



## Chapter 3

::: {.tb-proof}
**Proof of Result 3.3**

Differentiate (3.1) in $r,\theta,\lambda$. The resulting vectors are perpendicular and have lengths $1,r,r\sin\theta$. Their squared lengths give the distance formula; their product gives the positive volume factor. $\square$
:::


::: {.tb-proof}
**Proof of Result 3.5**

The last equality reverses the $\mu$ bounds to absorb $d\mu=-\sin\theta\,d\theta$. The integration uses positive area measure. $\square$
:::


::: {.tb-proof}
**Proof of Result 3.8**

The gradient follows by matching $dq$ to the physical line element. For flux and circulation use the same small spherical patch:

For the divergence formula, consider a small patch with sides $R\,d\theta$ and $R\sin\theta\,d\lambda$. The difference of meridional fluxes through its latitude edges is $R\partial_\theta(\sin\theta F_\theta)d\theta d\lambda$; the longitude edges contribute $R\partial_\lambda F_\lambda d\theta d\lambda$. Divide by patch area. Applying Stokes' theorem to the same patch yields the curl formula, with counterclockwise orientation viewed from outside. $\square$
:::


::: {.tb-proof}
**Proof of Result 3.10**

Substitute the gradient components from (3.4) into its divergence formula. Then use $\partial_\theta=-\sin\theta\,\partial_\mu$ and $\cos\varphi=\sin\theta$ to obtain the two coordinate forms. $\square$
:::


::: {.tb-proof}
**Proof of Result 3.14**

To check divergence, substitute the first two expressions into $[\partial_\lambda u+\partial_\varphi(v\cos\varphi)]/(R\cos\varphi)$; the mixed partials cancel. Substituting into the radial curl yields (3.6). $\square$
:::


::: {.tb-proof}
**Proof of Result 3.16**

Integrate the surface divergence of $f\nabla_sg$ over the closed sphere. There is no external boundary, so its integral is zero. Expand the product divergence and rearrange. Set $f=1$ for the second identity. $\square$
:::



## Chapter 4

::: {.tb-proof}
**Proof of Result 4.3**

When $g\ne0$, set $a=\langle f,g\rangle/\|g\|_2^2$ and expand $0\le\|f-ag\|_2^2=\|f\|_2^2-|\langle f,g\rangle|^2/\|g\|_2^2$. If $g=0$, the inequality is immediate. $\square$
:::


::: {.tb-proof}
**Proof of Result 4.5**

The pointwise bound $|f_n-f|^2\le\sup_D|f_n-f|^2$ integrates to $\|f_n-f\|_2^2\le\nu(D)\sup_D|f_n-f|^2$, whose right side tends to zero. $\square$
:::


::: {.tb-proof}
**Proof of Result 4.10**

Expand the squared norm and use $\langle e_j,e_k\rangle=\delta_{jk}$; the cross terms reduce to the retained coefficient sum. Nonnegativity gives Bessel's inequality. For a complete system the closed span is the whole space, so projections approach $f$ and the remainder tends to zero, yielding Parseval. The same orthogonal-remainder argument as (1.4) gives least-squares optimality. $\square$
:::



## Chapter 5

::: {.tb-proof}
**Proof of Result 5.2**

The strategic choice $I\prime=\gamma I$ turns the left side into a product derivative: $(Ia)\prime=I(a\prime+\gamma a)=Ib$. Integrate from zero to $t$ and use $I(0)=1$. The same calculation for the difference of two solutions gives zero, proving uniqueness. $\square$
:::


::: {.tb-proof}
**Proof of Result 5.4**

The matrix power series converges on finite time intervals and can be differentiated termwise there. Its derivative is $Ae^{tA}$, and $e^{0A}=I$, verifying both the equation and initial value. $\square$
:::


::: {.tb-proof}
**Proof of Result 5.8**

Integrate the term $-(pf\prime)\prime\overline g$ once and subtract the expression with the derivative transferred to $g$. The $q$ terms cancel. At either endpoint the real boundary relation makes $f\overline{g\prime}-f\prime\overline g=0$. For matching periodic $y,py\prime$, the two endpoint values cancel instead. $\square$
:::


::: {.tb-proof}
**Proof of Result 5.10**

Apply (5.3) to the eigenfunctions and substitute $\mathcal Ly_j=\lambda_jy_j$. With the same eigenfunction in both slots the eigenvalue equals its conjugate. With two real eigenvalues, subtracting gives (5.4). $\square$
:::


::: {.tb-proof}
**Proof of Result 5.14**

Seek a product $u=X(x)T(t)$. Dividing $XT'=\kappa X''T$ by $\kappa XT$ where nonzero yields $T'/(\kappa T)=X''/X=-\lambda$, because one side depends only on time and the other only on space. This gives the separated equations (5.5). $\square$
:::


::: {.tb-proof}
**Proof of Result 5.15**

A nonzero eigenfunction requires $\lambda_n=(n\pi/d)^2$ and $X_n=\sqrt{2/d}\sin(n\pi x/d)$, $n=1,2,\ldots$. For $\lambda=0$ the linear solution vanishes at both endpoints only if zero; for $\lambda<0$ the exponential solutions likewise give no nonzero Dirichlet mode. Expand $u_0$ in the orthonormal sine basis. Each coefficient satisfies $a_n\prime=-\kappa\lambda_na_n$, whose integrating-factor solution is $a_n(t)=a_n(0)e^{-\kappa\lambda_nt}$. Completeness supplies the initial limit. $\square$
:::


::: {.tb-proof}
**Proof of Result 5.18**

Expand $f$ and $u$ in $e_n$. The equation requires $u_n=f_n/\lambda_n$. Substitute these coefficients into the expansion for $u$ and use $f_n=\int f(y)\overline{e_n(y)}d\nu(y)$ to obtain the kernel formula. The hypotheses control the sense of the resulting series. $\square$
:::


::: {.tb-proof}
**Proof of Result 5.19**

Self-adjointness gives $\langle\mathcal Lu,e_0\rangle=\langle u,\mathcal Le_0\rangle=0$, proving necessity. For orthogonal data, invert each nonzero eigenvalue using the assumed inverse on that complement. The completeness kernel with its $e_0$ term removed is exactly $\delta_\nu-e_0(x)\overline{e_0(y)}$. Two solutions differ only in the null mode, which the chosen coefficient removes. $\square$
:::



## Chapter 6

::: {.tb-proof}
**Proof of Result 6.8**

Differentiate $E$ under the integral, insert the diffusion equation, and apply Green's first identity (2.9). The boundary term vanishes under the chosen conditions. Since $\kappa>0$, the remaining gradient-square integral is nonpositive. $\square$
:::


::: {.tb-proof}
**Proof of Result 6.9**

The difference $w=u-v$ obeys unforced diffusion with homogeneous boundary conditions. Applying (6.2) to $w$ and integrating in time gives $\|w(t)\|_2^2\le\|w(0)\|_2^2$. Take square roots. If the initial difference is zero, its norm stays zero. $\square$
:::


::: {.tb-proof}
**Proof of Result 6.11**

For the variational assertion, substitute $u+\varepsilon\eta$ and differentiate at $\varepsilon=0$. The coefficient of $\varepsilon$ is $\int\nabla u\cdot\nabla\eta-\int f\eta$, giving (6.3). This derives the stationary equation, while the existence assertion uses the cited theorem. $\square$
:::


::: {.tb-proof}
**Proof of Result 6.12**

Integrate $-\Delta u=f$ over $D$ and apply the divergence theorem to $\nabla u$; substitute $\partial_nu=g$. A constant has zero gradient and zero Laplacian, proving the stated freedom. On the closed sphere there is no boundary flux. $\square$
:::


::: {.tb-proof}
**Proof of Result 6.16**

Two time derivatives multiply the plane wave by $-\omega^2$, and two spatial derivatives multiply it by $-k^2$. Substitute into $u_{tt}=c^2u_{xx}$ and cancel the nonzero wave. Constant phase $kx-\omega t$ gives $dx/dt=\omega/k$; linearizing $\omega(k)$ about a narrow packet's central wavenumber gives its envelope speed. $\square$
:::


::: {.tb-proof}
**Proof of Result 6.18**

Differentiation gives $E\prime=\int_Du_tu_{tt}+c^2\nabla u\cdot\nabla u_t\,dV$. Substitute the wave equation and integrate $\int u_t\Delta u$ by parts. The two interior gradient integrals cancel, leaving $E\prime=c^2\int_{\partial D}u_t\partial_nu\,dA=0$. $\square$
:::


::: {.tb-proof}
**Proof of Result 6.20**

The time derivative contributes $Q_*/T_*=Q_*U_*/L_*$; advection contributes the same factor. Diffusion contributes $\kappa Q_*/L_*^2$. Dividing by $Q_*U_*/L_*$ leaves $\kappa/(U_*L_*)=\mathrm{Pe}^{-1}$. $\square$
:::



## Chapter 7

::: {.tb-proof}
**Proof of Result 7.2**

For $n\ne m$, integrate the exponential and use $e^{2\pi i(n-m)}=1$ to obtain zero. For $n=m$, the integrand is one. Multiplying the expansion by $e^{-ik_mx}$ and integrating therefore selects $c_m$. With normalized measure $dx/d$, these exponentials are orthonormal and $c_n$ has the units of $f$. Under $dx$, the normalized basis would instead be $d^{-1/2}e^{ik_nx}$. $\square$
:::


::: {.tb-proof}
**Proof of Result 7.3**

Completeness is the Fourier completeness theorem [@ArfkenWeber2005, Sections 14.1-14.4]. Apply the abstract Parseval identity from Chapter 4. For differentiation, integrate $d^{-1}\int_0^df\prime e^{-ik_nx}dx$ by parts; periodicity removes the endpoint term and leaves $ik_nc_n$. $\square$
:::


::: {.tb-proof}
**Proof of Result 7.6**

Integrate the coefficient integral by parts $p$ times. Matching periodic traces through order $p-1$ remove every endpoint term. Divide by $(ik_n)^p$ and bound the remaining integral by its absolute integral to obtain (7.3). $\square$
:::


::: {.tb-proof}
**Proof of Result 7.13**

Integration by parts removes the boundary term for $f\prime$ and produces $ik$; repeat once for $f\prime\prime$. For a shift set $y=x-a$ in the defining integral. The final identity is the Fourier Parseval theorem under the normalization in (7.5) [@ArfkenWeber2005, Sections 15.3-15.4]. $\square$
:::


::: {.tb-proof}
**Proof of Result 7.16**

In the double integral set $z=x-y$. Absolute integrability of $f(y)g(z)$ permits interchange of the integrals; the exponential factors into $e^{-iky}e^{-ikz}$, leaving the product in (7.7). $\square$
:::


::: {.tb-proof}
**Proof of Result 7.19**

For $u_t=\kappa u_{xx}$ on $\mathbb R$, transforming only in $x$ gives $\partial_t\widehat u=-\kappa k^2\widehat u$. Solve this scalar ODE and invert:

To verify the inverse Gaussian, let $I(x)=\int_{\mathbb R}e^{-ak^2}e^{ikx}dk$ for $a>0$. Integrating $\partial_k(e^{-ak^2})$ by parts gives $I'=-xI/(2a)$, hence $I(x)=I(0)e^{-x^2/(4a)}$. Squaring $I(0)$ and using polar coordinates gives $I(0)^2=\int_{\mathbb R^2}e^{-a(k^2+s^2)}dkds=\pi/a$. With $a=\kappa t$, dividing by $2\pi$ gives (7.8). The kernel integrates to one and has units of inverse length, preserving total mass for integrable initial data. Its width grows as $\sqrt{\kappa t}$. $\square$
:::


::: {.tb-proof}
**Proof of Result 7.21**

The discrete orthogonality sum $N^{-1}\sum_j e^{2\pi i(n-m)j/N}$ is one when $n-m$ is a multiple of $N$ and zero otherwise, by the geometric-series formula. Therefore mode indices are defined modulo $N$; indices above half the sample count represent negative wavenumbers. For even $N$, the Nyquist index $N/2$ coincides with its negative, so it is a special endpoint and cannot represent two independent traveling phases. $\square$
:::


::: {.tb-proof}
**Proof of Result 7.22**

Insert the absolutely convergent Fourier series into the DFT sum and interchange the finite sample sum with the series. Discrete orthogonality retains exactly indices $n+rN$. For Parseval insert the finite synthesis into $N^{-1}\sum_jf_j\overline f_j$; all unequal discrete modes cancel. $\square$
:::



## Chapter 8

::: {.tb-proof}
**Proof of Result 8.2**

Insert $Y=\Theta(\theta)\Phi(\lambda)$ into (3.5), multiply by $\sin^2\theta$, and separate the two variable dependences. The longitude equation is $\Phi\prime\prime+m^2\Phi=0$, whose single-valued periodic solutions require integer $m$. Choose $\Phi=e^{im\lambda}$ and set $\mu=\cos\theta$. $\square$
:::


::: {.tb-proof}
**Proof of Result 8.3**

The coefficient of $\mu^j$ in $(1-\mu^2)\Theta\prime\prime-2\mu\Theta\prime+\Lambda\Theta$ is $(j+2)(j+1)a_{j+2}+[\Lambda-j(j+1)]a_j$. Set it to zero. $\square$
:::


::: {.tb-proof}
**Proof of Result 8.6**

Orthogonality for different degrees follows by multiplying their differential equations, subtracting, and integrating; the boundary factor $1-\mu^2$ makes the regular polynomial boundary terms zero. The norm can also be derived from Rodrigues. The leading coefficient of $P_\ell$ is $a_\ell=(2\ell)!/[2^\ell(\ell!)^2]$. Since $P_\ell-a_\ell\mu^\ell$ has lower degree, orthogonality gives $\int P_\ell^2=a_\ell\int P_\ell\mu^\ell$. Define $I_\ell=\int_{-1}^1(1-\mu^2)^\ell d\mu$. Integrating Rodrigues by parts $\ell$ times gives $\int P_\ell\mu^\ell=2^{-\ell}I_\ell$: all endpoint terms vanish and $d^\ell\mu^\ell/d\mu^\ell=\ell!$.

For $\ell\ge1$, integrate the derivative of $\mu(1-\mu^2)^\ell$ over $[-1,1]$ to get $0=I_\ell-2\ell(I_{\ell-1}-I_\ell)$. Thus $I_\ell=2\ell I_{\ell-1}/(2\ell+1)$ with $I_0=2$. Iterating gives $I_\ell=2^{2\ell+1}(\ell!)^2/(2\ell+1)!$, and the norm is $a_\ell2^{-\ell}I_\ell=2/(2\ell+1)$. $\square$
:::


::: {.tb-proof}
**Proof of Result 8.11**

Longitude integration removes unequal orders. For equal nonnegative order $m$ but unequal degrees $\ell,j$, multiply the two associated Legendre equations by the other function, subtract, and integrate. The $m^2/(1-\mu^2)$ terms cancel, giving

$$
[\ell(\ell+1)-j(j+1)]\int_{-1}^1 P_\ell^mP_j^m\,d\mu
=\left[(1-\mu^2)\left(P_\ell^m(P_j^m)\prime-(P_\ell^m)\prime P_j^m\right)\right]_{-1}^1=0.
$$

Regularity makes the endpoint bracket zero: for $m=0$ the polynomial factors are finite, and for $m>0$ the pole factors in (8.4) make the product vanish. Distinct degrees have different $\ell(\ell+1)$, proving the cross integral is zero. For equal degrees use (8.4), whose factorials cancel $N_{\ell m}^2$. The eigenvalue follows by substituting the separated equations into $\Delta_s=R^{-2}\Delta_\Omega$. Negative orders follow by conjugation. $\square$
:::


::: {.tb-proof}
**Proof of Result 8.13**

The completeness assertion is the cited spherical harmonic theorem. Apply the Hilbert-space projection and Parseval results of Chapter 4 with the double index $(\ell,m)$ to obtain the norm limit and squared-coefficient sum. Only the constant harmonic has nonzero area integral, so $\langle f\rangle_A=f_0^0/\sqrt{4\pi}$. $\square$
:::


::: {.tb-proof}
**Proof of Result 8.18**

Integration by parts gives $\int R^2|\nabla_sY_\ell^m|^2d\Omega=-R^2\int\overline{Y_\ell^m}\Delta_sY_\ell^m d\Omega=\ell(\ell+1)$. Divide by the squared normalizing factor in (8.8). Rotation by $\mathbf e_r\times$ preserves tangent length, so the rotated family has the same norm. The curl of a gradient and the divergence of its rotated gradient vanish by cancellation of mixed derivatives in (3.4). $\square$
:::


::: {.tb-proof}
**Proof of Result 8.20**

For a smooth tangent field $\mathbf v$, let $\delta=\nabla_s\cdot\mathbf v$ and $\zeta=(\nabla\times\mathbf v)\cdot\mathbf e_r$. Both have zero area integral by the surface divergence and Stokes identities. Scalar harmonic inversion therefore supplies zero-mean potentials $\chi,\psi$ with $\Delta_s\chi=\delta$ and $\Delta_s\psi=\zeta$, by dividing each degree-$\ell\ge1$ coefficient by $-\ell(\ell+1)/R^2$. Then $\mathbf w=\mathbf v-\nabla_s\chi-\mathbf e_r\times\nabla_s\psi$ has zero divergence and radial curl. Such a field is called a harmonic tangent field.

The sphere is simply connected: every closed loop can be continuously shrunk to a point. Stokes' theorem therefore makes the integral of a curl-free smooth tangent field around every loop zero. Its line integral from a reference point is path-independent and defines a scalar $h$ with $\mathbf w=\nabla_sh$ (the potential-field argument of AW, Section 1.13). Since $\Delta_sh=0$, (3.8) gives $\int|\nabla_sh|^2dA=0$, hence $\mathbf w=0$. This proves the smooth decomposition $\mathbf v=\nabla_s\chi+\mathbf e_r\times\nabla_s\psi$. In particular, a divergence-free smooth field has the streamfunction representation. Expanding these potentials gives the $\mathbf E/\mathbf B$ modes; the construction here only needs smooth fields. A velocity generated from a streamfunction uses the latter family; treating its coordinate components as unrelated scalars does not encode that constraint. $\square$
:::



## Chapter 9

::: {.tb-proof}
**Proof of Result 9.2**

Insert $u_K=\sum_ja_je_j$ into the residual. Orthonormality makes $\langle\partial_tu_K,e_i\rangle=a_i\prime$. Linearity of $\mathcal L$ gives the matrix term, and moving the other terms to the right yields (9.1). $\square$
:::


::: {.tb-proof}
**Proof of Result 9.6**

Here $\deg p$ is polynomial degree. To prove the exactness, divide any polynomial of degree at most $2n-1$ as $p=P_ns+r$, with $s,r$ of degree at most $n-1$. Orthogonality gives $\int P_ns=0$, and $p(\mu_i)=r(\mu_i)$. Integrating the degree-$(n-1)$ Lagrange interpolant of $r$ exactly therefore integrates $p$. The Lagrange function that is one at $\mu_i$ and zero at the other nodes is $\ell_i(\mu)=P_n(\mu)/[(\mu-\mu_i)P_n'(\mu_i)]$; hence $w_i=\int\ell_i$. Evaluating this integral with the Legendre recurrence yields the explicit weight formula in (9.2), specified by the NIST Gauss-Legendre rule. This argument explains the extra exact degrees without assuming uniform latitude spacing. $\square$
:::


::: {.tb-proof}
**Proof of Result 9.8**

Write the area integral as $\int_{-1}^1\int_0^{2\pi}f(\mu,\lambda)d\lambda\,d\mu$. Apply the longitude weight $2\pi/M$ and latitude weights $w_i$, then divide by the total solid angle $4\pi$ for the mean. This gives (9.3); exactness follows whenever both component rules are exact on the integrand. $\square$
:::


::: {.tb-proof}
**Proof of Result 9.11**

These bounds make (9.4) exact in exact arithmetic for the stated bandlimited field. Longitude orthogonality eliminates different orders without aliasing. For the same order, the product $P_\ell^mP_j^m$ is $(1-\mu^2)^m$ times two polynomial derivatives, with total degree at most $\ell+j\le2L$. Gaussian quadrature therefore integrates it exactly. Individual odd-order functions need not be polynomials; their same-order products are. $\square$
:::


::: {.tb-proof}
**Proof of Result 9.12**

The product of two degree-$L$ scalar fields can contain degree $2L$. To compute its coefficients only through degree $L$, the integrand contains three harmonics. The largest possible longitude frequency in this triple product is $3L$, so the strict inequality prevents a nonzero multiple of $M$ from masquerading as zero. After longitude selection, the sum of the three absolute orders is even, because their signed sum is zero. The factors $(1-\mu^2)^{|m|/2}$ therefore combine into an integer power. The surviving latitude integrand is a polynomial of degree at most $3L$, and (9.2) applies. This proves exact low-degree projection, not exact recovery of every degree of the product. It is the reason for padding by roughly a factor $3/2$ relative to the minimal linear-transform grid. Vector derivatives and higher nonlinearities need their own degree analysis. $\square$
:::


::: {.tb-proof}
**Proof of Result 9.15**

The amplification factor is $1-\gamma\Delta t$. Requiring its absolute value to be at most one gives the scalar interval. The largest spherical diffusive rate occurs at degree $L$, so apply the interval to $\gamma_L=\kappa L(L+1)/R^2$. $\square$
:::



## Chapter 10

::: {.tb-proof}
**Derivation of Result 10.4**

The viscous Laplacian form assumes these constitutive and incompressibility conditions; it is not the general compressible stress law. Pressure enforces the divergence constraint. A Newtonian fluid has stress proportional to strain rate. In a changing basis, the inertial derivative of a vector is its rotating derivative plus $\boldsymbol\Omega\times$ that vector. Applying this rule twice to position produces $2\boldsymbol\Omega\times\mathbf u$ and $\boldsymbol\Omega\times(\boldsymbol\Omega\times\mathbf x)$; the latter is absorbed in $\Phi$. Coriolis does no work since $\mathbf u\cdot(\boldsymbol\Omega\times\mathbf u)=0$.
:::


::: {.tb-proof}
**Derivation of Result 10.9**

Take the vertical curl of horizontal momentum. The barotropic pressure term has no baroclinic curl source. The shallow absolute-vorticity stretching term is $-(\zeta+f)\nabla_s\cdot\mathbf u$, which vanishes under nondivergence. The remaining transport is $\partial_t\zeta+\mathbf u\cdot\nabla_s(\zeta+f)$. Substitution of (3.7) gives $\mathbf u\cdot\nabla_sb=(\psi_\lambda b_\varphi-\psi_\varphi b_\lambda)/(R^2\cos\varphi)$, fixing the sign in (10.2).
:::


::: {.tb-proof}
**Proof of Result 10.10**

The spherical Laplacian has eigenvalue $-\ell(\ell+1)/R^2$ at degree $\ell$. Divide each nonzero-degree coefficient of $\zeta=\Delta_s\psi$ by that eigenvalue. The omitted constant mode explains both the zero-mean compatibility condition and the freedom to choose the mean of $\psi$. $\square$
:::


::: {.tb-proof}
**Derivation of Result 10.14**

Substitution gives $i\omega(k^2+l^2)+i\beta k=0$. For $\beta>0$ the zonal phase speed $\omega/k$ is negative whenever $k\ne0$: crests propagate westward relative to the resting background. The zonal group speed is $\partial\omega/\partial k=\beta(k^2-l^2)/(k^2+l^2)^2$, which can have either sign. Phase and energy-envelope propagation must not be conflated. A uniform eastward background speed $U$ adds a Doppler shift $Uk$ to $\omega$.
:::


::: {.tb-proof}
**Derivation of Result 10.15**

On the full sphere, $J_s(\psi,f)=2\Omega\partial_\lambda\psi/R^2$. Substituting $\psi=A Y_\ell^m e^{-i\omega t}$ into the linearized equation gives the modal relation. The resulting coefficient equation is $i\ell(\ell+1)\omega+2i\Omega m=0$.
:::


::: {.tb-proof}
**Derivation of Result 10.19**

Because $Dq/Dt=0$, the chain rule gives $\partial_tC(q)=-\mathbf u\cdot\nabla_sC(q)$. Rewrite this as a divergence using nondivergence and integrate on the closed sphere to obtain (10.6).

For energy, integration by parts gives $K=-\tfrac12\langle\psi\zeta\rangle_A$. Self-adjointness of $\Delta_s$ makes $K\prime=-\langle\psi\zeta_t\rangle_A=\langle\psi J_s(\psi,q)\rangle_A$. Move advection onto $\psi$ under the integral; its derivative along $\mathbf u$ is $J_s(\psi,\psi)=0$. Thus $K\prime=0$. With sources the same calculation instead gives $K\prime=-\langle\psi(F+D)\rangle_A$.
:::


::: {.tb-proof}
**Proof of Result 10.21**

Green's identity gives $K=-\tfrac12\langle\psi\Delta_s\psi\rangle_A$; each harmonic contributes its eigenvalue $-\ell(\ell+1)/R^2$. For $Z$, square the vorticity coefficient $-\ell(\ell+1)\psi_\ell^m/R^2$. Parseval and $\langle a\rangle_A=(4\pi)^{-1}\int a\,d\Omega$ give the factors in (10.7). $\square$
:::



## Chapter 11

::: {.tb-proof}
**Proof of Result 11.12**

Expand the centered sum before taking expectation to obtain the double covariance sum. There are $N$ diagonal terms and $N-k$ pairs at each positive lag $k$, with the same number at negative lag. Substituting $\operatorname{Cov}(X_j,X_{j+k})=\sigma^2\rho_k$ gives (11.2). $\square$
:::


::: {.tb-proof}
**Proof of Result 11.16**

Expand $Y-a=(Y-m)+(m-a)$; the cross term vanishes conditionally. This proves the optimum. It extends to a fixed weighted quadratic norm on finite-dimensional profiles by summing the component identities. It does not automatically extend to $\mathbb E[\|Y-a\|/\|Y\|]$, whose weighting and unsquared norm differ. Also, variability between targets with the same external configuration need not be irreducible when the predictor sees extra state information. $\square$
:::



## Chapter 12

::: {.tb-proof}
**Proof of Result 12.2**

In the coefficient integral for $\mathcal Kf$, set $z=x-y$ modulo the period. The factor $e^{-ik_nx}$ becomes $e^{-ik_nz}e^{-ik_ny}$. The normalized $z$ integral is $\beta_n$ and the remaining normalized $y$ integral is $f_n$. Removing normalization in the operator integral multiplies the answer by $d$. Finite-measure $L^2$ functions are in $L^1$, which justifies these integrals. $\square$
:::


::: {.tb-proof}
**Proof of Result 12.4**

Expand $k(t)=\sum_{\ell\ge0}a_\ell P_\ell(t)$, with $a_\ell=(2\ell+1)\int_{-1}^1k(t)P_\ell(t)dt/2$. Apply (8.9) in (12.1), using $d\nu=d\Omega'$, and integrate against $f$. The addition theorem writes each kernel degree as a sum of $Y_\ell^m(\mathbf n)\overline{Y_\ell^m(\mathbf n\prime)}$. Integration against $f$ extracts its coefficients, giving the multiplier in (12.2). Interpret the expansions in $L^2$ under the stated hypotheses. $\square$
:::


::: {.tb-proof}
**Proof of Result 12.8**

A rotation maps the span of the $2\ell+1$ orders of degree $\ell$ into itself. A scalar multiple of the identity on that span commutes with every such mixing matrix. With scalar channels, a common channel matrix also commutes because it acts on channels, not orders [@Bonev2023sfno, Sections 3.4-4.1]. $\square$
:::


::: {.tb-proof}
**Proof of Result 12.13**

For Fourier coefficients, the product must obey the same conjugacy as its input: $R(-n)\widehat v(-n)=\overline{R(n)\widehat v(n)}$. The stated condition ensures this for every real input. On the sphere a multiplier shared across $m$ preserves $v_\ell^{-m}=(-1)^m\overline{v_\ell^m}$ for every input when that common channel matrix is real. Real pointwise weights and biases then keep the activation input real. $\square$
:::


::: {.tb-proof}
**Proof of Result 12.17**

The identity $\mu^2-1/3=(2/3)P_2(\mu)$ leaves only degree two, whose Laplacian eigenvalue is $-6/R^2$. The modal integrating-factor solution gives the time exponential. The mean is zero; the mean square follows from $\tfrac12\int_{-1}^1(\mu^2-1/3)^2d\mu=1/5-2/9+1/9=4/45$. $\square$
:::



## New results in the concise edition

**Proof of Result 7.24**

Multiply the two finite Fourier sums. Each pair gives $c_pd_q e^{ik_{p+q}x}$, because $k_p+k_q=k_{p+q}$. Group terms with $p+q=n$ to obtain $(fg)_n=\sum_pc_pd_{n-p}$. The largest possible absolute index is $2K$. $\square$

**Proof of Result 11.19**

Set $m_n=\mathbb E s^n$ and $V_n=\operatorname{Var}(s^n)$. The independent zero-mean innovation gives
$$
m_{n+1}=\alpha m_n,\qquad
V_{n+1}=\alpha^2V_n+\sigma_s^2(1-\alpha^2).
$$
Thus $m_n=\alpha^nm_0\to0$ and $V_n=\alpha^{2n}V_0+\sigma_s^2(1-\alpha^{2n})\to\sigma_s^2$. For $k\ge0$, iterate the recurrence:
$$
s^{n+k}=\alpha^ks^n+\sigma_s\sqrt{1-\alpha^2}\sum_{j=0}^{k-1}\alpha^{k-1-j}\xi^{n+j}.
$$
Every future innovation is independent of $s^n$. Its covariance with $s^n$ vanishes, leaving $\alpha^kV_n$. In the second-order stationary state $V_n=\sigma_s^2$; symmetry extends to negative lags. The e-folding statement follows from $\alpha^k=e^{-k\Delta t/\tau}$. $\square$

**Checks for Examples 9.21 and 11.20 and Model 10.24**

Since $P_2=(3\mu^2-1)/2$ has eigenvalue $-6/R^2$, diffusion multiplies its amplitude by $e^{-6\kappa t/R^2}$. Its initial mean square is $\tfrac12\int_{-1}^1(\mu^2-1/3)^2d\mu=1/5-2/9+1/9=4/45$, giving (9.8). A uniform variable $U\in[-1,1]$ has $\mathbb EU=0$ and $\mathbb EU^2=\tfrac12\int_{-1}^1u^2du=1/3$; hence $\sqrt3U$ has unit variance. In (10.8), $-\Delta_s$ has nonnegative eigenvalues $\ell(\ell+1)/R^2$; the prefixed minus sign makes each modal rate $-\gamma_\ell$. In the dissipation-only problem $\dot K=-2\sum_\ell\gamma_\ell K_\ell\le0$ and $\dot Z=-2\sum_\ell\gamma_\ell Z_\ell\le0$. Dimensions are $[\nu_p][R]^{-2p}=\mathrm s^{-1}$.

# Exercises and solutions

## Chapter 1

::: {.tb-exercise}
**Exercise 1.1 - Check a decay exponent**

*Application.* A decay model uses $e^{-\kappa kt}$. If $[\kappa]=\mathrm m^2\,\mathrm s^{-1}$, $[k]=\mathrm m^{-1}$, and $[t]=\mathrm s$, is the exponent admissible? How would a diffusive exponent change?
:::


**Solution to Exercise 1.1 - Check a decay exponent**

Its dimensions are $\mathrm m$, so it is inadmissible. The exponent $-\kappa k^2t$ is dimensionless.

::: {.tb-exercise}
**Exercise 1.2 - Change coefficients without changing length**

*Application.* Let $Q=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ and $\mathbf u=(2,1)^{\mathsf T}$. Compute $Q\mathbf u$ and compare lengths. Is $Q$ orthogonal?
:::


**Solution to Exercise 1.2 - Change coefficients without changing length**

$Q\mathbf u=(-1,2)^{\mathsf T}$ and both squared lengths equal $5$. Direct multiplication gives $Q^{\mathsf T}Q=I$, so $Q$ is orthogonal.

::: {.tb-exercise}
**Exercise 1.3 - Project onto a line**

*Application.* Project $(2,1)$ onto the span of $(1,1)/\sqrt2$. Verify (1.4) with comparison vector $(1,1)$.
:::


**Solution to Exercise 1.3 - Project onto a line**

The coefficient is $3/\sqrt2$, so the projection is $(3/2,3/2)$. The residual has squared length $1/2$. Its difference from $(1,1)$ has squared length $1/2$, whereas $(2,1)-(1,1)$ has squared length $1$.

::: {.tb-exercise}
**Exercise 1.4 - Connect the chapter results**

*Synthesis.* Why does multiplying a complex Fourier coefficient by $e^{i\alpha}$ preserve its squared modulus? What prevents a unique solution of $\operatorname{diag}(1,0)\mathbf u=(1,1)$?
:::

**Solution to Exercise 1.4 - Connect the chapter results**

Equation (1.1) gives $|e^{i\alpha}c|^2=|c|^2$. The second row of the proposed linear system is $0=1$, so there is no solution, rather than a merely nonunique one. If the second right-hand entry were zero, the second unknown would be arbitrary.

## Chapter 2

::: {.tb-exercise}
**Exercise 2.1 - Evaluate an advective rate**

*Application.* For $q(x,y,t)=x^2+yt$ and velocity $\mathbf u=(U,0)$, compute $Dq/Dt$ at a fixed $(x,y,t)$. Assume $x,y,t$ are dimensionless in this algebraic example.
:::


**Solution to Exercise 2.1 - Evaluate an advective rate**

$q_t=y$, $\nabla q=(2x,t)$, so $Dq/Dt=y+2Ux$.

::: {.tb-exercise}
**Exercise 2.2 - Divergence does not determine curl**

*Application.* Compute divergence and curl of $\mathbf F=(-y,x,0)$ and of the zero field. What do equal divergences fail to tell us?
:::


**Solution to Exercise 2.2 - Divergence does not determine curl**

Both divergences vanish. The first curl is $(0,0,2)$ and the second is zero; divergence does not determine local rotation.

::: {.tb-exercise}
**Exercise 2.3 - Check an area factor**

*Application.* For $\mathbf X(a,b)=(a,b,0)$, compute its surface area factor. What area corresponds to $0\le a\le2$, $0\le b\le3$?
:::


**Solution to Exercise 2.3 - Check an area factor**

The cross product of $(1,0,0)$ and $(0,1,0)$ has length one, so the area is $6$ square length units.

::: {.tb-exercise}
**Exercise 2.4 - Identify the compression term**

*Application.* Set diffusion and production to zero. If a uniform concentration is carried by a flow with constant divergence $d_0>0$, what ODE does a parcel concentration satisfy?
:::


**Solution to Exercise 2.4 - Identify the compression term**

It satisfies $Dq/Dt=-d_0q$, hence $q(t)=q(0)e^{-d_0t}$. Expansion dilutes concentration per volume.

::: {.tb-exercise}
**Exercise 2.5 - Connect the chapter results**

*Synthesis.* Derive $\partial_t\rho+\nabla\cdot(\rho\mathbf u)=0$ for mass density $\rho$. Under what condition does it imply $D\rho/Dt=0$? Why is no source needed for the translating-profile example above?
:::

**Solution to Exercise 2.5 - Connect the chapter results**

Apply (2.10) with $q=\rho$, flux $\rho\mathbf u$, and zero mass source. Expansion gives $D\rho/Dt=-\rho\nabla\cdot\mathbf u$, so incompressibility implies constant density along trajectories. For the translating profile, $q_t=-cq_0'$ and $cq_x=cq_0'$ cancel; advection accounts for the local change.

## Chapter 3

::: {.tb-exercise}
**Exercise 3.1 - Compute a spherical moment**

*Application.* Find the area mean of $\mu^4$ on a sphere, where $\mu=\sin\varphi$.
:::


**Solution to Exercise 3.1 - Compute a spherical moment**

$\langle\mu^4\rangle_A=\frac12\int_{-1}^1\mu^4d\mu=1/5$, independent of radius.

::: {.tb-exercise}
**Exercise 3.2 - Check an eigenfunction before using harmonics**

*Application.* Apply (3.6) to $q=\mu$ and to $q=1$.
:::


**Solution to Exercise 3.2 - Check an eigenfunction before using harmonics**

The results are $-2\mu/R^2$ and zero, respectively. The first follows from $\partial_\mu(1-\mu^2)=-2\mu$; the second has no derivatives.

::: {.tb-exercise}
**Exercise 3.3 - Diagnose an incompatible vorticity field**

*Reasoning.* Can a globally smooth streamfunction satisfy $\Delta_s\psi=c$ for a nonzero spatial constant $c$?
:::


**Solution to Exercise 3.3 - Diagnose an incompatible vorticity field**

No. Integrating gives $0=4\pi R^2c$, contrary to $c\ne0$. This is the constant-nullspace compatibility obstruction.

::: {.tb-exercise}
**Exercise 3.4 - Connect the chapter results**

*Synthesis.* Verify $\Delta_s\mu=-2\mu/R^2$. If $\psi=A\sin\varphi$, find $u$, $v$, and $\zeta$, including their units.
:::

**Solution to Exercise 3.4 - Connect the chapter results**

In (3.6), $\partial_\mu[(1-\mu^2)\partial_\mu\mu]=-2\mu$, and the longitude term is zero. For $\psi=A\sin\varphi=A\mu$, (3.7) gives $u=-A\cos\varphi/R$, $v=0$, and $\zeta=-2A\sin\varphi/R^2$. Here $[A]=\mathrm m^2\,\mathrm s^{-1}$, so speeds have units $\mathrm m\,\mathrm s^{-1}$ and vorticity $\mathrm s^{-1}$.

## Chapter 4

::: {.tb-exercise}
**Exercise 4.1 - Compare two measures**

*Application.* Compute the squared norm of $1$ on $[-1,1]$ under $d\mu$ and under $d\mu/2$. What changes when the measure is normalized?
:::


**Solution to Exercise 4.1 - Compare two measures**

The values are $2$ and $1$. Normalizing the measure changes coefficient normalization and turns the integral of a constant into its mean square.

::: {.tb-exercise}
**Exercise 4.2 - Check a quadratic basis function**

*Application.* Verify that $b_2(\mu)=\sqrt5(3\mu^2-1)/2$ is orthogonal to $1$ and has norm one under $d\mu/2$.
:::


**Solution to Exercise 4.2 - Check a quadratic basis function**

The mean is $\sqrt5(3/3-1)/2=0$. Its squared norm is $(5/4)(9/5-6/3+1)=1$.

::: {.tb-exercise}
**Exercise 4.3 - Distinguish a weak derivative from a distribution**

*Reasoning.* On $(-1,1)$, does the step $H$ belong to $L^2$? Does it belong to $H^1$? Explain using its derivative.
:::


**Solution to Exercise 4.3 - Distinguish a weak derivative from a distribution**

It is bounded on a finite interval, hence in $L^2$. Its derivative is a Dirac delta, which is not represented by an $L^2$ function; therefore it is not in $H^1$.

::: {.tb-exercise}
**Exercise 4.4 - Connect the chapter results**

*Synthesis.* Show that $\sqrt3\mu$ has norm one under $d\mu/2$. Why does small $L^2$ error in a streamfunction fail to guarantee small wind error? Which object is the derivative of a step?
:::


**Solution to Exercise 4.4 - Connect the chapter results**

Its squared norm is $\frac12\int_{-1}^13\mu^2d\mu=1$. The example $\sin(nx)/n$ has vanishing field norm but a derivative of nonvanishing norm; deriving wind differentiates streamfunction. The derivative of a step is a Dirac delta distribution, not an $L^2$ function.


::: {.tb-exercise}
**Exercise 4.5 - Prove the converse Parseval test**

*Independent proof.* Let $e_j$ be orthonormal in a Hilbert space. Suppose $\sum_j|\langle f,e_j\rangle|^2=\|f\|^2$ for every $f$. Prove completeness using the definition in this chapter.
:::

**Solution to Exercise 4.5 - Prove the converse Parseval test**

If $f$ is orthogonal to every $e_j$, the coefficient sum is zero. The hypothesis gives $\|f\|^2=0$, hence $f=0$. This is precisely completeness.

## Chapter 5

::: {.tb-exercise}
**Exercise 5.1 - Solve a forced scalar mode**

*Application.* For constant $\gamma>0$ and constant $b_0$, solve $a\prime+\gamma a=b_0$, $a(0)=0$. Give the long-time limit.
:::


**Solution to Exercise 5.1 - Solve a forced scalar mode**

$a(t)=b_0(1-e^{-\gamma t})/\gamma$, so $a(t)\to b_0/\gamma$.

::: {.tb-exercise}
**Exercise 5.2 - Identify the zero mode**

*Reasoning.* For $-y\prime\prime=\lambda y$ on $(0,d)$, compare whether a nonzero constant eigenfunction satisfies homogeneous Dirichlet versus homogeneous Neumann conditions.
:::


**Solution to Exercise 5.2 - Identify the zero mode**

It fails the Dirichlet conditions but satisfies both Neumann derivative conditions with eigenvalue zero.

::: {.tb-exercise}
**Exercise 5.3 - Use two modes**

*Application.* For $u_0(x)=\sin(\pi x/d)+2\sin(2\pi x/d)$, write $u(x,t)$ and identify the slower decay rate.
:::


**Solution to Exercise 5.3 - Use two modes**

$u=e^{-\kappa(\pi/d)^2t}\sin(\pi x/d)+2e^{-4\kappa(\pi/d)^2t}\sin(2\pi x/d)$. The first rate is $\kappa\pi^2/d^2$.

::: {.tb-exercise}
**Exercise 5.4 - Check the sign of the Green function**

*Application.* Use $G(x,y)=x_<(d-x_>)/d$ to solve $-u\prime\prime=1$ with $u(0)=u(d)=0$.
:::


**Solution to Exercise 5.4 - Check the sign of the Green function**

The integral gives $u(x)=(d-x)x^2/(2d)+x(d-x)^2/(2d)=x(d-x)/2$. Its second derivative is $-1$ and the boundary values vanish.

::: {.tb-exercise}
**Exercise 5.5 - Connect the chapter results**

*Synthesis.* For $u_0=\sin(2\pi x/d)$ in (5.6), what is the decay time? Why can $-u''=1$ on a periodic interval have no periodic solution?
:::

**Solution to Exercise 5.5 - Connect the chapter results**

The single mode has decay time $\tau=[\kappa(2\pi/d)^2]^{-1}$. Integrating $-u''=1$ over a periodic interval gives $0=d$, contradicting $d>0$. The forcing is not orthogonal to the constant nullspace.

## Chapter 6

::: {.tb-exercise}
**Exercise 6.1 - Count the required time data**

*Reasoning.* Compare the initial data required by $u_t=\kappa\Delta u$ and $u_{tt}=c^2\Delta u$. Why is the same initial field alone insufficient for the latter?
:::


**Solution to Exercise 6.1 - Count the required time data**

Diffusion uses $u(0)$, while the wave equation also needs $u_t(0)$. For a spatial mode, the second-order time ODE admits different motions sharing one displacement but different initial velocities.

::: {.tb-exercise}
**Exercise 6.2 - Estimate the difference of two solutions**

*Proof.* If two homogeneous-boundary diffusion solutions have initial fields differing by $w_0$, prove $\|u(t)-v(t)\|_2\le\|w_0\|_2$.
:::


**Solution to Exercise 6.2 - Estimate the difference of two solutions**

The difference $w=u-v$ satisfies the same diffusion equation and homogeneous boundary conditions. Integrating (6.2) gives $\|w(t)\|_2^2\le\|w(0)\|_2^2$; take square roots.

::: {.tb-exercise}
**Exercise 6.3 - Compare phase and group velocity**

*Application.* For a hypothetical dispersion relation $\omega=ak^2$ with $a>0$ and $k>0$, find both speeds. Are they equal?
:::


**Solution to Exercise 6.3 - Compare phase and group velocity**

The phase speed is $ak$ and the group speed is $2ak$. They differ because the relation is nonlinear in wavenumber.

::: {.tb-exercise}
**Exercise 6.4 - Compare two length scales**

*Application.* A flow has $\mathrm{Pe}=100$ at length $L_*$. With the same speed and diffusivity, what is the Peclet number at $L_*/100$?
:::


**Solution to Exercise 6.4 - Compare two length scales**

It is $1$. The large-scale ratio alone therefore does not justify neglecting diffusion at the smaller scale.

::: {.tb-exercise}
**Exercise 6.5 - Connect the chapter results**

*Synthesis.* Use (6.2) to compare two diffusion solutions with different initial fields. Why is a homogeneous Neumann Poisson solution unique only after fixing its mean? Can a large Peclet number justify dropping diffusion at arbitrarily small length?
:::


**Solution to Exercise 6.5 - Connect the chapter results**

Their difference $w$ obeys diffusion with homogeneous data at the boundary, so (6.2) implies $\|w(t)\|_2\le\|w(0)\|_2$. Constants have zero normal derivative and zero Laplacian, leaving the Neumann mean undetermined. A large Peclet number at one reference length cannot suppress diffusion at all shorter lengths because its rate scales as $\kappa/\ell^2$.


::: {.tb-exercise}
**Exercise 6.6 - Construct unstable backward data**

*Independent proof.* Use dimensionless periodic $x\in[0,2\pi]$, a dimensionless time $t$, and fixed $T>0$. For $u_t=-u_{xx}$, for positive integers $n$, consider $u_n(x,t)=e^{-n^2T}e^{n^2t}\sin(nx)$. Verify the PDE and show that its initial $L^2$ norm tends to zero while its norm at $T$ does not. What well-posedness property fails?
:::

**Solution to Exercise 6.6 - Construct unstable backward data**

Time differentiation multiplies by $n^2$, while $-\partial_x^2$ does the same. Since $\int_0^{2\pi}\sin^2(nx)dx=\pi$, the initial norm is $\sqrt\pi e^{-n^2T}\to0$, but the norm at $T$ is $\sqrt\pi$. Continuous dependence in $L^2$ fails.

## Chapter 7

::: {.tb-exercise}
**Exercise 7.1 - A phase-rotated coefficient**

*Application.* For $f(x)=\cos(x-\alpha)$ on a $2\pi$ interval, find $c_1,c_{-1}$ and the mean square.
:::


**Solution to Exercise 7.1 - A phase-rotated coefficient**

$c_1=e^{-i\alpha}/2$ and $c_{-1}=e^{i\alpha}/2$. Their squared moduli sum to $1/2$, independent of phase.

::: {.tb-exercise}
**Exercise 7.2 - Find the missing endpoint hypothesis**

*Counterexample.* A polynomial is smooth on $[0,d]$. Does that alone guarantee rapid decay of its periodic Fourier coefficients? Give a counterexample.
:::


**Solution to Exercise 7.2 - Find the missing endpoint hypothesis**

No. For $f(x)=x$, the values at zero and $d$ do not match, so the periodic extension jumps and its nonzero coefficients decay only as $1/|n|$.

::: {.tb-exercise}
**Exercise 7.3 - Track transform units**

*Application.* If $[f]=\mathrm K$ and $[x]=\mathrm m$, what are the units of $\widehat f(k)$, $dk$, and the inverse integral?
:::


**Solution to Exercise 7.3 - Track transform units**

They are $\mathrm K\,m$, $\mathrm m^{-1}$, and $\mathrm K$. The dimensionless inverse prefactor changes no units.

::: {.tb-exercise}
**Exercise 7.4 - Read a diffusive length**

*Application.* In (7.8), at what $|x|$ has the Gaussian exponent reached $-1$? How does that distance change when time is multiplied by four?
:::


**Solution to Exercise 7.4 - Read a diffusive length**

$|x|=2\sqrt{\kappa t}$. It doubles when time is quadrupled; the characteristic width scales as $\sqrt t$.

::: {.tb-exercise}
**Exercise 7.5 - Find the aliased index**

*Application.* On $N=10$ equally spaced points, which signed mode in $[-5,4]$ has the same samples as mode $7$?
:::


**Solution to Exercise 7.5 - Find the aliased index**

Mode $-3$, because $7-(-3)=10$ and $e^{2\pi i10j/10}=1$.

::: {.tb-exercise}
**Exercise 7.6 - Connect the chapter results**

*Synthesis.* Find the nonzero Fourier coefficients and mean square of $3\cos(2x)$ on a $2\pi$ interval. Explain why a round trip of an undersampled wave can be exact. Derive the decay rate of the $n$th periodic diffusion mode.
:::

**Solution to Exercise 7.6 - Connect the chapter results**

$c_2=c_{-2}=3/2$ and all others vanish, so the mean square is $9/2$. A DFT round trip recovers a finite sample vector, which is identical for aliased continuous modes by (7.10). The $n$th periodic diffusion coefficient decays at rate $\kappa(2\pi n/d)^2$; the zero mode is unchanged.

## Chapter 8

::: {.tb-exercise}
**Exercise 8.1 - Terminate a recurrence**

*Application.* At $m=0$ and $\Lambda=2$, use (8.2) to obtain the odd regular polynomial with $P(1)=1$.
:::


**Solution to Exercise 8.1 - Terminate a recurrence**

For the odd branch, $a_3=[1\cdot2-2]a_1/(3\cdot2)=0$, so it terminates at $a_1\mu$. Normalization gives $P(\mu)=\mu$.

::: {.tb-exercise}
**Exercise 8.2 - Generate the next degree**

*Application.* Use the degree recurrence and $P_1=\mu$, $P_2=(3\mu^2-1)/2$ to obtain $P_3$.
:::


**Solution to Exercise 8.2 - Generate the next degree**

$3P_3=5\mu P_2-2P_1=(15\mu^3-9\mu)/2$, so $P_3=(5\mu^3-3\mu)/2$.

::: {.tb-exercise}
**Exercise 8.3 - Recover a constant mode**

*Application.* For $f(\mathbf n)=C$, find $f_0^0$ and verify the area mean using (8.7).
:::


**Solution to Exercise 8.3 - Recover a constant mode**

$f_0^0=C\int(4\pi)^{-1/2}d\Omega=C\sqrt{4\pi}$; dividing by $\sqrt{4\pi}$ gives $C$.

::: {.tb-exercise}
**Exercise 8.4 - Apply zonal averaging**

*Application.* What is the zonal mean of $Y_\ell^m$ when $m\ne0$? What happens for $m=0$?
:::


**Solution to Exercise 8.4 - Apply zonal averaging**

The integral of $e^{im\lambda}$ vanishes for nonzero integer $m$, so the mean is zero. An order-zero harmonic is unchanged.

::: {.tb-exercise}
**Exercise 8.5 - Connect the chapter results**

*Synthesis.* Expand $\mu^2-1/3$ and solve $\Delta_s\psi=A(\mu^2-1/3)$ with zero mean. How many independent real degrees of freedom remain at cutoff $L=2$? Why is a two-dimensional periodic FFT on latitude-longitude coordinates not spherical harmonic analysis?
:::

**Solution to Exercise 8.5 - Connect the chapter results**

$\mu^2-1/3=(2/3)\sqrt{4\pi/5}Y_2^0$. Since its eigenvalue is $-6/R^2$, the zero-mean Poisson solution is $\psi=-AR^2(\mu^2-1/3)/6$. A real degree-$2$ field has $1+3+5=9$ independent real coefficients. A latitude-longitude periodic FFT assumes a rectangular periodic geometry; the sphere instead has a nonuniform area measure, coordinate poles, and associated Legendre latitude eigenfunctions.

## Chapter 9

::: {.tb-exercise}
**Exercise 9.1 - Diagonalize one linear term**

*Application.* If $\mathcal Le_j=-j^2e_j$ and forcing and nonlinearity vanish, derive the Galerkin ODE and its exact solution for $a_j(0)=A_j$.
:::


**Solution to Exercise 9.1 - Diagonalize one linear term**

$a_j\prime=-j^2a_j$, so $a_j(t)=A_je^{-j^2t}$.

::: {.tb-exercise}
**Exercise 9.2 - Choose a quadrature order**

*Application.* How many Gauss-Legendre nodes suffice to integrate every polynomial of degree $8$ exactly? Is the two-node rule sufficient for $\mu^4$?
:::


**Solution to Exercise 9.2 - Choose a quadrature order**

We need $2n-1\ge8$, hence $n\ge5$. Two nodes are exact only through degree three and do not suffice for $\mu^4$.

::: {.tb-exercise}
**Exercise 9.3 - A strict longitude bound**

*Application and boundary case.* At $L=4$, give sufficient $n,M$ for quadratic projection. Why is $M=12$ excluded by (9.5)?
:::


**Solution to Exercise 9.3 - A strict longitude bound**

$2n-1\ge12$ requires $n\ge7$, and $M>12$ requires $M\ge13$. With $M=12$, a frequency $3L=12$ can alias to zero.

::: {.tb-exercise}
**Exercise 9.4 - Separate stability from accuracy**

*Calculation and interpretation.* For $a\prime=-\gamma a$, compare backward Euler amplification at $\gamma\Delta t=10$ with exact amplification. Is its magnitude bounded by one?
:::


**Solution to Exercise 9.4 - Separate stability from accuracy**

Backward Euler gives $1/11\approx0.091$, whereas the exact factor is $e^{-10}\approx4.54\times10^{-5}$. It is stable but poorly resolves this decay.

::: {.tb-exercise}
**Exercise 9.5 - Check the zero predictor**

*Boundary case.* For nonzero-norm truth, what is weighted relative $L^2$ error of a zero prediction? What if truth also vanishes?
:::


**Solution to Exercise 9.5 - Check the zero predictor**

It is one when truth has nonzero norm. For zero-norm truth the ratio is undefined, including the zero-versus-zero case.

::: {.tb-exercise}
**Exercise 9.6 - Connect the chapter results**

*Synthesis.* Give sufficient $n,M$ for linear recovery and quadratic projection at $L=3$. Does adding latitude points change a fixed spectral cutoff? Why can a stable implicit diffusion step still be inaccurate?
:::


**Solution to Exercise 9.6 - Connect the chapter results**

At $L=3$, sufficient linear sizes are $n=4$, $M=7$, and sufficient quadratic sizes are $n=5$, $M=10$. More grid points at a fixed cutoff improve quadrature but do not introduce additional retained harmonics. A stable implicit step may damp a resolved mode at the wrong rate if the step is too large; stability is a bound on growth, not an accuracy estimate.


::: {.tb-exercise}
**Exercise 9.7 - A conserved mean in exact Galerkin transport**

*Independent proof.* On a closed sphere let a prescribed smooth tangent velocity be divergence-free, and take $q_t=-\mathbf u\cdot\nabla_sq$. An exact Galerkin approximation retains the constant harmonic. Prove that its mean coefficient stays constant. Which step would require a new check with approximate quadrature?
:::

**Solution to Exercise 9.7 - A conserved mean in exact Galerkin transport**

Test the Galerkin equation with the constant harmonic. The tendency is proportional to $-\int\mathbf u\cdot\nabla_sq\,d\Omega=-\int\nabla_s\cdot(q\mathbf u)d\Omega=0$. The closed-surface identity and nondivergence give zero. Approximate quadrature must reproduce that integral cancellation; residual orthogonality with an inexact inner product does not alone establish it.

## Chapter 10

::: {.tb-exercise}
**Exercise 10.1 - Check Coriolis work**

*Conceptual proof.* For an arbitrary velocity $\mathbf u$ and constant $\boldsymbol\Omega$, show that $2\boldsymbol\Omega\times\mathbf u$ cannot change kinetic energy directly.
:::


**Solution to Exercise 10.1 - Check Coriolis work**

The cross product is perpendicular to $\mathbf u$, so its scalar product with $\mathbf u$ is zero. It changes direction but makes no contribution to $D|\mathbf u|^2/(2Dt)$.

::: {.tb-exercise}
**Exercise 10.2 - A one-degree inversion**

*Application.* If $\zeta=B Y_2^0$ with $[B]=\mathrm s^{-1}$, find the zero-mean $\psi$ and its units.
:::


**Solution to Exercise 10.2 - A one-degree inversion**

$\psi=-BR^2Y_2^0/6$, with units $\mathrm m^2\,s^{-1}$. Applying the Laplacian multiplies by $-6/R^2$ and recovers the original vorticity.

::: {.tb-exercise}
**Exercise 10.3 - Read a global frequency**

*Calculation and units.* For $\ell=2$, $m=1$, determine $\omega/\Omega$. If $\Omega$ has units $\mathrm s^{-1}$, what are the units of the period $2\pi/|\omega|$?
:::


**Solution to Exercise 10.3 - Read a global frequency**

$\omega/\Omega=-2/(2\cdot3)=-1/3$. The period is $6\pi/\Omega$, with units seconds.

::: {.tb-exercise}
**Exercise 10.4 - Remove a source of false conservation**

*Model evaluation.* If forcing and dissipation are restored, is $K\prime$ still necessarily zero? Give its budget in terms of $\psi,F,D$.
:::


**Solution to Exercise 10.4 - Remove a source of false conservation**

No. The budget is $K\prime=-\langle\psi(F+D)\rangle_A$, whose value depends on how the sources correlate with the streamfunction.

::: {.tb-exercise}
**Exercise 10.5 - Connect the chapter results**

*Synthesis.* Check the sign of a Rossby wave's phase speed for positive $\beta$. Derive the units in (10.3). What happens to $K_\ell$ and $Z_\ell$ when all streamfunction power moves from degree $\ell=2$ to degree $\ell=4$ while total $K$ is held fixed?
:::

**Solution to Exercise 10.5 - Connect the chapter results**

Equation (10.4) gives $\omega/k=-\beta/(k^2+l^2)<0$ when $k\ne0$ and $\beta>0$. In (10.3), $R^2\zeta$ has units $\mathrm m^2\,\mathrm s^{-1}$, as required for $\psi$. At fixed total $K$ concentrated at one degree, moving from degree $2$ to $4$ multiplies $Z$ by $4\cdot5/(2\cdot3)=10/3$. This is a comparison of two spectra, not an inviscid-transfer trajectory constrained by all invariants.

## Chapter 11

::: {.tb-exercise}
**Exercise 11.1 - Scale a random variable**

*Application.* If $Y=3X+2$ with finite second moments, express its mean and variance in terms of those of $X$.
:::


**Solution to Exercise 11.1 - Scale a random variable**

$\mathbb EY=3m_X+2$ and $\operatorname{Var}(Y)=9\sigma_X^2$, because $Y-\mathbb EY=3(X-m_X)$.

::: {.tb-exercise}
**Exercise 11.2 - Name the missing averaging assumption**

*Reasoning.* A time series has constant ensemble mean and covariance depending only on lag. Does that prove its long-time mean equals the ensemble mean? Explain with the random-constant example.
:::


**Solution to Exercise 11.2 - Name the missing averaging assumption**

No. For $X(t)=B$, every trajectory keeps its realized $B$, while the ensemble mean is $\mathbb EB$. Equality requires an ergodic averaging property, not stationarity alone.

::: {.tb-exercise}
**Exercise 11.3 - Use negative correlation**

*Interpretation.* For a long series with $\rho_k=r^k$ and $r=-1/2$, what is the approximate ratio $N_{\rm eff}/N$? Does this denote a literal count of independent observations?
:::


**Solution to Exercise 11.3 - Use negative correlation**

The ratio is $(1-r)/(1+r)=3$. It is a variance-equivalent quantity, not a literal count of independent observations.

::: {.tb-exercise}
**Exercise 11.4 - Invert a normalization**

*Application.* If $z=(x-m)/(s+\epsilon)$, derive the inverse and state what dimensions $\epsilon$ must have.
:::


**Solution to Exercise 11.4 - Invert a normalization**

$x=(s+\epsilon)z+m$. The scale $\epsilon$ must have the same dimensions as $x$ and $s$ so the sum and resulting dimensionless $z$ are meaningful.

::: {.tb-exercise}
**Exercise 11.5 - Connect the chapter results**

*Synthesis.* Can ten overlapping windows from one run be assumed independent? For $r=0.8$, how many variance-equivalent samples do $900$ long-series samples supply approximately? Why does predicting the conditional mean not remove conditional variance?
:::

**Solution to Exercise 11.5 - Connect the chapter results**

Overlap shares observations and usually creates dependence; independence requires evidence about the sampling process. The geometric-correlation approximation gives $900/9=100$ variance-equivalent samples. Predicting $m(X)$ removes the squared bias term in (11.3), but not the remaining conditional variance, which concerns information absent from $X$.

## Chapter 12

::: {.tb-exercise}
**Exercise 12.1 - A degree-two kernel**

*Application.* For $k(t)=P_2(t)$ under $d\Omega$, find the only nonzero multiplier.
:::


**Solution to Exercise 12.1 - A degree-two kernel**

Legendre orthogonality gives $\kappa_2=2\pi\int_{-1}^1P_2^2dt=4\pi/5$; every other degree vanishes.

::: {.tb-exercise}
**Exercise 12.2 - Distinguish invariance and equivariance**

*Conceptual.* Is the area integral of a scalar field invariant or equivariant under rotation? What about the scalar field itself under the identity map?
:::


**Solution to Exercise 12.2 - Distinguish invariance and equivariance**

The area integral is invariant. The identity field map is equivariant: rotating before or after the identity gives the same rotated field.

::: {.tb-exercise}
**Exercise 12.3 - Detect a reality violation**

*Counterexample.* A scalar Fourier filter has $R(1)=i$ and $R(-1)=i$. Applied to $\cos x$, does it preserve a real field? What paired value would be needed?
:::


**Solution to Exercise 12.3 - Detect a reality violation**

It produces $i\cos x$, so it does not preserve reality. It needs $R(-1)=\overline{R(1)}=-i$.

::: {.tb-exercise}
**Exercise 12.4 - Change physical radius at fixed angular shape**

*Application.* In (12.6), double $R$ while keeping $A$ and $\kappa$ fixed. What happens to the decay time and to the initial area-mean square?
:::


**Solution to Exercise 12.4 - Change physical radius at fixed angular shape**

The decay time $R^2/(6\kappa)$ becomes four times larger. The initial area-mean square stays $4A^2/45$ because its angular shape and amplitude are unchanged.

::: {.tb-exercise}
**Exercise 12.5 - Connect the chapter results**

*Synthesis.* For the spherical kernel $k(t)=t$, which degrees survive, and what is their multiplier? Does allowing a different coefficient for each $m$ preserve all rotations? What must be specified before calling a model's error "small"?
:::


**Solution to Exercise 12.5 - Connect the chapter results**

$k(t)=P_1(t)$ has only degree one and multiplier $\kappa_1=4\pi/3$ by (12.2). Arbitrary order-dependent coefficients generally fail to commute with rotations that mix orders. A claim about error needs the output variable, units or normalization, norm and spatial weights, target distribution, sampling unit, and comparison scale.


::: {.tb-exercise}
**Exercise 12.6 - Bound an integral operator**

*Independent proof.* Let $K$ be a measurable kernel and define the nonnegative constant $C_K$ by

$$
C_K^2=\int_D\int_D|K(x,y)|^2d\nu(y)d\nu(x)<\infty.
$$

For $f\in L^2(D,d\nu)$, use Cauchy-Schwarz at fixed $x$, then integrate, to prove $\|\mathcal Kf\|_2\le C_K\|f\|_2$. Apply the bound to two $L^2$ inputs to describe noise amplification.
:::

**Solution to Exercise 12.6 - Bound an integral operator**

At almost every $x$, $|\mathcal Kf(x)|^2\le(\int|K(x,y)|^2d\nu(y))\|f\|_2^2$. Integrating in $x$ gives $\|\mathcal Kf\|_2^2\le C_K^2\|f\|_2^2$. By linearity, $\|\mathcal Kf-\mathcal Kg\|_2\le C_K\|f-g\|_2$, a bound on the amplification of an input perturbation.


# Supplementary background

## Chapter 2

::: {.tb-result}
**Result 2.4 - Hessian test at a critical point (quoted)**

The Hessian is symmetric for $C^2$ functions because mixed partial derivatives commute. A critical point has $\nabla f=0$; a positive-definite Hessian at a critical point, meaning $\mathbf h^{\mathsf T}H_f\mathbf h>0$ for every nonzero $\mathbf h$, implies a strict local minimum. This is the second-derivative test, quoted under the stated smoothness conditions [@ArfkenWeber2005, Section 5.6].
:::


::: {.tb-example}
**Example 2.7 - An integral with a polynomial factor**

Take $f=x$, $g'=e^x$, $g=e^x$ to obtain $\int_0^1xe^x dx=[xe^x]_0^1-\int_0^1e^x dx=e-(e-1)=1$. The multivariable chain rule is the same local-linearization rule applied to a trajectory.
:::



## Chapter 4

::: {.tb-definition}
**Definition 4.13 - Test functions, distributions, and point sources**

A test function $\eta\in C_c^\infty(D)$ is infinitely differentiable and zero outside a closed bounded subset lying inside $D$ (compact support). A distribution $T$ is a linear rule assigning a scalar $T[\eta]$ to each test function, continuous in the following sense: if all test functions have support in one fixed compact subset and every derivative converges uniformly to zero, their values under $T$ tend to zero. A locally integrable function (one integrable on every compact subset of $D$) defines $T_f[\eta]=\int_D f\eta$. The Dirac delta at $x_0$ is the distribution $\delta_{x_0}[\eta]=\eta(x_0)$; it is not an ordinary function of infinite height.
:::


::: {.tb-definition}
**Definition 4.14 - Distributional and weak derivatives**

$$
T_f'[\eta]=-T_f[\eta'],\qquad
\int f\eta'=-\int g\eta\ \Longrightarrow\ g=\partial_x f
\text{ in the weak sense}.
\tag{4.5}
$$

The integral equality must hold for every test function $\eta$; it defines an ordinary weak derivative when the distribution is represented by the locally integrable function $g$.
:::


::: {.tb-example}
**Example 4.15 - The derivative of a step**

There is no boundary term because the test function vanishes near the boundary. For the step $H(x)=0$ for $x<0$, $H(x)=1$ for $x>0$,
$T_H'[\eta]=-\int_0^\infty\eta'(x)dx=\eta(0)$, so $H'=\delta_0$ as distributions. Values at $x=0$ do not affect this identity.
:::


::: {.tb-definition}
**Definition 4.16 - First-order energy spaces**

The Sobolev space $H^1(D)$ consists of $L^2$ functions whose first weak partial derivatives are also in $L^2$. With dimensionless coordinates, its norm is $\|f\|_{H^1}^2=\|f\|_2^2+\sum_j\|\partial_jf\|_2^2$. With dimensional coordinates one can insert a reference length squared on the derivative terms; otherwise the displayed sum mixes units. $H_0^1(D)$ consists of all limits in the $H^1$ norm of sequences of compactly supported smooth functions. On a sufficiently regular bounded domain it encodes zero boundary values. This functional-analytic notation is an explicit extension of AW's energy and integration-by-parts methods; no general Sobolev embedding theorem is needed here.
:::



## Chapter 5

::: {.tb-result}
**Result 5.4 - Matrix exponential evolution**

For a constant finite matrix $A$, the initial-value problem $\mathbf a\prime=A\mathbf a$ has solution $\mathbf a(t)=e^{tA}\mathbf a(0)$, with $e^{tA}=\sum_{n\ge0}t^nA^n/n!$.
:::


::: {.tb-remark}
**Remark 5.5 - Modes and transient growth**

If $A$ has an eigenbasis, each eigencomponent evolves as $e^{\lambda_jt}$. Eigenvalues alone need not describe transient growth for a nonnormal matrix ($AA^*\ne A^*A$); we use orthogonal diagonalization only when its hypotheses hold.
:::


::: {.tb-definition}
**Definition 5.17 - Green's function for a chosen measure**

For a specified operator domain and boundary conditions, $G(x,y)$ is a response to a point source: $\mathcal L_xG=\delta_\nu(x,y)$, where $\int\delta_\nu(x,y)f(y)d\nu(y)=f(x)$.
:::


::: {.tb-result}
**Result 5.18 - Inverse as an eigenfunction kernel**

Suppose $\mathcal L$ has a complete orthonormal eigenbasis $e_n$ in $L^2(d\nu)$, real nonzero eigenvalues, and an inverse on the data under discussion. Then, in the appropriate norm or distributional interpretation,

$$
G(x,y)=\sum_n\frac{e_n(x)\overline{e_n(y)}}{\lambda_n},
\qquad u(x)=\int G(x,y)f(y)d\nu(y).
\tag{5.7}
$$
:::


::: {.tb-result}
**Result 5.19 - A null mode imposes compatibility**

Let $\mathcal L$ be self-adjoint in $L^2(d\nu)$ with a complete orthonormal eigenbasis and only one normalized null mode $e_0$. Assume it is invertible on the orthogonal complement of $e_0$. Then $\mathcal Lu=f$ is solvable exactly for $\langle f,e_0\rangle=0$ on that inverse domain. Removing the null mode from (5.7) gives $\mathcal L_xG=\delta_\nu-e_0(x)\overline{e_0(y)}$; choosing solution coefficient $u_0=0$ fixes the remaining null-mode freedom.
:::


::: {.tb-example}
**Example 5.20 - A one-dimensional Dirichlet Green function**

For a direct check, on $0<x<d$ the Dirichlet Green's function of $-d^2/dx^2$ is $G(x,y)=x_<(d-x_>)/d$, where $x_<=\min(x,y)$ and $x_>=\max(x,y)$. It vanishes at the endpoints, is continuous at $x=y$, and its derivative in $x$ jumps by $-1$. Therefore $-\partial_x^2G=\delta(x-y)$, with the required sign.
:::



## Chapter 6

::: {.tb-definition}
**Definition 6.10 - Weak Dirichlet formulation**

For real $f\in L^2(D)$, $-\Delta u=f$, and zero Dirichlet data, a weak solution $u\in H_0^1(D)$ satisfies

$$
\int_D\nabla u\cdot\nabla\eta\,dV=\int_Df\eta\,dV
\quad\text{for every real }\eta\in H_0^1(D).
\tag{6.3}
$$
:::


::: {.tb-result}
**Result 6.11 - Variational equation and weak existence**

For real $f\in L^2(D)$ on a bounded smooth domain with zero Dirichlet data, the stationary points of $\mathcal J[u]=\frac12\int_D|\nabla u|^2dV-\int_Dfu\,dV$ satisfy (6.3). A unique solution exists in $H_0^1(D)$; existence is a quoted weak Dirichlet theorem [@HunterPDE, Section 4.5].
:::


::: {.tb-counterexample}
**Counterexample 6.14 - Nonlinear transport need not stay smooth**

For nonlinear transport, $u_t+uu_x=0$ carries each initial value at its own speed; characteristics can cross, after which a classical differentiable solution fails and a conservation-law weak solution needs an additional admissibility rule. For a concrete smooth periodic initial field $u_0(\xi)=-\sin\xi$, a characteristic is $x(\xi,t)=\xi-t\sin\xi$. Its derivative $\partial x/\partial\xi=1-t\cos\xi$ first vanishes at $t=1$, so the smooth invertible characteristic map fails there. For $t>1$ nearby characteristics cross. No further shock theory is needed here.
:::


::: {.tb-result}
**Result 6.18 - Wave energy with no boundary flux**

For a sufficiently smooth real solution of $u_{tt}=c^2\Delta u$ with constant $c>0$, define $E=\tfrac12\int_D(u_t^2+c^2|\nabla u|^2)dV$. If the boundary flux satisfies $\int_{\partial D}u_t\partial_nu\,dA=0$, then $E$ is constant. Homogeneous fixed Dirichlet, homogeneous Neumann, and matching periodic data supply this condition.
:::



## Chapter 7

::: {.tb-definition}
**Definition 7.10 - Angular-wavenumber Fourier pair**

For $f\in L^1(\mathbb R)$ define the angular-wavenumber transform, with the following sign convention:

$$
\widehat f(k)=\int_{\mathbb R}f(x)e^{-ikx}dx,
\qquad f(x)=\frac1{2\pi}\int_{\mathbb R}\widehat f(k)e^{ikx}dk.
\tag{7.5}
$$
:::


::: {.tb-result}
**Result 7.11 - Fourier inversion and its sense of convergence (quoted)**

The inverse formula holds, for example, for smooth rapidly decaying functions. More generally, integrability of both $f$ and $\widehat f$ gives the continuous representative almost everywhere; $L^2$ inversion is in norm and uses the Plancherel extension, not necessarily an absolutely convergent integral. A rapidly decaying smooth function and all its derivatives decay faster than every inverse power of $|x|$. [@ArfkenWeber2005, Section 15.3].
:::


::: {.tb-example}
**Example 7.12 - The continuum limit fixes the inverse factor**

To see the factor $1/(2\pi)$, put the periodic problem on $[-d/2,d/2]$ and define $\Delta k=2\pi/d$. Then $c_n=d^{-1}\int f(x)e^{-ik_nx}dx\approx\widehat f(k_n)\Delta k/(2\pi)$. As $d\to\infty$, the Fourier sum becomes the integral in (7.5), under suitable decay assumptions. AW often uses a symmetric $1/\sqrt{2\pi}$ normalization and the opposite forward sign; coefficients must be converted before comparison.
:::


::: {.tb-result}
**Result 7.13 - Differentiation, translation, and Plancherel**

For smooth rapidly decaying $f$, with $\mathcal F$ denoting (7.5) and $a$ a spatial shift,

$$
\begin{aligned}
\widehat{f'}(k)&=ik\widehat f(k),\qquad \widehat{f''}(k)=-k^2\widehat f(k),\\
\mathcal F[f(x-a)](k)&=e^{-ika}\widehat f(k),\\
\int_{\mathbb R}|f|^2dx&=\frac1{2\pi}\int_{\mathbb R}|\widehat f|^2dk.
\end{aligned}
\tag{7.6}
$$

The last identity extends to $L^2$ by the Plancherel theorem.
:::


::: {.tb-remark}
**Remark 7.14 - Dimensions and cyclic frequency**

The symbol $\mathcal F$ denotes the transform in (7.5), and $a$ is a spatial shift. With $[x]=\mathrm m$ and $[f]=U$, $[k]=\mathrm m^{-1}$ and $[\widehat f]=U\,\mathrm m$. A transform with cyclic frequency $\xi=k/(2\pi)$ instead has $e^{-2\pi i\xi x}$ and no inverse $1/(2\pi)$ prefactor. The variable and the measure change together.
:::


::: {.tb-definition}
**Definition 7.15 - Whole-line convolution**

For integrable $f,g$, define convolution by $(f*g)(x)=\int_{\mathbb R}f(y)g(x-y)dy$.
:::


::: {.tb-result}
**Result 7.16 - Convolution becomes multiplication**

If $f,g\in L^1(\mathbb R)$, their convolution has transform

$$
\widehat{f*g}(k)
=\int\!\int f(y)g(z)e^{-ik(y+z)}dy\,dz
=\widehat f(k)\widehat g(k).
\tag{7.7}
$$
:::


::: {.tb-remark}
**Remark 7.17 - Products couple wavenumbers**

Absolute integrability justifies changing the integration order. A product instead becomes $\widehat{fg}(k)=(2\pi)^{-1}(\widehat f*\widehat g)(k)$, when the functions have enough integrability. Thus nonlinear multiplication couples frequencies rather than acting diagonally.
:::


::: {.tb-model}
**Model 7.18 - Diffusion on the whole line**

Take $u_t=\kappa u_{xx}$, $\kappa>0$, on $\mathbb R$, with smooth rapidly decaying initial data $u_0$. We seek the field at $t>0$.
:::


::: {.tb-result}
**Result 7.19 - Heat evolution is Gaussian smoothing**

In this model the Fourier amplitudes and physical solution are

$$
\widehat u(k,t)=e^{-\kappa k^2t}\widehat u_0(k),
\qquad u(x,t)=(G_t*u_0)(x),
\qquad G_t(x)=\frac{e^{-x^2/(4\kappa t)}}{\sqrt{4\pi\kappa t}},\quad t>0.
\tag{7.8}
$$
:::



## Chapter 8

::: {.tb-result}
**Result 8.3 - Power-series recurrence at order zero**

For $m=0$ and a power-series solution $\Theta=\sum_{j\ge0}a_j\mu^j$ near zero,

$$
a_{j+2}=\frac{j(j+1)-\Lambda}{(j+2)(j+1)}a_j.
\tag{8.2}
$$
:::


::: {.tb-definition}
**Definition 8.19 - A harmonic tangent field**

A smooth tangent field with zero surface divergence and zero radial curl is called a harmonic tangent field.
:::



## Chapter 11

::: {.tb-definition}
**Definition 11.15 - Conditional mean and conditional variance**

For predictor information $X$ and square-integrable scalar target $Y$, the conditional expectation $m(X)=\mathbb E[Y\mid X]$ is the mean given that information; it is characterized by $\mathbb E[(Y-m(X))h(X)]=0$ for suitable functions $h$. For a square-integrable predictor $a(X)$, the conditional variance is $\operatorname{Var}(Y\mid X)=\mathbb E[(Y-m(X))^2\mid X]$.
:::


::: {.tb-result}
**Result 11.16 - The conditional mean minimizes quadratic risk**

Let $Y$ and the predictor $a(X)$ have finite second moments. For $m(X)=\mathbb E[Y\mid X]$,

$$
\mathbb E[(Y-a(X))^2\mid X]
=\operatorname{Var}(Y\mid X)+[m(X)-a(X)]^2.
\tag{11.3}
$$

Consequently $a(X)=m(X)$ minimizes expected squared error.
:::


::: {.tb-definition}
**Definition 11.17 - Affine normalization for learning**

For a scalar training variable $x$, a mean $m$, standard deviation $s$, and small positive $\epsilon$ in the same units as $x$, affine normalization is $z=(x-m)/(s+\epsilon)$, with inverse $x=(s+\epsilon)z+m$. Fit these scales on training data only to avoid using held-out information. Equal sample weights for a numerical scaling convention need not coincide with physical area weights for a climatological mean. One changes coordinates for learning; the other defines an observable.
:::



## Chapter 12

::: {.tb-definition}
**Definition 12.1 - Integral kernel and its measure**

For input function $f$ on a domain $D$ with measure $d\nu$, an integral operator has the form

$$
(\mathcal Kf)(x)=\int_DK(x,y)f(y)d\nu(y).
\tag{12.1}
$$

The kernel $K(x,y)$ weights the influence of source point $y$ on output point $x$. This operator is linear when $K$ is fixed; a kernel depending on $f$ can produce a nonlinear overall map. Its physical units must combine those of $f$ and $d\nu$ to give the output units. The Green's operator (5.7) is one example.
:::


::: {.tb-result}
**Result 12.2 - Translation-invariant kernels on a periodic interval**

Let $f,k\in L^2([0,d])$ be periodic, with $K(x,y)=k(x-y)$. Write $k_n=2\pi n/d$ for angular wavenumber and $f_n$ for the coefficients of $f$ in the basis $e^{ik_nx}$. Define the kernel coefficients by $\beta_n=d^{-1}\int_0^d k(z)e^{-ik_nz}dz$. Under normalized integration $dy/d$, the operator has coefficients $(\mathcal Kf)_n=\beta_nf_n$. Under unnormalized $dy$ the multiplier is $d\beta_n$. The measure and coefficient normalization determine the factor together.
:::


::: {.tb-assumption}
**Assumption 12.3 - Square-integrable isotropic scalar kernel**

On the unit sphere, assume $k\in L^2([-1,1])$ and $f\in L^2(S^2,d\Omega)$, and interpret the expansions in $L^2$. Let $K(\mathbf n,\mathbf n')=k(\mathbf n\cdot\mathbf n')$ be isotropic, meaning dependent only on angular separation.
:::


::: {.tb-result}
**Result 12.4 - Isotropic spherical multiplier**

For $k\in L^2([-1,1])$ and $f\in L^2(S^2,d\Omega)$, let $a_\ell=(2\ell+1)\int_{-1}^1 k(t)P_\ell(t)dt/2$. The isotropic kernel $k(\mathbf n\cdot\mathbf n\prime)$ acting under solid-angle measure has the same multiplier for every order of a fixed degree:

$$
(\mathcal Kf)_\ell^m=\kappa_\ell f_\ell^m,
\qquad \kappa_\ell=\frac{4\pi a_\ell}{2\ell+1}
=2\pi\int_{-1}^1k(t)P_\ell(t)dt.
\tag{12.2}
$$
:::


::: {.tb-example}
**Example 12.5 - Constant kernel and a normalization check**

The same $\kappa_\ell$ acts for every $m$. For $k=1$, only $\kappa_0=4\pi$ survives and $\mathcal Kf=\int f\,d\Omega$ is constant, verifying the normalization. An integral under physical area $dA'$ supplies an additional $R^2$. An arbitrary position-dependent kernel couples harmonic modes; choosing spherical harmonics alone does not make an operator diagonal.
:::


::: {.tb-definition}
**Definition 12.6 - Rotations and scalar equivariance**

A group is a set of transformations closed under composition, with an identity, an inverse for every transformation, and associative composition. The rotation group $SO(3)$ consists of real $3\times3$ matrices $Q$ satisfying $Q^{\mathsf T}Q=I$ and $\det Q=1$. On scalar fields define the rotation action $(T_Qf)(\mathbf n)=f(Q^{-1}\mathbf n)$. A scalar-to-scalar map $\mathcal G$ is rotation-equivariant if

$$
\mathcal G(T_Qf)=T_Q\mathcal G(f)\quad\text{for every }Q\in SO(3).
\tag{12.3}
$$
:::


::: {.tb-definition}
**Definition 12.7 - Invariance and vector-field rotation**

It is invariant if $\mathcal G(T_Qf)=\mathcal G(f)$, as for an area integral. A vector field uses the action $T_Q\mathbf v(\mathbf n)=Q\mathbf v(Q^{-1}\mathbf n)$ instead; rotating only scalar component images misses the vector rotation.
:::


::: {.tb-result}
**Result 12.8 - Order-independent multipliers commute with rotations**

Rotations mix orders within a fixed degree. Consequently, a scalar linear multiplier shared by every $m$ at degree $\ell$ commutes with rotations; a separate arbitrary multiplier for each $m$ generally does not. An isotropic kernel satisfies this property by (12.2). Multiple scalar channels can mix through one channel matrix per degree, still shared across orders.
:::


::: {.tb-remark}
**Remark 12.9 - Preferred axes and discretization**

These statements concern full rotations of scalar fields with no preferred direction. A rotating planet has a specified rotation axis: holding that axis fixed reduces the physical symmetry. Geographic positional features, direction-dependent forcing, or latitude-dependent coefficients can deliberately reduce it. Continuous equivariance also does not guarantee exact discrete equivariance after approximate quadrature and unresolved nonlinear products.
:::


::: {.tb-definition}
**Definition 12.10 - Function-to-function learning and empirical risk**

Let $\mathcal G$ map an input field $a$ (an initial condition, forcing, or coefficient) to an output field $u$. A PDE solution map is an example; it can be nonlinear even though parts of its solver are linear. A parameter vector $\vartheta\in\mathbb R^p$ defines an approximation $\mathcal G_\vartheta$. For training pairs $(a_j,u_j)$, $j=1,\ldots,N$, a quadratic empirical risk is

$$
\mathcal R_N(\vartheta)=\frac1N\sum_{j=1}^N
\|\mathcal G_\vartheta(a_j)-u_j\|_Y^2,
\tag{12.4}
$$

where $\|\cdot\|_Y$ is a specified output norm, including its spatial weights and units. Empirical means refer to this finite dataset; population risk is the expectation under a stated distribution. Good training fit alone proves neither small held-out risk nor correct behavior outside the training distribution.
:::


::: {.tb-model}
**Model 12.11 - A spectral hidden-field update**

A common hidden-field update, with layer index $r$, is

$$
v_{r+1}(x)=\sigma\left(W_rv_r(x)+b_r(x)
+\mathcal T^{-1}\!\left[R_r\,\mathcal T v_r\right](x)\right).
\tag{12.5}
$$
:::


::: {.tb-definition}
**Definition 12.12 - Channels, activation, and spectral weights**

Here $v_r(x)$ is a vector of real scalar features (channels); $W_r$ is a channel matrix applied at each point; $b_r$ is a bias; $\sigma$ is a nonlinear activation applied to each component, for example $\max(0,z)$ for real $z$; $\mathcal T$ is Fourier or spherical harmonic analysis; $R_r$ is a learned spectral channel matrix, possibly truncated by degree; and $\mathcal T^{-1}$ synthesizes a field.
:::


::: {.tb-result}
**Result 12.13 - Spectral constraints preserve real features**

The real formulation requires real $W_r,b_r$ and conjugate-compatible spectral weights: Fourier matrices satisfy $R_r(-n)=\overline{R_r(n)}$, with real weights at self-conjugate zero and Nyquist modes. A spherical matrix shared across all orders of a degree must be real to preserve $f_\ell^{-m}=(-1)^m\overline{f_\ell^m}$. These conditions keep synthesis real before the real activation. A complex architecture instead needs an explicitly chosen complex activation.
:::


::: {.tb-definition}
**Definition 12.14 - Pointwise maps and finite-parameter gradient updates**

Input and output pointwise maps convert between physical variables and hidden features. The chain rule computes derivatives of (12.4) with respect to $\vartheta$; a gradient update $\vartheta\leftarrow\vartheta-\eta\nabla_\vartheta\mathcal R_N$ uses positive step size $\eta$. Learning these finite parameters does not mean optimizing directly over every possible function.
:::


::: {.tb-remark}
**Remark 12.15 - Equivariance and resolution require the whole model**

For a rotation-equivariant scalar spherical spectral layer, $R_r$ must be shared across $m$ at fixed $\ell$, and the remaining operations must respect the same action. Spatial nonlinearities create higher degrees, so truncation and sampling again matter. A fixed-parameter continuum formulation can be evaluated at several resolutions, but accuracy transfer still depends on quadrature, resolved scales, data, and the complete architecture. It is not established by matching array dimensions.
:::


::: {.tb-model}
**Model 12.16 - A degree-two diffusion initial condition**

Let the physical sphere have radius $R$, diffusivity $\kappa>0$, and real initial scalar $u_0=A(\mu^2-1/3)$, where $A$ is an amplitude with units $U$. Set no forcing and solve $u_t=\kappa\Delta_su$.
:::


::: {.tb-result}
**Result 12.17 - One mode through the complete analytic chain**

For the preceding model with amplitude $A$ in units $U$,

$$
u(\mu,t)=A(\mu^2-1/3)e^{-6\kappa t/R^2},
\qquad \langle u\rangle_A=0,
\qquad \langle u^2\rangle_A=\frac{4A^2}{45}e^{-12\kappa t/R^2}.
\tag{12.6}
$$
:::


::: {.tb-example}
**Example 12.18 - Representation, integration, and a stable time step**

For the mean square, integrate $\mu^4-2\mu^2/3+1/9$ under $d\mu/2$ to get $1/5-2/9+1/9=4/45$. A degree-$2$ harmonic representation is exact. Three Gaussian latitudes integrate its squared amplitude (degree four) exactly, and five equally spaced longitudes suffice for general degree-$2$ recovery. The decay time is $R^2/(6\kappa)$; a forward-Euler update is stable for this isolated mode if $\Delta t\le R^2/(3\kappa)$.
:::


::: {.tb-remark}
**Remark 12.19 - What an exact example verifies**

The time-$t$ solution operator has multiplier $e^{-\kappa\ell(\ell+1)t/R^2}$ at every degree. An isotropic learned linear map could approximate these multipliers. Changing a cutoff changes representable inputs; changing $R$ changes physical decay; an incorrect area rule changes reported mean-square error. Agreement on one sampled field does not verify all these properties. If $A$ is random with finite second moment, ensemble mean square replaces $A^2$ by $\mathbb EA^2$, which is a different average from the spatial one.
:::
