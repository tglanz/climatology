# Overview

Research snapshot: 2026-11-30. This CS-focused exploration contains 10 full entries and 10 runner ups. The [physical prior-art catalog](/Users/tal.glanzman/own/climatology/docs/previous-art-261130.md) remains separate. Scores measure usefulness for extending this project: 5 = direct foundation or close competitor; 4 = strong method/assumption reference; 3 = supporting foundation. Ties favor a concrete method for one of the candidate thesis directions.

Task: short vorticity observations -> deterministic long-run mean, with forcing controls hidden at inference. The scientific target averages realization dependence while retaining the physical effects of the forcing law. The target is not the entire invariant measure. A short observation need not identify either the forcing or its mean response uniquely.

Purpose: find useful methods to extend, rather than exclude any direction with prior art. Each full entry separates established contributions, relevance, inference inputs, stochasticity, and scope. Runner ups retain scored titles, tags, and primary links. Potential extensions are proposals, not novelty claims.

Main finding: three useful foundations are available. PTNO supports learning from noisy statistical labels. Neural Bayes estimation supports inference with hidden parameters. Statistical representation learning supports extracting persistent information from trajectories. None makes an unmodified SFNO application a new general learning method. A candidate extension must address a specific limitation and beat a corresponding adapted baseline.

Candidate distinctions requiring investigation:

- Observable configurations versus hidden forcing inferred from a trajectory.
- Unbiased Monte Carlo labels versus finite trajectory averages with transient bias.
- Independent realizations versus correlated windows from one realization.
- Squared-error mean estimation versus relative-norm regression.
- Coverage of a finite noisy label versus coverage of the latent climatology.

Search coverage: primary proceedings, journal pages, and arXiv manuscripts. PTNO's noisy-risk argument, the neural-Bayes replicate treatment, Jiang's contrastive construction, and the Noise2Noise loss argument received targeted method inspection. Other entries use primary abstracts/proceedings and selected sections. This is a scoped methods survey, not a claim of bibliographic completeness or reproduced performance. Publication dates follow the primary records; preprints remain marked.

The [thesis-options document](/Users/tal.glanzman/own/climatology/docs/cs-thesis-ideas-261130.md) turns these foundations into bounded proposals. Existing large BVE experiments are not assessed here.

# Tags

- **Observations only**: Physical controls are hidden at inference; simulator metadata may still organize training.
- **Known controls**: The predictor receives physical configuration or forcing information.
- **Statistical targets**: Predict or evaluate means, moments, or invariant diagnostics.
- **Noisy targets**: Training labels contain sampling or measurement variation.
- **Conditional unbiasedness**: Noise averages to zero conditional on the information needed by the risk argument.
- **Correlated data**: Observations have temporal or spatial dependence.
- **Finite-run bias**: Finite averages can differ systematically from a stationary expectation.
- **Neural operators**: Learn maps between fields or functions.
- **CNN**: Convolutional neural network.
- **Transformer**: Attention-based sequence model.
- **Set encoder**: Aggregate a collection under specified permutation symmetries.
- **Contrastive learning**: Learn representations by matching selected positive examples.
- **Amortized inference**: Reuse a simulation-trained estimator across new observed datasets.
- **Parameter inference**: Estimate hidden model parameters or their distributions.
- **Deterministic point estimate**: Fixed fitted parameters and inputs return a fixed estimate.
- **Stochastic sampling**: Inference produces random samples or estimates.
- **Uncertainty quantification**: Quantify uncertainty in a stated target.
- **Simulation budget**: Account for the cost of generating supervision or simulations.
- **Multi-fidelity**: Combine simulators or estimators with different costs and accuracies.
- **Adaptive inference**: Select computation or observation use according to the input.
- **Conformal prediction**: Calibrate prediction sets under stated data assumptions.
- **Sequential inference**: Update inference or stop after accumulating observations.
- **Theory**: Analytical assumptions, guarantees, or counterexamples.
- **Preprint**: Inspected manuscript has no verified peer-reviewed publication for this work.

# Art

## Top 10

### [5/5] PTNO: Training Neural Operators with Noisy Monte Carlo Estimates for Particle Transport Problems

**Tags:** Neural operators; Noisy targets; Conditional unbiasedness; Known controls; Simulation budget; Deterministic point estimate; Preprint

Cao et al. (2026), preprint. [Methods and appendices](https://arxiv.org/html/2609.40090v1).

#### Summary

Learn transport expectation fields from cheap Monte Carlo labels.

#### Relevancy

Closest extension base for noisy statistical supervision. Its configurations are observed; ours must be inferred from trajectories. The candidate extension must address hidden controls, dependence, or finite-run bias.

#### Model

**Input/output:** Transport configuration -> response field. **Architecture:** Neural operator. **Innovation:** Noisy-label training, allocation experiments, and prediction-normalized relative residuals.

#### Stochasticity

**Source:** Monte Carlo particle histories. **Predictor:** Deterministic surrogate. **Target:** Expectation field with conditionally unbiased noisy labels; this assumption needs separate justification for BVE averages.

#### Scope

**Physical:** Neutron and radiative transport.

**ML:** Known-configuration-to-expectation regression. Inspect the squared-risk result separately from its alternative loss's optimization claims.

### [5/5] Noise2Noise: Learning Image Restoration without Clean Data

**Tags:** CNN; Noisy targets; Conditional unbiasedness; Observations only; Deterministic point estimate

Lehtinen et al. (2018), ICML. [Paper](https://proceedings.mlr.press/v80/lehtinen18a.html); [full text](https://proceedings.mlr.press/v80/lehtinen18a/lehtinen18a.pdf).

#### Summary

Train restoration models using corrupted targets.

#### Relevancy

Foundational baseline for independent-replica supervision. Merely replacing clean labels with unbiased noisy labels is established. Trajectory dependence and initialization bias require additional treatment.

#### Model

**Input/output:** Corrupted observation -> restored signal. **Architecture:** Task-specific restoration networks. **Innovation:** Preserve the desired population estimator through suitable noisy supervision and loss.

#### Stochasticity

**Source:** Observation corruption or Monte Carlo sampling. **Predictor:** Deterministic restoration. **Target:** Loss-dependent signal estimate; mean recovery requires the relevant conditional expectation assumptions.

#### Scope

**Physical:** Imaging, rendering, and MRI examples.

**ML:** Noisy-to-noisy supervised regression. Independent BVE replicas would be an adaptation, not a new principle.

### [5/5] Likelihood-Free Parameter Estimation with Neural Bayes Estimators

**Tags:** Amortized inference; Parameter inference; Set encoder; Observations only; Deterministic point estimate; Uncertainty quantification

Sainsbury-Dale, Zammit-Mangion and Huser (2023), The American Statistician. [Methods](https://arxiv.org/html/2208.12942v5).

#### Summary

Train fast neural point estimators from simulated datasets.

#### Relevancy

Directly challenges novelty based only on hidden parameters at inference. A climatological functional can also be a decision target. Compare direct prediction with parameter-estimation pipelines.

#### Model

**Input/output:** Observed dataset -> parameter estimate. **Architecture:** Neural estimators, including DeepSets for independent replicates. **Innovation:** Bayes-risk training and variable-sample-size treatment.

#### Stochasticity

**Source:** Simulated datasets conditional on hidden parameters. **Predictor:** Deterministic point estimate; bootstrap intervals add a separate resampling procedure. **Target:** Loss-dependent Bayes estimator.

#### Scope

**Physical:** Spatial statistical models and sea-surface-temperature extremes.

**ML:** Amortized inference from replicated data. Independent-replicate symmetry does not imply permutation invariance of correlated time snapshots.

### [4/5] Partially Exchangeable Networks and Architectures for Learning Summary Statistics in Approximate Bayesian Computation

**Tags:** Amortized inference; Set encoder; Correlated data; Parameter inference; Observations only; Theory

Wiqvist et al. (2019), ICML. [Proceedings](https://proceedings.mlr.press/v97/wiqvist19a.html).

#### Summary

Build summary networks respecting partial exchangeability of Markovian data.

#### Relevancy

Stronger temporal-aggregation baseline than unrestricted snapshot pooling. Any proposed order-aware statistical encoder must distinguish its assumptions and benefits from this work.

#### Model

**Input/output:** Time series -> learned summary for parameter inference. **Architecture:** Partially exchangeable network (PEN). **Innovation:** Block-switch invariance and a representation result.

#### Stochasticity

**Source:** Conditionally Markovian data. **Predictor:** Deterministic summary; downstream ABC samples parameter uncertainty. **Target:** Inferential summary rather than climatology.

#### Scope

**Physical:** General time-series and static-model benchmarks.

**ML:** Likelihood-free summary learning. A vorticity-only process under hidden colored stirring need not satisfy the assumed observed-state Markov order.

### [4/5] Training neural operators to preserve invariant measures of chaotic attractors

**Tags:** Neural operators; Contrastive learning; Correlated data; Observations only; Statistical targets; Deterministic point estimate

Jiang et al. (2023), NeurIPS; inspected revised manuscript. [Full text](https://arxiv.org/html/2306.01187v3).

#### Summary

Train dynamical surrogates for statistical fidelity using transport or contrastive losses.

#### Relevancy

Close representation-learning precedent. Its encoder distinguishes environments without explicit parameter supervision. Pairing same-regime windows alone is therefore insufficient novelty.

#### Model

**Input/output:** Sequences -> invariant features; states -> future dynamics. **Architecture:** Contrastive encoder and neural-operator emulator. **Innovation:** Statistical feature losses supplement trajectory matching.

#### Stochasticity

**Source:** Chaotic dynamics and noisy observations. **Predictor:** Deterministic encoder/emulator. **Target:** Invariant diagnostics recovered through rollout; noisy measures can retain observation corruption.

#### Scope

**Physical:** Lorenz-96 and Kuramoto-Sivashinsky.

**ML:** Multi-environment statistical representation learning. A direct climatology decoder and independent-replica positives are possible extensions to test.

### [4/5] Multilevel neural simulation-based inference

**Tags:** Amortized inference; Multi-fidelity; Simulation budget; Parameter inference; Theory

Hikida et al. (2025), NeurIPS. [Proceedings](https://proceedings.neurips.cc/paper_files/paper/2025/hash/4bbd69ce4cea6aa3a08bde08a40fd65a-Abstract-Conference.html); [paper](https://arxiv.org/abs/2506.06087).

#### Summary

Use multilevel Monte Carlo ideas to reduce neural inference training cost.

#### Relevancy

Budget-aware learning already has methodological foundations. A new allocation method must improve on existing strategies and separate target averaging duration from spatial simulator fidelity.

#### Model

**Input/output:** Simulator observations -> inferential quantities. **Architecture:** Neural SBI objectives with multilevel estimation. **Innovation:** Exploit related simulators with different costs and fidelities.

#### Stochasticity

**Source:** Simulator randomness and Monte Carlo objective estimation. **Predictor:** Depends on SBI instantiation. **Target:** Parameter inference, not a direct stationary-mean field.

#### Scope

**Physical:** Scientific-simulator benchmarks.

**ML:** Fixed-budget neural SBI with theory and experiments. Adapting the approach to trajectory-statistic supervision needs bias and coupling analysis.

### [4/5] Noise2Self: Blind Denoising by Self-Supervision

**Tags:** Noisy targets; Conditional unbiasedness; Observations only; Theory; Deterministic point estimate

Batson and Royer (2019), ICML. [Proceedings](https://proceedings.mlr.press/v97/batson19a.html).

#### Summary

Estimate denoising risk without clean labels through restricted predictors.

#### Relevancy

Useful alternative when independent targets are unavailable. Its noise-independence assumptions cannot be assumed for spatially and temporally correlated turbulent fluctuations.

#### Model

**Input/output:** Noisy measurement -> denoised measurement. **Architecture:** J-invariant predictors with masking or restricted access. **Innovation:** Self-supervised risk estimation under independence across measurement partitions.

#### Stochasticity

**Source:** Measurement noise. **Predictor:** Deterministic denoiser after fixing the procedure. **Target:** Underlying signal, not automatically a stationary dynamical mean.

#### Scope

**Physical:** Images, microscopy, and single-cell measurements.

**ML:** Blind denoising. Masking adjacent vorticity samples does not by itself remove shared physical variability.

### [4/5] Unbiased Markov chain Monte Carlo with couplings

**Tags:** Finite-run bias; Conditional unbiasedness; Correlated data; Statistical targets; Theory

Jacob, O'Leary and Atchade (2020), JRSS B. [Author manuscript](https://arxiv.org/abs/1708.03625).

#### Summary

Construct unbiased expectation estimators from coupled Markov chains.

#### Relevancy

Shows that finite-run bias has established remedies. Direct deployment in Isca is unverified; designing efficient meeting couplings could exceed a master's scope.

#### Model

**Input/output:** Target distribution and coupled transitions -> unbiased expectation estimate. **Architecture:** Coupled chains and telescoping correction. **Innovation:** Remove initialization bias with random computation.

#### Stochasticity

**Source:** Markov-chain sampling and meeting time. **Predictor:** Random estimator. **Target:** Deterministic expectation; unbiasedness is not low variance or low cost.

#### Scope

**Physical:** Statistical-computation examples.

**ML:** Reference for label construction and theory. Independent replicas alone do not provide the required coupling or eliminate transient bias.

### [4/5] Split Conformal Prediction and Non-Exchangeable Data

**Tags:** Conformal prediction; Correlated data; Uncertainty quantification; Theory

Oliveira, Orenstein, Ramos and Romano (2024), JMLR 25(225). [Paper](https://jmlr.org/papers/v25/23-1553.html); [full text](https://jmlr.org/papers/volume25/23-1553/23-1553.pdf).

#### Summary

Analyze split conformal prediction under non-exchangeability.

#### Relevancy

Foundation for uncertainty under dependence. Coverage of finite noisy labels is distinct from coverage of an unobserved stationary mean. Neither implies arbitrary out-of-distribution validity.

#### Model

**Input/output:** Trained scores and calibration observations -> prediction sets. **Architecture:** Model-agnostic split conformal. **Innovation:** Concentration and decoupling arguments yield coverage penalties.

#### Stochasticity

**Source:** Dependent calibration/test observations. **Predictor:** Point model may be deterministic. **Target:** Set coverage under stated process conditions.

#### Scope

**Physical:** General time-series and spatiotemporal examples.

**ML:** Calibration theory. Profile-wide coverage and inference-time stopping require explicit score and validity choices.

### [4/5] Consistent Accelerated Inference via Confident Adaptive Transformers

**Tags:** Transformer; Adaptive inference; Conformal prediction; Uncertainty quantification

Schuster et al. (2021), EMNLP. [Paper](https://arxiv.org/abs/2104.08803).

#### Summary

Select an early model exit with calibrated consistency to a full model.

#### Relevancy

Useful starting point for adaptive computation. Matching a larger predictor is weaker than accuracy against true climatology; model-depth exits differ from collecting more observations.

#### Model

**Input/output:** Input sequence -> early prediction and exit decision. **Architecture:** Intermediate heads and a consistency classifier. **Innovation:** Calibrate adaptive exits with a conformal procedure.

#### Stochasticity

**Source:** Variation across data and calibration samples. **Predictor:** Can be deterministic. **Target:** Controlled consistency with a reference model.

#### Scope

**Physical:** NLP classification and regression.

**ML:** Adaptive model computation. Streaming observation acquisition would extend the current fixed-window, single-inference task.

## Runner ups

- **[4/5] [Stochastic Kriging for Simulation Metamodeling](https://pubsonline.informs.org/doi/10.1287/opre.1090.0754)**
  - **Tags:** Known controls; Noisy targets; Simulation budget; Uncertainty quantification

- **[4/5] [Characterizing Nonlinear Dynamics by Contrastive Cartography](https://journals.aps.org/prxlife/abstract/10.1103/jc9p-m3rn)**
  - **Tags:** Contrastive learning; Observations only; Correlated data; Statistical targets

- **[3/5] [Constructing Summary Statistics for Approximate Bayesian Computation: Semi-automatic ABC](https://arxiv.org/abs/1004.1112)**
  - **Tags:** Amortized inference; Parameter inference; Observations only; Theory

- **[3/5] [Learning Summary Statistic for Approximate Bayesian Computation via Deep Neural Network](https://arxiv.org/abs/1510.02175)**
  - **Tags:** Amortized inference; Parameter inference; Observations only

- **[3/5] [Deep Sets](https://proceedings.neurips.cc/paper_files/paper/2017/hash/f22e4747da1aa27e363d86d40ff442fe-Abstract.html)**
  - **Tags:** Set encoder; Amortized inference; Statistical targets; Theory

- **[3/5] [BayesFlow: Learning complex stochastic models with invertible neural networks](https://arxiv.org/abs/2003.06281)**
  - **Tags:** Amortized inference; Parameter inference; Observations only; Stochastic sampling; Uncertainty quantification

- **[3/5] [Towards a Neural Statistician](https://arxiv.org/abs/1606.02185)**
  - **Tags:** Amortized inference; Set encoder; Stochastic sampling

- **[3/5] [Neural Processes](https://arxiv.org/abs/1807.01622)**
  - **Tags:** Amortized inference; Stochastic sampling; Uncertainty quantification

- **[3/5] [Knowing When to Stop: Delay-Adaptive Spiking Neural Network Classifiers with Reliability Guarantees](https://arxiv.org/abs/2305.11322)**
  - **Tags:** Adaptive inference; Conformal prediction; Sequential inference; Uncertainty quantification

- **[3/5] [Time-uniform, nonparametric, nonasymptotic confidence sequences](https://arxiv.org/abs/1810.08240)**
  - **Tags:** Sequential inference; Uncertainty quantification; Correlated data; Theory
