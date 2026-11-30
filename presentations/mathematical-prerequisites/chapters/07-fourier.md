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
