# Counting half-size independent sets in regular and nearly regular uniform hypergraphs

Bill Parker, Mind37, December 2026.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25140347.svg)](https://doi.org/10.5281/zenodo.25140347)

The Zenodo archive [10.5281/zenodo.25140347](https://doi.org/10.5281/zenodo.25140347) always resolves to the latest
version.
- **Version 1.1.1** is [10.5281/zenodo.25143580](https://doi.org/10.5281/zenodo.25143580). It adds an introductory screening example and a conclusion to the paper; the theorems and code are
  unchanged.
- **Version 1.1.0** is [10.5281/zenodo.25143455](https://doi.org/10.5281/zenodo.25143455), the revised paper. It adds the degree-three theorem for four-element edges, the equality gadget
  and its size bound, and an exact algorithm for the screening application, together with their checks.
- **Version 1.0.1** is [10.5281/zenodo.25140357](https://doi.org/10.5281/zenodo.25140357). It adds the DOI to the
  first paper; its code is unchanged from 1.0.0.
- **Version 1.0.0** is [10.5281/zenodo.25140348](https://doi.org/10.5281/zenodo.25140348).

Suppose we must select half of a population while taking at most half of each of several overlapping groups. If
everyone belongs to the same number of groups, every group must split exactly in half. How hard is it to find such a
selection, and how hard is it to count them? This repository holds the paper
[`half-size-sets.pdf`](half-size-sets.pdf) and the programs that check its constructions.

Given a 2h-uniform hypergraph on 2m vertices, the paper counts the m-sets meeting each edge in at most h vertices.

- **Four-element edges, by degree.** Degrees zero and one are easy. At degree two every instance is feasible, yet
  counting is #P-complete (from a theorem of Barish and Shibuya). At degree three feasibility is NP-complete and
  counting complementary pairs is parsimoniously #P-complete, even for connected linear hypergraphs. One extra edge
  gives parsimonious hardness for individual sets.
- **The equality gadget is as small as possible.** Twelve four-element rows on fifteen private vertices force three
  terminals to agree, with a unique completion. Under the stated conditions no smaller gadget exists.
- **Larger edges.** At h = 1 and h = m − 1, regular instances can be counted in polynomial time. For every
  polynomial-time computable schedule 2 ≤ h(m) ≤ m − 2, feasibility is NP-complete even at degree 3h with exactly 3m
  edges, and counting is #P-complete. When the largest and smallest degrees differ by one, counting is parsimoniously
  #P-complete for every 1 ≤ h(m) ≤ m − 1.
- **Application.** Failures of a retrospective screening procedure based on calibrated rankings translate into
  intersection caps. Counting them is #P-complete in general, and an exact dynamic program handles a fixed number of
  rules.

## Replication

Use Python 3.12 with assertions enabled. Only the three solver checks (`solve.py`, `cubic/global_sat.py` and
`cubic/split_check.py`) need an external package, the Z3 solver. The recorded run used Python 3.12.16 and
z3-solver 5.5.0.0, pinned in `supplement/requirements.txt`.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r supplement/requirements.txt
sh supplement/verify.sh
```

The script regenerates all ten logs and compares each with the supplied copy. The other programs need only the
standard library, for example `python3 -B supplement/cubic/certificate.py`.

Section 4, four-element edges (`supplement/cubic/`):
- `test_cubic.py` enumerates every terminal and private assignment of the equality gadget. It also tests the signed
  logical encoding on small formulas and checks incidence structures. `rows.py` holds the fixed rows, and `parity.py`
  records the search that found them.
- `certificate.py` reads Table 1 from the manuscript and checks that it matches the generated rows. It verifies both
  parity sums and tests connectivity.
- `global_sat.py` enumerates exact bisections of seven complete cores with 528 to 1,584 vertices, without supplied
  agreement constraints, and filters them by the extra edge.
- `split_check.py` and `source_core.py` test an earlier degree-six splitting approach for comparison.

Sections 3 and 5–7:
- `regular.py` builds the scheduled instances. `structure.py` certifies 76 incidence matrices and runs 304 structure
  and witness checks. `solve.py` uses Z3 to compare all solutions of 120 instances with the predicted ones.
- `audit.py` independently rebuilds examples and checks them by matching subset sums or graph recursion.
- `padding.py` and `additions.py` check the graph endpoints and edge additions on 6,240 cores.
- `screen.py` compares the screening dynamic program with direct order statistics, including ties, in 1,440 cases.

The proofs do not depend on these programs. They test the places where a construction could go wrong, and they are no
substitute for an outside referee.

## Building the paper

Edit `half-size-sets.md` and run `sh build.sh` with Pandoc and Tectonic (the recorded build used Pandoc 3.14 and
Tectonic 0.17.0). This regenerates `half-size-sets.tex` and the PDF. The manuscript uses raw LaTeX for theorem
environments, TikZ figures and the bibliography, so a generic Markdown preview will omit parts of it.

## License and citation

Code: MIT License (see `LICENSE`). The paper is © 2026 Bill Parker. It is included so the archive is
self-contained.

If you use this, please cite the paper and this archive (see `CITATION.cff`).
