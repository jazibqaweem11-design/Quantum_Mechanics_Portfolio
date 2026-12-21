# Numerical Eigenvalue Problems in Quantum Physics (Python)

A small collection of Python scripts that solve standard quantum-mechanics problems by numerical diagonalization with NumPy and SciPy:

1. Energy spectrum of a 1D tight-binding atomic chain
2. Low-lying energy levels of the quantum harmonic oscillator (finite-difference method)
3. Eigenvalues and eigenvectors of a 3x3 non-Hermitian matrix, exported to CSV

The project shows how a physical Hamiltonian is turned into a matrix and how its spectrum is obtained and checked against analytical results.

## Contents

| File | Description |
|------|-------------|
| `tight_binding_chain.py` | Builds the nearest-neighbour Hamiltonian of an N-atom chain and finds its minimum and maximum energies for two hopping strengths |
| `harmonic_oscillator.py` | Discretizes the 1D Schrodinger equation on a grid and computes the lowest 5 energy levels |
| `eigenvalues.csv` | Eigenvalues of a 3x3 matrix (one complex-conjugate pair and one real eigenvalue) |
| `eigenvectors.csv` | Corresponding eigenvectors |

## Methods

### 1. Tight-binding chain
For N = 50 atoms with hopping energy t, the Hamiltonian is

H = -t (|i><i+1| + |i+1><i|)

which is a symmetric tridiagonal matrix. It is diagonalized with `numpy.linalg.eigvalsh`. The script is run for t = 0.5 and t = 1.5.

Analytical check: for an open chain the energies are E_k = -2t cos(k*pi/(N+1)), so the band edges approach -2t and +2t as N grows (about -1 and +1 for t = 0.5, and about -3 and +3 for t = 1.5).

### 2. Harmonic oscillator
In units hbar = m = omega = 1, the Hamiltonian is H = -1/2 d^2/dx^2 + 1/2 x^2. The second derivative is replaced by a central finite difference on a grid of N = 200 points over a box of length L = 10 (grid spacing dx is printed by the script). This gives a tridiagonal matrix that is solved with `scipy.linalg.eigh_tridiagonal`, selecting only the 5 lowest eigenvalues.

Analytical check: E_n = n + 1/2, i.e. 0.5, 1.5, 2.5, 3.5, 4.5.

### 3. Eigenvalues and eigenvectors in CSV
The 3x3 example matrix is non-Hermitian, so its eigenvalues are not all real: it has a complex-conjugate pair (about 1.572 +/- 1.056i) and one real eigenvalue (about 5.855). Results are saved to `eigenvalues.csv` and `eigenvectors.csv`.

## Requirements

- Python 3.9 or newer
- NumPy
- SciPy

```bash
pip install numpy scipy
```

## Usage

```bash
git clone https://github.com/YOUR-USERNAME/REPO-NAME.git
cd REPO-NAME
python tight_binding_chain.py
python harmonic_oscillator.py
```

## What I learned / skills shown

- Representing quantum Hamiltonians as matrices
- Finite-difference discretization of the Schrodinger equation
- Using efficient eigenvalue solvers for symmetric and tridiagonal matrices
- Validating numerical results against analytical solutions
- Handling complex eigenvalues of non-Hermitian matrices

## Possible extensions

- Plot the wavefunctions and probability densities of the oscillator
- Study convergence of the energies with grid size N and box size L
- Add on-site disorder to the chain (Anderson localization)
- Compare periodic and open boundary conditions

## Author

Qaweem Ahmad Jazib, Physics Educator

## License

MIT
