# Prior art summary

Saved: 2026-12-01. All 49 distinct papers from both catalogs, with duplicates counted once. Existing relevance scores (out of 5) are retained. CS papers can score highly as methodological references without matching BVE physics.

- **Direct:** no physical-time rollout; the output need not be a long-run mean.
- **Stochastic forcing:** **Y** yes, **N** no, **?** unverified, **--** not applicable. Measurement noise and Monte Carlo sampling do not count as physical forcing.
- **Hidden parameters:** **Y** omitted from predictor inputs, **N** supplied, **Fixed** not varied, **Infer** hidden at inference but known during supervised training.
- **Type:** ML = learned model; Hybrid = physics plus ML; Numerical = non-ML physical/statistical solver; Statistical = statistical inference or calibration.
- These are the existing survey assessments. This table does not add a new literature or experimental verification.

| Paper | Score | Type | Domain | Architecture / system | Prediction | Method | Stochastic forcing | Hidden parameters |
|---|---:|---|---|---|---|---|---|---|
| [Wind-wake CNN](https://www.mdpi.com/1996-1073/15/1/41) | 5 | ML | Turbine wakes | CNN autoencoder | Mean velocity | Direct | ? | Y |
| [Climate-emulator benchmarking](https://arxiv.org/html/2408.05288v2) | 5 | ML/statistics | Global climate | Linear and neural models | Ensemble means | Direct | ? | N |
| [DSS of a Jet](https://arxiv.org/html/1412.0381v2) | 4 | Numerical | Spherical BVE jets | Cumulant closures | Means, covariances | Statistical integration | Y | N |
| [LBM channel benchmark](https://arxiv.org/html/2606.16765v1) | 4 | ML | Obstructed channels | FNO; U-Net | Mean flow | Direct | N | Fixed inlet; Re given |
| [FLUME](https://arxiv.org/abs/2503.19708) | 4 | ML | Urban microclimate | Local FNO | Mean wind, temperature | Direct | ? | Fixed |
| [ClimateBench](https://doi.org/10.1029/2021MS002954) | 4 | ML/statistics | Global climate | CNN-LSTM; regressors | Ensemble means | Direct | ? | N |
| [ClimaX](https://proceedings.mlr.press/v202/nguyen23a.html) | 4 | ML | Weather and climate | Transformer | Means / future states | Direct / rollout | ? | N for projections |
| [Reduced DSS](https://doi.org/10.1017/jfm.2020.382) | 4 | Numerical | Spherical BVE jets | POD + cumulant closure | Means, covariances | Statistical integration | Mixed cases | N |
| [DSS of out-of-equilibrium jets](https://doi.org/10.1103/PhysRevLett.110.104502) | 4 | Numerical | Beta-plane jets | CE2 closure | Means, covariances | Statistical integration | Y | N |
| [Urban-canopy U-Net](https://arxiv.org/html/2507.06533v1) | 4 | ML | Urban airflow | U-Net | Mean speed, intensity | Direct | ? | Fixed |
| [DoMINO](https://arxiv.org/abs/2501.13350) | 4 | ML | Automotive flow | Point-cloud operator | Mean flow fields | Direct | ? | Fixed |
| [Invariant-measure learning](https://arxiv.org/html/2306.01187v3) | 4 | ML | Lorenz-96; KS | FNO + contrastive encoder | Next state | Rollout | N | N; encoder omits them |
| [Flame FNO](https://doi.org/10.1016/j.jaecs.2025.100380) | 3 | ML | Flickering flames | FNO + DMD outputs | Mean field, modes | Direct | Not established | Y |
| [Urban-wind GINO](https://www.sciencedirect.com/science/article/pii/S0360132326014022) | 3 | ML | Urban RANS flow | Geometry-informed operator | Mean flow | Direct | N | Fixed |
| [GINO](https://proceedings.neurips.cc/paper_files/paper/2023/hash/70518ea42831f02afc3a2828993935ad-Abstract-Conference.html) | 3 | ML | Automotive RANS flow | Graph operator + FNO | Mean fields | Direct | N | Fixed |
| [Transolver](https://proceedings.mlr.press/v235/wu24r.html) | 3 | ML | PDEs; aerodynamics | Physics-Attention transformer | Solution / mean fields | Direct | Task-dependent | Task-dependent |
| [Airfoil RANS U-Net](https://arxiv.org/abs/1810.08217) | 3 | ML | Airfoil flow | U-Net | Mean flow | Direct | N | N |
| [Resolvent DeepONet](https://doi.org/10.1017/jfm.2025.10847) | 3 | Hybrid | Channel turbulence | DeepONet + resolvent | Spectra, correlations | Direct calculation | Effective closure | Forcing spectrum inferred |
| [GenCFD](https://arxiv.org/html/2409.18359) | 3 | ML | Turbulent/compressible flows | Diffusion model | Flow distributions | Sampling | ? | Fixed/specified setup |
| [Stochastic Latent Transformer](https://arxiv.org/abs/2310.16741) | 3 | ML | Stochastic BVE jets | Autoencoder + transformer | Next wind profile | Rollout | Y | Fixed regime |
| [Vallis: NAO/annular modes](https://journals.ametsoc.org/view/journals/atsc/61/3/1520-0469_2004_061_0264_amasdm_2.0.co_2.xml) | 3 | Numerical | Spherical BVE | BVE solver | Next state | Rollout | Y | N |
| [PseudospectralNet](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2025MS004969) | 3 | Hybrid | Atmospheric dynamics | QG physics + U-Net | Tendencies | Rollout | N in QG setup | N |
| [IU-FNO](https://arxiv.org/abs/2305.10215) | 3 | ML | 3D turbulence | Implicit FNO + U-Net | Next-state increments | Rollout | N | Fixed |
| [ACE2](https://www.nature.com/articles/s41612-025-01090-0) | 3 | Hybrid | Global atmosphere | SFNO + physical corrections | Next state | Rollout | ? | N |
| [Learning dissipative dynamics](https://arxiv.org/html/2106.06898v2) | 3 | ML | Lorenz; KS; turbulence | Markov neural operator | Next state | Rollout | N | Fixed |
| [SFNO](https://arxiv.org/html/2306.03838v1) | 3 | ML | Shallow water; weather | Spherical neural operator | Next state | Rollout | N / ? by case | Fixed / unverified |
| [FNO](https://arxiv.org/html/2010.08895) | 3 | ML | Burgers; Darcy; Navier-Stokes | Fourier neural operator | Solution / future fields | Direct / rollout | N | Inputs given; other controls fixed |
| [Climate in a Bottle](https://arxiv.org/html/2505.06474v1) | 2 | ML | Global atmosphere | Diffusion + super-resolution | Atmospheric samples | Sampling | ? | N |
| [GFNO](https://www.sciencedirect.com/science/article/pii/S0360132326009467) | 2 | ML | Wind reconstruction | Graph/MLP + FNO | Mean / instantaneous fields | Direct | ? | Unverified |
| [Neural Operator theory](https://arxiv.org/abs/2108.08481) | 2 | ML/theory | Burgers; Darcy; Navier-Stokes | Integral neural operators | Solution fields | Task-dependent | N in main tests | Input functions given |
| [PTNO](https://arxiv.org/html/2609.40090v1) | 5 | ML | Particle transport | FNO + positive output head | Expected response fields | Direct | N; MC sampling | N |
| [Noise2Noise](https://proceedings.mlr.press/v80/lehtinen18a.html) | 5 | ML | Imaging; rendering; MRI | Restoration CNNs | Restored signal | Direct | N; corruption/sampling | -- |
| [Neural Bayes Estimators](https://arxiv.org/html/2208.12942v5) | 5 | ML | Spatial random fields | Neural estimators; DeepSets | Parameters | Direct | -- | Infer |
| [Partially Exchangeable Networks](https://proceedings.mlr.press/v97/wiqvist19a.html) | 4 | ML | Statistical time series | PEN + ABC | Summaries, parameters | Encoding + sampling | Statistical innovations | Infer |
| [Multilevel neural SBI](https://arxiv.org/html/2506.06087) | 4 | ML | OU; biology; cosmology | Neural density estimators + MLMC | Parameter distributions | Density estimation/sampling | Y in OU case | Infer |
| [Noise2Self](https://proceedings.mlr.press/v97/batson19a.html) | 4 | ML/statistics | Imaging; microscopy; cells | Restricted denoisers | Restored signal | Direct | N; measurement noise | -- |
| [Unbiased MCMC](https://arxiv.org/abs/1708.03625) | 4 | Statistical | Ising; statistical models | Coupled Markov chains | Expectations | Sequential sampling | -- | -- |
| [Non-exchangeable conformal prediction](https://jmlr.org/papers/v25/23-1553.html) | 4 | Statistical | Time-series/spatial data | Model-agnostic calibration | Prediction sets | Calibration | -- | -- |
| [Confident Adaptive Transformers](https://arxiv.org/abs/2104.08803) | 4 | ML | NLP | Transformer + exit controller | Class/value | Adaptive depth | -- | -- |
| [Stochastic Kriging](https://pubsonline.informs.org/doi/10.1287/opre.1090.0754) | 4 | Statistical ML | Simulation response surfaces | Gaussian process | Mean response | Direct | Application-dependent | N |
| [Contrastive Cartography](https://journals.aps.org/prxlife/abstract/10.1103/jc9p-m3rn) | 4 | ML | Nonlinear/biological dynamics | Contrastive encoder | Dynamical representation | Direct | Y in stochastic cases | Y |
| [Semi-automatic ABC](https://arxiv.org/abs/1004.1112) | 3 | Statistical | Stochastic-model benchmarks | Regression + ABC | Parameters | Sampling | Application-dependent | Infer |
| [Neural summaries for ABC](https://arxiv.org/abs/1510.02175) | 3 | ML | Ising; moving-average process | DNN + ABC | Summaries, parameters | Encoding + sampling | Innovations in MA case | Infer |
| [Deep Sets](https://proceedings.neurips.cc/paper_files/paper/2017/hash/f22e4747da1aa27e363d86d40ff442fe-Abstract.html) | 3 | ML | Sets; population statistics | Encoder-pool-decoder | Statistics / set outputs | Direct | -- | -- |
| [BayesFlow](https://arxiv.org/abs/2003.06281) | 3 | ML | Biology; ecology; cognition | Summary network + normalizing flow | Parameter posterior | Sampling | Model-dependent | Infer |
| [Neural Statistician](https://arxiv.org/abs/1606.02185) | 3 | ML | Dataset/few-shot learning | Hierarchical VAE | Dataset representation | Encoding/sampling | -- | -- |
| [Neural Processes](https://arxiv.org/abs/1807.01622) | 3 | ML | Function regression | Context encoder + latent decoder | Function distribution | Conditioning/sampling | -- | -- |
| [SpikeCP](https://arxiv.org/abs/2305.11322) | 3 | ML/statistics | Event-image classification | Spiking network + stopping rule | Class and stopping time | Adaptive observations | -- | -- |
| [Confidence sequences](https://arxiv.org/abs/1810.08240) | 3 | Statistical | Sequential estimation | Analytical confidence bounds | Estimates and bounds | Sequential updates | -- | -- |
