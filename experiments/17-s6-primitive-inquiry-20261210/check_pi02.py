"""Deterministic finite diagnostics for analytic energy-area and cutoff formulas."""
import hashlib
import json
import math
from pathlib import Path
import numpy as np

area_checks = []
for n in range(2, 13):
    energies = np.arange(n, dtype=float)**2 / n
    weights = np.arange(1, n+1, dtype=float)
    weights /= sum(weights)
    mean = float(weights @ energies)
    area = float(math.pi/2 * np.sum(weights[:, None]*weights[None, :]
                                    * abs(energies[:, None]-energies[None, :])))
    assert 0 <= area <= math.pi*mean
    area_checks.append({'dimension':n, 'exact_spectral_area':area,
                        'pi_mean_energy':math.pi*mean})

gamma = 1.
grids = np.linspace(0., 2., 201)
reports = []
for ratio in [4., 16., 64.]:
    upper_theta = math.atan(ratio)
    m = 2*upper_theta/math.pi
    tail = 1-m
    energy = math.log1p(ratio*ratio)/(2*math.pi*m)
    values = []
    for order in [512, 1024]:
        nodes, weights = np.polynomial.legendre.leggauss(order)
        theta = (nodes+1)*upper_theta/2
        char = np.cos(grids[:, None]*np.tan(theta)[None, :]) @ (weights/2)
        values.append(char)
    residual = float(np.max(abs(values[0]-values[1])))
    assert residual < 1e-9
    error = float(np.max(abs(values[1]-np.exp(-grids))))
    assert error <= 2*tail + 1e-10
    assert abs(values[1][0]-1) < 1e-12
    a = (1-math.exp(-1))/2
    eps = 2*tail
    lower = (a/math.pi)*(math.log(2*a/eps)-1+eps/(2*a)) if eps < 2*a else 0
    assert 0 <= lower <= energy
    # x=tan(theta): dx/(pi(1+x^2)) = dtheta/pi.
    nodes, weights = np.polynomial.legendre.leggauss(128)
    theta = (nodes+1)*upper_theta/2
    numerical_energy = float((weights/2) @ (np.tan(theta)/2))
    assert abs(numerical_energy-energy) < 1e-10
    reports.append({'Lambda_over_gamma':ratio, 'normalized_mass':m,
                    'uniform_analytic_diamond_bound':2*tail,
                    'grid_channel_error':error,
                    'quadrature_order_comparison_residual':residual,
                    'mean_energy_formula':energy,
                    'mean_energy_quadrature':numerical_energy,
                    'universal_log_lower_bound_at_T1':lower})

analytic_scaling = []
for eps in [1e-2, 1e-4, 1e-8, 1e-12]:
    ratio = 4/(math.pi*eps)
    m = 2*math.atan(ratio)/math.pi
    energy = math.log1p(ratio*ratio)/(2*math.pi*m)
    # Use reciprocal arctan to avoid cancellation at large cutoffs.
    error_bound = 4/math.pi*math.atan(1/ratio)
    assert error_bound <= eps*(1+1e-14)
    analytic_scaling.append({'epsilon':eps, 'cutoff_over_gamma':ratio,
                             'analytic_diamond_upper':error_bound,
                             'mean_energy_over_gamma':energy,
                             'energy_over_log_inverse_epsilon':energy/math.log(1/eps)})

report = {'status':'PASS: finite spectral and quadrature diagnostics',
          'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'numpy':np.__version__, 'units':'hbar=1; gamma=1; natural logarithms',
          'finite_spectral_area_checks':area_checks,
          'truncated_dephasing_checks':reports,
          'analytic_scaling_evaluations':analytic_scaling,
          'classical_countermodel':{'mean_energy':7/6, 'leakage_slope':3,
                                     'interval':'0<t<1/4', 'derivation':'analytic'},
          'limits':'Quadrature is floating, not an interval certificate. Uniform time/reference and arbitrary bath claims are analytic. No independent validation, lab experiment, optimized constant, finite-bath or arbitrary-GKLS upper construction.'}
print(json.dumps(report, indent=2))
