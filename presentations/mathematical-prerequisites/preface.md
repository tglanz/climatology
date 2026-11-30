# Scope and source conventions {.unnumbered #scope}

This graduate guide covers the mathematics needed for the barotropic vorticity equation (BVE), stochastic stirring, and spherical spectral calculations. It develops fields and calculus, spherical geometry, function spaces, ordinary and partial differential equations (ODEs and PDEs), Fourier modes, spherical harmonics, projection, and correlated random forcing. Elementary algebra is assumed; each new symbol and convention is defined before use.

The principal source is George B. Arfken and Hans J. Weber, *Mathematical Methods for Physicists*, sixth edition (2005), abbreviated **AW** [@ArfkenWeber2005], [local PDF](../../papers/methods-of-mathemacial-for-physicists.pdf). Section locators refer to this edition. Printed Arabic page $p$ is one-based PDF page $p+13$.

| Guide chapters | Principal AW sections |
|:--|:--|
| 1. Language and linear algebra | 1.1-1.5; 3.2-3.6; 6.1 |
| 2-3. Calculus and spherical geometry | 1.6-1.12, 1.16; 2.1-2.2, 2.5 |
| 4-6. Spaces and differential equations | 5.5-5.7; 9.1-9.8; 10.1-10.4; 17.4 |
| 7. Periodic Fourier analysis | 14.1-14.6; 15.5 |
| 8-9. Harmonics and discretization | 12.1-12.6, 12.8, 12.11; 14.6; 17.8 |
| 10. BVE, waves, and spectra | Vector and harmonic identities above |
| 11. Random forcing and averages | 19.1-19.2, 19.5-19.6 |

Physical models use Vallis's 2006 first edition [@Vallis2006], [local PDF](../../papers/atmospheric-and-oceanic-fluid-dymamics.pdf). The stirring law uses Vallis et al. (2004), especially Appendix A [@VallisEtAl2004], [local PDF](../../papers/vallis-etal-2024.pdf). NIST supplies the explicit Gaussian quadrature rule [@NISTDLMFQuadrature]; Hunter supplies the completeness statement for integral function spaces [@HunterPDE, Section 1.4]. These supplementary results are identified at use.

Read Chapters 1-8 in order, then spectral numerics (9), BVE applications (10), and random forcing (11). Definitions have a left rule, results a frame, and examples a top rule. Each chapter ends with its main terms and results.
