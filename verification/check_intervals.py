"""Check all dark jump directions on each proper interval of small chains."""

import numpy as np


def check(n, epsilon):
    a = np.sqrt(2 * epsilon / ((n - 1) * (1 - epsilon)))
    u = np.r_[1., np.full(n - 1, a), 1.]
    B = -np.diff(np.diag(a / u), axis=0)
    levels, modes = np.linalg.eigh(B.T @ B)
    v = modes[:, 1]
    assert levels[1] <= 2 * a**2 / n + 1e-12
    wall = np.eye(2**n)[:, [2**n - 2**(n-j) for j in range(n+1)]]
    count = 0
    for m in range(1, n):
        for left in range(n-m+1):
            right = left + m
            # Rows index local bits and columns index the complement.
            split = wall.reshape(2**left, 2**m, -1, n+1)
            split = split.transpose(1, 0, 2, 3).reshape(2**m, -1, n+1)
            basis, s, _ = np.linalg.svd(split @ u, full_matrices=False)
            span = basis[:, s > 1e-11]
            # The projector dominates C* C for every dark contraction C.
            proj = np.eye(2**m) - span @ span.T
            residual = np.einsum('ij,jbk->ibk', proj, split).reshape(-1, n+1)
            gram = residual.T @ residual
            local = B[left:right]
            assert np.linalg.eigvalsh(m*m * local.T @ local - gram)[0] >= -1e-10
            assert np.linalg.norm(residual @ u) < 1e-10
            if m == 2 and left and right < n:
                assert np.linalg.norm(gram) < 1e-10
            if m == 3 and left and right < n:
                assert np.linalg.norm(gram) > 0.99
            count += 1
    if n == 6:
        # Explicit [2,4] probe. Its output is outside the path.
        probe = np.zeros((8, 8))
        probe[2, [4, 6]] = np.array([1., -1.]) / np.sqrt(2)
        spin = np.kron(np.eye(2), np.kron(probe, np.eye(4)))
        output = spin @ wall
        assert np.linalg.norm(output @ u) < 1e-12
        assert np.linalg.norm(wall.T @ output) < 1e-12
        assert np.allclose(output.T @ output, np.outer(B[2], B[2]) / 2)
        assert np.isclose(np.linalg.norm(output @ v)**2, (v[2]-v[3])**2 / 2)
    return count


if __name__ == "__main__":
    total = sum(check(n, e) for n in (2, 4, 6, 8) for e in (1/8, 1/11, 1e-4))
    print(f"Passed {total} interval tests and the six-site off-path example.")
