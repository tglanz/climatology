# CS master's thesis options: learning long-run statistics from short trajectories

## Purpose and recommendation

Research snapshot: 2026-11-30. Scope: a CS master's thesis built around observation-only statistical prediction. The predictor receives vorticity, not forcing controls. The predictor returns a long-run zonal-wind mean in one inference. Training may use configuration identities and independent realizations. The [CS prior-art catalog](/Users/tal.glanzman/own/climatology/docs/cs-previous-art-261130.md) records the relevant foundations. The [physical catalog](/Users/tal.glanzman/own/climatology/docs/previous-art-261130.md) records the application precedents.

**Recommended first investigation:** extend noisy-label learning to hidden-forcing trajectory inputs. Test independent-replica supervision before designing a more elaborate method. The central candidate contribution is a training procedure and analysis for correlated, imperfect statistical supervision. Independent pairing alone is an established statistical idea. A successful thesis needs an additional demonstrated benefit or a substantive analysis beyond that identity.

Existing work is a foundation. Adapting a prior method can support a thesis when the extension addresses a precise limitation. A new architecture is optional. A renamed combination of standard components is insufficient evidence of methodological novelty. Supervisor acceptance and literature priority remain unresolved.

The proposals below are alternatives. Choose one core topic. Do not combine all five into one thesis. Schedule estimates assume part-time research over roughly one semester after the existing pipeline is usable. No model training, simulator campaign, or assessment of the user's larger experiment was performed for this exploration.

## Learning problem

Let $\theta$ denote hidden physical controls. Let $r$ index an independent realization. Let $X_{\theta,r,K}$ denote $K$ vorticity observations. Let $U_{\theta,r}(t)$ denote the zonal-wind profile. Assume an appropriate stationary regime with a finite mean

$$
C(\theta)=\mathbb E_{\pi_\theta}[U].
$$

The forcing distribution belongs to the tested family. The predictor does not receive $\theta$. Under squared loss, the population-optimal predictor is

$$
f^*(X)=\mathbb E[C(\theta)\mid X].
$$

This is an inference over hidden regimes under the training distribution. Finite observations may leave irreducible ambiguity. Arbitrary unseen forcing laws and unique parameter identification are not required claims. Predicting one mean does not recover the full invariant measure.

A finite label of duration $T$ can be written

$$
Y_{\theta,r,T}=C(\theta)+b_T(\theta)+\epsilon_{\theta,r,T},
\qquad
\mathbb E[\epsilon_{\theta,r,T}\mid\theta]=0.
$$

Here $b_T$ represents initialization or selection bias. Dependence within a stationary trajectory affects the label variance even when $b_T=0$. Independent realizations can remove input/target noise dependence. Independence does not remove $b_T$.

This framing extends noisy-label and amortized-inference foundations; it does not claim those principles as new. See [Noise2Noise](https://proceedings.mlr.press/v80/lehtinen18a.html) and [neural Bayes estimators](https://arxiv.org/html/2208.12942v5).

## What the current code already provides

These are source observations, not conclusions about trained runs.

| Current behavior | Source | Research implication |
|---|---|---|
| Time snapshots become input channels; each trajectory supplies one repeated target | [sample construction](/Users/tal.glanzman/own/climatology/ml/src/ml/data/simulation_data.py) | Cross-replica target selection needs an explicit sampler |
| The ordinary dataset loader returns only $(x,y)$ | [dataset](/Users/tal.glanzman/own/climatology/ml/src/ml/data/isca_dataset.py) | Training currently lacks replicate-aware batches |
| Prepared artifacts retain trajectory ownership and target tables | [prepared artifacts](/Users/tal.glanzman/own/climatology/ml/src/ml/data/prepared.py) | Identities can support grouping without exposing controls to the model |
| Configuration replicas stay in one split | [split validation](/Users/tal.glanzman/own/climatology/ml/src/ml/data/splits.py) | Preserve this boundary during pairing and calibration |
| MSE is available; the configuration default is weighted relative L2 | [loss](/Users/tal.glanzman/own/climatology/ml/src/ml/training/loss.py), [configuration](/Users/tal.glanzman/own/climatology/ml/src/ml/config.py) | State the elicited statistic before borrowing mean-risk guarantees |
| The relative loss averages unsquared error-norm ratios | [error definitions](/Users/tal.glanzman/own/climatology/ml/src/ml/diagnostics/errors.py) | The optimum need not be the conditional mean |
| Field, profile, and Legendre output heads already exist | [model](/Users/tal.glanzman/own/climatology/ml/src/ml/training/model.py) | Adding those heads is not an unimplemented thesis contribution |
| Reporting includes parameter references, replica variability, and per-window predictions | [evaluation contract](/Users/tal.glanzman/own/climatology/docs/model-evaluation.md) | Reuse the protocol; do not treat previous scores as current evidence |

The [older thesis note](/Users/tal.glanzman/own/climatology/ai-knowledege/thesis-exploration.md) contains hypotheses and historical descriptions. It is not an authoritative current implementation or novelty audit. In particular, latent-regime inference has established precedents. A mean profile is not an invariant measure. Uniform-longitude averaging already extracts the discrete zero-longitude mode; a spectral readout alone does not establish a superior symmetry guarantee. Physical coordinates and the entire architecture determine symmetry behavior.

## 1. Independent-replica supervision for statistical prediction

**Candidate title:** Learning stationary means from short observations and imperfect trajectory labels.

**Research question:** Can a replicate-aware training protocol improve observation-to-mean prediction at a fixed simulation budget?

**Foundation to extend:** [Noise2Noise](https://proceedings.mlr.press/v80/lehtinen18a.html), [PTNO](https://arxiv.org/html/2609.40090v1), and [unbiased MCMC](https://arxiv.org/abs/1708.03625). The proposed extension introduces hidden controls and dependent trajectory observations.

**Scoped method:** Pair an input from realization $r$ with a label from another realization $s$ of the same configuration. Exclude $r$ from any pooled target. Use squared loss for the mean-estimation claim. Use fixed training-only scaling. Separate label variance from detectable transient bias. Compare independent pairing with leave-one-replica-out pooled targets before adding a correction or regularizer. If batch sampling favors reliable configurations, use an explicit importance correction to preserve the intended configuration distribution.

**Analysis to deliver:** Establish the risk identity under conditional unbiasedness. Quantify the residual cross term when the assumption fails. Explain how correlated labels change estimator variance. Any finite-sample guarantee needs explicit mixing, boundedness, or moment assumptions. Do not promise a theorem for full BVE dynamics.

**Minimum experiments:** One analytically tractable AR(1) family and the existing BVE family. Vary label duration and number of training replicas. Hold input duration fixed initially. Compare same-trajectory, separated same-trajectory, independent-replica, pooled-label, and long-reference training. Keep the encoder and optimizer fixed.

**Success:** Improve held-out-configuration error or reach the same error with lower charged simulation cost. Show the benefit across training seeds and label budgets. Preserve between-configuration response.

**Stop or narrow:** If plain independent-pair MSE matches the proposed method, report the adaptation honestly. Do not claim a new learning algorithm. If initialization bias dominates, longer labels or a validated bias model are necessary.

**Boundary:** No new coupling algorithm for Isca. No full invariant-density prediction. No foundation-model pretraining.

**Effort:** Moderate; strongest fit to the existing data ownership and training code.

## 2. Temporal representations for hidden-regime statistical inference

**Candidate title:** Target-aware temporal summaries for direct statistical prediction.

**Research question:** Which temporal information improves mean prediction beyond instantaneous fields and simple averaged features?

**Foundation to extend:** [PEN](https://proceedings.mlr.press/v97/wiqvist19a.html), [neural Bayes estimation](https://arxiv.org/html/2208.12942v5), and [contrastive invariant features](https://arxiv.org/html/2306.01187v3).

**Scoped method:** Keep one shared spatial encoder. Compare ordered short-block encoding with snapshot pooling and pooled block features. Preserve time order inside each block. Supply block spacing when sampling varies. Compare ordinary supervised training with independent-replica feature alignment. Configuration identity may define training pairs; the predictor still receives observations only.

**Possible extension:** Make representation learning target-aware. Encourage agreement across realizations without discarding information needed for distinct mean responses. Compare against direct supervision and a straightforward adaptation of Jiang's encoder. Pair selection or an extra loss alone is not established novelty.

**Minimum experiments:** AR(1) controls with matched marginal distributions but different correlations, followed by BVE. Use an analytic target that actually depends on correlations in the toy test, such as lag-one covariance. On BVE, keep the climatological mean target. Sweep observation count at fixed cadence. Separately test fixed-count observations at different spacing. Shuffle order and remove eddies as diagnostic ablations.

**Success:** A temporal representation improves the accuracy/data-cost frontier on configurations excluded from training. Benefits must survive matched parameter counts and independent target evaluation.

**Stop or narrow:** If temporal shuffling has no effect, an order-sensitive model is not justified for the tested regime. If simple moment features match the encoder, study the simpler estimator.

**Boundary:** Do not assume arbitrary snapshot permutations preserve a Markov likelihood. Hidden colored forcing can make the observed vorticity process non-Markovian. Do not claim explicit forcing recovery without evaluating that target.

**Effort:** Moderate; best alternative if representation design is the preferred CS artifact.

## 3. One-inference uncertainty for a latent climatological mean

**Candidate title:** Calibrating statistical predictors against noisy reference averages.

**Research question:** Can prediction sets cover a shared climatological mean when calibration labels are finite-run estimates?

**Foundation to extend:** [split conformal under dependence](https://jmlr.org/papers/v25/23-1553.html) and [confidence sequences](https://arxiv.org/abs/1810.08240). Coverage for observed labels is an existing starting point.

**Scoped method:** Retain a deterministic point model. Fit a configuration-level uncertainty procedure using independent replica means. Separate estimated reference uncertainty from predictor error. Begin with scalar profile coefficients. Extend to one weighted whole-profile error score only if the scalar analysis works.

**Minimum experiments:** A toy family with known stationary expectations, then BVE configurations with independently constructed references. Compare naive finite-label calibration, long-reference calibration, and the proposed correction. Report coverage and interval width. Reserve calibration configurations before model selection.

**Success:** Match specified marginal coverage with narrower intervals or fewer reference simulations than conservative baselines.

**Stop or narrow:** If reference bias cannot be bounded, claim coverage of the finite reference target only. Do not claim exact latent-mean coverage. Non-exchangeability penalties do not automatically handle arbitrary parameter extrapolation.

**Boundary:** Fixed input duration and one point-model inference. No online stopping guarantee. No requirement for stochastic point predictions. A pointwise latitude interval is not simultaneous profile coverage.

**Effort:** Moderate to high; a statistics-oriented advisor would be useful.

## 4. Allocating a training simulation budget

**Candidate title:** Cost-aware data generation for learning statistical functionals.

**Research question:** Should the next compute unit extend an existing run, start another realization, or add a new physical configuration?

**Foundation to extend:** [stochastic kriging](https://pubsonline.informs.org/doi/10.1287/opre.1090.0754), [PTNO](https://arxiv.org/html/2609.40090v1), and [multilevel neural SBI](https://arxiv.org/abs/2506.06087).

**Scoped method:** Freeze the predictor family. Use a small pilot budget to estimate label variability and validation sensitivity. Compare a simple cost-aware acquisition rule against uniform allocation and a fixed coverage-first schedule. Select one acquisition criterion. Include its retraining overhead.

**Minimum experiments:** Cheap stochastic systems first. Use available BVE trajectories for a retrospective feasibility study. A retrospective truncation study measures retained-data efficiency, not actual saved compute. A subsequent bounded prospective study is needed for measured generation savings.

**Success:** Lower reference error at equal total generation and training cost across several budgets.

**Stop or narrow:** If allocation choices barely affect performance, stop developing the controller. If the rule only helps one hand-picked regime, report that limit.

**Boundary:** Fix spatial resolution. Treat duration and independent replication as the allocation choices. Adding T42/T85 multilevel coupling is optional future work.

**Effort:** Moderate to high; simulation design and reproducible cost accounting are the main work.

## 5. Adaptive observation duration: optional extension

**Candidate title:** Reliable stopping for observation-based statistical inference.

**Research question:** Can a predictor request more observations only for difficult regimes?

**Foundation to extend:** [Confident Adaptive Transformers](https://arxiv.org/abs/2104.08803), [SpikeCP](https://arxiv.org/abs/2305.11322), and [time-uniform inference](https://arxiv.org/abs/1810.08240).

**Scoped method:** Choose a finite set of observation-prefix lengths. Calibrate one stopping rule. Compare with fixed-duration predictors at matched expected observation cost.

**Minimum experiments:** Known-mean toy processes followed by a bounded BVE study. Evaluate final error, observation duration, and coverage after stopping.

**Success:** Reduce observation cost at a fixed error/coverage target.

**Stop or narrow:** Stable predictions can still be consistently wrong. Do not use prediction stability as a validity proof. If calibration is unreliable under regime shift, restrict the claim to the calibrated regime distribution.

**Boundary:** This changes the current single-inference requirement. Repeated prefix evaluations are multiple inferences. Treat this topic as optional unless that task change is accepted.

**Effort:** High relative to the first two topics. Not the recommended starting thesis.

## Shared experiment contract

- Keep physical controls hidden from every observation-only predictor. Controls and configuration IDs may organize training, pairing, and evaluation.
- Hold out entire configurations for generalization. Keep all their replicas and windows together. Construct calibration and reference pools without training leakage.
- Compare identical input information. A vorticity-derived short-window wind estimate can match the model's measurements. State the inversion convention. Treat directly observed wind as an additional-information reference.
- Include a compact CNN or temporal-summary baseline beside SFNO. Include known-parameter regression as a privileged-information reference.
- For two-stage inference, compare direct $f(X)$ with $\mathbb E[C(\theta)\mid X]$ approximated through a parameter posterior where feasible. The plug-in $C(\mathbb E[\theta\mid X])$ can differ. Do not attribute a plug-in failure to all two-stage methods.
- Evaluate weighted physical MSE/RMSE, configuration-response amplitude, and within-configuration prediction dispersion. Report per-window inference before averaging predictions across windows.
- Use independent reference realizations when feasible. Estimate reference uncertainty. Do not count windows or latitude points as independent experimental replicates.
- Report interpolation separately from extrapolation. Report uncertainty across training seeds and configurations. Do not require a method with hidden controls to beat a reference supplied the true controls.
- Charge spinup, discarded runs, input generation, target generation, selection diagnostics, training, and inference. Avoid double-counting reused trajectory segments.
- A short label selected using the full-run convergence reference still incurs the full reference's cost. Distinguish hypothetical truncation savings from prospective savings.
- Use existing data for the first feasibility pilot. Inventory available realizations before fixing the grid. The larger experiment has not been inspected or ranked here.

## Analytical checks performed during exploration

These are small exact checks, not BVE experiments or novel theorems.

For a fixed deterministic weight matrix $W$, independent target realization $s$, and $\mathbb E[\epsilon_s\mid X,\theta]=0$,

$$
\mathbb E\|f(X)-Y_s\|_W^2
=
\mathbb E\|f(X)-C(\theta)\|_W^2
+
\mathbb E\|\epsilon_s\|_W^2.
$$

This equation assumes zero label bias. Target-dependent weighting generally destroys the constant-offset argument. A random affine normalizer fitted from the same noisy data also needs care; fix training scaling or analyze the additional dependence.

Exact enumeration used $\theta\in\{-2,2\}$ and independent noises $\eta,\xi\in\{-1,1\}$. All variables were uniform. The input was $X=\theta+\eta$. The independent target was $Y=\theta+\xi$.

| Predictor | Clean squared risk | Independent-target risk | Same-noise-target risk |
|---|---:|---:|---:|
| $0$ | 4 | 5 | 5 |
| $X$ | 1 | 2 | 0 |
| $X/2$ | 1.25 | 2.25 | 1.25 |

Reliability weighting also needs care under hidden controls. A squared loss weighted by $w(\theta)>0$ generally targets

$
f_w(X)=\frac{\mathbb E[w(\theta)C(\theta)\mid X]}{\mathbb E[w(\theta)\mid X]},
$

rather than $\mathbb E[C(\theta)\mid X]$. Thus inverse-variance weights are not automatically neutral. For an uninformative input, equally likely means 1 and 3, and weights 1 and 9, the weighted optimum is 2.8 instead of 2. This analytical example identifies a concrete target-preservation issue for an extension.

The independent-target risk adds 1 for every listed predictor. The shared-noise target changes the objective. Real same-trajectory averages need not share all the input noise, but they can retain a nonzero dependence term.

For a scalar label equally likely to be 1 or 3, MSE is minimized at 2. The unsquared relative loss $\mathbb E[|a-Y|/|Y|]$ is minimized at 1. This is a counterexample to transferring a mean-estimation guarantee to the current relative loss. It is not a claim that the existing loss is a software bug.

For stationary unit-variance AR(1) samples with lag correlation $\rho$, exact finite-window variance gives

$$
K_{\rm eff}
=
\frac{K^2}{K+2\sum_{h=1}^{K-1}(K-h)\rho^h}.
$$

At $K=10$, effective sample sizes are 10.0000, 3.8456, and 1.3743 for $\rho=0,0.5,0.9$. This quantity concerns sample-mean variance. It does not determine all information available to a nonlinear predictor.

Checks used Python standard-library exact rational arithmetic for the risk examples and the correlation formula. No random seeds, training, new dependencies, or simulator execution were needed.

## Recommended master's proposal

**Working title:** Data-efficient learning of long-run statistics from short trajectories under hidden forcing.

**Core artifact:** One replicate-aware training method with an explicit loss/target analysis. Keep SFNO as a backbone. Use the current same-trajectory learner and standard independent-pair MSE as serious baselines.

**Bounded claim to pursue:** Under a measured simulation budget, the method improves direct statistical estimation from short observations when supervision contains dependent sampling error. Hidden forcing remains hidden at inference. The precise improvement remains to be demonstrated.

**Milestones:**

1. **Weeks 1-2:** Reproduce the analytic controls. Audit configuration/replica identities. Check label-duration bias and available independent references.
2. **Weeks 3-5:** Run the fixed-backbone supervision pilot. Use same-trajectory, gap-separated, cross-replica, pooled-label, and long-reference conditions. Predeclare compute accounting.
3. **Weeks 6-10:** Pursue one extension only if the pilot exposes a consistent failure. Candidate extensions are a validated bias treatment or a data-allocation rule. Otherwise switch to the representation topic.
4. **Weeks 11-14:** Test held-out configurations and one cheap stochastic family. Complete ablations, uncertainty estimates, and a reproducible release.
5. **Weeks 15-16:** Write the thesis. State negative results and remaining assumptions.

**Decision gate:** The first pilot must establish a failure that an existing adaptation does not already solve. If plain MSE with independent targets solves the problem, the next research question must explain an additional limitation. A supervisor may accept a rigorous comparative empirical thesis, but that acceptance must not be assumed.

**Still open:** Which independent reference realizations exist? Are finite-label errors mostly variance or transient bias? Does temporal order matter after controlling observation duration? Which proposed methodological increment survives comparison with adapted prior art?
