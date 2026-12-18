# Thirty milestones: finite-depth QAOA mixing

[Repository overview](../README.md) · [Watrous educational bridge](WATROUS_BRIDGE.md) · [Scientific account](../science/README.md)

This project-defined map has 12 background milestones and 18 innovation milestones. The background starts with individual states, controls and measurements and ends with the operational mixing problem. The longer second phase develops the shared Haar benchmark, slow-pair mechanism, global probability theorem, local relaxation law, and energy-measurement consequence into one scientific story. The map identifies understanding targets rather than attempting to cover every calculation.

Anchor references below refer to John Watrous, *The Theory of Quantum Information* (2018), with chapter links and the scope of each reading in the [educational bridge](WATROUS_BRIDGE.md). The QAOA-specific results and probability arguments are in the linked project science files, not in the textbook.

## Phase I — Background and preliminaries

### M01 — Qubits, product states and marginals

- **Central question:** How do we describe one qubit, a register of many qubits, and a selected pair within that register?
- **Understanding target:** Distinguish the vector of a pure state from its density operator, and explain how a two-qubit marginal can be mixed even when the whole register is pure.
- **Dependencies and story role:** None; establishes the quantum state objects used throughout.
- **Conceptual connection:** The projector onto the product input $`|+\rangle^{\otimes n}`$ and a partial trace over the other qubits are the starting data.
- **Source pointers:** Watrous §§1.1.1, 2.1, 2.1.3; [model](../science/model.md); [pair reduction](../science/pair-relaxation.md#exact-reduction).

### M02 — Local Pauli operators and rotations

- **Central question:** What happens when a transformation is applied to only one qubit or a pair?
- **Understanding target:** Recognize the meaning of X, Y, Z rotations and tensor products, and distinguish commuting from anticommuting Pauli operators.
- **Dependencies and story role:** M01; translates elementary matrices into physical controls and observables.
- **Conceptual connection:** Each elementary vertex or edge generator in the QAOA model is a Hermitian Pauli operator, squaring to identity.
- **Source pointers:** Watrous §§1.1.1–1.1.2, 2.2; [model](../science/model.md); [independent Pauli rotations](../science/mixing-separation.md#2-multi-angle-qaoa-an-exact-first-moment-in-one-round).

### M03 — Singlet and triplet subspaces

- **Central question:** Why does exchanging two qubits distinguish the singlet from the triplets?
- **Understanding target:** Explain why the antisymmetric two-qubit state is orthogonal to the three-dimensional symmetric subspace, and why identical rotations on both qubits preserve the singlet.
- **Dependencies and story role:** M01–M02; identifies the local slow-mode witness before introducing dynamics.
- **Conceptual connection:** The singlet projector P and the zero-magnetization triplet projector Q will describe transfer under the difference of the two edge weights.
- **Source pointers:** Watrous §§1.1.2, 7.1; [one-pair obstruction](../science/mixing-separation.md#3-a-finite-star-obstruction-from-one-pair).

### M04 — A graph as a cost Hamiltonian

- **Central question:** How does a weighted graph become a diagonal quantum observable?
- **Understanding target:** Explain the ZZ edge term, why all cost terms commute, and how measuring all qubits in the Z basis samples the Ising energy. Recognize the star center and leaf roles.
- **Dependencies and story role:** M02; assembles local interactions into a many-qubit model.
- **Conceptual connection:** The graph gives shared parent interactions for leaves, an algebraic structure that later isolates the pair dynamics.
- **Source pointers:** Watrous §§1.1.2, 2.3; [model](../science/model.md); [energy identity](../science/energy-moments.md#1-exact-finite-depth-identity).

### M05 — Standard and multi-angle QAOA

- **Central question:** What changes when independently adjustable generator angles replace two global angles?
- **Understanding target:** Describe one cost-then-mixer round in both architectures and distinguish elementary rotations, generator weights and angle choices.
- **Dependencies and story role:** M02, M04; specifies the two native control architectures.
- **Conceptual connection:** A global cost angle ties together all edge rotations, whereas independently sampled edge and vertex angles permit separate averaging.
- **Source pointers:** Watrous §2.2; [model](../science/model.md); [native-round comparison](../science/mixing-separation.md).

### M06 — Random circuits as channels

- **Central question:** What state describes the output before the sampled circuit angles are revealed?
- **Understanding target:** Relate an individual unitary realization to an angle-averaged density operator and know when independent successive layers compose as channels.
- **Dependencies and story role:** M01, M05; turns a circuit family into a dynamical object.
- **Conceptual connection:** A first moment is the averaged conjugation map, not an average unitary matrix or a separately sampled weight instance.
- **Source pointers:** Watrous §§2.1–2.2, 4.1.1; [bridge](WATROUS_BRIDGE.md#translate-the-notation-and-task); [model](../science/model.md).

### M07 — Measurement and distinguishability

- **Central question:** How can one measured event certify the difference between two density operators?
- **Understanding target:** Use Born probabilities for projector tests and interpret half trace distance as the largest achievable difference of event probabilities.
- **Dependencies and story role:** M01, M03, M06; establishes operational evidence rather than relying on visual similarity of states.
- **Conceptual connection:** Observing different singlet probabilities certifies a lower bound on the distance from the reference ensemble.
- **Source pointers:** Watrous §2.3, §3.1 Theorem 3.4; [bridge example](WATROUS_BRIDGE.md#a-two-leaf-example); [mixing separation, Section 3](../science/mixing-separation.md#3-a-finite-star-obstruction-from-one-pair).

### M08 — Symmetry and commutants

- **Central question:** What does it mean for an observable or subspace to be unchanged by all the available controls?
- **Understanding target:** Explain a commuting operator, invariant subspace and commutant; distinguish exact exchange symmetry of two equal-weight leaves from global X parity.
- **Dependencies and story role:** M02–M05; organizes circuit invariances without assuming every pair of leaves is symmetric.
- **Conceptual connection:** Exact symmetries protect sector populations. A nearly conserved projector can reveal a slow mode even when exact exchange symmetry is absent.
- **Source pointers:** Watrous §7.1, including the commutant discussion; [model](../science/model.md); [common Haar target](../science/mixing-separation.md#1-the-common-haar-target).

### M09 — Reachability is not a rate

- **Central question:** What does the dynamical Lie algebra tell us, and what does it leave undetermined?
- **Understanding target:** Distinguish elementary generators, their Lie closure, the generated connected subgroup and the number of rounds used by a random circuit.
- **Dependencies and story role:** M05, M08; separates an eventual control-group result from finite-layer dynamics.
- **Conceptual connection:** Generic weighted star and branched graph instances inherit the same free control Lie algebra for standard and multi-angle QAOA; that result is not a mixing-time estimate.
- **Source pointers:** Watrous §7.1 for operator algebra vocabulary; [model](../science/model.md); [common Haar target and imported classification](../science/mixing-separation.md#1-the-common-haar-target).

### M10 — Haar first moments

- **Central question:** What benchmark should we use for the ensemble of random native controls?
- **Understanding target:** Explain invariant Haar averaging, why it fixes exactly the commutant, and why averaging over the generated group need not equal averaging over the full unitary group.
- **Dependencies and story role:** M06, M08–M09; establishes the proper limiting comparison.
- **Conceptual connection:** Both control sets are compared with a common group twirl, not with an unconstrained fully mixed state.
- **Source pointers:** Watrous §7.2.1, Proposition 7.20; [bridge first moment](WATROUS_BRIDGE.md#first-moment-and-an-exact-one-round-comparison); [common Haar target](../science/mixing-separation.md#1-the-common-haar-target).

### M11 — Resources, quenched weights and fresh angles

- **Central question:** What is charged as a layer, and what is random in the experiment?
- **Understanding target:** Distinguish graph-native layers, independent real controls, gate count and scheduled physical depth. Separate newly drawn angles from edge weights fixed for each instance.
- **Dependencies and story role:** M04–M06, M09; fixes the fair comparison and the probabilistic order.
- **Conceptual connection:** The cost-angle second-moment bound controls the strength of symmetry breaking per round; the global statement averages angles first, then asks about probability over disorder.
- **Source pointers:** Watrous §4.1.1 for averaged channels; [model and resources](../science/model.md); [mixing separation](../science/mixing-separation.md).

### M12 — Assemble the background mixing problem

- **Central question:** How can two ansatzes generate the same group but have very different random-circuit performance?
- **Understanding target:** Formulate the target quantity: half trace distance between the finite-layer first-moment output on the stated input and the Haar average of that input on the native group. Distinguish it from higher-unitary-moment convergence and optimizer performance.
- **Dependencies and story role:** M01–M11; integrates the complete preliminary framework.
- **Conceptual connection:** The central research problem is quantitative convergence under different permitted controls, not discovery of a new Lie-algebra classification.
- **Source pointers:** Watrous §§2.2, 3.1, 7.2.1; [model](../science/model.md); [interpretation](../science/interpretation.md).

## Phase II — Narrative and innovation

### M13 — Determine the common reference state

- **Central question:** Which Pauli strings commute with every elementary native generator on a connected graph?
- **Understanding target:** Explain why commuting with all vertex X operators permits only I/X strings, and why edge ZZ operators force their X-inclusion bits to agree across the graph.
- **Dependencies and story role:** M08–M10, M12; derives the reference state from elementary commutation rather than assuming full-unitary Haar.
- **Conceptual connection:** Connectivity leaves only I and global X parity; the input is in the positive-parity sector and its twirl is the normalized projection onto that sector.
- **Source pointers:** Watrous §7.1; [mixing separation, Section 1](../science/mixing-separation.md#1-the-common-haar-target).

### M14 — Exact first moment in one multi-angle round

- **Central question:** Why can independent uniform rotations reach the benchmark after a single complete round?
- **Understanding target:** Derive the map averaging a Pauli rotation and reason why their conjugation maps commute even when the Pauli matrices anticommute.
- **Dependencies and story role:** M02, M05–M06, M13; supplies the fast side of the separation.
- **Conceptual connection:** Commuting projections onto individual fixed spaces compose to the group twirl. This is an exact first moment for every input, using independent controls and not a two-design assertion.
- **Source pointers:** Watrous §§4.1.1, 7.2.1; [mixing separation, Section 2](../science/mixing-separation.md#2-multi-angle-qaoa-an-exact-first-moment-in-one-round).

### M15 — The protected pair at exactly equal weights

- **Central question:** What prevents the global-angle circuit from populating an initially empty singlet when two couplings coincide?
- **Understanding target:** Relate the leaf-exchange symmetry of the cost and global mixer to the conserved singlet projector; explain why the product input has zero singlet content.
- **Dependencies and story role:** M03–M05, M08, M13; isolates the slow mechanism at its exactly symmetric endpoint.
- **Conceptual connection:** Distinguish this exact nongeneric obstruction from the nearly degenerate instances addressed by the theorem.
- **Source pointers:** Watrous §7.1; [mixing separation, Section 3](../science/mixing-separation.md#3-a-finite-star-obstruction-from-one-pair).

### M16 — The symmetry-breaking perturbation

- **Central question:** When the two weights differ slightly, which operator couples the singlet to the other pair states?
- **Understanding target:** Split the cost into its equal-weight part and the mismatch term; explain why the latter exchanges singlet and zero-magnetization triplet and why the central Z factor contributes only a sign.
- **Dependencies and story role:** M02–M03, M15; identifies the local transfer mechanism.
- **Conceptual connection:** The perturbation is proportional to the gap, while symmetric averaging makes the resulting transfer probability quadratic in the gap.
- **Source pointers:** Watrous §§1.1.2, 2.2; [two-leaf bridge](WATROUS_BRIDGE.md#a-two-leaf-example); [mixing separation, Section 3](../science/mixing-separation.md#3-a-finite-star-obstruction-from-one-pair).

### M17 — From one exchange to a finite-depth lower bound

- **Central question:** How does a small transfer probability in each global-angle round constrain total singlet population?
- **Understanding target:** Interpret the adjoint projector identity, the cancellation of the odd interference term, and the bound $`p_{L}\leq L\sigma^2\delta^2`$. Connect this to the reference singlet probability of 1/4.
- **Dependencies and story role:** M06–M07, M11, M13, M16; converts local symmetry breaking into a rigorous finite-depth witness.
- **Conceptual connection:** The proof uses a bounded cost-angle second moment and conditional symmetry/independence, not Gaussianity or a bound on how the mixer is randomized.
- **Source pointers:** Watrous §§2.2–2.3, 3.1; [mixing separation, Section 3](../science/mixing-separation.md#3-a-finite-star-obstruction-from-one-pair).

### M18 — Extreme-value gap statistics on the weighted star

- **Central question:** Why is the closest of many independent leaf weights typically much closer than ordinary consecutive spacing?
- **Understanding target:** Interpret the exact uniform closest-gap law and its limiting exponential distribution after multiplying the gap by the square of the number of leaves.
- **Dependencies and story role:** M11, M17; connects the circuit's local obstruction to its size dependence.
- **Conceptual connection:** The inverse-square local transfer scale turns a gap of order $`m^{-2}`$ into a typical depth of order $`m^4`$; the constant is random.
- **Source pointers:** [Closest-gap law](../science/mixing-separation.md#closest-gap-law); [relaxation time on a star](../science/pair-relaxation.md#a-weighted-star).

### M19 — Many near pairs with disjoint supports

- **Central question:** How can we find a growing number of slow witnesses rather than only the closest pair?
- **Understanding target:** Explain why the expected count of sufficiently close pairs grows, why overlapping pair counts are controlled, and why a slowly growing selection of disjoint pairs works with high probability.
- **Dependencies and story role:** M17–M18; promotes a constant distinguishing advantage into an ensemble-level strategy.
- **Conceptual connection:** The randomness is in the weights; disjoint pair supports allow a compatible joint measurement, not an assumption of independent quantum states.
- **Source pointers:** [Mixing separation, Section 4](../science/mixing-separation.md#4-strong-separation-trace-distance-tends-to-one).

### M20 — Near-maximal global separation at subquartic depth

- **Central question:** How do multiple nearly conserved singlet projectors give trace distance approaching its maximum?
- **Understanding target:** Explain the no-singlet measurement, its small failure probability on the actual circuit via an operator union bound, and its exponentially small success probability on the target. Interpret convergence in probability for every prescribed subquartic depth sequence.
- **Dependencies and story role:** M07, M13, M17, M19; establishes the main slow side of the separation.
- **Conceptual connection:** The theorem contrasts almost maximal distance at $`L=o(m^4)`$ with exact Haar first moment in one multi-angle round. It is not a matching global upper bound at the quartic scale.
- **Source pointers:** Watrous §3.1; [mixing separation, Section 4](../science/mixing-separation.md#4-strong-separation-trace-distance-tends-to-one).

### M21 — The mechanism without a high-degree hub

- **Central question:** Does the slow mixing arise solely from the expensive physical scheduling of a star?
- **Understanding target:** Describe the path-backbone family with two pendant leaves per vertex, its independent designated pair differences and its constant two-qubit gate scheduling depth per round.
- **Dependencies and story role:** M04, M11, M16–M20; separates the obstruction from a high-degree geometric artifact.
- **Conceptual connection:** Linear many independent sibling-pair gaps yield a subquadratic strong obstruction, while the independent multi-angle protocol still requires only one native round.
- **Source pointers:** [Mixing separation, Section 5](../science/mixing-separation.md#5-the-obstruction-persists-at-bounded-degree); [model](../science/model.md).

### M22 — Autonomous reduced pair dynamics

- **Central question:** Why can the whole interacting circuit be replaced by a two-leaf averaged channel for the local witness?
- **Understanding target:** Follow the central Z eigenspaces, partial trace over the remainder, and symmetric angle averaging that produces the same reduced channel for both signs of the cost.
- **Dependencies and story role:** M01, M06, M11, M16; establishes an exact lower-dimensional description even when the leaves are correlated with their surroundings.
- **Conceptual connection:** The reduced channel relies on the leaves sharing their sole neighbor and on fresh independent angles, not on maintaining a product state.
- **Source pointers:** Watrous §2.1.3, §2.2; [exact pair reduction](../science/pair-relaxation.md#exact-reduction).

### M23 — The two-correlation recurrence

- **Central question:** Why does only a two-dimensional recurrence remain after a uniform mixer-angle average?
- **Understanding target:** Explain how XX and YY transform under the averaged cost rotation and why the uniform mixer equates YY and ZZ. Recognize the initial data and the singlet formula in terms of those two correlations.
- **Dependencies and story role:** M02, M03, M22; makes the local relaxation quantitatively calculable.
- **Conceptual connection:** The two-by-two matrix T is a closed recurrence for the relevant expectations, not a two-dimensional full system or unitary approximation.
- **Source pointers:** Watrous §§1.1.2, 2.2; [pair recurrence](../science/pair-relaxation.md#a-two-dimensional-recurrence).

### M24 — A matching local relaxation scale

- **Central question:** Does the local lower bound reflect the true time scale of singlet relaxation for concrete angle laws?
- **Understanding target:** Explain why nonnegative correlation components for Gaussian cost angles (and the specified small-gap bounded-angle regime) yield both lower and upper bounds on the remaining singlet deficiency.
- **Dependencies and story role:** M17, M23; upgrades the local obstruction into matching order bounds on the local witness.
- **Conceptual connection:** The singlet probability approaches 1/4 on the inverse-square gap scale at fixed angle budget; this says nothing about upper-bounding the entire system's mixing.
- **Source pointers:** [Matching local relaxation bounds](../science/pair-relaxation.md#matching-local-relaxation-bounds).

### M25 — The slow eigenvalue and diffusion coefficient

- **Central question:** What numerical coefficient controls relaxation in the rescaled small-gap limit?
- **Understanding target:** Distinguish the eigenvalue at one when the gap vanishes from the uniformly separated fast eigenvalue; interpret the first perturbative correction and the resulting exponential.
- **Dependencies and story role:** M23–M24; refines local order estimates into a sharp relaxation law.
- **Conceptual connection:** At fixed angle variance, the local rescaled deficiency is governed by $`\exp(-4\sigma^2t/3)`$ when the layer count times gap squared approaches t. This limit requires the specified cost and mixer distributions.
- **Source pointers:** Watrous §1.1.2 for matrix vocabulary; [slow-mode coefficient](../science/pair-relaxation.md#the-slow-mode-coefficient).

### M26 — A distribution of local relaxation depths

- **Central question:** Why does the depth of the slowest pair have a limiting distribution rather than one deterministic coefficient?
- **Understanding target:** Explain how the uniform small-gap half-depth asymptotic combines with the closest-gap limiting law, and distinguish a typical order or fixed quantile from a mean or a high-probability fixed constant.
- **Dependencies and story role:** M18, M21, M25; combines disorder statistics and local dynamics.
- **Conceptual connection:** The random inverse-square scaled gap gives the law of the rescaled local witness half-depth; the global upper bound remains open.
- **Source pointers:** [From random weights to random relaxation times](../science/pair-relaxation.md#from-random-weights-to-random-relaxation-times).

### M27 — An energy-measurement signature

- **Central question:** How does the near-twin mechanism affect an actual sampled energy?
- **Understanding target:** Explain the symmetry forcing zero mean energy and how squaring the star cost cancels the central Pauli, leaving a sum of weighted leaf-pair ZZ correlations.
- **Dependencies and story role:** M04, M06–M07, M13, M23; connects the local recurrence to an observable of the optimization circuit itself.
- **Conceptual connection:** Under the stated Gaussian/uniform angle ensemble, the nonnegative excess over the Haar energy-measurement variance is an exact sum of pair correlators.
- **Source pointers:** Watrous §2.3; [energy moments, Section 1](../science/energy-moments.md#1-exact-finite-depth-identity).

### M28 — The contribution of all gaps to the energy excess

- **Central question:** Why does the mean energy-variance excess decay like the inverse square root of the number of layers?
- **Understanding target:** Relate the local diffusion profile to a shrinking strip of weight differences of order $`L^{-1/2}`$, use a uniform Gaussian bound to understand why the other pairs do not dominate, and interpret the resulting coefficient.
- **Dependencies and story role:** M25, M27; turns an individual slow mode into the disorder-mean energy result.
- **Conceptual connection:** The averaged excess divided by the square of the leaf count is asymptotic to $`7\sqrt{3\pi}/(18\sigma\sqrt L)`$ as both counts grow; this is a sum over weighted pairs, not only the closest pair.
- **Source pointers:** [Energy moments, Section 2](../science/energy-moments.md#2-a-uniform-estimate-on-the-pair-correlation); [Section 3](../science/energy-moments.md#3-disorder-average-and-typical-instances).

### M29 — When the energy effect is typical of individual weight instances

- **Central question:** When can the disorder-mean energy signature be trusted for a randomly drawn, fixed instance?
- **Understanding target:** Explain why pair sums share variables, why disjoint pairs are independent only for the weights, and why controlling overlapping pair covariances yields relative concentration while $`L=o(m^4)`$ and L grows.
- **Dependencies and story role:** M19, M27–M28; separates an annealed result from a typical-instance statement.
- **Conceptual connection:** The mean and convergence-in-probability claims have different joint-limit conditions; no concentration conclusion is asserted at or above the quartic scale.
- **Source pointers:** [Energy moments, Section 3](../science/energy-moments.md#3-disorder-average-and-typical-instances).

### M30 — Synthesis: what finite-depth expressivity does and does not imply

- **Central question:** What precise scientific conclusion survives when the common control group, native-round separation, bounded-degree example, local relaxation rate and energy signature are considered together?
- **Understanding target:** Explain why the same exponentially large generic dynamical Lie algebra can coexist with radically different first-moment rates, how the rate is tied to angle-sharing and gap statistics, and which claims require additional assumptions. Distinguish the improvement in the available control model from a universal native gate-count advantage.
- **Dependencies and story role:** M12–M29; integrates the entire innovation phase.
- **Conceptual connection:** The project establishes one-round versus strong global-angle first-moment obstructions, matched local relaxation and a direct energy-measurement effect. It leaves global matching upper bounds, unrestricted control schedules, higher moments and variational-gradient or objective-landscape barren-plateau claims outside the proved conclusions.
- **Source pointers:** [Interpretation](../science/interpretation.md); [mixing boundaries](../science/mixing-separation.md#6-interpretation-and-limits); [energy boundaries](../science/energy-moments.md#4-interpretation-and-boundaries); [scientific account](../science/README.md).
