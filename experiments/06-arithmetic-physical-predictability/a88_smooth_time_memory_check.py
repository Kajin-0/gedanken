import numpy as np, scipy, json
from scipy.integrate import solve_ivp,quad
H=np.diag([-1.,1.,-2.,2.]); a=np.ones(4)/2; C=np.array([.25,.25,-1.,-1.]); beta=-5/8;k0=.5;phi=np.pi
def env(s):return k0*np.sin(np.pi*s)**8
I=quad(lambda s:env(s)**2/(1-beta*env(s)**2)**3,0,1)[0];J=quad(lambda s:env(s)**2,0,1)[0];tau=phi/(beta**2*I)
def run(d,rtol=2e-9):
 T=tau/d**2;B=T*J;res=[]
 for th in [0,1]:
  A=H+th*np.outer(a,a)-.5j*np.outer(C,C);F=np.zeros((5,5),complex);F[1:,1:]=A-d*np.eye(4);V=np.zeros((5,5));V[0,1:]=a;V[1:,0]=a
  def rhs(t,y):
   z=y[:5]+1j*y[5:10];dz=-1j*(F+env(t/T)*V)@z
   return np.r_[dz.real,dz.imag,abs(C@z[1:])**2]
  y=np.zeros(11);y[0]=1
  sol=solve_ivp(rhs,(0,T),y,method='Radau',rtol=rtol,atol=rtol/1000);assert sol.success
  z=sol.y[:5,-1]+1j*sol.y[5:10,-1];loss=(sol.y[10,-1]+np.vdot(z[1:],z[1:]).real)/2
  res.append((z[0],loss,abs(1-abs(z[0])**2-2*loss),sol.nfev))
 c0,D0,e0,n0=res[0];c1,D1,e1,n1=res[1];o=abs((1+c0.conjugate()*c1)/2);dist=(abs(D0-D1)+np.sqrt(max(0,(2-D0-D1)**2-4*o**2)))/2
 return dict(delta=d,T=T,B=B,D=max(D0,D1),Pe=(1-dist)/2,product=B**2*max(D0,D1),phase=np.angle(c1/c0),balance=max(e0,e1),nfev=n0+n1)
print(tau,J,I)
rows=[run(d) for d in [.2,.14,.1,.07,.05,.035]]
print(json.dumps(rows,indent=2))
tight=run(.035,2e-10)
print(tight)
print("relative loss diff",abs(tight['D']/rows[-1]['D']-1))
print("empirical exponents",np.polyfit(np.log([r['B'] for r in rows[-4:]]),np.log([r['D'] for r in rows[-4:]]),1)[0])
print("versions",np.__version__,scipy.__version__)

def run_loss(d,mu=0.,eta=0.,mode='bulk',rtol=2e-9):
 T=tau/d**2;B=T*J;res=[];P=np.eye(4) if mode=='bulk' else np.outer(a,a)
 for th in [0,1]:
  A=H+th*np.outer(a,a)-.5j*(np.outer(C,C)+eta*P);F=np.zeros((5,5),complex);F[0,0]=-.5j*mu;F[1:,1:]=A-d*np.eye(4);V=np.zeros((5,5));V[0,1:]=a;V[1:,0]=a
  def rhs(t,y):
   z=y[:5]+1j*y[5:10];dz=-1j*(F+env(t/T)*V)@z;x=z[1:]
   return np.r_[dz.real,dz.imag,abs(C@x)**2+eta*np.vdot(x,P@x).real+mu*abs(z[0])**2]
  y=np.zeros(11);y[0]=1
  sol=solve_ivp(rhs,(0,T),y,method='Radau',rtol=rtol,atol=rtol/1000);assert sol.success
  z=sol.y[:5,-1]+1j*sol.y[5:10,-1];loss=(sol.y[10,-1]+np.vdot(z[1:],z[1:]).real-np.expm1(-mu*T))/2
  r=np.exp(-mu*T/2);res.append((z[0],loss,abs(1-(abs(z[0])**2+r*r)/2-loss)))
 c0,D0,e0=res[0];c1,D1,e1=res[1];o=abs((np.exp(-mu*T)+c0.conjugate()*c1)/2);dist=(abs(D0-D1)+np.sqrt(max(0,(2-D0-D1)**2-4*o**2)))/2
 return dict(delta=d,mu=mu,eta=eta,mode=mode,T=T,B=B,D=max(D0,D1),Pe=(1-dist)/2,product=B**2*max(D0,D1),balance=max(e0,e1))
lossrows=[]
for d in [.1,.05,.035]:
    lossrows.append(run_loss(d,mu=.001*d**6,eta=.001*d**6,mode='bulk'))
    lossrows.append(run_loss(d,mu=.001*d**6,eta=.001*d**4,mode='port'))
print(json.dumps(lossrows,indent=2))
