"""Experiment 04 frozen-design audit. Python 3.13.5, numpy 2.3.5,
scipy 1.17.0, pandas 2.2.3 (archive mode only). GHz, ps.
Run: python verify_frozen_filters.py [checkpoint.zip]
No optimizer; analytic enclosures evaluated in floating point.
"""
import sys, hashlib, zipfile, tempfile, importlib.util
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.special import spence

P=np.array([2,3,5,7,11,13,17,19,23,29,31,37],float)
DB=10/np.log(10)
FROZEN={
6:[6.931471805599453,8.36302654197036,17.820888302310635,21.250189166230584,23.08445221904735,25.649493574615366],
8:[6.931471805599453,10.208154235612666,16.33277263975751,21.158762066918346,21.588707938462058,26.18113554135703,29.030650822628854,29.444389791664403],
12:[6.931471805599453,11.000922425706626,16.10585786671344,19.44007688129538,23.943724803420803,25.648566699410953,28.262529188088536,29.45072817957735,31.418895679083477,33.69438214920711,34.3466616679049,36.10917912644224]}
OLD={6:18.746238496916718,8:24.5018818678821,12:31.895224692228144}

def verify(x):
    x=np.array(x,float); n=len(x); t=x*.001; r=P[:n]**(-.5); A=4*r/(1-r)**2
    base=10*np.log(P[:n]); target=10*np.log10(2)
    def loss(f,y):return DB*np.log1p(A*np.sin(np.pi*np.asarray(f)[...,None]*y*.001)**2).sum(axis=-1)
    def width(y):return 2*brentq(lambda f:loss(f,y)-target,0,25)
    fw=width(x); ref=width(base)
    assert abs(x.sum()-base.sum())<1e-6 and abs(x[0]-base[0])<1e-8 and abs(x[-1]-base[-1])<1e-8
    assert np.diff(x).min()>=.1-1e-7 and .98-1e-8<=fw/ref<=1.02+1e-8
    # Fourier-series absolute second-derivative bound. Interpolation error <= M h^2/8.
    M=2*DB*np.pi**2*np.sum(A*t*t)
    def enclosure(a,b):
        q=np.linspace(a,b,int(np.ceil((b-a)/.01))+1); y=loss(q,x); v=y.min()
        return (float(v-M*(q[1]-q[0])**2/8),float(v))
    g=np.sum(t*r/(1-r)); mean=-20*np.log10(1-r).sum()
    c06=mean+2*DB/(np.pi*1975)*np.sum(spence(1-r)/t)
    return enclosure(25,2000),enclosure(2000,3000),fw,g*1000,c06,20*np.pi**2/np.log(10)*g/(1/25-1/2000)

if __name__=='__main__':
    for n,x in FROZEN.items():
        band,hold,fw,g,c06,bd=verify(x)
        assert abs(band[0]-OLD[n])<.02
        print(n,'R_min enclosure',band,'holdout',hold,'FWHM GHz',fw,'excess delay ps',g,'C06 dB',c06,'Bode dB',bd)
    if len(sys.argv)>1:
        import pandas as pd
        with zipfile.ZipFile(sys.argv[1]) as z, tempfile.TemporaryDirectory() as tmp:
            hashes=[line.split() for line in z.read('SHA256SUMS').decode().splitlines()]
            assert len(hashes)==19 and all(hashlib.sha256(z.read(name)).hexdigest()==sha for sha,name in hashes)
            path=Path(tmp); name='arithmetic_rejection_bounds.py'; (path/name).write_bytes(z.read(name))
            spec=importlib.util.spec_from_file_location('original_bounds',path/name); old=importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
            counts=[0,0]; discrepancy=0.
            for j,name in enumerate(['arithmetic_inverse_design_results.csv','arithmetic_inverse_refinement_results.csv']):
                with z.open(name) as fh:d=pd.read_csv(fh)
                for _,row in d.iterrows():
                    n=int(row.N);x=row[[f'delay_{i+1}_ps' for i in range(n)]].to_numpy(float)
                    band,hold,fw,*_=verify(x)
                    assert abs(fw-row.FWHM_GHz)<1e-8
                    assert band[0]<=row.rejection_upper_dB+1e-7 and band[1]>=row.rejection_lower_dB-1e-7
                    assert hold[1]>=row.holdout_rejection_lower_dB-1e-7
                    if j==1:
                        r=P[:n]**(-.5);old.A=4*r/(1-r)**2;old.W=4*np.log1p(old.A)
                        lo,hi,_,_=old.certify(x*.001,25,2000,.01)
                        discrepancy=max(discrepancy,abs(-hi-row.rejection_lower_dB),abs(-lo-row.rejection_upper_dB))
                    counts[j]+=1
            assert counts==[42,6] and discrepancy<.02
            print('PASS: 19 hashes,',sum(counts),'designs, 6 original enclosures, maximum replay discrepancy',discrepancy)
