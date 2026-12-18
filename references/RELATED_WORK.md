# Related work and provenance

[Project overview](../README.md) · [Bibliography](references.bib)

## Control algebra and QAOA

Mao, Yuan, Allcock and Zhang, [QAOA-MaxCut has barren plateaus for almost all graphs](https://arxiv.org/abs/2512.24577), develop the weighted-QAOA Lie-algebra results used here. Their Theorems 1–2 and Lemma 9 identify generic equality with the multi-angle Lie algebra and the exponential dimension for the relevant connected graph families. This project does not claim that classification or its barren-plateau implications. It asks a different, finite-layer question about convergence of the first-moment ensemble under specific angle laws. The exact independent-angle twirl follows directly from commuting Pauli conjugation projections; the disorder-dependent obstruction and local pair dynamics are the focus here.

Fontana et al., [The Adjoint Is All You Need: Characterizing Barren Plateaus in Quantum Ansätze](https://arxiv.org/abs/2309.07902), *Nature Communications* 15, 7171 (2024), relate gradient-variance results to Lie-algebraic structure and moment assumptions. Their design-regime analysis motivates distinguishing controllability from the rate of reaching the appropriate moment. A first-moment result alone does not establish the gradient-variance conclusion of a second-moment analysis.

## Random circuits and relaxation

Hearth, Flynn, Chandran and Laumann, [Unitary k-designs from random number-conserving quantum circuits](https://arxiv.org/abs/2306.01035), analyze moment formation and slow modes in random circuits with exact conservation laws. The slow modes here instead arise from approximate exchange symmetries of random pendant couplings and precise globally shared angle distributions. No quantitative result from their model is imported.

## Mathematical background

John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press (2018), provides the operator, channel, measurement and Haar integration language used throughout. The [source bridge](../learning/WATROUS_BRIDGE.md) identifies precise sections and the project-specific arguments beyond them.

## Scope of the comparison

The distinction emphasized here is between equality of available Lie algebras and the actual native random control distributions' convergence. The Pauli projection identity, order-statistic tools, perturbation theory and second-moment estimates are standard techniques. The scientific account applies them to a specific disorder-relaxation mechanism; no priority claim about all possible versions of that mechanism is implied by this reference list.
