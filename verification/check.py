"""Direct worst-survival check on the full one-particle propagator."""
from math import sqrt
import numpy as np
from scipy.linalg import expm,svdvals

def traps(N,m):
    a=round((3-sqrt(5))*N/2)
    M=int(N**(1/m))
    while (M+1)**m<=N:
        M+=1
    while M**m>N:
        M-=1
    return np.array([a]+[a+M**s for s in range(m-1)])

def drift(N,m,sites):
    H=np.diag(np.ones(N-2),1)
    P=np.zeros(N-1)
    P[sites-1]=1
    return -1j*(H+H.T)-N**(-1+1/m)*np.diag(P)

for N in [40,72,96]:
    for m in [2,3,4]:
        sites=traps(N,m)
        G=drift(N,m,sites)
        scale=N**(2+1/m)
        values=[svdvals(expm((r*scale)*G))[0]**2 for r in [.01,1.]]
        print('N',N,'sinks',sites,'survival',values)
        assert .8<values[0]<=1.0000001 and 0<=values[1]<.01
    # Mirror positions both fall on exact nodes of the fourth sine.
    G=drift(N,2,np.array([N//4,3*N//4]))
    v=np.sqrt(2/N)*np.sin(4*np.pi*np.arange(1,N)/N)
    assert np.linalg.norm(G@v+2j*np.cos(4*np.pi/N)*v)<1e-12

for N in (144,512,2048,8192,75025):
    for m in (2,3,4):
        j=np.arange(1,N//2+1)
        waves=np.sin(np.pi*np.outer(j,traps(N,m))/N)
        ratio=np.max(abs(waves),axis=1)/np.maximum(1/j,N**(-1/m))
        assert np.min(ratio)>.005
print('Sine weights and dark-mode control verified.')
