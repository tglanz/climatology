# Review and verification record

Date: 30 November 2026.

## Concise edition

The student document now has nine chapters ending with the stochastically stirred
spherical BVE. It retains definitions, hypotheses, physical interpretations,
chapter summaries, and thirteen relevant worked examples. Peripheral
stratification detail, transform-grid de-aliasing, and implementation defaults
are outside the student sequence. The PDF decreased from 55 to 38 pages; the
Markdown word count decreased by about one third.

The user's latest instruction overrides the textbook skill's default placement
of formal arguments and problems. All 37 original proof/derivation blocks and
all thirty problem statements were transferred to instructor-solutions.md;
the thirty checked answers remain there. Supporting supplementary definitions
and numerical material were preserved with their original identifiers. The
student document contains no formal argument blocks, problem sets, answer key,
or editorial notices directing readers to the instructor material.

## Fresh reader reviews

The Computer science graduate and Earth science professor agents independently
reviewed the condensed manuscript and instructor material. These are agent
personas, not claims of review by credentialed humans. They checked that the
cuts preserved the physical chain, assumptions, notation, and useful examples.

The review found missing first-use explanations for the Legendre argument
mu, the word elliptic, the overdot, and residual stratification terminology.
The revision restores concise definitions or uses the already-defined Poisson
terminology. Instructor references now identify the exact companion objects;
absolute temperature and the specific gas constant are defined locally in the
supplementary potential-temperature discussion. Both agents re-reviewed the
corrections and reported no remaining actionable findings. Neither reviewer
requested restoring the excluded topics to the student text.

## Verification

- Nine substantive chapters, 121 numbered teaching objects, thirteen examples,
  and 47 milestone equations in the student document.
- Of the original 49 numbered expressions, 45 remain unchanged. The Kelvin and
  layer-PV statements retain their conclusions without intermediate argument
  steps, at the same equation identifiers. Thermal wind (3.8) and quadratic
  de-aliasing (8.5) remain in the instructor supplement. No student equation
  reference points to an absent identifier.
- The 38-page PDF contains every retained numbered equation and teaching-object
  label, a populated outline, 55 resolving internal links, and 314 named
  destinations. Its chapter/section running headers, contents, equations,
  references, and every page were rendered and visually inspected.
- XeLaTeX completed three passes without overfull boxes or missing characters.
  No clipped equations, overlapping content, or isolated formal-object headings
  were observed. Structural PDF checks also pass.
- The source/build checks validate unique ordered object identifiers, chapter
  questions and summaries, instructor argument targets, all thirty matching
  problem/answer identifiers, ASCII prose, and manuscript/book synchronization.
- Quarto 1.8.26 rendered all 31 book pages. The ten fluid-dynamics HTML pages
  have 500 checked local links, with no missing files or fragment destinations.
- Scoped repository whitespace checks pass. Source editions, citations,
  normalization conventions, physical assumptions, and evidence hashes remain
  unchanged. The build record hashes the current manuscript and instructor key.

Concurrent mathematical-prerequisite work, project documents, and the modified
Isca submodule were preserved. No simulation, training job, or experiment result
was changed by this revision.
