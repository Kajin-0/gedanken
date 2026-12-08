import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import norm
# Conditional common-noise limit of averaged Bloch SDE; independent component averaged out.
# Euler-Maruyama paired +/- paths, finite-step diagnostic only.
g=1.; phi=.1; gamma=.2; kap=gamma+4*phi; T=np.pi/2
rng=np.random.default_rng(2842); P=8192; steps=2048; dt=T/steps
# Rotate v to y=i*v. u'=-kap*u/2-g*y; y'=-kap*y/2+g*u*(1-2e*p)-2i sqrt(h)y dB; p'= -gamma*p+2g Re(u conj(y))
def run(h,e):
    u=np.ones(P,complex); y=np.zeros(P,complex); p=np.zeros(P)
    for _ in range(steps):
        dw=rng.normal(0,np.sqrt(dt),P)
        u,y,p=(u+dt*(-kap*u/2-g*y),y+dt*(-kap*y/2+g*u*(1-2*e*p))-2j*np.sqrt(h)*y*dw,p+dt*(-gamma*p+2*g*np.real(u*np.conj(y))))
    return u

def ode(e):
    return solve_ivp(lambda t,z:[-kap*z[0]/2-g*z[1],-kap*z[1]/2+g*z[0]*(1-2*e*z[2]),-gamma*z[2]+2*g*z[0]*z[1]],[0,T],[1,0,0],rtol=1e-12,atol=1e-14).y[0,-1]
print('Reduced common-noise SDE, not exact finite spin or independent noise simulation; paths',P,'steps',steps)
base=ode(0); print('deterministic dark',base,'cubic finite difference',ode(1e-5)/1e-5)
# remove deterministic Euler drift for noise-scaling diagnostic
ue=1.; ye=0.
for _ in range(steps): ue,ye=ue+dt*(-kap*ue/2-g*ye),ye+dt*(-kap*ye/2+g*ue)
print('Euler baseline',ue)
for h in [.04,.02,.01,.005]:
    u=run(h,0)-ue
    rr=np.sqrt(np.mean(u.real**2)); ii=np.sqrt(np.mean(u.imag**2))
    print(f'h={h:.4g} real_rms={rr:.8g} imag_rms={ii:.8g} real/h={rr/h:.6g} imag/sqrt(h)={ii/np.sqrt(h):.6g}')
    assert rr<4*h and ii<3*np.sqrt(h)
print('PASS four loose scaling checks; no convergence certification')
