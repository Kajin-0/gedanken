import json, numpy as np, scipy
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261209)
rows=[]
for n in [1,2,4,7]:
 for gamma in [.5,2.]:
  for B in [.1,1.,4.]:
   # dense random selfadjoint, port dimension 1 or 2. finite observable almost surely
   d=min(n,1+(n%3==1)); G=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); J=(G+G.conj().T)/(2*np.sqrt(n)); A=np.eye(n,d,dtype=complex)
   x=rng.normal(size=n)+1j*rng.normal(size=n); s=float(rng.uniform(.4,1.)); x=x/np.linalg.norm(x)*s
   c=np.sqrt(B*(B+gamma))/s; target=s*np.sqrt(B/(B+gamma))
   # State X, real memory M, integrated cost, port loss
   def rhs(t,y):
    X=y[:n]; M=y[n].real; z=A.conj().T@X; p=np.vdot(z,z).real
    return np.r_[-1j*J@X-(gamma/2+c*M)*(A@z),c*p,c*c*p,gamma*p]
   y=np.r_[x,0j,0j,0j]; t=0.; err=0.; mx=0.
   for step in range(12):
    end=t+min(50*2**step,1600)
    sol=solve_ivp(rhs,(t,end),y,rtol=2e-9,atol=2e-11,method='DOP853'); assert sol.success
    z=A.conj().T@sol.y[:n]; mx=max(mx,c*np.max(np.linalg.norm(z,axis=0)))
    e=np.sum(abs(sol.y[:n])**2,axis=0)+sol.y[n].real**2+sol.y[n+2].real-s*s
    err=max(err,np.max(abs(e))); y=sol.y[:,-1];t=end
    if np.linalg.norm(y[:n])<1e-5*s: break
   assert abs(y[n].real-target)<2e-6 and y[n+1].real<=B+2e-6 and mx<=np.sqrt(B*(B+gamma))+1e-8
   rows.append(dict(n=n,d=d,gamma=gamma,B=B,t=t,error=float(abs(y[n].real-target)),cost_error=float(abs(y[n+1].real-B)),balance_error=float(err),peak_ratio=float(mx/np.sqrt(B*(B+gamma)))))
print(json.dumps(dict(numpy=np.__version__,scipy=scipy.__version__,cases=len(rows),max_target_error=max(r['error'] for r in rows),max_cost_error=max(r['cost_error'] for r in rows),max_balance_error=max(r['balance_error'] for r in rows),max_peak_ratio=max(r['peak_ratio'] for r in rows),rows=rows),indent=2))
