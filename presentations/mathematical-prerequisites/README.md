# Mathematical prerequisites

Graduate prerequisites for the barotropic vorticity equation (BVE), stochastic
stirring, and spherical spectral analysis. Arfken and Weber (2005), sixth edition,
is the principal source. Physical models use Vallis (2006); the forcing recurrence
uses Vallis et al. (2004), Appendix A.

- [PDF](mathematical-prerequisites.pdf): 47 pages, 11 chapters, 73 numbered
  equations, linked contents, running chapter/subchapter headers, and summaries.
- [Markdown](mathematical-prerequisites.md): assembled from `preface.md`,
  `chapters/*.md`, and `repository-map.md`.
- [Instructor material](instructor-solutions.md).
- [Review record](review.md) and [reproducible build record](build-record.json).

## Scope and source ownership

The sequence covers mathematical language, calculus, spherical geometry, function
spaces, eigenfunction problems, PDEs, periodic Fourier analysis, spherical
harmonics, spectral numerics, BVE diagnostics, and correlated random forcing.
Examples address units, transport, area normalization, modal decay, harmonic
expansion, aliasing, and forcing variance. Existing equation and object identifiers
are preserved; gaps reflect the shorter scope.

Definitions use a left rule, results a frame, and examples a top rule. The
explicitly requested `tg-make-textbook` conventions apply subject to the user's
30 November 2026 concise-format revision.

The preface maps topics to the supplied Arfken and Weber edition. Printed Arabic
page $p$ is one-based PDF page $p+13$. Supplementary sources are cited where used.
The bibliography is shared with `book/references.bib`.

Ten mathematical book chapters are generated from these chapter files. The
physical companion owns the book's fluid sequence. The general book's broader
operator-learning chapter and whole-line Fourier appendix remain separate from
this BVE prerequisite sequence. Book equation and object identifiers use an M
prefix. Repository-specific locations appear in the reading map.

## Build

Requires Python 3, Pandoc with citeproc, XeLaTeX, and the TeX Live packages in
`header.tex`. From the repository root:

```sh
python3 presentations/mathematical-prerequisites/build.py --sync-book
python3 presentations/mathematical-prerequisites/build.py --check
python3 presentations/mathematical-prerequisites/build.py
```

Edit the chapter files, then regenerate. `--source-only` assembles Markdown;
`--sync-book` assembles and synchronizes the generated book chapters. `--check`
checks ordered unique identifiers, equation references, student format, exercise
coverage in the instructor material, and source/book parity. The PDF build uses
three LaTeX passes and rejects overfull boxes or missing glyphs.

Render the book with `quarto render book --to html`.

## Verify

With NumPy, pypdf, Pillow, and Poppler available:

```sh
python3 presentations/mathematical-prerequisites/verify.py --render
```

The verifier checks 47 bounded mathematical probes, document/build hashes,
numbered equations, teaching labels, internal links, page numbers, and running
headers. Every page is rendered under ignored `.build/qa/` for visual inspection.
No simulation or model-training job is required.
