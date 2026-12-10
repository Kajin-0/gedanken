#!/usr/bin/env python3
"""Exact discrete nullspace, smooth dominance and finite witness certificates."""
from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict
import hashlib,json,math

nu={(2,1):1,(1,2):-1,(2,0):-1,(0,2):1,(1,0):1,(0,1):-1}

def marginals(a,b):
    out=defaultdict(int)
    for (x,y),v in nu.items():out[a*x+b*y]+=v
    return dict(out)

def multiply(A,B):
    C=defaultdict(int)
    for (x,y),a in A.items():
        for (u,v),b in B.items():C[x+u,y+v]+=a*b
    return {k:v for k,v in C.items() if v}

def main():
    H=multiply(multiply({(1,0):1,(0,0):-1},{(0,1):1,(0,0):-1}),{(1,0):1,(0,1):-1})
    assert H==nu
    marg={str((a,b)):marginals(a,b) for a,b in [(1,0),(0,1),(1,1)]}
    assert all(all(v==0 for v in row.values()) for row in marg.values())
    # At Fourier point (s,t)=(pi,pi/2), z=-1,w=-i, exact Gaussian-integer arithmetic.
    phase=sum(c*((-1)**x)*((-1j)**y) for (x,y),c in nu.items())
    assert phase==-4
    C=sum(4*(1+x*x)*(1+y*y) for x,y in nu)
    assert C==136
    def p(x,y):return 1/((1+F(x)**2)*(1+F(y)**2)) # pi^2-scaled centered density
    h=lambda x,y:sum(c*p(F(x)-u,F(y)-v) for (u,v),c in nu.items())
    assert p(0,1)==F(1,2) and h(0,1)==-F(2,5)
    assert p(0,1)+2*h(0,1)==-F(3,10)
    N=128;r=F(17,18)
    D=-2+4*sum((2*r**n-r**(3*n))/F(4*n*n-1) for n in range(1,N+1))
    bound=F(6,2*N+1);margin=D-bound
    epsilon=F(1,250)
    noise=3*epsilon*(2-F(2,2*N+1))
    K=24*sum(F(n,4*n*n-1) for n in range(1,N+1))
    assert margin>F(3,100) and K<35
    eta=F(1,200000000)
    # sqrt(2eta)=1/10000 exactly.
    leakage=K/F(10000)
    assert F(1,10000)**2==2*eta and margin-noise-leakage>0
    out={'status':'PASS exact inverse kernel and rational finite-data certificate; no experimental data',
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'signed_kernel':[[x,y,c] for (x,y),c in nu.items()], 'vanishing_marginals':marg,
      'fourier_kernel_at_pi_pi_over2':str(int(phase.real)),
      'smooth_Cauchy_translation_dominance':C,'positive_density_perturbation':str(F(1,272)),
      'pi2_scaled_signed_density_at_alpha_beta_plus1':str(-F(3,10)),
      'N':N,'r':str(r),'tau':'log(18/17) in inverse near-coherence-rate units',
      'D_exact':str(D),'static_bound_exact':str(bound),'margin_exact':str(margin),
      'margin_gt_3_over100':True,'epsilon':str(epsilon),'coherence_error_budget_exact':str(noise),
      'population_leakage_eta':str(eta),'leakage_coefficient_exact':str(K),'leakage_budget_exact':str(leakage),
      'final_gap_exact':str(margin-noise-leakage),
      'diagnostics':{'D_float':float(D),'margin_float':float(margin),'final_gap_float':float(margin-noise-leakage),'max_time_float':N*math.log(18/17)},
      'limits':'Analytic proofs establish all-time nullspace, global density positivity and the universal witness. Exact arithmetic checks the finite instantiated certificate. No independent review or experiment.'}
    Path(__file__).with_name('inverse_quotient_receipt.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':out['status'],'margin':float(margin),'gap_with_both_error_bounds':float(margin-noise-leakage),'max_time':out['diagnostics']['max_time_float']}))

if __name__=='__main__':main()
