# Overview

Research snapshot: 2026-11-30. Ten papers receive full entries; twenty others appear as runner ups with scored titles, tags, and source links. This 30-work shortlist comes from an initial 40-work survey, reassessed for stochasticity and deterministic prediction of long-run averages. Sources include arXiv, JMLR, NeurIPS/PMLR, AGU/AMS, Cambridge/JFM, Nature, AIAA, and publisher records. Versions count once. This scoped survey does not establish bibliographic completeness.

Goal: learn a deterministic map from short observations to the long-run mean of a stochastically driven system, without generating and averaging future realizations. Explicit random forcing and evidence of averaging out realization dependence matter alongside direct inference, neural-operator comparisons, and climate/BVE relevance. Our Isca BVE uses temporally correlated random stirring; the network should estimate its statistical response, not predict the particular future noise history. See the [stirring description](/Users/tal.glanzman/own/climatology/docs/isca-barotropic-stirring.md) and [sample contract](/Users/tal.glanzman/own/climatology/docs/pre-processing.md).

Define $\theta$ as the fixed physical controls, including the forcing distribution and its temporal correlations; $\omega$ as one noise realization; $U_\theta(t,\varphi;\omega)$ as zonal-mean wind at time $t$ and latitude $\varphi$; and $T$ as averaging duration. The desired climatology is

$$
C_\theta(\varphi)=\lim_{T\to\infty}\frac{1}{T}
\int_0^T U_\theta(t,\varphi;\omega)\,dt.
$$

An appropriate stationary ergodic regime can make this limit independent of $\omega$. This is an assumption to assess, not a consequence of using a deterministic network. Current labels are finite-trajectory estimates; they retain sampling variation and may not resolve slow regime changes. Different noisy input windows can also produce different deterministic predictions. The aim is a common mean for the same forcing law while retaining differences between physical configurations.

Averaging removes dependence on individual fluctuations, not the physical effects of stochastic forcing. Through nonlinear eddy feedbacks, forcing variance and correlation can change the mean even when the forcing itself has zero mean; [spherical-jet statistical dynamics](https://arxiv.org/html/1412.0381v2) make this distinction explicit. Observation noise, random initial conditions, deterministic chaos, process forcing, and uncertainty across fitted models are assessed separately below.

Observed position: the wind-wake CNN is a close deterministic short-observation-to-mean precedent, but its turbulent precursor is not evidence of the same stochastic forcing law as our BVE. Direct FNO mean-flow benchmarks and FLUME average resolved turbulent variability. Periodic flame means and steady RANS means provide weaker evidence for averaging stochastic realizations. Deterministic cumulant equations provide the closest physical mechanism for randomly forced jets, while still requiring statistical integration.

| Read first | Source of variability | What the method does with it |
|---|---|---|
| [Zhang et al., wind wakes](https://www.mdpi.com/1996-1073/15/1/41) | Turbulent precursor and wake fluctuations | Deterministic short-input-to-time-mean CNN; explicit random forcing unverified |
| [Lutjens et al., internal variability](https://arxiv.org/html/2408.05288v2) | Climate realizations under the same forcing | Tests residual noise in ensemble-mean labels and deterministic emulators |
| [Marston et al., spherical jets](https://arxiv.org/html/1412.0381v2) | Explicit stochastic BVE stirring | Deterministic equations for moments; retain forcing covariance |
| [Schroder et al., channel benchmark](https://arxiv.org/html/2606.16765v1) | Turbulent flow with prescribed inlet velocity | Direct mean prediction; preliminary U-Net beats FNO |
| [Qin et al., FLUME](https://arxiv.org/abs/2503.19708) | LES variability under fixed boundaries | Deterministic mean predictions; model ensembles quantify uncertainty |
| [Watson-Parris et al., ClimateBench](https://doi.org/10.1029/2021MS002954) | Internal climate variability across ensemble members | Direct forced-response prediction and comparisons against statistical baselines |

Candidate niche: short noisy vorticity windows -> a common long-run zonal wind mean across realizations of the same stochastic forcing law, using SFNO and controlled deterministic alternatives. No exact match was identified. Neither that search result nor the deterministic architecture establishes novelty or successful elimination of realization variability.

Title scores measure relevance, not paper quality: **1/5** irrelevant; **2/5** peripheral target or general foundation; **3/5** supporting method/physics with a substantial task mismatch; **4/5** close statistical prediction or explicit stochastic-BVE mechanism; **5/5** strongest observation-to-mean precedent or evidence about whether averaging adequately removes realization variability. No score claims that all our requirements have already been met. The retained scores span 2-5.

Guidelines:

- Separate the source of variability, the predictor's inference randomness, and the statistic being predicted in each full entry; runner ups retain their assessed tags. "Not established" means unverified in the inspected setup, not proven absent.
- A deterministic mean, variance, or spectrum predictor need not sample randomness. Conversely, a deterministic time stepper can generate chaotic variability, and fixing a generative seed fixes one sample rather than producing a mean.
- Distinguish time averages, ensemble averages, invariant statistics, and closure-model means. Explicit stochastic forcing receives more weight than periodic-cycle averaging or random parameter sampling alone.
- Evidence for our goal should compare predictions from independent input windows and forcing seeds against well-sampled reference means, while preserving the response to changed forcing statistics. A constant output is not successful noise averaging.
- Keep full entries dense; retain input/output, architecture, innovation, physical/ML scope, and primary citations. Runner ups contain only scored linked titles and tags. Comparisons apply only to the cited setting. Mark access limits, preliminary results, and preprints; do not infer generalization or convergence from approximation theory.

Terminology: CFD = computational fluid dynamics; DNS = direct numerical simulation; LES = large-eddy simulation; RANS = Reynolds-averaged Navier-Stokes; QG = quasi-geostrophic; SST = sea-surface temperature. Inference cost excludes training and reference-data generation unless stated otherwise. Stochasticity assessments are literature checks, not reproduced numerical experiments.

The incomplete supplied title "Physics-Informed Neural Networks for Time-Averaged RANS Closure" remains unverified. Some original seeds were omitted during relevance pruning; the wind-wake ResearchGate reference was resolved to its publisher.

# Tags

## Prediction target and inference

- **Direct statistics**: Output means, moments, or spectra without reconstructing an instantaneous physical trajectory; statistical-equation solvers also qualify.
- **One-shot prediction**: A learned forward map returns its stated target without recursive physical-time forecasts. The target may be a mean or a distant snapshot.
- **Mean-field reconstruction**: Recover a dense mean field from observations that are already averaged.
- **Next-step prediction**: Predict the next state or increment.
- **Rollout prediction**: Advance a dynamical or tendency model repeatedly in physical time.
- **Long-run statistics**: Assess statistical behavior after extended physical-time integration.
- **Parameter conditioning**: Supply forcing, operating conditions, or physical parameters explicitly.
- **Probabilistic**: Predict or sample a conditional distribution.

## Stochasticity and averaging

- **Stochastic forcing**: Explicit random-in-time driving in the physical system; distinct from random initial conditions or inference noise.
- **Chaotic dynamics**: Unpredictable trajectories from deterministic dynamics; this does not itself establish stochastic forcing.
- **Noisy observations**: Observation/measurement corruption, distinct from physical process noise.
- **Random inputs**: Random initial conditions or coefficient fields across cases; not necessarily noise during time evolution.
- **Internal variability**: Climate differences across times or realizations under the same external forcing.
- **Deterministic inference**: Fixed fitted parameters and inputs give the same output without noise sampling; includes deterministic statistical solvers.
- **Stochastic inference**: Different inference noise draws yield different outputs from the same conditioning data.
- **Time-average target**: Labels average a finite trajectory or cycle; infinite-time convergence is not implied.
- **Ensemble-average target**: Labels average different realizations; they need not equal a stationary time mean.
- **Closure-mean target**: Labels are means supplied by steady closed RANS equations, rather than averages of resolved stochastic trajectories.
- **Periodic dynamics**: Variability dominated by repeating cycles, without an established stochastic-averaging test.
- **Uncertainty quantification**: Prediction intervals or ensembles across fitted models; distinguish this from physical realization variability.

## Methods

- **Neural operators**: Learn maps between functions.
- **FNO**: Fourier neural operator.
- **SFNO**: Spherical Fourier neural operator.
- **DeepONet**: Branch-trunk operator architecture.
- **Graph networks**: Graph-based spatial processing or graph neural operators.
- **Transformer**: Attention-based model.
- **CNN**: Convolutional neural network; includes U-Net.
- **Autoencoder**: Encode/decode through a learned latent representation.
- **Recurrent networks**: Recurrent state updates inside the architecture.
- **Hybrid physics-ML**: Combine a physical solver/operator with learned components.
- **Statistical closure**: Approximate unresolved terms in equations for moments or statistics.
- **Reduced-order model**: Represent fields or statistics with fewer degrees of freedom.
- **Diffusion**: Generate samples through iterative denoising.
- **Linear regression**: Linear response or pattern-scaling baseline.

## Geometry and physics

- **Sphere**: Global spherical domain.
- **Cartesian grid**: Regular spatial lattice.
- **Unstructured mesh**: Irregular spatial samples or native CFD mesh.
- **Fluid dynamics**: Fluid motion.
- **Thermodynamics**: Temperature, heat transport, or atmospheric thermodynamic processes.
- **Turbulence**: Turbulent flow or turbulent-statistics target.
- **Zonal jets**: Organized zonal flows and their variability.
- **BVE**: Barotropic vorticity equation.
- **Climate**: Atmospheric statistics, variability, or forced climate response.
- **Combustion**: Reacting-flow application.

## Role and publication status

- **Theory**: Operator-learning foundations.
- **Review**: Synthesis of methods and evidence.
- **Benchmark**: Shared dataset or explicit comparative evaluation.
- **Preprint**: Inspected reference is an arXiv/workshop manuscript without a verified journal/conference version of that work.

# Art

## Top 10

Full entries are ordered by score. Ties prioritize direct statistical prediction, neural-operator comparisons, and stochastic BVE/climate physics. Stochastic physics and stochastic prediction remain distinct criteria.

### [5/5] Time-Averaged Wind Turbine Wake Flow Field Prediction Using Autoencoder Convolutional Neural Networks

**Tags:** Direct statistics; One-shot prediction; CNN; Autoencoder; Cartesian grid; Fluid dynamics; Turbulence; Deterministic inference; Time-average target

Zhang et al. (2022; online 2021), Energies 15, 41. [Paper](https://www.mdpi.com/1996-1073/15/1/41).

#### Summary

Estimate a converged mean turbine-wake field from a short set of LES velocity observations.

#### Relevancy

Closest observation-to-mean precedent: deterministic CNN inference suppresses short-window turbulent fluctuations toward a long-time mean. Inflow comes from a turbulent precursor, not a verified explicit random-forcing law. No neural-operator comparison or independent-seed invariance test is established.

#### Model

- **Input/output:** Five velocity snapshots -> 3D mean streamwise velocity. The validation description averages the five snapshots before inference.
- **Architecture:** Six-layer 3D convolutional encoder-decoder with spatial augmentation.
- **Innovation:** Learn a short-observation-to-mean shortcut instead of accumulating a long simulated trajectory.

#### Stochasticity

**Source:** Turbulent precursor inflow and wake fluctuations; no explicit random-in-time forcing law verified. **Predictor:** Deterministic CNN. **Target:** Converged LES time mean; finite-duration and short-input variability remain possible.

#### Scope

**Physical:** Turbulent atmospheric-boundary-layer flow around SWiFT wind turbines.

**ML:** Supervised short-context-to-long-average regression; wind power is derived from the predicted mean field.

### [5/5] The Impact of Internal Variability on Benchmarking Deep Learning Climate Emulators

**Tags:** Direct statistics; Linear regression; Transformer; Parameter conditioning; Climate; Benchmark; Deterministic inference; Ensemble-average target; Internal variability

Lutjens et al. (2025), JAMES 17, e2024MS004619. [Paper](https://doi.org/10.1029/2024MS004619); [author version](https://arxiv.org/abs/2408.05288).

#### Summary

Show that noisy finite ensembles can distort rankings of direct climate-response emulators.

#### Relevancy

Critical evaluation match: deterministic mean-response learning can overfit realization noise in finite averages. Linear regression beats ClimaX on three of four original variables; increasing ensemble targets from three to fifty changes rankings. It directly tests the assumption that averaging adequately removes internal variability.

#### Model

- **Input/output:** Forcing/emissions predictors -> climate-response maps averaged across ensemble members.
- **Architecture:** Linear pattern scaling compared with existing neural emulators.
- **Innovation:** Separate forced response from internal variability when constructing benchmark labels.

#### Stochasticity

**Source:** Different initial-condition realizations under identical forcing pathways. **Predictor:** Deterministic linear/neural mean-response emulators. **Target:** Ensemble means; residual noise falls with better sampling but can contaminate labels and scores.

#### Scope

**Physical:** Climate-change responses in NorESM2 and MPI-ESM1.2-LR ensembles.

**ML:** Direct mean-response regression and architecture benchmarking; motivates simple baselines, independent replicas, and uncertainty on reference means.

### [4/5] Direct Statistical Simulation of a Jet

**Tags:** Direct statistics; Statistical closure; Reduced-order model; Sphere; BVE; Zonal jets; Turbulence; Review; Stochastic forcing; Deterministic inference

Marston, Qi and Tobias (2019 book chapter; preprint 2014), Zonal Jets: Phenomenology, Genesis, and Physics. [Author version](https://arxiv.org/abs/1412.0381); [chapter](https://doi.org/10.1017/9781107358225.022).

#### Summary

Compute spherical jet means and covariances through truncated equations for equal-time cumulants.

#### Relevancy

Closest physical/statistical mechanism: explicit random stirring drives spherical BVE jets, while deterministic cumulant equations predict means and correlations. Forcing covariance remains in the mean dynamics through eddy feedbacks. It removes the need to simulate each realization, but still integrates a closed statistical model.

#### Model

- **Input/output:** Forcing, dissipation, geometry, and initial cumulants -> evolving mean vorticity and correlations.
- **Architecture:** Cumulant hierarchy truncated at second or higher orders.
- **Innovation:** Systematic statistical equations with assessed realizability and eddy-interaction approximations.

#### Stochasticity

**Source:** Explicit Gaussian stochastic stirring with prescribed covariance and renewal time. **Predictor:** Deterministic cumulant equations for the statistical state. **Target:** Mean/covariance of randomly forced flow; closure error remains and fluctuations are represented statistically.

#### Scope

**Physical:** Stochastically forced barotropic jets on a rotating sphere.

**ML:** No neural model. Provides a physics-based comparator and identifies which statistical quantities a learned surrogate might replace.

### [4/5] A Validated LBM Dataset and Pipeline for Surrogate Modeling of Turbulent 3D Obstructed Channel Flows

**Tags:** Direct statistics; One-shot prediction; Neural operators; FNO; CNN; Parameter conditioning; Cartesian grid; Turbulence; Benchmark; Preprint; Deterministic inference; Time-average target

Schroder, Kavane and Kostler (2026 arXiv version; workshop manuscript), arXiv:2606.16765. [Full text](https://arxiv.org/html/2606.16765v1).

#### Summary

Generate validated turbulent-flow data and compare direct mean-flow surrogates, including FNO, factorized FNO, hybrid FNO, and U-Net.

#### Relevancy

Close operator-versus-CNN test for deterministic mean prediction over turbulent variability. Explicit stochastic forcing is not established. Preliminary validation favors U-Net over FNO (NRMSE 0.0159 versus 0.0359); low resolution, limited tuning, and missing uncertainty across runs limit the conclusion.

#### Model

- **Input/output:** Geometry mask and Reynolds-number conditioning -> averaged flow; the main comparison evaluates mean streamwise velocity.
- **Architecture:** Spectral operator variants versus a convolutional U-Net.
- **Innovation:** Validated data pipeline and a common direct-statistics comparison.

#### Stochasticity

**Source:** Resolved turbulent fluctuations under prescribed inlet velocity; stochastic forcing is not established. **Predictor:** Deterministic FNO/U-Net variants. **Target:** Time-averaged flow; independent forcing-realization averaging is not separately demonstrated.

#### Scope

**Physical:** 3D obstructed channels; channel Reynolds numbers 1,000-10,000.

**ML:** Geometry/condition-to-mean-field inference without physical-time rollout.

### [4/5] Fast localized urban microclimate emulator: wind and temperatures in unseen urban morphologies

**Tags:** Direct statistics; Neural operators; FNO; Cartesian grid; Fluid dynamics; Thermodynamics; Turbulence; Preprint; Deterministic inference; Time-average target; Uncertainty quantification

Qin et al. (2026 revision; preprint 2025), arXiv:2503.19708v3, FLUME. [Current record](https://arxiv.org/abs/2503.19708); [inspected v3 PDF](https://arxiv.org/pdf/2503.19708v3). Earlier title: Data-efficient rapid prediction of urban airflow and temperature fields for complex building geometries.

#### Summary

Predict LES time-averaged urban velocity and temperature directly from building geometry using a localized FNO.

#### Relevancy

Close operator-based deterministic LES-mean prediction, with fixed forcing and geometric inputs. It averages turbulent variability, but does not establish averaging across explicit random-forcing realizations. Ensemble/conformal uncertainty concerns prediction reliability, not a need to generate stochastic weather. No controlled non-operator ranking is verified.

#### Model

- **Input/output:** Coordinates, signed distance, and directional building-distance features -> mean velocity components and temperature.
- **Architecture:** Four-layer local FNO with gated channel processing; overlapping spatial patches. Ensembles and conformal calibration add uncertainty intervals.
- **Innovation:** Directional geometry encoding, data-efficient patch learning, and uncertainty assessment.

#### Stochasticity

**Source:** LES variability under prescribed inflow/thermal conditions; explicit random forcing is not established. **Predictor:** Each fitted FNO is deterministic; multiple fits provide uncertainty intervals. **Target:** Time means; uncertainty across fits differs from physical realization noise.

#### Scope

**Physical:** 3D urban boundary-layer flow with prescribed inflow and thermal conditions.

**ML:** Geometry-to-long-average regression. Spatial patches and uncertainty ensembles require multiple evaluations; there is no physical-time rollout.

### [4/5] ClimateBench v1.0: A Benchmark for Data-Driven Climate Projections

**Tags:** Direct statistics; One-shot prediction; CNN; Recurrent networks; Parameter conditioning; Sphere; Climate; Benchmark; Deterministic inference; Ensemble-average target; Internal variability

Watson-Parris et al. (2022), JAMES 14, e2021MS002954. [Paper](https://doi.org/10.1029/2021MS002954).

#### Summary

Predict annual climate-response maps directly from greenhouse-gas and aerosol forcing histories.

#### Relevancy

Close climate analogue: deterministic neural/statistical emulators target the forced response while averaging internal variability across members. Compares CNN-LSTM, Gaussian processes, random forests and pattern scaling. Targets are annual ensemble responses, not stationary BVE means; three members leave substantial realization noise.

#### Model

- **Input/output:** CO2, methane, and aerosol forcings; the neural baseline uses ten-year windows -> annual temperature, temperature range, precipitation, and precipitation extremes.
- **Architecture:** CNN spatial encoding followed by LSTM and a dense map decoder; alternative statistical regressors.
- **Innovation:** Common scenario holdout and spatial/global climate-response metrics.

#### Stochasticity

**Source:** Initial-condition ensemble members show internal climate variability; explicit stochastic parameterizations are not isolated here. **Predictor:** Relevant neural/mean predictions are deterministic. **Target:** Annual fields averaged over members, reducing realization variability without setting it identically to zero.

#### Scope

**Physical:** Global coupled-Earth-system responses from NorESM2.

**ML:** Direct forcing-history-to-statistic prediction; no six-hour weather rollout.

### [4/5] ClimaX: A foundation model for weather and climate

**Tags:** Direct statistics; One-shot prediction; Transformer; Parameter conditioning; Sphere; Climate; Deterministic inference; Ensemble-average target; Internal variability

Nguyen et al. (2023), ICML, PMLR 202. [Proceedings](https://proceedings.mlr.press/v202/nguyen23a.html).

#### Summary

Pretrain a variable-flexible transformer and adapt it to weather, downscaling, and direct climate-projection tasks.

#### Relevancy

Close for its climate-projection task: a deterministic transformer learns ensemble-average responses from forcing data. This resembles removing realization variability, but finite ensembles retain noise and the mean is time-dependent. Its weather forecasts are a separate task.

#### Model

- **Input/output:** For climate projections, forcing variables/history -> annual climate-response fields.
- **Architecture:** Variable-specific patch tokens, cross-variable aggregation, transformer backbone, and task-specific output projection.
- **Innovation:** Transfer across heterogeneous variables, resolutions, and datasets.

#### Stochasticity

**Source:** CMIP/ClimateBench internal variability across realizations; not a controlled stochastic-BVE forcing experiment. **Predictor:** Deterministic projection head. **Target:** Ensemble-average annual response; suppression of residual realization noise must be evaluated rather than assumed.

#### Scope

**Physical:** Global weather and forced climate responses.

**ML:** Task-dependent; the relevant projection head predicts statistical fields directly. Large-model skill must be read alongside the internal-variability study below.

### [4/5] Dimensional reduction of direct statistical simulation

**Tags:** Direct statistics; Statistical closure; Reduced-order model; Sphere; BVE; Zonal jets; Stochastic forcing; Deterministic inference

Allawala, Tobias and Marston (2020), JFM 898, A21. [Paper](https://doi.org/10.1017/jfm.2020.382); [author repository](https://eprints.whiterose.ac.uk/id/eprint/160554/).

#### Summary

Compress second-order statistical dynamics with proper orthogonal decomposition (POD), including parameter continuation.

#### Relevancy

Close physical/objective match: reduced deterministic statistical dynamics replace explicit turbulent realizations, including a randomly driven spherical jet. This supports predicting stable statistics while retaining forcing effects. POD and moment-equation integration differ from a one-pass learned climatology map.

#### Model

- **Input/output:** Forcing parameters and initial mean/covariance in a reduced basis -> jet means and covariances.
- **Architecture:** POD-projected second-order cumulant equations using zonal or ensemble averages.
- **Innovation:** Reduce the dimensional cost of evolving correlations directly.

#### Stochasticity

**Source:** Includes both a deterministically relaxing jet and a stochastically driven spherical flow. **Predictor:** Deterministic POD-reduced cumulant equations. **Target:** Means/covariances under the prescribed dynamics, including stochastic forcing statistics.

#### Scope

**Physical:** Two barotropic flows on the rotating sphere: a relaxing unstable jet and stochastically generated jets.

**ML:** POD is unsupervised reduction, not a supervised neural operator from short data to climatology.

### [4/5] Direct Statistical Simulation of Out-of-Equilibrium Jets

**Tags:** Direct statistics; Statistical closure; BVE; Zonal jets; Turbulence; Stochastic forcing; Deterministic inference

Tobias and Marston (2013), Physical Review Letters 110, 104502. [Paper](https://doi.org/10.1103/PhysRevLett.110.104502).

#### Summary

Compare second-order cumulant closure with directly simulated jet statistics across degrees of departure from equilibrium.

#### Relevancy

Close statistical mechanism: deterministic moment equations represent the effects of random BVE forcing without generating every realization. CE2's declining accuracy for meandering jets shows why stochastic covariance/eddy interactions cannot simply be discarded. It remains a statistical integrator, not amortized ML.

#### Model

- **Input/output:** Barotropic forcing/dissipation parameters and initial statistics -> mean jets and covariance.
- **Architecture:** Coupled deterministic evolution equations for first and second cumulants.
- **Innovation:** Measure the operating limits of direct statistical closure against full dynamics.

#### Stochasticity

**Source:** Explicit stochastic stirring of beta-plane turbulence. **Predictor:** Deterministic second-order cumulant equations. **Target:** Jet means and covariance; neglected interactions can bias the predicted statistics.

#### Scope

**Physical:** Stochastically forced barotropic beta-plane turbulence.

**ML:** No ML; numerical statistical-state evolution rather than instantaneous-state rollout or one-pass regression.

### [4/5] From large-eddy simulations to deep learning: A U-net model for fast urban canopy flow predictions

**Tags:** Direct statistics; One-shot prediction; CNN; Cartesian grid; Fluid dynamics; Turbulence; Deterministic inference; Time-average target

Vargiemezis and Gorle (2025), Sustainable Cities and Society. [Author preprint](https://arxiv.org/abs/2507.06533); [publisher](https://www.sciencedirect.com/science/article/pii/S2210670725008753).

#### Summary

Replace LES with direct predictions of urban mean velocity and velocity variability at multiple heights.

#### Relevancy

Close deterministic-statistics comparator: one CNN predicts both the mean and variability of turbulent flow. Predicting a variance is compatible with deterministic inference. Geometry replaces short observations; robustness to different stochastic forcing laws is not established.

#### Model

- **Input/output:** Building maps, signed distances and gradients -> mean velocity magnitude and its standard deviation/derived turbulence intensity.
- **Architecture:** U-Net with spatial-attention skip connections and stacked height slices.
- **Innovation:** LES-supervised multi-height statistics with a gradient-sensitive loss.

#### Stochasticity

**Source:** Turbulent atmospheric-boundary-layer inflow and resolved eddies; its temporal noise law is not specified in the inspected setup. **Predictor:** Deterministic U-Net. **Target:** Mean and standard deviation/intensity; it predicts statistics rather than random realizations.

#### Scope

**Physical:** Urban canopies under turbulent atmospheric inflow and multiple wind directions.

**ML:** Direct geometry-to-statistics prediction; no instantaneous trajectory reconstruction.

## Runner ups

- **[4/5] [DoMINO: A Decomposable Multi-scale Iterative Neural Operator for Modeling Large Scale Engineering Simulations](https://arxiv.org/html/2501.13350v1)**  
  **Tags:** Direct statistics; Neural operators; Unstructured mesh; Fluid dynamics; Turbulence; Preprint; Deterministic inference; Time-average target

- **[4/5] [Training neural operators to preserve invariant measures of chaotic attractors](https://arxiv.org/html/2306.01187v3)**  
  **Tags:** Rollout prediction; Long-run statistics; Neural operators; Benchmark; Deterministic inference; Chaotic dynamics; Noisy observations; Random inputs

- **[3/5] [Single-snapshot-based dynamical mode prediction of a flickering flame via a Fourier-neural-operator network](https://doi.org/10.1016/j.jaecs.2025.100380)**  
  **Tags:** Direct statistics; One-shot prediction; Neural operators; FNO; Reduced-order model; Combustion; Fluid dynamics; Deterministic inference; Time-average target; Periodic dynamics

- **[3/5] [A geometry-informed neural operator for fast prediction of three-dimensional urban wind fields](https://www.sciencedirect.com/science/article/pii/S0360132326014022)**  
  **Tags:** Direct statistics; One-shot prediction; Neural operators; FNO; Graph networks; Unstructured mesh; Fluid dynamics; Turbulence; Deterministic inference; Closure-mean target

- **[3/5] [Geometry-Informed Neural Operator for Large-Scale 3D PDEs](https://proceedings.neurips.cc/paper_files/paper/2023/hash/70518ea42831f02afc3a2828993935ad-Abstract-Conference.html)**  
  **Tags:** Direct statistics; One-shot prediction; Neural operators; FNO; Graph networks; Unstructured mesh; Fluid dynamics; Turbulence; Deterministic inference; Closure-mean target

- **[3/5] [Transolver: A Fast Transformer Solver for PDEs on General Geometries](https://proceedings.mlr.press/v235/wu24r.html)**  
  **Tags:** Direct statistics; One-shot prediction; Neural operators; Transformer; Unstructured mesh; Fluid dynamics; Benchmark; Deterministic inference; Closure-mean target

- **[3/5] [Deep Learning Methods for Reynolds-Averaged Navier-Stokes Simulations of Airfoil Flows](https://doi.org/10.2514/1.J058291)**  
  **Tags:** Direct statistics; One-shot prediction; CNN; Cartesian grid; Parameter conditioning; Fluid dynamics; Turbulence; Deterministic inference; Closure-mean target

- **[3/5] [Neural operator-based stochastic forcing for resolvent prediction of space-time turbulence statistics in channel flows](https://doi.org/10.1017/jfm.2025.10847)**  
  **Tags:** Direct statistics; Neural operators; DeepONet; Hybrid physics-ML; Statistical closure; Turbulence; Deterministic inference

- **[3/5] [Generative AI for efficient statistical computation of fluids](https://www.nature.com/articles/s41467-026-76390-x)**  
  **Tags:** Diffusion; Probabilistic; Neural operators; FNO; Turbulence; Fluid dynamics; Stochastic inference; Random inputs

- **[3/5] [Stochastic Latent Transformer: Efficient Modeling of Stochastically Forced Zonal Jets](https://doi.org/10.1029/2023MS004177)**  
  **Tags:** Next-step prediction; Rollout prediction; Long-run statistics; Transformer; Autoencoder; Probabilistic; BVE; Zonal jets; Stochastic forcing; Stochastic inference

- **[3/5] [A Mechanism and Simple Dynamical Model of the North Atlantic Oscillation and Annular Modes](https://journals.ametsoc.org/view/journals/atsc/61/3/1520-0469_2004_061_0264_amasdm_2.0.co_2.xml)**  
  **Tags:** Rollout prediction; Long-run statistics; Sphere; BVE; Zonal jets; Climate; Stochastic forcing

- **[3/5] [PseudospectralNet: Toward Hybrid Atmospheric Models for Climate Simulations](https://doi.org/10.1029/2025MS004969)**  
  **Tags:** Rollout prediction; Long-run statistics; Hybrid physics-ML; CNN; Sphere; Climate; Fluid dynamics; Deterministic inference; Chaotic dynamics

- **[3/5] [Long-term predictions of turbulence by implicit U-Net enhanced Fourier neural operator](https://doi.org/10.1063/5.0158830)**  
  **Tags:** Next-step prediction; Rollout prediction; Long-run statistics; Neural operators; FNO; CNN; Cartesian grid; Turbulence; Deterministic inference; Chaotic dynamics; Random inputs

- **[3/5] [ACE2: Accurately learning subseasonal to decadal atmospheric variability and forced responses](https://doi.org/10.1038/s41612-025-01090-0)**  
  **Tags:** Next-step prediction; Rollout prediction; Long-run statistics; Neural operators; SFNO; Parameter conditioning; Sphere; Climate; Thermodynamics; Deterministic inference; Internal variability

- **[3/5] [Learning Dissipative Dynamics in Chaotic Systems](https://arxiv.org/html/2106.06898v2)**  
  **Tags:** Next-step prediction; Rollout prediction; Long-run statistics; Neural operators; FNO; Turbulence; Deterministic inference; Chaotic dynamics

- **[3/5] [Spherical Fourier Neural Operators: Learning Stable Dynamics on the Sphere](https://arxiv.org/html/2306.03838v1)**  
  **Tags:** Neural operators; SFNO; Next-step prediction; Rollout prediction; Sphere; Fluid dynamics; Climate; Deterministic inference

- **[3/5] [Fourier Neural Operator for Parametric Partial Differential Equations](https://arxiv.org/abs/2010.08895)**  
  **Tags:** Neural operators; FNO; Theory; Cartesian grid; Fluid dynamics; Deterministic inference; Random inputs

- **[2/5] [Climate in a Bottle: Towards a Generative Foundation Model for the Kilometer-Scale Global Atmosphere](https://arxiv.org/html/2505.06474v1)**  
  **Tags:** Diffusion; Probabilistic; Parameter conditioning; Sphere; Climate; Preprint; Stochastic inference; Internal variability

- **[2/5] [GFNO: A generalized Fourier neural operator framework for wind flow field reconstruction from sparse observations](https://www.sciencedirect.com/science/article/pii/S0360132326009467)**  
  **Tags:** Mean-field reconstruction; Neural operators; FNO; Graph networks; CNN; Fluid dynamics; Turbulence; Benchmark; Deterministic inference

- **[2/5] [Neural Operator: Learning Maps Between Function Spaces](https://arxiv.org/abs/2108.08481)**  
  **Tags:** Neural operators; Theory; Fluid dynamics; Deterministic inference
