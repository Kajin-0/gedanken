"""Independent finite-spin/Bargmann identities and unequal-phase diagnostics.
Only existing NumPy. No asymptotic or full trace theorem is numerically proved.
"""
import hashlib
import json
from pathlib import Path
import numpy as np


def spin(ell):
    j = np.arange(-ell, ell+1, dtype=float)
    up = np.diag(np.sqrt((ell-j[:-1])*(ell+j[:-1]+1)), -1)
    return j, (up+up.T)/2, (up-up.T)/(2j)


def rotate_zero(ell, angle):
    j, jx, jy = spin(ell)
    eig, vec = np.linalg.eigh(jy)
    return (vec*np.exp(-1j*angle*eig))@vec[ell].conjugate()


def kernel(r, size):
    t, s = np.tanh(r), 1/np.cosh(r)
    c = np.sqrt(s)
    out = np.zeros((size, size), dtype=complex)
    out[0, 0] = c
    for m in range(0, size-2, 2):
        out[0, m+2] = t*np.sqrt((m+1)/(m+2))*out[0, m]
    for n in range(size-1):
        if n:
            out[n+1] -= t*np.sqrt(n/(n+1))*out[n-1]
        out[n+1, 1:] += s*np.sqrt(np.arange(1, size)/(n+1))*out[n, :-1]
    return out


def legendre(n, x):
    p, q = 1+0j, complex(x)
    if n == 0:
        return p
    for k in range(1, n):
        p, q = q, ((2*k+1)*x*q-k*p)/(k+1)
    return q


identity_errors = []
addition_errors = []
r1, r2 = .35, .55
alpha1, alpha2 = np.arcsin(np.tanh(r1)), np.arcsin(np.tanh(r2))
fock = kernel(r1, 48)
for ell in (1, 2, 5, 11, 18):
    vg, vh = rotate_zero(ell, alpha1), rotate_zero(ell, alpha2)
    ids = np.arange(2*ell+1)
    identity_errors.append(float(np.max(abs(fock[ids, 2*ell-ids]
                              -np.sqrt(1/np.cosh(r1))*vg))))
    jj = np.arange(-ell, ell+1)
    for phi in (0, .23, .71):
        actual = np.sum(vg*vh[::-1]*np.exp(2j*phi*jj))
        x = np.cos(alpha1)*np.cos(alpha2)-np.sin(alpha1)*np.sin(alpha2)*np.cos(2*phi)
        addition_errors.append(float(abs(actual-legendre(ell, x))))
assert max(identity_errors) < 1e-10
assert max(addition_errors) < 1e-10

theta = 2*np.pi*(np.sqrt(2)-1)
rows = []
for ell in (20, 40, 80, 160, 320):
    jj, jx, jy = spin(ell)
    vg, vh = rotate_zero(ell, alpha1), rotate_zero(ell, alpha2)
    prob = abs(vg)**2
    second = float(prob@(jj/ell)**2)
    exact_second = float(np.sin(alpha1)**2*(ell+1)/(2*ell))
    assert abs(second-exact_second) < 1e-11
    chirps = []
    for p, q in ((1, 1), (1, 2), (2, -1), (1, -1)):
        for scaled_beta in (0., .3, 1.):
            beta = scaled_beta/ell
            phase = theta*((p+q)*(ell*ell+jj*jj)+2*(p-q)*ell*jj)
            value = np.sum(vg*vh[::-1]*np.exp(-beta*(ell+jj))*np.exp(1j*phase))
            chirps.append({'p':p,'q':q,'beta_ell':scaled_beta,
                           'degree_coefficient_without_scalar_kernel_factors':complex(value)})
    # Rotation H_0: squeezed heat is a small SL(2,C) boost in spin space.
    beta = .4/ell
    squeeze = .4
    t, s, qb = np.tanh(squeeze), 1/np.cosh(squeeze), np.exp(-beta)
    den = 1-qb*qb*t*t
    aa, bb = t*(1-qb*qb)/den, s*s*qb/den
    dd = np.sqrt(bb*bb-aa*aa)
    boost = np.arctanh(aa/bb)
    eig, vec = np.linalg.eigh(jx)
    narrow = dd**ell*((vec*np.exp(boost*eig))@vec[ell].conjugate())
    rows.append({'ell':ell,'spin_norm_error':float(abs(np.linalg.norm(vg)-1)),
                 'magnetic_second_moment':second,'exact_second_moment':exact_second,
                 'arcsine_second_moment_limit':float(np.sin(alpha1)**2/2),
                 'narrow_state_l1':float(np.sum(abs(narrow))),
                 'narrow_state_Jz_norm':float(np.linalg.norm(jj*narrow)),
                 'chirps':chirps})

out={'status':'PASS finite representation/addition/moment identities and stated diagnostics',
     'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'numpy':np.__version__, 'maximum_spin_kernel_identity_error':max(identity_errors),
     'maximum_addition_identity_error':max(addition_errors),'rows':rows,
     'scope':'Exact finite spin matrices compared to independent Bargmann recurrence. Large-spin chirps are diagnostics, no certified convergence rate, complex saddle theorem, all-word trace or transport proof.'}
print(json.dumps(out,indent=2,default=lambda x:{'real':x.real,'imag':x.imag}))
