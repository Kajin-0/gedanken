import math, itertools, sys
from fractions import Fraction
from collections import Counter
from datetime import datetime, timezone
from math import comb
import mpmath as mp
mp.mp.dps=60
print('Python',sys.version.split()[0],'mpmath',mp.__version__,'start',datetime.now(timezone.utc).isoformat())
B=1/(mp.mpf('8.617333262145e-5')*1687)
# The shared 1000-state reference is exactly uniform.
A=Counter(((-1 if i==0 else 1 if i==1 else 0),int(i<2)) for i in range(1000))
D=Counter(((-1 if i==0 else 1 if i==1 else 0),int(2<=i<4)) for i in range(1000))
def marginal(tab,k):
    out=Counter()
    for key,v in tab.items():out[key[k]]+=v
    return out
assert marginal(A,0)==marginal(D,0) and marginal(A,1)==marginal(D,1)
for tab in (A,D):
    ec=sum(Fraction(k[0]*v,1000) for k,v in tab.items())
    ej=sum(Fraction(k[1]*v,1000) for k,v in tab.items())
    ecj=sum(Fraction(k[0]*k[1]*v,1000) for k,v in tab.items())
    assert ec==0 and ej==Fraction(1,500) and ecj==ec*ej
print('exact_label_counts',sorted(A.items()),sorted(D.items()))
def rows(p,c,d,aligned):
    if aligned:return [(-c,-d*(1-2*p),p),(c,-d*(1-2*p),p),(0,2*p*d,1-2*p)]
    return [(-c,2*p*d,p),(c,2*p*d,p),(0,-d*(1-2*p),2*p),(0,2*p*d,1-4*p)]
def mgf(tab,u,v):return sum(w*mp.exp(-B*(u*c+v*d)) for c,d,w in tab)
def correction(tab):return -mp.log(mgf(tab,1,1)/mgf(tab,1,0))/B
def rho(p,c,d):return 1/mp.sqrt(1+(d/c)**2*(1-2*p))
f=lambda x:mp.nstr(x,15)
p=mp.mpf('.001'); d=mp.mpf('.008')
for c in map(mp.mpf,['.020','2']):
    a,b=rows(p,c,d,True),rows(p,c,d,False)
    ga,gb=correction(a),correction(b)
    za=1-2*p+2*p*mp.cosh(B*c)*mp.exp(B*d)
    zb=1-4*p+2*p*mp.cosh(B*c)+2*p*mp.exp(B*d)
    gap=mp.log(za/zb)/B
    assert abs(gap-(gb-ga))<mp.mpf('1e-50')
    if c==2:
        assert gap*1000>mp.mpf('5.5') and rho(p,c,d)>mp.mpf('.99999')
    print('c',f(c),'gA_meV',f(1000*ga),'gB_meV',f(1000*gb),'gap_meV',f(1000*gap),'rho',f(rho(p,c,d)))
    for tab in (a,b):
        # Relative variance of global exponential weights: log(1+CV^2)/N
        r=mp.log(mgf(tab,2,2)/mgf(tab,1,1)**2)
        print('global_weight_log_second_moment_ratio_per_site',f(r),'log10_1plus_CV2_N1024',f(1024*r/mp.log(10)))
# Exhaustive compressed local product law comparison (all sequences).
keys=sorted(A.keys()|D.keys()); count=0
for n in range(1,5):
    overlap=0
    for seq in itertools.product(keys,repeat=n):
        overlap+=min(math.prod(A[x] for x in seq),math.prod(D[x] for x in seq));count+=1
    assert Fraction(overlap,1000**n)==Fraction(996,1000)**n
print('Bayes product sequence comparisons',count,'5pct_single_site_count',math.ceil(math.log(.1)/math.log(.996)))
print('Bayes_N1024_one_snapshot',f(mp.mpf('.5')*mp.mpf('.996')**1024))
checks=0; worst=mp.mpf(0); max_small=mp.mpf(0)
for p,c,d in itertools.product(map(mp.mpf,['.001','.01','.1','.25']),map(mp.mpf,['.02','.1','.5','2']),map(mp.mpf,['.008','.03'])):
    for aligned in (True,False):
        tab=rows(p,c,d,aligned)
        # comparison to D-only correction, exact from finite sums
        dd=-mp.log(mgf(tab,0,1))/B
        err=abs(correction(tab)-dd)
        bound1=B*2*c*d/4
        bound2=B*mp.exp(B*(2*c+d))*mp.sqrt(2*p*c*c*2*p*(1-2*p)*d*d)
        for bound in (bound1,bound2):
            worst=max(worst,err-bound);checks+=1
            assert err<=bound+mp.mpf('1e-12')
        if c==mp.mpf('.02') and d==mp.mpf('.008'):max_small=max(max_small,1000*err)
print('mixed_bound_comparisons',checks,'max_positive_violation_eV',f(worst),'max_small_cap_error_meV',f(max_small))
print('all frozen checks passed','end',datetime.now(timezone.utc).isoformat())
