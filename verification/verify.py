#!/usr/bin/env python3
"""Finite scientific and optional source-structure checks for weighted QAOA.

Run from any directory. Requires NumPy; does not require a quantum SDK.
The finite checks are corroboration of, not substitutes for, the proofs.
"""
import argparse
import math
import re
from pathlib import Path
from urllib.parse import unquote

import numpy as np


I2 = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2.0)
TOL = 2e-10


def tensor_ops(n, sites):
    """Computational basis bit 0 is the rightmost tensor factor."""
    a = np.array([[1.0]])
    for i in reversed(range(n)):
        a = np.kron(a, sites.get(i, I2))
    return a


def plus_density(n):
    d = 1 << n
    return np.ones((d, d), dtype=complex) / d


def z_signs(n):
    basis = np.arange(1 << n)[:, None]
    return 1 - 2 * ((basis >> np.arange(n)) & 1)


def cost_energies(n, edges):
    z = z_signs(n)
    return sum(w * z[:, i] * z[:, j] for i, j, w in edges)


def gaussian_cost_factors(energies, sigma):
    # E_gamma exp[-i gamma(E_z-E_z')] with gamma ~ N(0,sigma^2).
    delta = energies[:, None] - energies[None, :]
    return np.exp(-0.5 * sigma**2 * delta**2)


def exact_ensemble_step(rho, cost_factors, walsh, mixer_keep):
    """Average the full density matrix without sampling the angles.

    Uniform beta on [-pi,pi] exactly dephases distinct total-X eigenspaces.
    """
    after_cost = rho * cost_factors
    in_x = walsh @ after_cost @ walsh
    return walsh @ (in_x * mixer_keep) @ walsh


def pair_operators(n, i, j):
    return [tensor_ops(n, {i: p, j: p}) for p in (X, Y, Z)]


def expect(rho, a):
    # trace(rho @ a), without the cubic matrix multiplication
    return float(np.einsum("ij,ji->", rho, a).real)


def singlet_projector(n, i, j):
    a = sum(pair_operators(n, i, j))
    return (np.eye(1 << n) - a) / 4


def recurrence(w1, w2, sigma, distribution="gaussian"):
    if distribution == "uniform":
        u, v = np.sinc(2 * (w1-w2)), np.sinc(2 * (w1+w2))
    else:
        u = np.exp(-2 * sigma**2 * (w1 - w2)**2)
        v = np.exp(-2 * sigma**2 * (w1 + w2)**2)
    a, b = (u + v) / 2, (u - v) / 2
    return np.array([[a, b], [b / 2, (a + 1) / 2]])


def check_full_recurrence(n, edges, siblings, sigma, layers, check_star_energy, distribution="gaussian"):
    """Compare all selected sibling reduced correlations to independent 2x2 recurrences."""
    hc = cost_energies(n, edges)
    walsh = tensor_ops(n, dict.fromkeys(range(n), H))
    mx = z_signs(n).sum(axis=1)
    mixer_keep = mx[:, None] == mx[None, :]
    factors = (np.sinc(hc[:, None] - hc[None, :]) if distribution == "uniform"
               else gaussian_cost_factors(hc, sigma))
    rho = plus_density(n)
    pairs = [(pair_operators(n, i, j), recurrence(wi, wj, sigma, distribution),
              np.array([1.0, 0.0]), (wi, wj))
             for (i, j, wi, wj) in siblings]
    max_err = max_energy_err = 0.0
    max_bound_violation = 0.0
    for layer in range(layers + 1):
        yy = []
        for ops, _, xy, (wi, wj) in pairs:
            measured = np.array([expect(rho, a) for a in ops])
            predicted = np.array([xy[0], xy[1], xy[1]])
            max_err = max(max_err, float(np.max(np.abs(measured - predicted))))
            singlet = (1 - sum(measured)) / 4
            u = (np.sinc(2 * (wi - wj)) if distribution == "uniform"
                 else math.exp(-2 * sigma**2 * (wi - wj)**2))
            eta = (1 - u) / 2
            max_bound_violation = max(max_bound_violation, singlet -
                                      (1 - (1 - eta)**layer))
            # Independent sharper bounds on s=x+2y used by the analysis.
            s = xy[0] + 2 * xy[1]
            assert (1 - 2 * eta)**layer - TOL <= s <= (1 - eta)**layer + TOL
            yy.append(wi * wj * xy[1])
        if check_star_energy:
            baseline = sum(w**2 for _, _, w in edges)
            diag = rho.diagonal().real
            true_energy = np.dot(diag, hc)
            true_second = np.dot(diag, hc**2)
            max_energy_err = max(max_energy_err, abs(true_energy),
                                 abs(true_second - (baseline + 2 * sum(yy))))
        assert abs(np.trace(rho) - 1) < TOL
        assert np.max(np.abs(rho - rho.conj().T)) < TOL
        if layer != layers:
            rho = exact_ensemble_step(rho, factors, walsh, mixer_keep)
            for k, (ops, t, xy, weights) in enumerate(pairs):
                pairs[k] = (ops, t, t @ xy, weights)
    assert max_err < TOL and max_bound_violation < TOL
    if check_star_energy:
        assert max_energy_err < TOL
    assert np.linalg.eigvalsh(rho).min() > -TOL
    print(f"Full density, {distribution}, n={n}, layers={layers}: pair max error {max_err:.3g}, "
          f"singlet-bound violation {max_bound_violation:.3g}, "
          f"energy error {max_energy_err:.3g}")


def check_adjoint_singlet():
    """Check fixed-pair adjoint identity for Gaussian AND discrete symmetric angles."""
    n = 5
    w1, w2 = 1.10, 1.17
    hc = cost_energies(n, [(0, 1, w1), (0, 2, w2), (0, 3, 1.6), (0, 4, 1.9)])
    p = singlet_projector(n, 1, 2)
    q = (tensor_ops(n, {1: I2, 2: I2}) +
         tensor_ops(n, {1: X, 2: X}) +
         tensor_ops(n, {1: Y, 2: Y}) -
         tensor_ops(n, {1: Z, 2: Z})) / 4  # |T_0><T_0|
    walsh = tensor_ops(n, dict.fromkeys(range(n), H))
    mx = z_signs(n).sum(axis=1)
    mask = mx[:, None] == mx[None, :]
    # Mixer leaves the singlet invariant exactly.
    assert np.max(np.abs(walsh @ ((walsh @ p @ walsh) * mask) @ walsh - p)) < TOL
    delta = w1 - w2
    g = .7
    ediff = hc[:, None] - hc[None, :]
    for factors, eta in [
        (gaussian_cost_factors(hc, g), (1 - np.exp(-2 * g**2 * delta**2)) / 2),
        (np.cos(g * ediff), np.sin(g * delta)**2),
    ]:
        assert np.max(np.abs(p * factors - ((1 - eta) * p + eta * q))) < TOL
        assert eta <= g**2 * delta**2 + TOL
    print("Adjoint singlet identity: Gaussian and symmetric two-point distributions.")


def independent_pauli_round(rho, paulis):
    # Exactly integrates independently uniform angle around each involution.
    for p in paulis:
        rho = (rho + p @ rho @ p) / 2
    return rho


def check_twirl(n, edges, rng):
    """Group-average projection on commutant span{I,X^{⊗n}} for connected graph."""
    d = 1 << n
    # Enumerate Pauli masks using symplectic commutation exactly. Each X_i
    # forbids a Z mask at i; each ZZ_ij requires equal X mask bits at i,j.
    survivors = [(xmask, zmask) for xmask in range(d) for zmask in range(d)
                 if all((zmask >> i) & 1 == 0 for i in range(n))
                 and all(((xmask >> i) ^ (xmask >> j)) & 1 == 0
                         for i, j, _ in edges)]
    assert survivors == [(0, 0), (d - 1, 0)]
    global_x = tensor_ops(n, dict.fromkeys(range(n), X))
    paulis = [tensor_ops(n, {i: X}) for i in range(n)]
    paulis += [tensor_ops(n, {i: Z, j: Z}) for i, j, _ in edges]
    dense = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    mixed = dense @ dense.conj().T
    mixed /= np.trace(mixed)
    for rho in (mixed, plus_density(n)):
        expected = (np.trace(rho) * np.eye(d) + expect(rho, global_x) * global_x) / d
        exact = independent_pauli_round(rho, paulis)
        shuffled = independent_pauli_round(rho, [paulis[i] for i in rng.permutation(len(paulis))])
        assert np.max(np.abs(exact - expected)) < TOL
        assert np.max(np.abs(shuffled - expected)) < TOL
    # Check the Pauli-basis joint singlet count on two disjoint pairs of leaves.
    # This use of n=5 graph has center 0; no singlet projector includes center.
    if n == 5:
        p1, p2 = singlet_projector(n, 1, 2), singlet_projector(n, 3, 4)
        haar = (np.eye(d) + global_x) / d
        joint = [expect(haar, (np.eye(d)-p1) @ (np.eye(d)-p2)),
                 expect(haar, p1 @ (np.eye(d)-p2) + (np.eye(d)-p1) @ p2),
                 expect(haar, p1 @ p2)]
        assert np.max(np.abs(np.array(joint) - np.array([9, 6, 1]) / 16)) < TOL
    print(f"Independent-generator twirl: n={n}, both inputs and shuffled order.")


def check_slow_rate():
    sigma = .4
    target_rate = 4 * sigma**2 / 3
    errors, relaxation = [], []
    for delta in (.01, .002, .0004):
        w1, w2 = 1.4 - delta / 2, 1.4 + delta / 2
        t = recurrence(w1, w2, sigma)
        eigs = np.linalg.eigvals(t)
        slow = max(eigs)
        actual = (1 - slow) / delta**2
        errors.append(abs(actual - target_rate))
        length = round(1.3 / delta**2)
        predicted = math.exp(-target_rate * length * delta**2)
        measured = np.array([1, 2]) @ np.linalg.matrix_power(t, length) @ np.array([1, 0])
        relaxation.append(abs(measured - predicted))
    assert max(errors) < 1e-5 and relaxation[-1] < 2e-7
    print("Slow-rate errors:", [f"{e:.3g}" for e in errors],
          "crossover errors:", [f"{e:.3g}" for e in relaxation])


def check_spacing(rng):
    """Finite Monte Carlo smoke test (fixed seed), not a proof of the exact law."""
    for m in (6, 24, 100):
        reps = 20000
        gaps = np.diff(np.sort(rng.random((reps, m)), axis=1), axis=1).min(axis=1)
        t = (1 - .5 ** (1 / m)) / (m - 1)
        empirical = float(np.mean(gaps > t))
        exact = (1 - (m - 1) * t) ** m
        assert abs(empirical - exact) < .015
        print(f"Closest-gap survival at median, m={m}: {empirical:.4f}, exact {exact:.4f}")


def energy_quadrature(length, sigma, order=80):
    """Deterministic product Gauss-Legendre finite integral.

    Integrate E_{w,z~U[1,2]}[w*z*y_L(w,z)] by symmetry, using
    t=sqrt(L)*(z-w). Return sqrt(L)*the averaged kernel, truncated when
    delta*sqrt(L)>14/sigma where Gaussian tails are numerically immaterial.
    """
    nodes, weights = np.polynomial.legendre.leggauss(order)
    t_max = min(math.sqrt(length), 14 / sigma)
    t = (nodes + 1) * (t_max / 2)
    dt = weights * (t_max / 2)
    delta = t[:, None] / math.sqrt(length)
    base = 1 + (nodes[None, :] + 1) * ((1 - delta) / 2)
    dw = weights[None, :] * ((1 - delta) / 2)
    high = base + delta
    u = np.exp(-2 * sigma**2 * delta**2)
    v = np.exp(-2 * sigma**2 * (base + high)**2)
    a, b = (u + v) / 2, (u - v) / 2
    # Similarity diag(1,sqrt(2)) T diag(1,1/sqrt(2)) is symmetric.
    mat = np.empty((*a.shape, 2, 2))
    mat[..., 0, 0], mat[..., 1, 1] = a, (a + 1) / 2
    mat[..., 0, 1] = mat[..., 1, 0] = b / np.sqrt(2)
    eigval, eigvec = np.linalg.eigh(mat)
    y = np.sum(eigvec[..., 1, :] * eigvec[..., 0, :] * eigval**length,
               axis=-1) / np.sqrt(2)
    return float(2 * np.sum(dt[:, None] * dw * base * high * y))


def check_energy_asymptotic():
    # Target is the annealed normalized excess (large m, large L).
    # The factor (m-1)/m converts the pair-kernel to finite-m excess/m^2.
    sigma = .6
    target = 7 * math.sqrt(3 * math.pi) / (18 * sigma)
    vals = [energy_quadrature(l, sigma) for l in (100, 10000, 1000000)]
    doubled = energy_quadrature(1000000, sigma, 160)
    assert abs(vals[-1] - doubled) < 2e-8
    assert abs(vals[-1] / target - 1) < .003
    assert abs(vals[-1] - target) < abs(vals[0] - target)
    print("Scaled annealed pair kernel:", [f"{x:.6f}" for x in vals],
          f"asymptotic target {target:.6f}")


def check_structure():
    """Source-path checks; hosted mathematical rendering is a separate requirement."""
    root = Path(__file__).resolve().parents[1]
    for required in ("README.md", "llms.txt", "science", "learning", "references",
                     "verification/README.md", "verification/verify.py"):
        assert (root / required).exists(), f"missing expected path {required}"
    paths = sorted(root.rglob("*.md"))
    # Local Markdown links with no space (and optional fragment).
    link = re.compile(r"(?<!!)\[[^\]\n]+\]\((<?[^\s)]+>?)\)")
    checked = 0
    for file in paths:
        content = file.read_text(encoding="utf-8")
        for match in link.finditer(content):
            url = match.group(1).strip("<>")
            if re.match(r"[a-z][a-z0-9+.-]*:", url, re.I) or url.startswith("//"):
                continue
            target = unquote(url.split("#", 1)[0])
            if not target:
                continue
            assert (file.parent / target).exists(), f"bad local link {file.relative_to(root)}: {url}"
            checked += 1
    # Identify a conventional milestone document without requiring its title case.
    milestone_files = [p for p in (root / "learning").glob("*.md")
                       if "milestone" in p.name.lower()]
    if milestone_files:
        text = milestone_files[0].read_text(encoding="utf-8")
        heading = re.findall(r"^#{1,6}\s+(?:Milestone\s+)?M?(\d{1,2})[. :\-–—]", text, re.M | re.I)
        rows = re.findall(r"^\|\s*(?:\*\*)?(?:Milestone\s+)?(\d{1,2})(?:\*\*)?\s*\|", text,
                          re.M | re.I)
        numbers = heading or rows
        if numbers:
            assert sorted(map(int, numbers)) == list(range(1, 31)), "expected exactly milestones 1–30"
        else:
            raise AssertionError("milestone document found but numeric entries not recognized")
    print(f"Structure: {len(paths)} Markdown files; {checked} local links checked.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--structure", action="store_true",
                        help="Also check source layout and local Markdown links.")
    parser.add_argument("--extended", action="store_true",
                        help="Also run fixed-seed spacing and energy-integral checks.")
    args = parser.parse_args()
    rng = np.random.default_rng(163)
    weights = [1.06, 1.08, 1.37, 1.81]
    star = [(0, j + 1, w) for j, w in enumerate(weights)]
    star_pairs = [(i + 1, j + 1, wi, wj) for i, wi in enumerate(weights)
                  for j, wj in enumerate(weights) if i < j]
    check_full_recurrence(5, star, star_pairs, sigma=.4, layers=100, check_star_energy=True)
    backbone = [(0, 1, .95), (0, 2, 1.2), (0, 3, 1.201),
                (1, 4, 1.5), (1, 5, 1.76)]
    check_full_recurrence(6, backbone, [(2, 3, 1.2, 1.201), (4, 5, 1.5, 1.76)],
                          sigma=.65, layers=50, check_star_energy=False)
    uniform_weights = [1.20, 1.28, 1.305]
    uniform_star = [(0, j + 1, w) for j, w in enumerate(uniform_weights)]
    uniform_pairs = [(i + 1, j + 1, wi, wj) for i, wi in enumerate(uniform_weights)
                     for j, wj in enumerate(uniform_weights) if i < j]
    check_full_recurrence(4, uniform_star, uniform_pairs, sigma=math.pi / math.sqrt(3),
                          layers=60, check_star_energy=True, distribution="uniform")
    check_adjoint_singlet()
    check_twirl(5, star, rng)
    check_twirl(6, backbone, rng)
    check_slow_rate()
    if args.extended:
        check_spacing(rng)
        check_energy_asymptotic()
    if args.structure:
        check_structure()
    print("All selected checks passed.")


if __name__ == "__main__":
    main()
