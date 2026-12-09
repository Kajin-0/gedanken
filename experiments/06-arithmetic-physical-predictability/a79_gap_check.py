import numpy as np, json
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.special import roots_legendre
W=10.; gamma=2.; f=2*np.arctan(W)/np.pi
rows=[]
# discrete pure point reference with weights 2^-j/2 at +/-1/j, tail weight exactly accounted for by truncation tolerance
j=np.arange(1,61,dtype=float); E=np.r_[1/j,-1/j]; weights=np.tile(2.**(-j)/2,2)
# continuum Gaussian quadrature for spectral integrals (NOT long-time trajectory simulation)
g,w=roots_legendre(256); Ec=W*g; wc=W*w
for e in [.25,.125,.0625,.03125,.015625]:
    rr=[]
    for label,H,mu in [('purepoint',E,weights),('continuum',Ec,wc)]:
        a=np.sum(mu/(1+H*H)); v=np.sqrt((1-e*e)/a)*np.sqrt(mu)
        x=np.r_[e,1j*v/(1-1j*H)]; z=x[0]; X=x[1:]
        deriv=np.r_[-z-1j*e*np.vdot(v,X),-1j*e*v*z-1j*e*e*H*X]
        assert np.linalg.norm(deriv+e*e*x)<1e-12
        assert abs(np.linalg.norm(x)-1)<1e-12
        R=1/(2+e*e*np.sum(v*v/(1+1j*e*e*H)))
        delta_bound=np.sqrt(max(0,1-2*R.real))
        rr.append(dict(label=label,eigen_res=float(np.linalg.norm(deriv+e*e*x)),norm_err=float(abs(np.linalg.norm(x)-1)),delta_r_bound=float(delta_bound)))
    a=(1-e*e)/f
    root=brentq(lambda m:2*m*m+a*(np.sqrt(f)-m)**2-1,.55,1/np.sqrt(2))
    peak=np.sqrt(1-a*f/(1+a))
    assert root<.68 and peak<.75
    rows.append(dict(epsilon=e,models=rr,quadratic_upper=float(root),peak_only_upper=float(peak),delta_pair_upper=float(sum(r['delta_r_bound'] for r in rr))))
print(json.dumps(dict(f=f,rows=rows,limit_quadratic_upper=brentq(lambda m:2*m*m+(np.sqrt(f)-m)**2/f-1,.55,1/np.sqrt(2)),limit_peak_upper=np.sqrt(1-f/(1+f))),indent=2))
