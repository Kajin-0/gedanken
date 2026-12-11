"""Exact invariant 2x2 blocks; diagnostic identities, NOT infinite no-go validation.

Units hbar=1. NumPy only; deterministic fixed parameters. No Fock compression.
"""
import json
import math
import numpy as np

I = np.eye(2, dtype=complex)
Z = np.diag([1., -1.]).astype(complex)
X = np.array([[0., 1.], [1., 0.]], dtype=complex)
TIMES = [math.pi / 7, math.sqrt(2), .37, -.24]
PHASES = [(0.13, math.sqrt(3), .23), (-.31, .17, -.11),
          (.24, -.32, math.pi / 5), (.11, .23, -.07)]


def word(n, x=None):
    lam = n + 1.5
    result = I.copy()
    for t, (a, b, c) in zip(TIMES, PHASES):
        if x is None:
            k = np.array([[.5, math.sqrt((n+1)*(n+2))],
                          [math.sqrt((n+1)*(n+2)), -.5]])
            ev, u = np.linalg.eigh(k)
            gate = (u * np.exp(-1j * t * ev)) @ u.conj().T
        else:
            axis = math.sqrt(max(0., 1-x*x)) * X + x * Z
            gate = math.cos(t*lam)*I - 1j*math.sin(t*lam)*axis
        diag = np.diag(np.exp(1j*np.array([a*(n+2)**2+b*(n+2)+c,
                                         a*n*n+b*n-c])))
        result = diag @ gate @ result
    return result


def main():
    spectrum = physical = endpoint_offdiag = endpoint_unitarity = 0.
    diagnostics = []
    for n in [0, 1, 7, 31, 127, 1023]:
        lam = n+1.5
        k = np.array([[.5, math.sqrt((n+1)*(n+2))],
                      [math.sqrt((n+1)*(n+2)), -.5]])
        spectrum = max(spectrum, float(np.max(np.abs(k@k/lam**2-I))))
        physical = max(physical, float(np.max(np.abs(word(n)-word(n, 1/(2*n+3))))))
        end = word(n, 1.)
        endpoint_offdiag = max(endpoint_offdiag, abs(end[0, 1]), abs(end[1, 0]))
        endpoint_unitarity = max(endpoint_unitarity, float(np.max(np.abs(end.conj().T@end-I))))
        diagnostics.append({'n':n, 'physical_word_diagonal_norm':float(np.linalg.norm(np.diag(word(n)))),
                            'artificial_endpoint_diagonal_moduli':np.abs(np.diag(end)).tolist()})
    assert spectrum < 1e-12
    assert physical < 1e-10
    assert endpoint_offdiag < 1e-12
    assert endpoint_unitarity < 1e-12
    print(json.dumps({'status':'PASS_finite_identities_only','numpy':np.__version__,
        'max_relative_squared_spectrum_error':spectrum,
        'max_physical_vs_analytic_word_error':physical,
        'max_artificial_endpoint_offdiagonal':float(endpoint_offdiag),
        'max_artificial_endpoint_unitarity_error':endpoint_unitarity,
        'diagnostics':diagnostics,
        'limits':'No finite test proves analytic uniqueness or infinite exact-control impossibility.'},indent=2))


if __name__ == '__main__':
    main()
