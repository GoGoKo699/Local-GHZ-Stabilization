"""Six physical spins at epsilon = 1/8. Test stationary balance and excitation loss."""
import numpy as np
from numpy.linalg import eigh, eigvals, eigvalsh, norm, solve
from scipy.linalg import expm

N = 6
DIM = 2**N
BETA = 2 / (7 * (N - 1))
WALL = np.sqrt(BETA)  # wall amplitude
Z = 2 + (N - 1) * BETA
TOL = 1e-11
PAIR = np.eye(4)  # 00, 01, 10, 11
PATH = np.eye(DIM)[:, [(2**j - 1) << (N - j) for j in range(N + 1)]]
D = PATH @ np.array([1] + [WALL] * (N - 1) + [1]) / np.sqrt(Z)


def unit(i, j):
    """Two-site matrix unit |i><j|."""
    return np.outer(PAIR[i], PAIR[j])


def lift(op, bond):
    return np.kron(np.eye(2**bond), np.kron(op, np.eye(2 ** (N - 2 - bond))))


def hamiltonian():
    """Act on physical strings, with site one the leftmost bit."""
    h = np.zeros((DIM, DIM))
    for i in range(DIM):
        s = f"{i:0{N}b}"
        h[i, i] = 2 * s.count("10") + 4 * s.count("01")
        h[i, i] += BETA * ((s[0] == "0") + (s[-1] == "1"))
        z = [-1] + [1 - 2 * int(x) for x in s] + [1]
        for j in range(1, N + 1):
            coupling = -WALL if j in (1, N) else -1
            h[i ^ (1 << (N - j)), i] = coupling * (z[j + 1] - z[j - 1]) / 2
    return h


def check_local_support():
    for bond in range(N - 1):
        t = np.moveaxis(D.reshape([2] * N), (bond, bond + 1), (0, 1))
        t = t.reshape(4, -1)
        if bond in (0, N - 2):
            end, opposite = (0, 3) if bond == 0 else (3, 0)
            w = PAIR[end] + WALL * PAIR[2]
            lower = np.outer(w, w) + unit(opposite, opposite)
        else:
            lower = np.diag([1, 0, BETA, 1])
        assert eigvalsh(t @ t.T - lower / (2 * Z))[0] >= -TOL


def jumps(r):
    """The perturbation changes the left reset alone. H stays fixed."""
    local = [(2 * unit(0, 1), b) for b in range(N - 1)]
    left = WALL * unit(0, 0) - unit(0, 2) + r * (unit(0, 0) - PAIR / Z)
    local += [(left, 0), (WALL * unit(3, 3) - unit(3, 2), N - 2)]
    for b in range(N - 1):
        assert sum(norm(op, 2)**2 for op, i in local if i == b) <= 6
    ops = [lift(op, b) for op, b in local]
    assert max(abs(D @ op @ D) for op in ops) < TOL
    return ops


def stationary_state(drift, ops):
    """Check cleanup and path invariance for these examples, then solve on the path."""
    weights = sum(2 ** (N - 2 - b) * lift(unit(1, 1), b) for b in range(N - 1))
    adjoint = drift.conj().T @ weights + weights @ drift
    adjoint += sum(op.T @ weights @ op for op in ops)
    assert eigvalsh(adjoint + weights / 2)[-1] < TOL
    for op in [drift, *ops]:
        assert norm(op @ PATH - PATH @ (PATH.T @ op @ PATH)) < TOL

    # Column-major vectorization. All jumps in this example are real.
    m = PATH.T @ drift @ PATH
    restricted = [PATH.T @ op @ PATH for op in ops]
    identity = np.eye(N + 1)
    generator = np.kron(identity, m) + np.kron(m.conj(), identity)
    generator += sum(np.kron(op, op) for op in restricted)
    modes = np.sort(eigvals(generator).real)
    assert abs(modes[-1]) < TOL and modes[-2] < -1e-4
    generator[0] = identity.flatten()
    rhs = np.zeros(len(generator))
    rhs[0] = 1
    rho = solve(generator, rhs).reshape(identity.shape, order="F")
    sigma = PATH @ rho @ PATH.T
    assert norm(sigma - sigma.conj().T) < TOL
    assert abs(np.trace(sigma) - 1) < TOL and eigvalsh(sigma)[0] >= -TOL
    residual = drift @ sigma + sigma @ drift.conj().T
    residual += sum(op @ sigma @ op.T for op in ops)
    assert norm(residual) < TOL
    return sigma


def check_trial(h, gap, v, r):
    ops = jumps(r)
    k = sum(op.T @ op for op in ops)
    drift = -1j * h - k / 2
    sigma = stationary_state(drift, ops)
    p = np.outer(D, D)
    q = np.eye(DIM) - p
    fidelity = (D @ sigma @ D).real
    eta = 1 - fidelity
    leakage = sum(norm(op @ D)**2 for op in ops)
    gain = np.trace(sum(op.T @ p @ op for op in ops) @ (q @ sigma @ q)).real
    cross = (D @ k @ q @ sigma @ D).real
    assert abs(gain - fidelity * leakage - cross) < TOL
    assert -TOL <= eta <= 1 / (8 * N**3)
    assert leakage <= 40 * eta + TOL
    if r:
        # Omitting the coherence term or reversing its sign must fail.
        assert abs(gain - fidelity * leakage) > 1e-7
        assert abs(gain - fidelity * leakage + cross) > 1e-7
    else:
        assert abs(eta) + leakage < TOL

    kappa = v @ k @ v
    assert np.sqrt(kappa) <= np.sqrt(3 * Z * leakage) + np.sqrt(6) * gap / WALL + TOL
    assert 0 < kappa <= 80 / N**3
    time = 1 / (2 * kappa)
    x = expm(time * drift) @ v
    assert abs(np.exp(1j * gap * time) * (v @ x) - 1) <= np.sqrt(kappa * time) / 2 + TOL
    assert abs(v @ x)**2 - (v @ sigma @ v).real > 1 / 4
    print(f"r={r:g}  eta={eta:.12g}  A={leakage:.12g}  kappa={kappa:.12g}")
    print(f"  gain={gain:.12g}  F*A={fidelity * leakage:.12g}  cross={cross:.12g}")


def main():
    h = hamiltonian()
    assert norm(h - h.T) + norm(h @ D) < TOL
    energies, vectors = eigh(h)
    gap = energies[1]
    assert abs(energies[0]) < TOL and 0 < gap < energies[2]
    assert abs(gap - min(np.roots([35, -142, 111, -2]))) < TOL
    assert 4 * BETA / (Z * N) <= gap <= 2 * BETA / N
    v = vectors[:, 1]
    assert norm(v - PATH @ (PATH.T @ v)) < TOL
    print(f"gap={gap:.15g}  second={energies[2]:.15g}")
    check_local_support()
    for r in (0, 1 / 400):
        check_trial(h, gap, v, r)


if __name__ == "__main__":
    main()
