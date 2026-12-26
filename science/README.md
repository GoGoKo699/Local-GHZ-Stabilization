# Scientific account

Two different pure targets on the same domain-wall path lead to different preparation problems.

## Full support along the path

In the [prescribed ground state](boundary-mixing.md) every wall position has nonzero amplitude. The target's local supports force a reservoir with dark two-site jumps to act on the path only at the boundaries. At fixed accuracy, even the fastest such preparation takes a factor of order $`n`$ longer than the inverse Hamiltonian gap. The [converse](boundary-mixing.md#from-a-small-rate-to-a-long-time) controls the first excitation even when jumps send it outside the path. The [attaining dynamics](boundary-contraction.md) combine a uniform frequency estimate with reset recycling and global cleanup.

[GHZ Ground-State Gap](https://github.com/GoGoKo699/GHZ-Ground-State-Gap/blob/2d0f851f39ffe9ab9af2a97c3dd382f47e1983c0/science/ground-path.md) gives the full many-wall spectrum and optimizes the gap fraction with this data state held fixed. Here the Hamiltonian stays fixed and the jumps vary.

For [small stationary error](robust-mixing.md) the jumps may act in the interior. Controlling the total rate on the target and comparing the first excitation bond by bond preserves cubic mixing at fixed accuracy. The [six-site test](robust-mixing.md#start-with-six-spins) uses designed GHZ infidelity 1/8.

## Beyond neighboring pairs

The [interval theorem](interval-jumps.md) allows dark jumps on any fixed number of consecutive sites. Grouping wall positions by their exterior strings bounds every local response by a sum of squared differences. This forces time at least of order $`n^2/\epsilon`$ when the Hamiltonian preserves the path and acts there as a scaled, shifted positive Laplacian. The [signed path](https://github.com/GoGoKo699/GHZ-Ground-State-Gap/blob/79291654c1efd84b4df68f71728680da3f53ac6b/science/signed-path.md) changes the eigenvectors, allowing a [four-site reservoir](https://github.com/GoGoKo699/GHZ-Stabilization-Speed-Limit/blob/f1cfd6f5e287b019da57ef9d68f638bec7415a52/science/positive-wall.md) to reach the same prescribed amplitudes in time $`O(n/\sqrt\epsilon)`$ at trace tolerance $`1/4`$.

## Alternating support along the path

An open chain of qubits can carry both a target GHZ superposition and the intermediate configurations needed to prepare it. The construction studied here uses a coherent path through monotone domain-wall states, with weak endpoint couplings and loss on alternating intermediate states. Two-qubit cleanup jumps remove configurations outside this path. Every control term is time independent and acts on at most two neighboring qubits.

For every even chain length $`N\geq4`$, the generator has a unique pure stationary state with a specified GHZ infidelity $`\epsilon`$. A direct convergence proof gives a worst-input time polynomial in $`N`$ and $`1/\epsilon`$. This conclusion includes arbitrary initial quantum coherences and uses no retained auxiliary system, feedback or postselection. Engineered Markovian reservoirs remain part of the physical model.

## Reading route for alternating support

| Page | Question answered |
|---|---|
| [Model and stationary state](model.md) | Which two-body terms are applied, and why is their dark state close to GHZ plus? |
| [Removal of reverse domain walls](cleanup.md) | Why does every initial state approach the monotone subspace? |
| [Convergence along the coherent path](convergence.md) | How do no-jump survival and jump-induced population transfer give a global mixing bound? |
| [Accuracy, resources and perturbations](resources.md) | What is charged, how long does a requested GHZ accuracy take, and what calibration errors are tolerated? |
| [Related work](../references/related-work.md) | Which ingredients are inherited, and which combination is established here? |
| [Numerical verification](../verification/README.md) | How can the finite-size identities and stationary-state checks be reproduced? |

## Proof structure for alternating support

The target is annihilated by every jump, and its amplitudes cancel all Hamiltonian transitions into odd path vertices. Stationarity follows directly. Global attraction requires two further arguments.

First, a weighted count of reverse domain walls decreases under the full quantum evolution. Its zero eigenspace is exactly the monotone path subspace. This operator inequality bounds leakage for arbitrary density operators, including states with coherences between legal and illegal configurations.

Second, the path Hamiltonian has a unique zero mode on its even vertices. A pinned-path singular-value bound controls all remaining modes. An explicit two-dimensional Lyapunov equation bounds their no-jump survival, while every jump deposits a quantified amount of population in the dark state. Combining these bounds gives exponential contraction over intervals of polynomial duration. Projection and trace-distance contractivity join the two parts into a uniform full-space mixing theorem.

The perturbation estimates use that uniform mixing statement, rather than a dissipative spectral gap alone. The numerical checks reproduce finite instances of the operator identities; the analytical argument supplies the arbitrary-size guarantee.
