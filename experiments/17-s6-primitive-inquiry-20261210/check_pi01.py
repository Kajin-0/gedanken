"""Finite deterministic diagnostics. Universal statements are proved analytically."""
import hashlib
import itertools
import json
from pathlib import Path
import numpy as np

J = np.array([[0., -1.], [1., 0.]])
I = np.eye(2)


def kron_all(xs):
    z = np.ones((1, 1))
    for x in xs:
        z = np.kron(z, x)
    return z


def swap(d):
    z = np.zeros((d*d, d*d))
    for i in range(d):
        for j in range(d):
            z[j*d+i, i*d+j] = 1
    return z


def grouped_two(rho, da, db):
    z = np.kron(rho, rho).reshape([da, db, da, db]*2)
    return z.transpose(0, 2, 1, 3, 4, 6, 5, 7).reshape((da*db)**2, (da*db)**2)


def partial(rho, dims, keep):
    keep = list(keep)
    rest = [j for j in range(len(dims)) if j not in keep]
    dk = int(np.prod([dims[j] for j in keep]))
    dr = int(np.prod([dims[j] for j in rest]))
    order = keep + rest + [j+len(dims) for j in keep+rest]
    z = rho.reshape(dims+dims).transpose(order).reshape(dk, dr, dk, dr)
    return np.trace(z, axis1=1, axis2=3)


def skew_basis(d):
    result = []
    for i in range(d):
        for j in range(i):
            z = np.zeros((d, d)); z[i, j] = 1; z[j, i] = -1
            result.append(z)
    return result


def visible(rho, da, db):
    z = rho.reshape(da, db, da, db)
    return (rho + z.transpose(2, 1, 0, 3).reshape(da*db, da*db))/2


def gamma(m):
    phase = np.array([1j**i.bit_count() for i in range(2**m)])
    return np.real(np.outer(phase, phase.conj()))/(2**m)


def entropy(rho):
    eig = np.linalg.eigvalsh(rho)
    assert eig.min() > -2e-12
    eig = eig[eig > 1e-12]
    return float(-sum(eig*np.log2(eig)))


def expect(rho, op):
    return float(np.einsum('ij,ji->', rho, op))


residual = 0.
arbitrary = []
for da, db in itertools.product(range(2, 5), repeat=2):
    a = np.diag(np.arange(1, da+1)/sum(range(1, da+1)))
    b = np.diag(np.arange(1, db+1)/sum(range(1, db+1)))
    p = np.kron(a, b)
    x = sum(((u+2*v) % 5 - 2 or 1)*np.kron(ka, kb)
            for u, ka in enumerate(skew_basis(da))
            for v, kb in enumerate(skew_basis(db)))
    x *= min(np.diag(p))/(2*np.max(np.sum(abs(x), axis=1)))
    rho = p+x
    assert np.linalg.eigvalsh(rho).min() > 0
    assert np.allclose(visible(rho, da, db), p, atol=1e-14)
    r2 = grouped_two(rho, da, db)
    sa, sb = swap(da), swap(db)
    c = expect(r2, np.kron(sa, sb)) - expect(r2, np.kron(sa, np.eye(db*db)))*expect(r2, np.kron(np.eye(da*da), sb))
    exact = float(np.sum(x*x))
    residual = max(residual, abs(c-exact))
    assert abs(c-exact) < 1e-13 and c > 0
    arbitrary.append({'da':da, 'db':db, 'activated_swap_covariance':c})

family = []
for t in [-1., -.75, -.5, -.25, 0., .25, .5, .75, 1.]:
    rho = (np.eye(4)-t*np.kron(J, J))/4
    r2 = grouped_two(rho, 2, 2)
    c = expect(r2, np.kron(swap(2), swap(2))) - .25
    assert abs(c-t*t/4) < 1e-14
    family.append({'t':t, 'covariance':c})

memory = []
omega = gamma(2)
for n in range(1, 5):
    rho = gamma(2*n)
    a = partial(rho, [2]*(2*n), range(n))
    b = partial(rho, [2]*(2*n), range(n, 2*n))
    assert np.allclose(visible(rho, 2**n, 2**n), np.kron(a, b), atol=1e-14)
    for k in range(n):
        assert np.array_equal(partial(rho, [2]*(2*n), [k, n+k]), omega)
    sa, sb = entropy(a), entropy(b)
    assert abs(sa-1) < 1e-12 and abs(sb-1) < 1e-12
    for signs in itertools.product((-1, 1), repeat=max(0, n-1)):
        proj = np.eye(2**n)
        for k, s in enumerate(signs, 1):
            ops = [I]*n; ops = list(ops); ops[0] = J; ops[k] = J
            proj = proj @ ((np.eye(2**n)+s*kron_all(ops))/2)
        assert abs(np.trace(proj)-2) < 1e-14
        assert np.array_equal(proj@proj, proj)
    if n >= 2:
        ops = [I]*n; ops = list(ops); ops[0] = J; ops[1] = J
        q = kron_all(ops)
        assert abs(expect(a, q)+1) < 1e-14
    memory.append({'repetitions':n, 'local_entropy_bits':sa,
                   'local_temporal_total_correlation_bits':n-sa,
                   'one_pair_marginals_match_omega':True,
                   'source_partition_visible_projection_factors':True,
                   'local_code_sign_patterns_checked':2**max(0, n-1)})

report = {'status':'PASS: finite deterministic diagnostics only',
          'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'numpy':np.__version__, 'units':'dimensionless; entropy base2; full HS and trace norms',
          'arbitrary_real_state_examples':arbitrary,
          'maximum_swap_identity_residual':residual,
          'rebit_family':family, 'correlated_repeat_countermodels':memory,
          'limits':'No theorem prover, independent reviewer, device-independent iid certificate, universal simulator bound or empirical experiment. Finite checks do not prove arbitrary dimension or repetition number.'}
print(json.dumps(report, indent=2))
