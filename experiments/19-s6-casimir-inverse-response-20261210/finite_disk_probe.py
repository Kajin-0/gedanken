"""Boundary-consistent axisymmetric eddy-current Galerkin probe.

Not the experimental square plate and not an actual-data fit. Units SI.
Only NumPy; Bessel functions evaluated by deterministic angular quadrature.
"""
import hashlib
import json
import math
from pathlib import Path
import numpy as np

MU0 = 4*math.pi*1e-7
SIGMA = 5.77e7
DEPTH = .025
MOMENT = 2.98e-3


def gauss(n, lo, hi):
    x,w = np.polynomial.legendre.leggauss(n)
    return lo+(x+1)*(hi-lo)/2, w*(hi-lo)/2


def j1(z, order=512):
    theta,w = gauss(order,0.,math.pi)
    st = np.sin(theta)
    flat = np.asarray(z).ravel()
    ans = np.empty_like(flat)
    for i in range(0,len(flat),1024):
        ans[i:i+1024] = np.sin(flat[i:i+1024,None]*st) @ (w*st/math.pi)
    return ans.reshape(np.asarray(z).shape)


def build(radius,nr,nz,nk,kmax,angular,radial_order=12):
    k,wk = gauss(nk,0.,kmax)
    faces = np.linspace(0.,radius,nr+1)
    xr,wr = gauss(radial_order,0.,1.)
    rnodes = faces[:-1,None]+(faces[1:]-faces[:-1])[:,None]*xr
    rweights = (faces[1:]-faces[:-1])[:,None]*wr*rnodes
    vals = j1(k[:,None,None]*rnodes[None,:,:],angular)
    F = np.sum(vals*rweights[None,:,:],axis=2)
    dz = DEPTH/nz
    h = -np.expm1(-k*dz)
    diff = abs(np.arange(nz)[:,None]-np.arange(nz)[None,:])
    Z = np.exp(-k[:,None,None]*np.maximum(diff-1,0)*dz)*(h/k)[:,None,None]**2
    selfz = 2*(k*dz+np.expm1(-k*dz))/(k*k)
    Z[:,np.arange(nz),np.arange(nz)] = selfz[:,None]
    products = (wk[:,None,None]*F[:,:,None]*F[:,None,:]).reshape(nk,nr*nr)
    L = (products.T @ Z.reshape(nk,nz*nz)).reshape(nr,nr,nz,nz).transpose(0,2,1,3).reshape(nr*nz,nr*nz)*MU0*math.pi
    volumes = np.pi*(faces[1:]**2-faces[:-1]**2)[:,None]*np.ones((1,nz))*dz
    resistance = volumes.ravel()/SIGMA
    inverse_root = 1/np.sqrt(resistance)
    B = inverse_root[:,None]*L*inverse_root[None,:]
    eigen,V = np.linalg.eigh((B+B.T)/2)
    assert eigen[0] > -1e-12*max(1.,eigen[-1])
    return k,wk,F,dz,h,inverse_root,eigen,V


def fields(model,height,lateral,frequencies,angular):
    k,wk,F,dz,h,inverse_root,eigen,V = model
    nz = V.shape[0]//F.shape[1]
    factors = np.exp(-k[:,None]*(height+np.arange(nz)[None,:]*dz))*h[:,None]
    # Downward source moment, matching the explicit orientation in the paper.
    source = -MU0*MOMENT/2 * (F.T @ (wk[:,None]*factors)).ravel()
    receiver = MU0/2*(F.T @ ((wk*j1(k*lateral,angular))[:,None]*factors)).ravel()
    a = V.T @ (inverse_root*source)
    d = V.T @ (inverse_root*receiver)
    out = []
    for freq in frequencies:
        omega = 2*math.pi*freq
        value = np.sum(d*a*(1j*omega/(1-1j*omega*eigen)))
        out.append(complex(value))
    return out


def infinite_plate(height,lateral,freq):
    k,w = gauss(768,0.,1000.)
    omega = 2*math.pi*freq
    p = np.sqrt(k*k-1j*MU0*SIGMA*omega)
    r = (k-p)/(k+p)
    rslab = r*(-np.expm1(-2*p*DEPTH))/(1-r*r*np.exp(-2*p*DEPTH))
    return -MU0*MOMENT/(4*math.pi)*np.sum(w*k*k*j1(k*lateral)*rslab*np.exp(-2*k*height))


def packed(z):
    return {'real_nT':z.real*1e9,'imag_nT':z.imag*1e9,
            'magnitude_nT':abs(z)*1e9,'phase_degrees':math.degrees(np.angle(z))}


if __name__ == '__main__':
    reports=[]
    configurations=[(.15,24,8,512,2000.,512),(.15,36,12,768,3000.,768),
                    (.2121320344,36,12,768,3000.,768),(.30,48,12,768,3000.,768)]
    for radius,nr,nz,nk,kmax,angular in configurations:
        model=build(radius,nr,nz,nk,kmax,angular)
        samples=[]
        for height,lateral in [(.042,.042),(.062,.062)]:
            vals=fields(model,height,lateral,[12.,50.],angular)
            for freq,z in zip([12.,50.],vals):
                ref=infinite_plate(height,lateral,freq)
                samples.append({'h_m':height,'x_m':lateral,'frequency_Hz':freq,
                                'finite_disk':packed(z),'infinite_slab':packed(ref),
                                'relative_complex_difference':abs(z-ref)/abs(ref),
                                'relative_magnitude_difference':abs(z)/abs(ref)-1})
        reports.append({'radius_m':radius,'radial_cells':nr,'depth_cells':nz,
                        'spectral_k_nodes':nk,'spectral_k_max_per_m':kmax,
                        'minimum_L_over_R_eigenvalue_s':float(model[-2][0]),
                        'maximum_L_over_R_eigenvalue_s':float(model[-2][-1]),'samples':samples})
    print(json.dumps({'status':'COMPLETED numerical boundary probe, not an experimental certificate',
                      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                      'parameters':{'conductivity_S_per_m':SIGMA,'thickness_m':DEPTH,'moment_A_m2':MOMENT},
                      'reports':reports,
                      'limits':'Axisymmetric disk replaces the square; pure azimuthal currents and magnetoquasistatics. Quadrature/Galerkin and large-radius convergence must be inspected, not assumed. No actual-data fit or microscopic Au inference.'},indent=2))
