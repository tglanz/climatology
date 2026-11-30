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
