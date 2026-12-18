# Finite verification

The checks use Python 3 and NumPy. From the repository root, run:

```bash
python verification/verify.py
python verification/verify.py --extended --structure
```

The first command checks exactly averaged ensemble-density matrices in three small graph/angle instances, not sampled individual QAOA trajectories:

- A five-qubit weighted star, with all six leaf pairs and 100 global-angle rounds. Independently evolve the full density matrix under the Gaussian cost-angle channel and the exact uniform mixer twirl in its Walsh basis; compare the three measured pair correlations to the two-dimensional recurrence, the singlet upper bound, and the measured energy moments.
- A six-qubit graph with two distinct adjacent centers and two pendant siblings per center, checking the pair recurrence for 50 rounds.
- A four-qubit star with weights 1.20, 1.28, and 1.305 and 60 rounds, with bounded uniform cost angles on the same interval as the uniform mixer. The exact cost-channel factor is then a sinc function.
- The adjoint singlet identity under both Gaussian and symmetric two-point cost angles; mixer invariance of the singlet.
- One independent-angle round on both graphs, using the exact Pauli-conjugation average and comparing to the projection onto the span of the identity and global bit flip, including arbitrary input states and shuffled generator order. Also check the joint Haar singlet count for two disjoint leaf pairs.
- The slow eigenvalue expansion and scaling-window crossover for three fixed small coupling differences.

The optional extended checks compare the exact nearest-gap survival law against deterministic-seed numerical sampling at three finite sizes, and compare deterministic numerical quadrature of the annealed weighted pair kernel against the claimed asymptotic coefficient. The structure option checks source paths and local Markdown links and, where a conventional milestone file is present, its numbered entries.

All operator and matrix comparisons are finite numerical checks with explicit tolerances. The probabilistic separation, limiting laws, and the Gaussian energy-moment asymptotic rest on the mathematical proofs rather than on sampled gap statistics, small instances or agreement with quadrature. Source checks do not establish GitHub's hosted mathematical rendering or substitute for final visual review.
