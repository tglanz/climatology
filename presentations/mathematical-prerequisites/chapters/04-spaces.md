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
