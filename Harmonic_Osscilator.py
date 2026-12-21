import numpy as np
from scipy.linalg import eigh_tridiagonal 
N,L=200,10
x=np.linspace(-L/2,L/2,N); dx=x[1]-x[0]
V=0.5*x**2
E,psi=eigh_tridiagonal(1/dx**2 +V, -0.5/dx**2*np.ones(N-1), select='i', select_range=(0,4))
print(E)
print(dx)
