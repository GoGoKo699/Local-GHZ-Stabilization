# Widening the jumps at fixed Hamiltonian

A dark jump on an interior pair cannot detect any error on the prescribed wall path. A three-site window can detect an amplitude difference. How fast can these new channels prepare the same state if the Hamiltonian still acts as the positive path Laplacian? The first excitation has small differences across **all** short windows. This gives a lower bound even when a jump creates more walls.

## Theorem

Use an even open chain of $`n\ge2`$ qubits. Write $`|j\rangle=|1^j0^{n-j}\rangle`$ for a wall position and $`\mathcal M`$ for their span. Fix $`0\lt\epsilon\le1/8`$ and put

```math
\begin{aligned}
a&=\sqrt{\frac{2\epsilon}{(n-1)(1-\epsilon)}},\\
u&=(1,a,\ldots,a,1),\\
|d\rangle&=\sum_{j=0}^n u_j|j\rangle/\|u\|.
\end{aligned}
```

For path amplitudes $`v`$ let $`z_j=a v_j/u_j`$ and $`(Bv)_i=z_{i-1}-z_i`$ for $`1\le i\le n`$. The [positive path Hamiltonian](https://github.com/GoGoKo699/GHZ-Ground-State-Gap/blob/889d03c2cd1b693f83fe09038b719a01c2144446/science/ground-path.md) is $`B^\dagger B`$. Consider the [time-independent Lindblad dynamics](boundary-mixing.md#target-and-dynamics) on the qubits alone under these assumptions.

- The Hamiltonian preserves $`\mathcal M`$ and restricts there to $`cB^\dagger B+bI`$ for real $`b,c`$.
- Each jump $`C`$ satisfies $`C|d\rangle=0`$ and acts on an interval $`X_C`$ of at most $`R\lt n`$ sites. Its output can leave $`\mathcal M`$.
- At each site $`i`$, the squared operator norms satisfy $`\sum_{C:\,i\in X_C}\|C\|^2\le1`$.

Since $`Bd=0`$ and all jumps are dark, $`P=|d\rangle\langle d|`$ is stationary. The time until every input is within trace distance $`1/4`$ of $`P`$ obeys

```math
\boxed{t_{\mathrm{mix}}(1/4)\ge
\frac{n(n-1)(1-\epsilon)}{3R^2\epsilon}.}
```

The bound also holds under a unit site budget shared with Hamiltonian terms. The assumption about the Hamiltonian concerns its actual action in the representation with dark jumps. Shifting jumps by multiples of the identity can change that action.

## What one interval sees

For $`X_C=[\ell,r]`$ the wall labels $`\ell-1,\ldots,r`$ all have ones to the left and zeros to the right of the interval. Every other label has a distinct exterior string. A jump supported on the interval preserves those exterior bits. Projecting $`C|d\rangle=0`$ onto each exterior therefore kills the singleton labels separately and gives

```math
C\sum_{j=\ell-1}^r u_j|j\rangle=0.
```

Choose $`q`$ equal to the endpoint $`0`$ or $`n`$ if present in the group. There is at most one since $`R\lt n`$. Otherwise take $`q=\ell-1`$. Subtract $`(v_q/u_q)u`$ on the group. The residual at $`q`$ vanishes and every other label is interior, hence

```math
v_j-u_j v_q/u_q=z_j-z_q.
```

This is a signed sum of at most $`R`$ consecutive entries of $`Bv`$ on the interval. Cauchy–Schwarz bounds each squared residual by $`R\sum_{i=\ell}^r |(Bv)_i|^2`$. There are at most $`R`$ such residuals in orthogonal basis states. Applying the operator norm and summing using the site budget yields

```math
\begin{aligned}
\|Cv\|^2&\le R^2\|C\|^2\sum_{i=\ell}^r |(Bv)_i|^2,\\
\kappa:=\sum_C\|Cv\|^2&\le R^2\|Bv\|^2.
\end{aligned}
```

For example, on six spins the window $`[2,4]`$ groups labels $`1,2,3,4`$. Its local patterns are 000, 100, 110 and 111. The unit jump $`|010\rangle(\langle100|-\langle110|)/\sqrt2`$ detects $`(v_2-v_3)/\sqrt2`$ and produces an off-path string. At the left edge, $`[1,3]`$ instead groups labels $`0,1,2,3`$. Taking $`q=0`$ leaves residuals $`v_j-av_0`$ for $`1\le j\le3`$. This choice avoids dividing the estimate by the small amplitude $`a`$.

## From one excitation to a time bound

Take $`v`$ a unit eigenvector for the smallest positive eigenvalue of $`B^\dagger B`$, orthogonal to $`d`$. The rows of $`B`$ are independent. Testing $`BB^\dagger`$ on the normalized constant vector gives

```math
\kappa\le R^2\|Bv\|^2\le 2R^2a^2/n.
```

The Hamiltonian hypothesis gives $`Hv=E v`$. Put $`D=\sum_C C^\dagger C`$ and $`x(t)=e^{(-iH-D/2)t}v`$ on the full spin space. If $`\kappa=0`$ the excitation is stationary and mixing fails. Otherwise remove the phase of the initial eigenvector as in the [pair proof](boundary-mixing.md#from-a-small-rate-to-a-long-time). We have

```math
\begin{aligned}
\frac{d}{dt}\big(e^{iEt}\langle v,x\rangle\big)
&=-\tfrac12 e^{iEt}\langle v,Dx\rangle,\\
-\frac{d}{dt}\|x\|^2&=\langle x,Dx\rangle.
\end{aligned}
```

With $`y=|\langle v,x(t)\rangle|`$, integrate and use Cauchy–Schwarz, first for $`D^{1/2}v,D^{1/2}x`$ and then in time. This gives

```math
1-y\le\tfrac12\sqrt{\kappa t(1-\|x(t)\|^2)}
\le\tfrac12\sqrt{\kappa t(1-y^2)}.
```

The state from $`|v\rangle\langle v|`$ dominates $`|x(t)\rangle\langle x(t)|`$ because variation of constants adds the positive recycling terms. Testing the projector onto $`v`$ gives a trace distance at least $`y^2`$ from $`P`$. Reaching tolerance requires $`y\le1/2`$, hence $`\kappa t\ge4(1-y)/(1+y)\ge4/3`$. Substitution proves the theorem.

## What changes with the controls

For [adjacent pairs](boundary-mixing.md), only the ends contribute, giving the tighter optimum $`\Theta(n^3/\epsilon)`$ at fixed accuracy under the six-per-bond jump budget. A constant rescaling of time converts bounded bond and site strengths when comparing orders. The interval bound $`\Omega(n^2/\epsilon)`$ for fixed $`R`$ uses no endpoint restriction. Its sharpness for wider jumps remains open.

[GHZ Ground-State Gap](https://github.com/GoGoKo699/GHZ-Ground-State-Gap/blob/79291654c1efd84b4df68f71728680da3f53ac6b/science/signed-path.md) analyzes the replacement of $`B^\dagger B`$ by $`B^\dagger S B`$ with alternating diagonal signs in $`S`$. The first excitation used here need no longer be an eigenvector, so the phase cancellation fails. [GHZ Stabilization Speed Limit](https://github.com/GoGoKo699/GHZ-Stabilization-Speed-Limit/blob/f1cfd6f5e287b019da57ef9d68f638bec7415a52/science/positive-wall.md) combines that propagation with four-site returns to reach $`O(n/\sqrt\epsilon)`$ for the same state from every input. The comparison leaves the optimum with a redesigned two-site Hamiltonian and pair jumps open.

[Scientific guide](README.md) · [Window checks](../verification/README.md#interval-jumps) · [Learning example](../learning/RIVAS_HUELGA_BRIDGE.md#three-sites-can-detect-a-difference)
