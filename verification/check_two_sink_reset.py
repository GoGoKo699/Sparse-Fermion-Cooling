"""Finite checks for two interior vacuum jumps. Requires NumPy and SciPy."""
from itertools import combinations
from math import sqrt
import numpy as np
from scipy.linalg import expm, svdvals


def drift(N):
    n = N - 1
    a = round(N * (3 - sqrt(5)) / 2)
    H = np.diag(np.ones(n - 1), 1)
    H += H.T
    P = np.diag(np.isin(np.arange(1, N), (a, a+1)).astype(float))
    return H, P, -1j * H - P / sqrt(N)


def finite_lift():
    # Compare the entire four-mode Lindblad superoperator to the exterior lift.
    N = 5
    n, t = N-1, 1.7
    H, P, G = drift(N)
    S = expm(t * G)
    a, s, b = np.linalg.svd(S)
    lift = np.vstack([np.diag(np.sqrt(1-s*s)) @ b, S])
    subsets = [x for k in range(n+1) for x in combinations(range(n), k)]
    index = {x: i for i, x in enumerate(subsets)}
    M = 2**n
    c = np.zeros((n, M, M))
    for j, x in enumerate(subsets):
        for r, k in enumerate(x):
            c[k, index[x[:r] + x[r+1:]], j] = (-1)**r
    Hf = sum(c[i].T @ c[j] for i, j in zip(*H.nonzero()))
    unit = np.eye(M)
    # Column-major vectorization.
    L = -1j * (np.kron(unit, Hf) - np.kron(Hf.T, unit))
    for i in np.flatnonzero(P.diagonal()):
        Q = c[i].T @ c[i]
        L += (2*np.kron(c[i], c[i])-np.kron(unit, Q)-np.kron(Q.T, unit))/sqrt(N)
    actual = expm(t*L)
    expected = np.zeros_like(actual)
    for bath in subsets:
        K = np.zeros((M, M), complex)
        for i, out in enumerate(subsets):
            rows = bath + tuple(j+n for j in out)
            for j, inp in enumerate(subsets):
                if len(inp) == len(rows):
                    K[i, j] = np.linalg.det(lift[np.ix_(rows, inp)])
        expected += np.kron(K.conj(), K)
    np.testing.assert_allclose(actual, expected, atol=1e-11)
    np.testing.assert_allclose(actual[0, -1], np.prod(1-s*s), atol=1e-11)
    print("full four-mode channel maximum discrepancy", abs(actual-expected).max())


def check_mass():
    # Integrate Tr Im R by summing Lorentzian antiderivatives from all poles.
    for N in (15, 32, 61, 128):
        H, _, G = drift(N)
        poles = np.linalg.eigvals(1j*G)
        assert np.all(poles.imag < 0)
        edges = np.r_[-np.inf, np.linalg.eigvalsh(H), np.inf]
        phases = np.arctan((edges[:, None]-poles.real)/(-poles.imag))
        mass = np.diff(phases.sum(axis=1))
        assert mass.min() >= 0 and mass.max() <= 2*np.pi+1e-9
        np.testing.assert_allclose(mass.sum(), (N-1)*np.pi)
        print(N, "maximum clean gap mass", mass.max())


def finite_survivals():
    for N in (32, 64, 128, 256):
        _, _, G = drift(N)
        p = svdvals(expm(N**2.5 * G))**2
        print(N, "trace", p.sum(), "largest", p[0])
        assert 0 < p.sum() < .01
        print("fraction in the top two directions", (p[0]+p[1])/p.sum())


if __name__ == "__main__":
    finite_lift()
    check_mass()
    finite_survivals()
