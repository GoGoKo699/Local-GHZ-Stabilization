# Local GHZ Stabilization

**Autonomous approximate GHZ preparation on a chain of physical qubits using nearest-neighbor two-body dynamics.**

Both constructions use an even number $`N\geq4`$ of qubits with fixed local Hamiltonian terms and engineered dissipative jumps. From every initial density operator, the evolution converges to a unique pure state with tunable GHZ-plus fidelity. Intermediate domain-wall configurations of the data qubits provide the coherent preparation path, so the model requires no retained clock register or additional on-site level.

## Optimal mixing for a prescribed ground state

What changes when the target has positive amplitude at **every** wall position? Take even $`n\ge4`$, stationary GHZ infidelity $`0\lt\epsilon\le1/8`$, and amplitudes $`(1,a,\ldots,a,1)`$ with $`a^2=2\epsilon/[(n-1)(1-\epsilon)]`$. [GHZ Ground-State Gap](https://github.com/GoGoKo699/GHZ-Ground-State-Gap) computes the full spectrum of a chain with this unique ground state. Its inverse absolute gap has order $`n^2/\epsilon`$.

For [that fixed Hamiltonian](science/boundary-mixing.md), optimize over time-independent adjacent-pair jumps annihilating the target, with squared operator norms summing to at most six per bond and no auxiliaries. Write trace distance as half the trace norm of the difference. At tolerance $`0\lt\delta\le1/4`$, the optimal worst-input time is

```math
\boxed{\displaystyle
\inf_{\{L_\ell\}}t_{\mathrm{mix}}(\delta)=
\Theta\!\left(\frac{n^3}{\epsilon}\log\frac1\delta\right).}
```

At fixed accuracy this costs a factor of $`n`$ over the inverse gap. The [local supports](science/boundary-mixing.md#local-supports) force all interior jumps to vanish on the path. Only the two ends can detect the first excitation. [Two endpoint resets and cleanup](science/boundary-contraction.md) attain the bound. The [six-qubit example](science/boundary-mixing.md#six-qubits) distinguishes the Hamiltonian gap, jump rate and dissipative gap.

## Preparation with alternating amplitudes

The original construction uses a different Hamiltonian. Its target has zero amplitude at each odd position, so the reservoir can act on every odd bond. The following time is a sufficient bound for that choice.

Let $`N=2m`$ and choose $`0<\epsilon\leq1/8`$. The explicit stationary state has fidelity

```math
F_{\rm GHZ}=\frac{2}{2+(m-1)\alpha^2}=1-\epsilon,
\qquad
\alpha^2=\frac{2\epsilon}{(m-1)(1-\epsilon)}.
```

With bounded local strengths, a sufficient worst-input time to trace distance $`\delta`$ from that stationary state is

```math
t_{\rm mix}(\delta)
=O\left(
N\log\frac{N}{\delta}
+N^2\epsilon^{-3/2}\log\frac{2}{\delta}
\right),
\qquad 0<\delta<1.
```

Here trace distance means one half of the trace norm. At that time the GHZ fidelity is at least $`1-\epsilon-\delta`$. The [convergence proof](science/convergence.md) gives the full constants and establishes convergence for arbitrary initial coherences. The sum of local strengths is $`O(N)`$; the [resource account](science/resources.md) gives the conversion for a fixed total strength budget and a conservative perturbation guarantee.

## Read the result

| Goal | Route |
|---|---|
| Compare the two targets | [Lower bound for every dark pair jump](science/boundary-mixing.md) and [matching construction](science/boundary-contraction.md) |
| Understand the alternating model | [Scientific overview](science/README.md) and [explicit model](science/model.md) |
| Check the alternating construction | [Full-space cleanup](science/cleanup.md), then [path convergence](science/convergence.md) |
| Assess physical assumptions | [Accuracy, resources and perturbations](science/resources.md) |
| Compare prior constructions | [Related work](references/related-work.md) and [bibliography](references/references.bib) |
| Reproduce finite-size checks | [Verification instructions](verification/README.md) |

## Study the construction

The [study guide](learning/README.md) connects the open-system foundations to the construction and its proof. Its educational anchor is Ángel Rivas and Susana F. Huelga, *Open Quantum Systems: An Introduction* (2012), using the fixed [arXiv:1104.5242v2](https://arxiv.org/abs/1104.5242v2) edition.

Use the [source-to-project bridge](learning/RIVAS_HUELGA_BRIDGE.md) to connect dynamical maps and Lindblad generators to the stationary-state and convergence arguments. The [30-milestone map](learning/MILESTONES.md) then organizes the questions, dependencies and understanding targets, from the mathematical foundations through cleanup, path convergence and perturbation bounds. Each part returns to the corresponding scientific page and, where useful, the finite-size verification.

## Scope

The theorem concerns even chains and a specified Markovian generator whose controls act on at most two neighboring qubits. Preparation is unconditional and time independent. The reservoir model is assumed; a microscopic implementation must supply the corresponding dissipation and coherent controls. The alternating construction has a conservative mixing estimate. The optimality theorem concerns only the prescribed ground state with the specified generator constraints. The perturbation guarantee requires errors that decrease with system size and does not establish protection at a fixed nonzero local noise rate.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
