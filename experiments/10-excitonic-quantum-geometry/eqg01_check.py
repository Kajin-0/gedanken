"""EQG-01: deterministic toy-model check, no external data.
Run python3 eqg01_check.py; requires numpy/scipy. Not a proof.
"""
import numpy as np
from scipy.optimize import brentq

M, ty, tz = 10., 1., 1.
def grid(n):
    k=(np.arange(n)+.5)*2*np.pi/n-np.pi
    return k[:,None], k[None,:]

def coefficient(B,n=1024):
    y,z=grid(n)
    m=M+ty*(1-np.cos(y))+tz*(1-np.cos(z))
    D=B+2*(m-M)
    return 12*ty*tz*np.mean((np.sin(y)*np.sin(z))**2/m/D**4)/np.mean(D**-2)

def band(y,z,lam):
    m=M+ty*(1-np.cos(y))+tz*(1-np.cos(z))
    b=lam*np.sin(y)*np.sin(z)
    E=np.hypot(m,b)
    return E,b/E

def displacement(B,qy,qz,lam,n=512):
    y,z=grid(n)
    E0,_=band(y,z,lam)
    U=1/np.mean(1/(2*E0-(2*M-B)))
    ep,sp=band(y+qy/2,z+qz/2,lam)
    em,sm=band(y-qy/2,z-qz/2,lam)
    pair=ep+em
    en=brentq(lambda en: np.mean(1/(pair-en))-1/U,
               pair.min()-U-1,pair.min()-1e-10,xtol=1e-13)
    f=1/(pair-en)
    return np.mean(f*f*(sp+sm))/np.mean(f*f)

if __name__ == "__main__":
    for B in [.02,.1,.5,1,2,5,10,30]:
        print("B, 2M C:",B,2*M*coefficient(B))
    q=lam=.02
    for B in [.1,1,5]:
        C=coefficient(B,512)
        r=displacement(B,q,q,lam)
        rev=displacement(B,-q,-q,lam)
        mirror=displacement(B,-q,q,lam)
        axis=displacement(B,0,q,lam)
        rel=r/(lam*q*q*C)-1
        print("B, C, numerical, relative, reverse, mirror, axis:",
              B,C,r/(lam*q*q),rel,rev,mirror,axis)
        assert C>0 and abs(rel)<2e-4
        assert abs(r-rev)<1e-16 and abs(r+mirror)<1e-16 and abs(axis)<1e-16
