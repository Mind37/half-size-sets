# Counting half-size independent sets in regular and nearly regular uniform hypergraphs

Bill Parker, Mind37, December 2026.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25140347.svg)](https://doi.org/10.5281/zenodo.25140347)

Archived at Zenodo: [10.5281/zenodo.25140347](https://doi.org/10.5281/zenodo.25140347) always resolves to the latest
version.
- **Version 1.0.1** adds this DOI to the paper; the code is unchanged.
- **Version 1.0.0** is [10.5281/zenodo.25140348](https://doi.org/10.5281/zenodo.25140348).

Suppose we must select half of a population while taking at most half of each of several overlapping groups. If
everyone belongs to the same number of groups, every group must split exactly in half. Does that extra structure make
the number of possible selections easier to count? This repository holds the paper
[`half-size-sets.pdf`](half-size-sets.pdf) and the programs that check its constructions.

Given a 2h-uniform hypergraph on 2m vertices, the paper counts the m-sets meeting each edge in at most h vertices.

- **Endpoints are easy.** For h = 1 and h = m − 1, regular instances can be counted in polynomial time, even after a
  fixed number of extra edges.
- **Everything in between is hard.** For every polynomial-time computable schedule 2 ≤ h(m) ≤ m − 2, feasibility is
  NP-complete even at degree 3h with exactly 3m edges. Counting complementary pairs is #P-complete under
  parsimonious reductions, and counting individual sets under a one-query reduction.
- **One extra edge breaks the symmetry.** Adding a single specified edge keeps one member of each complementary pair.
  For every 1 ≤ h(m) ≤ m − 1, counting is parsimoniously #P-complete when the largest and smallest degrees differ by
  one.
- **Degree two.** For four-element edges, counting is already hard at degree two (from a theorem of Barish and
  Shibuya), although every degree-two instance is feasible.
- **Application.** Counting the calibration samples that make a ranking-based screening procedure miss a protected
  item is #P-complete in general, with a polynomial algorithm for a fixed number of rules.

## Replication

Use Python 3.10 or later with assertions enabled. Only `solve.py` needs an external package, the Z3 solver; the
recorded run used Python 3.12.16 and z3-solver 5.5.0.0 (pinned in `supplement/requirements.txt`).

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r supplement/requirements.txt
sh supplement/verify.sh
```

The script regenerates every log and compares it with the supplied copy. The other programs need only the standard
library, for example `python3 -B supplement/additions.py`.

- `regular.py` builds the hypergraphs from signed exact-one triples, enumerates satisfying assignments and encodes
  the predicted solutions.
- `structure.py` checks the AND gadget, 76 incidence matrices (nonsingular modulo either of two primes, which
  certifies nonsingularity over the rationals) and 304 structure and witness cases.
- `padding.py` tests common padding and checks all labelled regular graphs on two, four and six vertices.
- `additions.py` compares inclusion-exclusion with brute force for 6,240 regular cores with zero to two added edges,
  at both endpoints.
- `solve.py` uses Z3 to enumerate every solution of 120 instances and compares each family with the predicted one.
  A solver timeout is treated as an error.

The proofs do not depend on these programs. The solver and the predicted encodings share the instance generator, so
the comparison can expose extra solutions to the generated instances but cannot certify that the generator implements
the proof at every size.

## Building the paper

Edit `half-size-sets.md` and run `sh build.sh` with Pandoc and Tectonic (the recorded build used Pandoc 3.14 and
Tectonic 0.17.0). This regenerates `half-size-sets.tex` and the PDF. The manuscript uses raw LaTeX for theorem
environments, TikZ figures and the bibliography, so a generic Markdown preview will omit parts of it.

## License and citation

Code: MIT License (see `LICENSE`). The paper is © 2026 Bill Parker. It is included so the archive is
self-contained.

If you use this, please cite the paper and this archive (see `CITATION.cff`).
