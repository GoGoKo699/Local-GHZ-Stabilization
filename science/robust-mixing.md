# Cubic mixing survives a small stationary error

Can a reservoir mix faster if its stationary state may miss the prescribed wall state by a small amount? The answer is no at the scale below. The reservoir can now act in the interior, but stationarity limits its **total** action there.

## Theorem

Keep the [physical Hamiltonian and wall state](boundary-mixing.md#target-and-dynamics) on an even open chain $`n\ge4`$. Write $`|j\rangle=|1^j0^{n-j}\rangle`$ and set

```math
\epsilon=\frac18,\quad
\beta=a^2=\frac{2}{7(n-1)},\quad Z=\frac{16}{7},
\qquad d=\frac{(1,a,\ldots,a,1)}{\sqrt Z}
```

in wall coordinates, with $`a\gt0`$. The designed GHZ infidelity is $`\epsilon`$. Use time-independent jumps on adjacent pairs, with no auxiliaries or feedback. In the representation with this **fixed** $`H`$, require $`\langle d|J_\ell|d\rangle=0`$ and a sum of squared operator norms at most six per bond. No compensating change of Hamiltonian is allowed.

For a unique globally attracting stationary state $`\sigma`$ require

```math
\eta=1-\langle d|\sigma|d\rangle\le \frac{1}{8n^3}.
```

Define $`t_{\mathrm{mix}}(1/4)`$ by the first time at which every input is within half trace norm $`1/4`$ of **its generator's stationary state** $`\sigma`$. Optimizing over the indicated jumps gives

```math
\boxed{\displaystyle
\frac{n^3}{80}\le\inf t_{\mathrm{mix}}(1/4)=\Theta(n^3).}
```

The earlier [exact resets and cleanup](boundary-contraction.md) attain the upper order with $`\eta=0`$. Their per-bond cost is at most $`5+\beta`$. The lower bound allows mixed outputs, coherences and jumps leaving the path. It concerns fixed trace tolerance. The [all-tolerance dark theorem](boundary-mixing.md#theorem) uses the stronger individual darkness assumption.

## Start with six spins

Now $`\beta=2/35`$ and $`\eta\le1/1728`$. The reflection-even block of $`BB^\dagger`$ in the [gap calculation](boundary-mixing.md#six-qubits) gives the smallest root of $`35x^3-142x^2+111x-2=0`$. Diagonalizing all 64 spin states gives $`\Delta=0.0184515817283`$ and second excitation energy $`0.303072147457`$.

For $`P=|d\rangle\langle d|`$, $`Q=I-P`$, set $`p=1-\eta`$, $`R=Q\sigma Q`$ and $`w=Q\sigma d`$. Write $`K=\sum_\ell J_\ell^\dagger J_\ell`$, $`A=\langle d|K|d\rangle`$ and let $`\kappa=\langle v|K|v\rangle`$ for the normalized first excitation $`v`$. Since $`Hd=0`$ and the jumps are centered, stationary population balance reads

```math
pA=g-\mathrm{Re}\langle d|K|w\rangle,
\qquad g=\sum_\ell\mathrm{Tr}(R J_\ell^\dagger P J_\ell).
```

To test the coherence term, add $`r(|00\rangle\langle00|-7I/16)`$ to the [left reset](boundary-contraction.md#endpoint-resets) only. The target probability of $`00`$ there is $`7/16`$, so centering is preserved with $`H`$ unchanged.

| Six-spin quantity | Original resets | Perturbation of strength 1/400 |
|---|---:|---:|
| Stationary infidelity to the wall | 0 | 0.000479075438 |
| Total jump rate on the first excitation | 0.005768457501 | 0.005875123971 |
| Target loss weighted by its population | 0 | 0.000001537349 |
| Recycling gain | 0 | 0.000001362690 |
| Real coherence term before subtraction | 0 | −0.000000174659 |

The [finite check](../verification/check_robust.py) verifies path invariance for these examples, solves the stationary equation on the path and tests its residual and reverse-wall drift in the full space. It rejects dropping the coherence or changing its sign. The perturbation raises the initial rate slightly. The argument below decides the asymptotic mixing question.

## What the target marginal controls

Let $`\rho_i`$ be the target marginal on bond $`i,i+1`$. For interior bonds $`2\le i\le n-2`$ group equal exterior strings in the partial trace. The endpoints of the path individually supply $`00`$ and $`11`$. The positions $`i-1,i,i+1`$ supply one coherent vector $`a s`$, where $`s=|00\rangle+|10\rangle+|11\rangle`$. Consequently, in the basis $`00,01,10,11`$,

```math
\begin{aligned}
Z\rho_i&\ge |00\rangle\langle00|+|11\rangle\langle11|
+\beta |s\rangle\langle s|\\
&\ge \tfrac12\mathrm{diag}(1,0,\beta,1).
\end{aligned}
```

For the second line use $`|x+y+z|^2\ge |y|^2/2-2(|x|^2+|z|^2)`$ and $`\beta\le1/4`$. At the left end let $`u_L=|00\rangle+a|10\rangle`$. Put $`h_L=u_L+a|11\rangle`$. Grouping positions zero through two and keeping the far endpoint gives

```math
\begin{aligned}
Z\rho_1&\ge |h_L\rangle\langle h_L|
+|11\rangle\langle11|\\
&\ge \tfrac12\left(|u_L\rangle\langle u_L|+
|11\rangle\langle11|\right).
\end{aligned}
```

The last inequality uses $`|x+az|^2\ge |x|^2/2-\beta|z|^2`$. Reflection and bit complementation exchange the ends. By the [local supports](boundary-mixing.md#local-supports) these bounds cover every nonzero direction. Thus the positive eigenvalues are at least $`m=\beta/(2Z)=1/[16(n-1)]`$.

## From balance to a small total rate

Apply the [target jump rate theorem in Dissipative Locality and Accuracy](https://github.com/GoGoKo699/Dissipative-Locality-Accuracy/blob/77a2d4b9ae2c3c38ff6a458f3489134bbb21f5d9/science/target-jump-rate.md) with odd and even bonds as the two disjoint classes. The crucial restriction in that proof is to the Schmidt support **outside** each jump. It contains both $`d`$ and the jump output from $`d`$. After this restriction the local kernel contributions from disjoint bonds have orthogonal input spaces. A bound on the full operator $`K`$ alone would lose a factor of order $`n`$.

With class count two and cost six, the resulting inequality is

```math
\left(\sqrt{1-\eta}-2\sqrt{\eta/(3m)}\right)\sqrt A
\le4\sqrt\eta .
```

In fact the following estimates hold up to $`\eta\le3/[512(n-1)]`$, which includes the specified tolerance since $`(n-1)/n^3\le3/64`$. Then $`\eta\le1/512`$ and $`\eta/m\le3/32`$. The coefficient exceeds $`0.64`$, hence $`A\le40\eta`$.

## Transfer to the first excitation

Write $`v_j=u_j f_j`$, with $`u=(1,a,\ldots,a,1)`$. The [path factorization](boundary-mixing.md#the-first-two-excitations) implies $`\sum_j(f_j-f_{j-1})^2=\Delta/\beta`$, with the sum over the $`n`$ edges and a real choice of $`v`$. The lowest eigenvector of $`BB^\dagger`$ is positive and reflection-even. Applying $`B^\dagger`$ gives a reflection-odd vector proportional to $`v`$. Thus $`f`$ is odd under reflection. Cauchy–Schwarz and $`\Delta\le2\beta/n`$ give

```math
4\max_j|f_j|^2=(\max f-\min f)^2
\le n\Delta/\beta\le2.
```

On an interior bond, write $`v`$ in its three local components $`00,10,11`$ tensored with exterior vectors. Their squared norms sum to one. The middle component has squared norm $`|v_i|^2\le\beta/2`$. Weighted Cauchy–Schwarz, with weights $`1,\beta,1`$, bounds every such jump by

```math
\begin{aligned}
\|Jv\|^2
&\le (1-|v_i|^2+|v_i|^2/\beta)\\
&\quad\times\left(\|J|00\rangle\|^2+\beta\|J|10\rangle\|^2+
\|J|11\rangle\|^2\right)\\
&\le 3Z\|Jd\|^2 .
\end{aligned}
```

The local norms use the two-qubit matrix. The exterior vectors need not be orthogonal.

At the left end, replace $`v_1`$ by $`a v_0`$ for this estimate alone. The modified vector has local factors $`u_L`$ and $`|11\rangle`$, with exterior squared norms summing to $`|v_0|^2+\sum_{j\ge2}|v_j|^2\le1`$. The end marginal bound therefore gives squared jump norm at most $`2Z\|Jd\|^2`$ on this vector. The residual has norm $`|v_1-a v_0|=\Delta|v_0|/a`$ by the endpoint equation. The right residual has norm $`\Delta|v_n|/a`$. Taking the triangle inequality in the direct sum over jumps gives

```math
\sqrt\kappa\le \sqrt{3ZA}+\sqrt6\,\Delta/a .
```

For $`\eta\le1/(8n^3)`$, use $`n\beta\le8/21`$ to obtain

```math
n^{3/2}\sqrt\kappa
\le\sqrt{240/7}+\sqrt{64/7}\lt\sqrt{80}.
```

## From a rate to worst-input time

Start in $`v`$ and set $`x_t=\exp[(-iH-K/2)t]v`$. The evolved density dominates $`|x_t\rangle\langle x_t|`$ by positivity of the recycling integral. For $`r=|\langle v|x_t\rangle|`$, the [no-jump overlap argument](boundary-mixing.md#from-a-small-rate-to-a-long-time) gives

```math
1-r\le\tfrac12\sqrt{\kappa t}\sqrt{1-\|x_t\|^2}
\le\tfrac12\sqrt{\kappa t}\sqrt{1-r^2}.
```

This uses only $`Hv=\Delta v`$ and decay of the no-jump norm. For $`\kappa t\le1`$, squaring and cancelling $`1-r`$ when positive gives $`r\ge3/5`$. The probability of the projector onto $`v`$ is therefore at least $`9/25`$, versus at most $`\eta`$ in $`\sigma`$ by orthogonality to $`d`$. The probability difference exceeds $`1/4`$. If $`\kappa=0`$ the excitation is stationary, precluding the required attraction. Otherwise mixing requires at least $`1/\kappa`$, proving the theorem.

More generally, in the larger error window above, the same comparison gives $`t_{\mathrm{mix}}(1/4)=\Omega(1/(\eta+n^{-3}))`$. Thus quadratic mixing with this fixed Hamiltonian would require at least order $`n^{-2}`$ stationary infidelity to the wall. Whether that larger error suffices remains open.
