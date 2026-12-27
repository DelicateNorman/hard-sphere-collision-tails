# How rare are exponentially many collisions?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) — equal proposers, 50% each.

[Note (PDF)](proof.pdf) · [Text](proof.md) · [Exact clock](cone.py) · [Physical replay](spheres.py)

We ask for a quadratic exponent for the upper tail of the **total future** collision count. The open-ended question about phase volume comes from [Burago and Ivanov, §1, question 2](https://arxiv.org/abs/1809.02800v2); our particular probability law, proposed rate and supporting arguments are specified here. We do not claim that the original authors conjectured this rate.

## Reproduction

Use Python 3 without optimization (assertions on). Only the second experiment needs mpmath (tested with 1.3.0).

    python3 -B cone.py
    python3 -B spheres.py

- The first program advances every linear gap with rational arithmetic, checks all zeros and incoming slopes, tests vertex disjointness and reflects by the full Gram matrix. The event grid contains all kinks; linear interpolation excludes intervening negative gaps. It checks 8, 19, 42, 184, 758, 3060 and 12274 hits at levels 2, 3, 4, 6, 8, 10 and 12. Three negative controls remove a feedback term, change a terminal weight and alter a launch slope. All three were rejected.
- The second program constructs actual centers and velocities in 3D with deterministic small random perturbations. It compares the earliest forward roots of the quadratic distance equations over **all pairs**. It consults the expected pair list only after the physical trajectory is computed. It prints the particle count, decimal precision, seed, hit count, largest timing discrepancy in mesh units and absolute energy residual. The 14-sphere case gave 184 hits and mesh error about 2.61e-41 at 180 and 260 decimals (seed 123). A separate seed gave the same count. This is a numerical diagnostic, not interval arithmetic. The experiment uses a larger displacement scale than the conservative proof and tests only even counts.
- The experiments use neither the time grid of the probability upper bound nor empirical sampling of the tail. See §§3–6 for the measure argument and §§12–15 for stability over full neighborhoods, the use of almost-everywhere regular data, and the common speed rescaling. Both arguments require expert review. The improvement using Shelley's December preprint is explicitly conditional on its deterministic estimate.

Checks on 27 December 2026 included citations to Burago–Ivanov, arXiv, Hexagon, OpenAlex, Semantic Scholar, DataCite/Zenodo and the Physics Commons catalogs and proposal threads. Related preprints on planar existence, deterministic counts and finite schedules concern different quantities. The three-disk inelastic problem [#10190](https://github.com/OpenRSI-Foundation/physics-commons/issues/10190) does not take the many-body elastic limit. We found no resolution of the quadratic rate. Searches are not exhaustive.

## Records and licenses

[Development](development.jsonl) contains 47 selected dated entries: public progress, the tool calls writing the programs, section drafts, a revision to §6 and [21 check excerpts](trace.jsonl). For reconstruction, concatenate the raw section strings in order, replacing the tail of §6 beginning with “### A second” with the revision text. Both programs and the 23,280-character manuscript were checked against those records. These are selected technical excerpts, not a full transcript.

To typeset with Pandoc, TeX Live and the included header:

    pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext

OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivations, drafting, code and checks. Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Cited works remain with their respective authors.
