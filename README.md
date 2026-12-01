# A counterexample to uniqueness of the double regular simplex

[![Exact diagnostic](https://github.com/DannyExperiments/double-simplex-counterexample/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/double-simplex-counterexample/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/double-simplex-counterexample/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/double-simplex-counterexample/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/double-simplex-counterexample/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/double-simplex-counterexample/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/double-simplex-counterexample/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/double-simplex-counterexample/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24722052-blue)](https://doi.org/10.5281/zenodo.24722052)

There are 32 distinct unit vectors in $\mathbb R^{15}$ such that every triple contains a pair with inner product $-1/15$. The set has maximum cardinality and admits no partition into two regular 15-simplices.

[Full manuscript](paper/main.pdf) · [Q4636 proof](proof/Q4636.md) · [Original source](https://arxiv.org/abs/2504.11086) · [Literature for Q4636](audits/LITERATURE.md)

The matching lift supplies centering. Clebsch support, the uncentered constructions, and the centered Gram correspondence have earlier sources. The manuscript claims no smallest dimension.

## Explore the worked example

![The odd cycle in the complementary graph](figures/guide.gif)

Each vertex splits into two twins and each edge in the cycle becomes all four possible edges between the twin fibers. One selected copy of the five-cycle already prevents a two-coloring.

[Open the offline interactive guide](figures/guide.html)

## Verification

The Lean scope is the signed folded-cube support, anticommutation sign identities, and odd-cycle certificate. [Replay instructions](REPRODUCIBILITY.md) · [Internal mathematical review](audits/REFEREE.md) · [AI assistance](AI_DISCLOSURE.md)
