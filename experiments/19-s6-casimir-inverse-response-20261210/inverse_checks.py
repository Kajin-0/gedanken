"""Deterministic checks for the conditional boundary spectral inverse proof.

SI for geometry/tail calculations. Interpolation and dual falsifier inputs are
explicitly synthetic normalized examples, never experimental data.
Requires the already present NumPy only. Run from any directory; writes stdout.
"""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import math
import numpy as np


def main():
    omega = 2*math.pi*np.array([12.,20.,50.])
    tau = np.geomspace(.001,.1,6)
    kernels = 1/(1-1j*omega[:,None]*tau[None,:])
    matrix = np.vstack([kernels.real,kernels.imag])
    synthetic_z = np.array([1+.25j,-.4+.7j,.2-.1j])
    coefficients = np.linalg.solve(matrix,np.r_[synthetic_z.real,synthetic_z.imag])
    matrices = np.array([[[abs(c),c],[c,abs(c)]] for c in coefficients])
    residual = float(np.max(np.abs(kernels@coefficients-synthetic_z)))
    minimum_eigenvalue = float(np.linalg.eigvalsh(matrices).min())
    # Joint inductance completion from the proof, not fixed experimental coils.
    B = np.sqrt(abs(coefficients))[:,None]*np.c_[np.ones(6),np.sign(coefficients)]
    Lloop = np.diag(tau)
    Lport = B.T@np.diag(1/tau)@B+np.eye(2)
    joint = np.block([[Lport,B.T],[B,Lloop]])
    schur_error = float(np.max(abs(Lport-B.T@np.diag(1/tau)@B-np.eye(2))))
    assert residual < 1e-9 and minimum_eigenvalue >= -1e-10
    assert np.linalg.eigvalsh(joint)[0] > 0 and schur_error < 1e-8

    # Exact rational polynomial identity for the actual frequency ratio.
    a,b = 12,50
    factor = Fraction(b-a,b+a)
    lhs = [factor,factor*(a*a+b*b)-(b*b-a*a),factor*a*a*b*b]
    rhs = [factor,-2*a*b*factor,(a*b)**2*factor]
    assert lhs == rhs and factor == Fraction(19,31)
    sharp_tau = 1/math.sqrt(omega[0]*omega[-1])
    sharp_value = (1/(1+(omega[0]*sharp_tau)**2)
                   -1/(1+(omega[-1]*sharp_tau)**2))
    assert abs(sharp_value-float(factor)) < 1e-14
    # An explicit normalized synthetic dataset violates a certified bound.
    synthetic_gap = Fraction(4,5)-Fraction(3,5)-2*Fraction(1,100)
    assert synthetic_gap == Fraction(9,50) and synthetic_gap > 0

    mu0,sigma,V = 4*math.pi*1e-7,5.77e7,.3*.3*.025
    rV = (3*V/(4*math.pi))**(1/3)
    tau_bound = mu0*sigma*rV*rV/2
    tail = []
    for Q in [1000.,2e6]:
        h,moment,M = .042,2.98e-3,1.
        k0 = 2*math.pi*50/299792458.
        A = 2*h*math.sqrt(1-(k0/Q)**2)
        polynomial = Q*Q/A+2*Q/(A*A)+2/(A**3)
        log10_T = (math.log10(mu0*moment*M/(4*math.pi))
                   +math.log10(polynomial)-A*Q/math.log(10))
        tail.append({'Q_per_m':Q,'log10_upper_bound_tesla_for_M_1':log10_T})

    here = Path(__file__).resolve().parent
    boundary = json.loads((here/'finite_disk_receipt.json').read_text())
    boundary_code_hash = hashlib.sha256((here/'finite_disk_probe.py').read_bytes()).hexdigest()
    assert boundary['script_sha256'] == boundary_code_hash
    samples = [s for r in boundary['reports'] for s in r['samples']]
    assert all(s['finite_disk']['imag_nT'] < 0 for s in samples)
    fine = boundary['reports'][1]['samples']
    coarse = boundary['reports'][0]['samples']
    mesh_change = max(abs(f['finite_disk']['magnitude_nT']/c['finite_disk']['magnitude_nT']-1)
                      for c,f in zip(coarse,fine))
    assert mesh_change < .002
    print(json.dumps({
        'status':'PASS scoped numerical and exact-rational checks; not independent validation',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'numpy_version':np.__version__,
        'synthetic_interpolation':{'frequencies_Hz':[12,20,50],
            'tau_s':tau.tolist(),'z_real':synthetic_z.real.tolist(),'z_imag':synthetic_z.imag.tolist(),
            'signed_weights':coefficients.tolist(),'matrix_condition_number':float(np.linalg.cond(matrix)),
            'maximum_complex_residual':residual,'minimum_atom_eigenvalue':minimum_eigenvalue,
            'diagonal_mass_each':float(sum(abs(coefficients))),
            'joint_inductance_min_eigenvalue':float(np.linalg.eigvalsh(joint)[0]),
            'schur_identity_error':schur_error,
            'warning':'Synthetic normalized values; large completion is permitted, not specified Cu/Au geometry.'},
        'exact_two_frequency_certificate':{'factor_12_50':str(factor),
            'lhs_polynomial_in_y_squared':[str(v) for v in lhs],
            'sos_polynomial_in_y_squared':[str(v) for v in rhs],
            'sharp_tau_s':sharp_tau,'sharp_value':sharp_value,
            'synthetic_1_4_ratio_uncertainty_margin':str(synthetic_gap)},
        'uniform_copper_volume_bound':{'V_m3':V,'sigma_S_per_m':sigma,'rV_m':rV,'tau_max_s':tau_bound},
        'planar_spatial_tail':tail,
        'finite_disk_receipt_check':{'code_hash_matches':True,
            'all_sampled_imaginary_fields_negative':True,'coarse_to_fine_maximum_relative_amplitude_change':mesh_change},
        'limits':'No raw data fit; no numerical proof of a universal theorem, actual square or microscopic Au model.'
    },indent=2))


if __name__ == '__main__':
    main()
