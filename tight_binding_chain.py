import numpy as np 
N,t1=50, 0.5
H_1= -t1*(np.eye(N, k=1) + np.eye(N, k=-1))
E_1=np.linalg.eigvalsh(H_1)
print(E_1.min(), E_1.max())

N,t2=50, 1.5
H_2= -t2*(np.eye(N, k=1) + np.eye(N, k=-1))
E_2=np.linalg.eigvalsh(H_2)
print(E_2.min(), E_2.max())
