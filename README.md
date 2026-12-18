# QAOA Disorder Relaxation

How many native random QAOA layers are needed to approach the first moment of the generated unitary group? For continuously weighted graphs, global-angle and independent-angle controls can generate the same Lie algebra, even though their random circuits mix at very different rates.

## Main results

Consider a star with n-1 leaves, independent edge weights uniform on [1,2], and the all-plus input. A standard layer has a single cost angle and a single mixer angle. The comparison uses the Haar first moment of the common native control group, which preserves global X parity.

- **Exact one-round first moment.** Independent, uniform angles for every edge and every vertex give the group-Haar first-moment channel exactly, on every input.
- **Strong subquartic obstruction.** Independent symmetric standard cost angles with uniformly bounded second moment leave the averaged state at half trace distance tending to one from the Haar target, in disorder probability, for every prescribed layer count $`L=o(n^4)`$. A bounded-degree tree family gives a corresponding obstruction at $`L=o(n^2)`$.
- **Exact local relaxation.** For Gaussian cost angles of variance $`\sigma^2`$ and uniform mixer angles, a pendant pair of weight difference $`\delta`$ has an autonomous two-component recurrence. Its slow mode decays on the scale $`\delta^{-2}`$, with limiting decay rate $`4\sigma^2/3`$ in rescaled time.
- **Energy-measurement moments.** On the star, the annealed excess energy-measurement variance divided by the squared leaf count is asymptotic to $`7\sqrt{3\pi}/(18\sigma\sqrt L)`$ as both system size and layer count grow. The excess is self-averaging when $`L=o(n^4)`$.

The two native formats use different random control resources: two angles versus one per edge and vertex per round. The results compare layer count under the specified distributions, not equal parameter budgets or equal physical circuit depths.

## Read the science

| Topic | Account |
|---|---|
| Definitions, disorder, resources and Haar target | [Model](science/model.md) |
| Exact independent-angle twirl and global-angle lower bounds | [Mixing separation](science/mixing-separation.md) |
| Autonomous channel, recurrence and relaxation law | [Pendant-pair relaxation](science/pair-relaxation.md) |
| Energy measurement, asymptotic coefficient and concentration | [Energy moments](science/energy-moments.md) |
| Scope, open questions and interpretation | [Interpretation](science/interpretation.md) |

See the [science index](science/README.md) for dependencies and theorem scope.

## Verify and learn

- [Finite verification](verification/README.md): reproducible density-matrix, Pauli, recurrence, spacing and quadrature checks.
- [Thirty milestones](learning/MILESTONES.md): a route from quantum states and channels to the mixing and disorder results.
- [Watrous bridge](learning/WATROUS_BRIDGE.md): the relevant sections of *The Theory of Quantum Information* and the specific gaps beyond it.
- [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib).

These are first-moment mixing results, not an assertion about variational gradient barren plateaus, unitary two-designs, or an optimal global mixing upper bound. The latter remains open.

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
