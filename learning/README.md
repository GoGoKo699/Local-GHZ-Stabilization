# Learning the construction

The physical task is to prepare a coherent GHZ superposition on an open qubit chain using fixed local Hamiltonian terms and dissipation. The intermediate configurations needed for preparation are states of the same qubits that form the output. Two targets on that path illustrate how the choice of amplitudes controls the available jumps. The alternating target leaves every odd vertex empty. The prescribed ground state occupies every vertex, so among dark pair jumps only the end bonds can detect an excitation on the path. Three sites already permit interior comparisons.

The educational anchor is Ángel Rivas and Susana F. Huelga, *Open Quantum Systems: An Introduction* (2012). All source locators in this learning route refer to the [author version arXiv:1104.5242v2](https://arxiv.org/html/1104.5242v2), dated 9 February 2012. The [bibliography](../references/references.bib) records the book and version under `RivasHuelga2012`.

## Reading routes

| Starting point | Route |
|---|---|
| See the alternating target in a small system | Read the [four-qubit example](RIVAS_HUELGA_BRIDGE.md#a-complete-four-qubit-example), including its exact stationary state and preparation bound. |
| Understand why changing the target changes the time | Compare the [six-qubit chain](RIVAS_HUELGA_BRIDGE.md#six-qubits-and-two-endpoint-resets) with the four-qubit example. |
| Check optimality for the prescribed ground state | Read the [limit for all admissible jumps](../science/boundary-mixing.md) and the [matching construction](../science/boundary-contraction.md). |
| Allow a mixed stationary state | Check the [coherence term](RIVAS_HUELGA_BRIDGE.md#when-the-wall-is-only-approximately-stationary) and [transfer to the first excitation](../science/robust-mixing.md#transfer-to-the-first-excitation). |
| Understand the effect of jump range | Work through [one three-site probe](RIVAS_HUELGA_BRIDGE.md#three-sites-can-detect-a-difference) and [the interval bound](../science/interval-jumps.md). |
| Connect open-system foundations to the construction | Follow the [Rivas–Huelga bridge](RIVAS_HUELGA_BRIDGE.md), which maps notation and identifies the proof ingredients supplied by this project. |
| Follow the conceptual dependencies | Use the [30-milestone map](MILESTONES.md), from local prerequisites to the global preparation guarantee and its scope. |
| Follow the proof for the alternating target | Start from the [scientific account](../science/README.md), then follow the model, cleanup, convergence, and resource pages. |
| Check the numerical implementation | Use the [verification instructions](../verification/README.md), alongside the analytical statements that each finite check addresses. |

The bridge translates the source notation into the two generators. The milestone map connects their proof techniques. The canonical science pages contain the full statements and proofs. Primary research references in [related work](../references/related-work.md) provide attribution and model comparisons alongside the single educational anchor.

## The distinctions that organize the argument

The designed state is exactly stationary and only approximately GHZ. Its stationary infidelity $`\epsilon`$ determines the generator, while the mixing accuracy $`\delta`$ determines how long that generator runs. A state annihilated by every jump still requires a global-attraction proof. Locality refers to the physical qubits and the actual Hamiltonian and jump terms, while the smaller domain-wall path is a subspace used to analyze them.

Both constructions assume engineered reservoirs. The alternating model comes with a sufficient mixing time and size-dependent perturbation estimates. For the prescribed ground state the optimization fixes the Hamiltonian and varies the adjacent-pair jumps under a per-bond strength budget. The sharp result applies within that class. A separate lower bound allows wider jumps while holding the path Hamiltonian fixed up to scale and shift.
