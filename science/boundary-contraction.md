# Boundary resets attain the mixing bound

The [converse](boundary-mixing.md) identifies the two boundary amplitudes that a local reservoir can detect. To prove that they suffice, we need a uniform estimate for every superposition of excited states. We first bound survival between jumps, then count the target population gained when the jumps recycle amplitude. A separate estimate removes reverse walls from arbitrary inputs.

## Endpoint resets

Use the [fixed Hamiltonian and target](boundary-mixing.md#target-and-dynamics) with $`\beta=a^2`$ and $`Z=2+(n-1)\beta`$. Apply $`C_j`$ on every bond, $`J_L`$ on the first and $`J_R`$ on the last.

```math
\begin{aligned}
C_j&=2|00\rangle\langle01|,\\
J_L&=|00\rangle(a\langle00|-\langle10|),\\
J_R&=|11\rangle(a\langle11|-\langle10|).
\end{aligned}
```

The jumps annihilate $`d`$ and cost at most $`4+1+\beta\lt6`$ per bond. Both the jumps and their effects $`L^\dagger L`$ preserve $`\mathcal M`$. On that path the cleanups vanish, while the resets send $`x`$ to $`d_L(x)|0\rangle`$ and $`d_R(x)|n\rangle`$ with

```math
d_L(x)=ax_0-x_1,\qquad d_R(x)=ax_n-x_{n-1}.
```

Let $`h=H|_{\mathcal M}`$, $`k=K|_{\mathcal M}`$ and $`A=-ih-k/2`$. Then $`\langle x|k|x\rangle=|d_L(x)|^2+|d_R(x)|^2`$. The no-jump evolution $`e^{tA}`$ preserves $`\mathcal M\cap d^\perp`$ because both $`h`$ and $`k`$ kill $`d`$.

For the real normalized first excitation $`v`$, the reset rate is exactly

```math
\kappa_*=\frac{\Delta^2}{\beta}(|v_0|^2+|v_n|^2).
```

To see the scale, write $`v_j=u_j f_j`$ as in the [gap estimate](boundary-mixing.md#the-first-two-excitations). The squared range of $`f`$ is at most $`n\Delta/\beta\le2`$. Its weighted mean is zero, so $`|f_j|^2\le2`$. The total interior mass is at most $`2(n-1)\beta\le4/7`$. Thus

```math
\frac{3\Delta}{7\beta}\le\frac{\kappa_*}{\Delta}
\le\frac{\Delta}{\beta},\qquad
\frac{\kappa_*}{\Delta}=\Theta(1/n).
```

The following argument shows that superpositions cannot delay convergence beyond the resulting time scale.

## A uniform frequency bound

For every unit vector $`x\in\mathcal M\cap d^\perp`$ and every real $`\omega`$ we claim

```math
r=\|(h-ik/2-\omega I)x\|\ge\frac{\beta}{100n^2}.
```

It suffices to consider $`r\le\beta/n^2`$. Taking the imaginary and real parts of the expectation gives

```math
\begin{aligned}
|d_L(x)|^2+|d_R(x)|^2&\le2r,\\
E=\langle x|h|x\rangle&\in[\Delta,4],\qquad |E-\omega|\le r.
\end{aligned}
```

Set $`F=(h-ik/2-EI)x`$, so $`\|F\|\le2r`$. Replacing the frequency by $`E`$ ensures a real angle in the recurrence below. The endpoint equations are

```math
\begin{aligned}
Ex_0&=(1-i/2)a d_L(x)-F_0,\\
Ex_n&=(1-i/2)a d_R(x)-F_n.
\end{aligned}
```

Since $`E\ge\Delta\ge\beta/(2n)`$ and $`\sqrt r\le a/n`$, both endpoint magnitudes are at most $`5n\sqrt r/a`$. Indeed the right-hand sides are bounded by $`(\sqrt{5/2}+2/n)a\sqrt r`$.

### Propagation through the interior

Put $`y_0=ax_0`$, $`y_n=ax_n`$ and $`y_j=x_j`$ in the interior. We have $`y_1=y_0-d_L(x)`$ and for $`1\le j\lt n`$,

```math
\begin{aligned}
y_{j+1}&=(2-E)y_j-y_{j-1}+g_j,\\
g_j&=\tfrac i2\big(d_L(x)\mathbf1_{j=1}
+d_R(x)\mathbf1_{j=n-1}\big)-F_j .
\end{aligned}
```

Cauchy–Schwarz gives $`\sum_j |g_j|\le\sqrt r+2\sqrt n\,r\le2\sqrt r`$. Choose $`\theta\in[0,\pi]`$ with $`2-E=2\cos\theta`$. Set $`S_j=\sin(j\theta)/\sin\theta`$ using the continuous limits at the edges. These numbers satisfy the homogeneous recurrence with $`S_0=0`$ and $`S_1=1`$. Iteration gives

```math
\begin{aligned}
y_j={}&(S_j-S_{j-1})y_0-S_jd_L(x)\\
&+\sum_{\ell=1}^{j-1} S_{j-\ell}g_\ell .
\end{aligned}
```

The bound $`|S_j|\le j`$ follows from the sine addition formula. The first term needs a little more care.

- If $`E\le2`$, then $`\theta\le\pi/2`$. The identity $`S_j-S_{j-1}=\cos((j-1/2)\theta)/\cos(\theta/2)`$ bounds its coefficient by $`\sqrt2`$. Here $`|y_0|\le5n\sqrt r`$.
- If $`E\ge2`$, the endpoint equation improves $`|y_0|`$ to at most $`2\sqrt r`$. The crude bound $`|S_j-S_{j-1}|\le2n`$ now suffices.

In both cases $`|x_j|\le11n\sqrt r`$ inside. Including the two endpoints and using $`n\beta\le8/21`$ gives

```math
1=\|x\|^2\le(50+121n\beta)\frac{n^2r}{\beta}
\lt100\frac{n^2r}{\beta}.
```

This proves the claim. It controls all real frequencies, including those near the edges of the path spectrum.

## A finite interval of contraction

Write $`\eta=\beta/(100n^2)`$. To convert the frequency bound into a time estimate, use a sine cutoff as in [Wei, Section 2](https://arxiv.org/abs/1811.11904). For a unit vector $`x\in\mathcal M\cap d^\perp`$ define $`f(t)=\sin(\pi t/T)e^{tA}x`$ on $`[0,T]`$ and extend by zero. Both endpoints vanish, so its weak derivative has no boundary terms. The Fourier transform of $`f'-Af`$ is $`(i\omega I-A)\widehat f(\omega)`$. The frequency estimate with argument $`-\omega`$ and Plancherel give

```math
\eta\|f\|_{L^2}\le\|f'-Af\|_{L^2}.
```

Only the derivative of the sine remains on the right. The squared norm of $`e^{tA}x`$ has derivative $`-\langle e^{tA}x|k|e^{tA}x\rangle\le0`$. Consequently

```math
\eta\sqrt{T/2}\,\|e^{TA}x\|\le\frac{\pi}{\sqrt{2T}}.
```

With $`T=2\pi/\eta`$ the no-jump survival probability is at most $`1/4`$ on the entire excited subspace of the path.

## Population gained from recycling

Let $`\rho_t=e^{t\mathcal L}(\rho_0)`$ start on $`\mathcal M`$ and put $`p(t)=\mathrm{Tr}(P\rho_t)`$. Each reset output has target probability $`1/Z`$. The Hamiltonian and anticommutator have zero contribution to the target population derivative because $`hd=kd=0`$. Therefore

```math
p'(t)=Z^{-1}\mathrm{Tr}(k\rho_t).
```

Variation of constants gives $`\rho_t\ge e^{tA}\rho_0e^{tA^\dagger}`$. Put $`\sigma_t=e^{tA}\rho_0e^{tA^\dagger}`$. Then $`-\partial_t\mathrm{Tr}(\sigma_t)=\mathrm{Tr}(k\sigma_t)`$, so

```math
p(T)-p(0)\ge Z^{-1}(1-\mathrm{Tr}(\sigma_T)).
```

The no-jump trace contains no cross term between $`d`$ and its orthogonal complement since $`A`$ and $`A^\dagger`$ kill $`d`$. The contraction estimate gives $`\mathrm{Tr}(\sigma_T)\le p(0)+(1-p(0))/4`$. Thus

```math
1-p(T)\le\left(1-\frac{3}{4Z}\right)(1-p(0)).
```

Iteration and $`\tfrac12\|\rho-P\|_1\le\sqrt{1-\mathrm{Tr}(P\rho)}`$ give trace error at most $`\delta/2`$ after $`\lceil(8Z/3)\log(2/\delta)\rceil`$ intervals. This accounts for every recycled trajectory without access to a jump record.

## Reverse walls

For the full spin system let $`q_j=|01\rangle\langle01|_{j,j+1}`$, $`w_j=2^{n-1-j}`$ and

```math
V=\sum_{j=1}^{n-1}w_j q_j .
```

As in the [cleanup argument for the alternating construction](cleanup.md), a weighted count detects leakage from the path. Here a geometric choice of weights gives a constant decay exponent. Both endpoint resets commute with every $`q_j`$. At the left end the second bit stays zero, and at the right end the penultimate bit stays one. Neither reset creates or removes a reverse wall. The diagonal energies also commute with $`V`$.

The adjoint action of each cleanup dissipator on $`V`$ is diagonal. A cleanup on bond $`j`$ at rate four removes its reverse wall or moves it one bond to the right. The change in $`V`$ is at most $`-w_j/2`$ whenever that jump is active. The summed dissipative drift is therefore at most $`-2V`$.

The only coherent move that changes $`V`$ is $`001\leftrightarrow011`$ at an interior site $`j`$. In this two-dimensional block the hopping magnitude is one and the weight difference is $`w_{j-1}-w_j=w_j`$. The commutator contribution has eigenvalues $`\pm w_j`$ on the block and vanishes outside it. It is bounded above by

```math
w_j P_{0,j-1}P_{1,j+1}\le w_j(q_{j-1}+q_j).
```

Summation using $`w_{j+1}=w_j/2`$ gives the operator inequalities

```math
i[H,V]\le\tfrac32 V,\qquad
\mathcal L^\dagger(V)\le-\tfrac12 V.
```

If $`\Pi`$ projects onto $`\mathcal M`$, then $`I-\Pi\le V\le(2^{n-1}-1)I`$. Integration proves the leakage estimate for every initial state, including coherent superpositions of strings with different wall counts.

```math
\mathrm{Tr}((I-\Pi)\rho_t)\le(2^{n-1}-1)e^{-t/2}.
```

## Global attraction

Take $`t_0=2\log(4(2^{n-1}-1)/\delta^2)`$. At this time the leakage is at most $`\delta^2/4`$. The normalized projection of $`\rho_{t_0}`$ onto $`\mathcal M`$ lies within trace distance $`\delta/2`$ of it. Indeed, project a purification and normalize. Its squared overlap with the original purification equals the probability of the projection. Tracing out the reference only decreases the distance.

The projection is a comparison state in the proof. The physical evolution continues unchanged. Trace-distance contractivity, followed by the path result for the comparison state, gives

```math
t_{\mathrm{mix}}(\delta)\le t_0+
T\left\lceil\frac{8Z}{3}\log\frac2\delta\right\rceil,
\qquad T=\frac{200\pi n^2}{\beta}.
```

Here $`Z\le16/7`$ and $`\beta=\Theta(\epsilon/n)`$. The bound gives the upper half of the [optimal mixing theorem](boundary-mixing.md#theorem) and proves uniqueness of the stationary state.

For a decay estimate at arbitrary large time $`t`$, use half the time for cleanup and half for the path. The projection error is at most $`\sqrt{2^{n-1}-1}\,e^{-t/8}`$ once the leakage bound is below one. The comparison state's error is at most $`\exp[-3\lfloor t/(2T)\rfloor/(8Z)]`$. Increasing the prefactor for small times gives a bound $`C_n e^{-ct\beta/n^2}`$ with a uniform $`c\gt0`$. This last estimate supplies the [lower bound on the achievable dissipative gap](boundary-mixing.md#the-dissipative-gap).

[Optimal mixing and the six-qubit check](boundary-mixing.md) · [Scientific overview](README.md)
