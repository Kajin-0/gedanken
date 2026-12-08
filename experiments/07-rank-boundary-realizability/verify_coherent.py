"""Checks of coherent-to-Poisson Gram example and product-to-Fock embedding.
No general SDP or channel optimization; proof load-bearing.
"""
import platform
import numpy as np
import scipy
from scipy.stats import binom, poisson
import sympy as s
H=s.Matrix([[1,s.I],[-s.I,1]])
assert H.det()==0 and H.trace()==2
assert (H-s.eye(2)).eigenvals()=={-1:1,1:1}
assert s.re(H)==s.eye(2)
print('exact Gram example: H rank',H.rank(),'H-I eigenvalues -1,+1; real part I')
print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__,'SymPy',s.__version__)
# For normalized product xi, one excitation mode is identical at each k.
# Overlap with coherent vector = Bhattacharyya affinity of Bin and Pois.
# Test trace norm via 1 - affinity^2 <= 2 TV, with TV <= 2 a^4/N.
maxratio=0.; count=0
for N in (2,8,32,128,512,2048):
    for a in np.linspace(0,2,31):
        mu=a*a; k=np.arange(N+1); p=mu/(N+mu)
        b=binom.pmf(k,N,p); q=poisson.pmf(k,mu)
        tv=.5*(np.abs(b-q).sum()+poisson.sf(N,mu))
        aff=np.sqrt(b*q).sum(); dist=np.sqrt(max(0,1-aff**2))
        assert tv<=2*mu*mu/N+1e-12
        assert dist*dist<=2*tv+1e-12
        if mu>0: maxratio=max(maxratio,tv/(2*mu*mu/N))
        count+=1
print('binomial/coherent embedding comparisons',count,'max TV / bound',format(maxratio,'.9g'))
print('PASS')
