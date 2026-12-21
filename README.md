# Quantum Mechanics Portfolio

A collection of computational physics simulations, numerical solvers, and interactive projects designed to visualize and explore core principles of quantum mechanics.

## About This Repository
This portfolio bridges analytical quantum theory with numerical computation. Each project focuses on solving quantum systems from first principles—translating wavefunctions, operators, and differential equations into visual, interactive code.

# Numerical Eigenvalue Problems in Quantum Physics (Python)

A small collection of Python scripts that solve standard quantum-mechanics problems by numerical diagonalization with NumPy and SciPy:

1. Energy spectrum of a 1D tight-binding atomic chain
2. Low-lying energy levels of the quantum harmonic oscillator (finite-difference method)
3. Eigenvalues and eigenvectors of a 3×3 non-Hermitian matrix, exported to CSV

The project shows how a physical Hamiltonian is turned into a matrix and how its spectrum is obtained and checked against analytical results.

## Contents

| File | Description |
|------|-------------|
| `tight_binding_chain.py` | Builds the nearest-neighbour Hamiltonian of an $N$-atom chain and finds its minimum and maximum energies for two hopping strengths |
| `harmonic_oscillator.py` | Discretizes the 1D Schrödinger equation on a grid and computes the lowest 5 energy levels |
| `eigenvalues.csv` | Eigenvalues of a 3×3 matrix (one complex-conjugate pair and one real eigenvalue) |
| `eigenvectors.csv` | Corresponding eigenvectors |

## Methods

### 1. Tight-binding chain
For $N = 50$ atoms with hopping energy $t$, the Hamiltonian is

$$H = -t \sum_{i} \left( |i\rangle\langle i+1| + |i+1\rangle\langle i| \right)$$

which is a symmetric tridiagonal matrix. It is diagonalized with `numpy.linalg.eigvalsh`. The script is run for $t = 0.5$ and $t = 1.5$.

**Analytical check:** For an open chain, the energies are $E_k = -2t \cos\left(\frac{k\pi}{N+1}\right)$, so the band edges approach $-2t$ and $+2t$ as $N$ grows (about $-1$ and $+1$ for $t = 0.5$, and about $-3$ and $+3$ for $t = 1.5$).

### 2. Harmonic oscillator
In units $\hbar = m = \omega = 1$, the Hamiltonian is

$$H = -\frac{1}{2}\frac{d^2}{dx^2} + \frac{1}{2}x^2$$

The second derivative is replaced by a central finite difference on a grid of $N = 200$ points over a box of length $L = 10$ (grid spacing `dx` is printed by the script). This gives a tridiagonal matrix that is solved with `scipy.linalg.eigh_tridiagonal`, selecting only the 5 lowest eigenvalues.

**Analytical check:** $E_n = n + \frac{1}{2}$, i.e., `0.5, 1.5, 2.5, 3.5, 4.5`.

### 3. Eigenvalues and eigenvectors in CSV
The 3×3 example matrix is non-Hermitian, so its eigenvalues are not all real: it has a complex-conjugate pair (about $1.572 \pm 1.056i$) and one real eigenvalue (about $5.855$). Results are saved to `eigenvalues.csv` and `eigenvectors.csv`.

## Requirements

- Python 3.9 or newer
- NumPy
- SciPy

```bash
pip install numpy scipy
