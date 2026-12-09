import numpy as np
from scipy.linalg import eig
from math import pi
import json
# dimensionless angular-frequency units, single excitation, gamma=g=Delta=1
h=.5; g=1.; gamma=2*h; Delta=1.; th=[-.5,.5]
rows=[]
for om in [4.,8.,16.,32.,64.,128.,256.]:
    k=1/om
    shifts=[]; projs=[]; lows=[]
    for theta in th:
        d=0j
        for _ in range(100):
            nxt=k*k/(om+d-theta-g*g/(om+d+1j*h))
            if abs(nxt-d)<=1e-15*abs(nxt): d=nxt;break
            d=nxt
        shifts.append(d)
        H=np.array([[om,k,0],[k,theta,g],[0,g,-1j*h]],complex)
        lam,U=eig(H)
        j=int(np.argmin(abs(lam-(om+d))))
        v=np.array([1,d/k,g*(d/k)/(om+d+1j*h)])
        assert np.linalg.norm(H@v-(om+d)*v)<1e-10
        assert abs(d.imag+h*abs(v[2])**2/np.vdot(v,v).real)<1e-14
        P=1/np.dot(v,v);projs.append(P)
        assert abs(P-U[0,j]*np.linalg.inv(U)[j,0])<1e-10
        lows.append([(lam[l]-om,U[0,l]*np.linalg.inv(U)[l,0]) for l in range(3) if l!=j])
    T=pi/abs((shifts[1]-shifts[0]).real)
    B=k*k*T
    amp=[P*np.exp(-1j*d*T)+sum(c*np.exp(-1j*l*T) for l,c in low) for P,d,low in zip(projs,shifts,lows)]
    D=[(1-abs(a)**2)/2 for a in amp] # including passive reset after pulse
    F=abs((1+np.conj(amp[0])*amp[1])/2)+np.sqrt(D[0]*D[1])
    overlap=abs((1+np.conj(amp[0])*amp[1])/2)
    dist=.5*(abs(D[0]-D[1])+np.sqrt(max(0,(2-D[0]-D[1])**2-4*overlap**2)))
    Pe=(1-dist)/2
    assert 0<=Pe<=.5 and min(D)>=0
    dmax=max(D); s=(1-2*np.sqrt(Pe*(1-Pe)))/Delta
    C=max(np.hypot(t,h) for t in th)/g
    lb=gamma*g*g*max(0,s-dmax/gamma-C*np.sqrt(s*dmax/gamma))**2
    assert B*dmax>=lb-1e-9
    rows.append(dict(omega=om,peak=k,T=T,fluence=B,D0=D[0],D1=D[1],dose_fluence=B*dmax,Pe=Pe,Froot=F,lower_product=lb,asymptotic_product=pi*pi*gamma*g*g/(2*Delta*Delta)))
print(json.dumps(rows,indent=2))
