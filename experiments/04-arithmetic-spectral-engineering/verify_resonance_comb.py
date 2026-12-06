"""Analytic Fejer resonance-comb bound; numerical regression only (not interval arithmetic).
Run: python verify_resonance_comb.py [directory containing archived CSVs]
Units: GHz, ps. Requires numpy; no optimization.
"""
import csv
import sys
from pathlib import Path
import numpy as np
P=np.array([2,3,5,7,11,13,17,19,23,29,31,37],float)
DB=10/np.log(10)

def bound(r,tau,a=25,b=2000,j=0):
    t=np.asarray(tau)*.001; r=np.asarray(r)
    M=int(np.floor(b*t[j]))
    if M<1 or a*t[j]>1: raise ValueError('band must contain all anchor orders 1 through M')
    L=-20*np.log10(1-r)
    return (1+1/M)*np.delete(L,j).sum(),M

def comb(r,tau,a=25,b=2000,j=0):
    U,M=bound(r,tau,a,b,j); t=np.asarray(tau)*.001; r=np.asarray(r)
    m=np.arange(1,M+1); w=2/M*(1-m/(M+1)); f=m/t[j]
    assert abs(w.sum()-1)<1e-12
    A=4*r/(1-r)**2
    R=DB*np.log1p(A*np.sin(np.pi*f[:,None]*t)**2).sum(axis=1)
    # The weighted-average inequality is the analytic theorem; below tests its implementation.
    avg=float(w@R); low=float(R.min())
    assert low<=avg+1e-10 and avg<=U+1e-10
    return U,M,avg,low,float(f[R.argmin()])

if __name__=='__main__':
    for n in (6,8,12):
        r=P[:n]**(-.5);t=10*np.log(P[:n]);print(n,'prime',comb(r,t))
    # Equal/integer-ratio delays: exact recurrence. Single ring: zero bound.
    assert comb([.8],[7])[0]==0
    assert comb([.8,.9],[7,14])[3]<1e-20
    rng=np.random.default_rng(20261206)
    for _ in range(1000):
        n=int(rng.integers(2,13));r=rng.uniform(.01,.98,n);t=rng.uniform(1,39,n)
        comb(r,t)
    print('PASS 1000 stress cases, single ring, integer-ratio recurrence')
    if len(sys.argv)>1:
        count=0
        for name in ['arithmetic_inverse_design_results.csv','arithmetic_inverse_refinement_results.csv']:
            with open(Path(sys.argv[1])/name,newline='') as fh:
                for row in csv.DictReader(fh):
                    n=int(row['N']);r=P[:n]**(-.5);t=np.array([float(row[f'delay_{i+1}_ps']) for i in range(n)])
                    U,M,avg,low,f=comb(r,t)
                    assert abs(t[0]-10*np.log(2))<1e-8 and M==13
                    assert float(row['rejection_lower_dB'])<=low+1e-9
                    if row.get('seed')=='winner':
                        old=float(row['uniform_average_upper_dB']);print(n,'winner: U, M, mean, min, f',U,M,avg,low,f,'uniform improvement',old-U)
                        assert old-U>=1
                    count+=1
        assert count==48
        print('PASS 48 frozen configurations')
