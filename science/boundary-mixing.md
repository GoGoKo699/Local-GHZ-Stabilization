# Optimal mixing with a near-GHZ ground state

How long does a reservoir need to prepare a prescribed ground state? On this chain, the fastest allowed dynamics take a factor of $`n`$ longer at fixed accuracy than the inverse Hamiltonian gap. The reason lies in the support of the target. Giving every wall position a nonzero amplitude closes the interior loss channels used by the [alternating construction](model.md). With dark pair jumps, only the two ends can remove the first excitation, and the excitation has small amplitude in precisely the directions those ends can detect.

## Theorem

Fix an even open chain of $`n\ge4`$ qubits, $`0\lt\epsilon\le1/8`$ and the Hamiltonian below. Let $`\Delta`$ denote its absolute ground-state gap. Optimize over time-independent adjacent-pair jumps that individually annihilate the target, with squared operator norms summing to at most six on each bond. There are no auxiliary sites, measurements or feedback. For $`0\lt\delta\le1/4`$,

```math
\Delta^{-1}=\Theta(n^2/\epsilon),\qquad
\inf_{\{L_\ell\}} t_{\mathrm{mix}}(\delta)
=\Theta\!\left(\frac{n^3}{\epsilon}\log\frac1\delta\right).
```

All constants are uniform. The [endpoint resets and cleanup](boundary-contraction.md) attain the upper bound from every initial density operator. The converse below allows jumps whose outputs leave the wall path. This optimization fixes the Hamiltonian and imposes individual darkness. At trace tolerance 1/4, [the cubic order survives small stationary error](robust-mixing.md) even when individual jumps act on the target.

The [interval bound](interval-jumps.md) explains what remains of this obstruction when longer jumps can also act in the interior.

## Target and dynamics

Write $`|j\rangle=|1^j0^{n-j}\rangle`$ and $`\mathcal M=\mathrm{span}\{|j\rangle:0\le j\le n\}`$. Choose $`a\gt0`$ and set

```math
\beta=a^2=\frac{2\epsilon}{(n-1)(1-\epsilon)},\qquad
Z=2+(n-1)\beta.
```

```math
|d\rangle=\frac{|0\rangle+a\sum_{j=1}^{n-1}|j\rangle+|n\rangle}{\sqrt Z},
\qquad P=|d\rangle\langle d|.
```

The squared GHZ-plus overlap is $`2/Z=1-\epsilon`$. Use Pauli matrices $`X_j,Z_j`$ with $`Z_0=-I`$ and $`Z_{n+1}=I`$ as boundary scalars. Fix $`\Omega=(-a,-1,\ldots,-1,-a)`$ and

```math
\begin{aligned}
H&=\tfrac12\sum_{j=1}^n\Omega_j X_j(Z_{j+1}-Z_{j-1})\\
 &\quad+2N_{10}+4N_{01}+\beta(P_{0,1}+P_{1,n}).
\end{aligned}
```

Here $`N_{bc}`$ counts adjacent physical pairs in pattern $`bc`$ by summing their projectors, and $`P_{b,j}`$ projects site $`j`$ onto bit $`b`$. Expanding the difference of the two neighbors gives only one-site and adjacent-pair terms.

With $`K=\sum_\ell L_\ell^\dagger L_\ell`$, the generator and mixing convention are

```math
\mathcal L(\rho)=-i[H,\rho]+\sum_\ell L_\ell\rho L_\ell^\dagger
-\tfrac12\{K,\rho\},
```

```math
t_{\mathrm{mix}}(\delta)=\inf\left\{t\ge0:
\sup_{\rho}\tfrac12\|e^{t\mathcal L}(\rho)-P\|_1\le\delta\right\}.
```

The supremum runs over all initial density operators. An empty set gives infinite time. The designed infidelity $`\epsilon`$ and the finite-time trace error $`\delta`$ play different roles.

## The first two excitations

A spin flips only when its neighbors differ. The wall then moves by one site, so $`\mathcal M`$ is invariant. On this path $`h=H|_{\mathcal M}=B^\dagger B`$ with

```math
Bx=(ax_0-x_1,\ x_1-x_2,\ \ldots,\ x_{n-1}-ax_n)^T.
```

The kernel is the line through $`d`$. The positive eigenvalues $`\lambda_1\lt\cdots\lt\lambda_n`$ are those of the ordinary graph Laplacian on $`n`$ vertices with $`\beta`$ added to both endpoint diagonals. This follows by multiplying out $`BB^\dagger`$. Its tridiagonal recurrence gives simplicity, and absolute row sums give $`\lambda_n\le4`$.

The [full spin spectrum in GHZ Ground-State Gap](https://github.com/GoGoKo699/GHZ-Ground-State-Gap/blob/2d0f851f39ffe9ab9af2a97c3dd382f47e1983c0/science/ground-path.md) places the first off-path level at $`2+\lambda_1+\lambda_2`$. In particular, $`d`$ is the unique ground state, $`\Delta=\lambda_1`$ and the second excitation has energy $`\lambda_2`$. To see the separation directly, a sector with $`q`$ reverse walls has $`2q+1`$ walls including the boundaries. Changing the hopping signs of reverse walls by the parity of the sum of their positions yields the sum of $`2q+1`$ copies of $`h`$ on the antisymmetric subspace plus $`2qI`$. The distinct occupied levels include at least three when $`q\ge1`$.

We will use

```math
\frac{4\beta}{Zn}\le\Delta\le\frac{2\beta}{n}.
```

The constant vector tests the upper bound on $`BB^\dagger`$. For the lower bound write a real unit vector $`x\perp d`$ as $`x_j=u_j f_j`$ with $`u=(1,a,\ldots,a,1)`$. Then $`\|Bx\|^2=\beta\sum_{j=1}^n(f_j-f_{j-1})^2`$. With weights $`u_j^2/Z`$, the mean of $`f`$ vanishes and the variance is $`1/Z`$. Comparing to the midpoint bounds the variance by a quarter of the squared range. Cauchy–Schwarz bounds that squared range by $`n\|Bx\|^2/\beta`$, as required.

## Local supports

On an interior pair the reduced support of $`d`$ is the span of $`|00\rangle,|10\rangle,|11\rangle`$. Fixing the remaining string with the wall sufficiently far to the left or right isolates $`00`$ and $`11`$ separately. The remaining string obtained with the wall on the pair then supplies an independent vector with a nonzero $`10`$ component. At the ends the supports are

```math
\begin{aligned}
S_L&=\mathrm{span}\{|00\rangle+a|10\rangle,\ |11\rangle\},\\
S_R&=\mathrm{span}\{|00\rangle,\ |11\rangle+a|10\rangle\}.
\end{aligned}
```

A local jump annihilating $`d`$ vanishes on its entire reduced support by the Schmidt decomposition. Thus every interior jump kills all of $`\mathcal M`$. Both end supports also exclude $`01`$, which never occurs on the path. The only detectable input amplitudes on $`\mathcal M`$ are therefore

```math
d_L(x)=ax_0-x_1,\qquad d_R(x)=ax_n-x_{n-1},
```

each divided by $`\sqrt{1+\beta}`$ for a unit local probe. The two terms in each amplitude have identical remaining strings. This restriction concerns the jump inputs and imposes no assumption that the outputs remain on the path.

Let $`v`$ be the normalized first excitation. Its endpoint equations are $`a d_L(v)=\Delta v_0`$ and $`a d_R(v)=\Delta v_n`$. The bond budget bounds its total jump rate by

```math
\begin{aligned}
\kappa&=\langle v|K|v\rangle\\
&\le\frac{6\Delta^2(|v_0|^2+|v_n|^2)}{\beta(1+\beta)}
\le\frac{24\beta}{(1+\beta)n^2}.
\end{aligned}
```

## From a small rate to a long time

An initial rate alone need not control later loss. Set $`M=H-iK/2`$ and let $`x_t=e^{-itM}v`$. Variation of constants expresses the evolved density from $`v`$ as $`|x_t\rangle\langle x_t|`$ plus a positive integral of recycled states. In particular, the no-jump term gives a lower bound even when recycling creates other walls.

Differentiate $`e^{it\Delta}\langle v|x_t\rangle`$. The Hamiltonian cancels, leaving $`-e^{it\Delta}\langle v|K|x_t\rangle/2`$. Since $`-\partial_t\|x_t\|^2=\langle x_t|K|x_t\rangle`$, Cauchy–Schwarz gives

```math
\begin{aligned}
|e^{it\Delta}\langle v|x_t\rangle-1|
&\le\tfrac12\sqrt{\kappa t}\sqrt{1-\|x_t\|^2}\\
&\le\tfrac12\sqrt{\kappa t}.
\end{aligned}
```

For $`t\lt1/\kappa`$ the outcome $`|v\rangle\langle v|`$ has probability greater than $`1/4`$ and zero probability in the target. Hence $`t_{\mathrm{mix}}(1/4)\ge1/\kappa`$. If $`\kappa=0`$, the first excitation itself is stationary.

## A slow mode at every accuracy

For $`\kappa\gt0`$ we locate an eigenvalue of $`M`$ near $`\Delta`$. This step supplies the logarithmic dependence on accuracy. The second path-Laplacian level is $`4\sin^2(\pi/(2n))\ge8/n^2`$ by concavity of sine up to $`\pi/4`$. Adding the positive endpoint terms can only raise it. With $`g=\lambda_2-\Delta`$ and $`n\beta\le8/21`$,

```math
n^2 g\ge8-16/21,\qquad n^2\kappa\le16/7.
```

In particular $`g\gt3\kappa`$. Both $`M`$ and $`M^\dagger`$ kill $`d`$. Restrict to $`d^\perp`$, split off $`v`$ and write $`Q=I-P-|v\rangle\langle v|`$. For $`|z-\Delta|\le2\kappa`$ the compression $`D=Q(M-z)Q`$ on the range of $`Q`$ has real part at least $`(g-2\kappa)I`$. It is invertible throughout the disk.

Put $`b=QKv`$, $`y=D^{-1}b`$ and $`s=\|K^{1/2}y\|`$. We have $`|\langle y|b\rangle|\le s\sqrt\kappa`$. Taking real and imaginary parts of $`\langle y|D|y\rangle=\langle y|b\rangle`$ yields

```math
\begin{aligned}
(g-2\kappa)\|y\|^2&\le s\sqrt\kappa,\\
s^2/2&\le s\sqrt\kappa+2\kappa\|y\|^2.
\end{aligned}
```

Since $`g-2\kappa\gt\kappa`$, these inequalities give $`s\lt6\sqrt\kappa`$ and $`|b^\dagger y|\lt6\kappa`$. The two off-diagonal blocks of $`M-z`$ are $`-ib^\dagger/2`$ and $`-ib/2`$. Its scalar Schur complement is

```math
\Delta-z-i\kappa/2+b^\dagger D^{-1}b/4.
```

On the boundary it differs from $`\Delta-z`$ by less than $`2\kappa`$. Rouché's theorem gives a zero inside the disk, hence an eigenvalue $`z`$ of $`M`$ on $`d^\perp`$. Its unit right eigenvector $`\psi`$ has no-jump survival $`e^{2t\,\mathrm{Im}\,z}\ge e^{-4\kappa t}`$. Testing $`I-P`$ thus proves

```math
t_{\mathrm{mix}}(\delta)\ge\frac{\log(1/\delta)}{4\kappa}.
```

The [matching construction](boundary-contraction.md) makes this order attainable using boundary resets and reverse-wall cleanup.

## The dissipative gap

For generators converging to $`P`$ from every input, let $`\gamma`$ be the smallest $`-\mathrm{Re}\,\lambda`$ over nonzero generator eigenvalues. The slow vector just found gives the eigenoperator $`|\psi\rangle\langle d|`$ with eigenvalue $`-iz`$. Thus $`\gamma\le2\kappa`$ for every such generator.

In the other direction the [global attraction proof](boundary-contraction.md#global-attraction) gives trace error bounded by $`C_n e^{-ct\beta/n^2}`$ for the explicit generator, with a uniform $`c\gt0`$. Density operators span the complex operator space, so every nonstationary mode decays at least that fast. Consequently the supremum of $`\gamma`$ under the stated constraints is $`\Theta(\epsilon/n^3)`$. The direct mixing proof also controls the time needed before the exponential decay becomes useful.

## Six qubits

At $`n=6`$ and $`a=1/5`$, $`Z=11/5`$ and $`\epsilon=1/11`$. The [verification routines](../verification/README.md) compare the 64-dimensional spin Hamiltonian and the seven-dimensional path. The rates below use the [specified resets](boundary-contraction.md#endpoint-resets) and initial state $`|v\rangle\langle v|`$.

| Quantity | Value |
|---|---:|
| Full Hamiltonian gap | 0.013039983656364 |
| Full spectral width | 16.08 |
| Lowest energy outside the path | 2.305664007454 |
| Reduced ranks from left to right | (2, 3, 3, 3, 2) |
| Total jump rate | 0.004156373549354 |
| Initial decrease of first-excitation population per unit time | 0.002124460842573 |
| Initial increase of target population per unit time | 0.001889260704252 |
| Trace distance to the target at time $`1/\Delta`$ | 0.872716129228 |
| Full generator gap in real part | 0.001790701766693 |

The lowest eigenvector $`f`$ of $`BB^\dagger`$ can be chosen strictly positive by irreducibility and negative off-diagonal entries. It is reflection-even by simplicity. In the normalized even basis the matrix is

```math
\begin{pmatrix}
1+\beta&-1&0\\
-1&2&-1\\
0&-1&1
\end{pmatrix}.
```

Thus $`\Delta`$ is the smallest root of $`25x^3-101x^2+78x-1=0`$. With $`\|f\|=1`$, $`v=B^\dagger f/\sqrt\Delta`$ and each reset contributes $`\Delta|f_1|^2`$. Differentiating the lowest eigenvalue with respect to $`\beta`$ gives the total rate

```math
\begin{aligned}
\kappa_*&=\Delta\,\partial_\beta\Delta\\
&=\Delta\frac{\Delta^2-3\Delta+1}
{3\Delta^2-2(4+\beta)\Delta+3+3\beta}.
\end{aligned}
```

Each reset output retains first-excitation probability $`|v_0|^2=|v_n|^2`$. The initial population loss is therefore $`\kappa_*(1-|v_0|^2)`$, while the target gains $`\kappa_*/Z`$.

### Why the path certifies the full generator gap

The [reverse-wall estimate](boundary-contraction.md#reverse-walls) and projection argument bound the distance to operators supported on $`\mathcal M`$ by $`O_n(e^{-t/4})`$ for every initial density operator. This subspace of operators is invariant. Passing to the quotient gives the same decay exponent on a spanning set because density operators span the full operator space. All quotient eigenvalues therefore have real parts at most $`-1/4`$. Block triangularity gives the full spectrum as the union of the quotient and path spectra.

On the path, the $`49\times49`$ generator has a rational characteristic polynomial $`p`$ with a simple zero. The exact check applies Routh's sign rule to $`p(s-\tau)`$. For the rational thresholds $`0.00179070176669`$ and $`0.00179070176670`$, the right-half-plane counts are respectively one and two, including the shifted stationary root. All pivots are nonzero. These thresholds strictly bracket the full generator gap.

## Why the chain starts at four sites

At $`n=2`$ one bond covers the whole system. For an orthonormal basis $`\{e_j\}_{j=1}^3`$ of $`d^\perp`$, the jumps $`\sqrt2|d\rangle\langle e_j|`$ cost six in total and give $`\partial_t(1-\mathrm{Tr}(P\rho_t))=-2(1-\mathrm{Tr}(P\rho_t))`$. Fixed-error mixing stays bounded as $`\epsilon`$ tends to zero.

[Scientific overview](README.md) · [Boundary contraction proof](boundary-contraction.md) · [Related work](../references/related-work.md)
