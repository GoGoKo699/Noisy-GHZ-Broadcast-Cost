"""Finite checks of coherence contraction, including noncommuting blocks."""
from math import log2
import numpy as np

def entropy(v):
    return -sum(x*log2(x) for x in v if x>1e-14)

def coherence(a):
    return entropy(a.diagonal().real)-entropy(np.linalg.eigvalsh(a))

def bound(c,p):
    lo,hi=0,.5
    for _ in range(64):
        q=(lo+hi)/2
        if entropy([q,1-q])<1-c:
            lo=q
        else:
            hi=q
    z=p+(1-2*p)*q
    return 1-entropy([z,1-z])

rng=np.random.default_rng(402)
for n in range(1,5):
    D=2**n
    for p in (.01,.1,.41):
        factor=np.array([[(1-2*p)**((i^j).bit_count()) for i in range(D)] for j in range(D)])
        for r in (1,3,D):
            v=rng.normal(size=(D,r))+1j*rng.normal(size=(D,r))
            a=v@v.conj().T
            a/=a.trace()
            assert coherence(a*factor)/n <= bound(coherence(a)/n,p)+1e-10
        a=np.array([[.5,.39],[.39,.5]])
        x=np.array([[1.]])
        for _ in range(n):
            x=np.kron(x,a)
        assert abs(coherence(x*factor)/n-bound(coherence(x)/n,p)) < 1e-10
print(bound(.5,.1))
print('PASS')
