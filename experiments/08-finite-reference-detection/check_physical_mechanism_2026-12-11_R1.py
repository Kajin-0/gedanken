"""Finite-reference physical predictions, revision1, hbar=Delta=1.

NumPy+stdlib only. All curves are synthetic predictions, NOT measurements.
Finite-K double precision is not interval certification or an asymptotic proof.
"""
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import numpy as np


def beta(a, b):
    return Fraction(math.factorial(a-1)*math.factorial(b-1), math.factorial(a+b-1))


def exact_constants(a):
    z = beta(2*a+1, 2*a+1)
    gamma = Fraction(a*a, 4)*(beta(2*a-3, 2*a+1)+beta(2*a-1, 2*a-1))/z
    initial = Fraction(a*a, 2)*(2*beta(2*a-1, 2*a+1)-2*beta(2*a, 2*a))/z
    return {'gamma':str(gamma), 'initial_deficit':str(initial)}


def model(k, a=2, b=None, modulation=0., flat=False):
    b = a if b is None else b
    ell = k+2
    grid = np.arange(1, k+2, dtype=float)/ell
    f = grid**a*(1-grid)**b*np.exp(modulation*np.sin(np.pi*grid))
    if flat:
        f = np.ones(k+1)
    pi = f*f; pi /= pi.sum()
    p = np.r_[1., pi[1:]/(pi[1:]+pi[:-1]), 0.]
    u, v = np.sqrt(p), np.sqrt(1-p)
    w = np.sqrt(pi[:-1]*pi[1:])
    up = .5*u[1:k+1]*u[2:k+2]
    down = .5*v[1:k+1]*v[:k]
    a0 = .5*u[1:k+1]*u[:k]
    a1 = .5*v[2:k+2]*v[1:k+1]
    t0 = np.diag(a0)+np.diag(up[:-1], -1)
    t1 = np.diag(a1)+np.diag(down[1:], 1)
    hellinger = .5*(np.diff(u)**2+np.diff(v)**2)
    loss = .5*(hellinger[:-1]+hellinger[1:])
    s = np.diag(a0+a1)+np.diag(np.sqrt(up[:-1]*down[1:]), 1)+np.diag(np.sqrt(up[:-1]*down[1:]), -1)
    gaps, vecs = np.linalg.eigh(np.eye(k)-s)
    spectral_weights = (vecs.T@np.sqrt(w))**2
    return dict(k=k, ell=ell, pi=pi, p=p, w=w, t0=t0, t1=t1,
                a0=a0, a1=a1, loss=loss, gaps=gaps, vecs=vecs,
                weights=spectral_weights)


def coherence(m, n):
    return float(np.sum(m['weights']*np.power(1-m['gaps'], n)))


def lifetime(m, initial=None):
    if initial is None:
        weights = m['weights']
    else:
        # Flat T is symmetric. This is a DIFFERENT initial-state comparison.
        weights = (np.ones(m['k'])@m['vecs'])*(m['vecs'].T@initial)
    def c(n):return float(np.sum(weights*np.power(1-m['gaps'], n)))
    low, high = 0, 1
    while c(high) >= .5:
        high *= 2
    while high-low > 1:
        mid = (high+low)//2
        if c(mid) >= .5:low = mid
        else:high = mid
    return {'max_preceding_null_trials':low, 'useful_trial_count_including_first':low+1,
            'last_coherence':c(low), 'next_coherence':c(high)}


def kraus(m, phi, sign):
    k = m['k']; result = []
    for b in (0, 1):
        z = np.zeros((k+1, 2*(k+1)), complex)
        for e in range(b, k+b+1):
            prob = m['p'][e] if b == 0 else 1-m['p'][e]
            amplitude = np.sqrt(prob/2)*np.exp(1j*phi*b*(e-b))
            if e <= k:z[e-b, e] = amplitude
            if e >= 1:z[e-b, k+e] = sign*amplitude
        result.append(z)
    return result


def full_channel_checks():
    max_effect = max_mode = max_pop = max_cov = 0.
    for k in range(1, 9):
        m = model(k)
        h = np.diag(np.arange(k+1)); ht = np.diag(np.r_[np.arange(k+1), np.arange(k+1)+1])
        phase = np.arange(k+1)*.27
        c = np.sqrt(m['pi'])*np.exp(1j*phase)
        rho = .8*np.outer(c, c.conj())+.2*np.diag(m['pi'])
        x = np.diag(rho, -1)
        for phi in (0., .17, .6, math.pi/2):
            predicted = (m['t0']+np.exp(1j*phi)*m['t1'])@x
            for sign in (-1, 1):
                baseline = kraus(m, 0., sign); noisy = kraus(m, phi, sign)
                effect0 = sum(z.conj().T@z for z in baseline)
                effect1 = sum(z.conj().T@z for z in noisy)
                max_effect = max(max_effect, float(np.max(np.abs(effect1-effect0))))
                result = 2*sum(z@np.kron(np.eye(2)/2, rho)@z.conj().T for z in noisy)
                max_mode = max(max_mode, float(np.max(np.abs(np.diag(result, -1)-predicted))))
                max_pop = max(max_pop, float(np.max(np.abs(np.diag(result)-m['pi']))))
                for b, z in enumerate(noisy):
                    max_cov = max(max_cov, float(np.max(np.abs(h@z-z@ht+b*z))))
    assert max(max_effect, max_mode, max_pop, max_cov) < 3e-13
    return dict(max_effect_change=max_effect, max_mode_residual=max_mode,
                max_stationary_population_residual=max_pop, max_covariance_residual=max_cov)


def joint_unitary_checks():
    hadamard = np.array([[1., 1.], [1., -1.]])/math.sqrt(2)
    bitflip = np.array([[0., 1.], [1., 0.]])
    swap = np.array([[1., 0., 0., 0.], [0., 0., 1., 0.],
                     [0., 1., 0., 0.], [0., 0., 0., 1.]])
    unitary_error = energy_error = kraus_error = su_error = column_error = 0.
    for k in range(1, 9):
        m = model(k); dim = 4*(k+1)
        gate = np.zeros((dim, dim), complex)
        def index(i, n, pointer):return 2*(i*(k+1)+n)+pointer
        for e in range(1, k+1):
            rotation = np.array([[np.sqrt(m['p'][e]), -np.sqrt(1-m['p'][e])],
                                 [np.sqrt(1-m['p'][e]), np.sqrt(m['p'][e])]])
            block = np.kron(rotation, hadamard)@swap
            special = block.copy(); special[:, 1] *= -1
            su_error = max(su_error, abs(np.linalg.det(special)-1))
            column_error = max(column_error, float(np.max(np.abs(special[:, [0, 2]]-block[:, [0, 2]]))))
            ids = [index(i, e-i, pointer) for i in (0, 1) for pointer in (0, 1)]
            gate[np.ix_(ids, ids)] = block
        for i, n, block in [(0, 0, hadamard), (1, k, hadamard@bitflip)]:
            special = block.copy()
            if i == 0:special[:, 1] *= -1
            su_error = max(su_error, abs(np.linalg.det(special)-1))
            column_error = max(column_error, float(np.max(np.abs(special[:, 0]-block[:, 0]))))
            ids = [index(i, n, pointer) for pointer in (0, 1)]
            gate[np.ix_(ids, ids)] = block
        energy = np.diag([i+n for i in (0, 1) for n in range(k+1) for pointer in (0, 1)])
        unitary_error = max(unitary_error, float(np.max(np.abs(gate.conj().T@gate-np.eye(dim)))))
        energy_error = max(energy_error, float(np.max(np.abs(energy@gate-gate@energy))))
        for phi in (0., .6):
            phase = np.diag([np.exp(1j*phi*i*n) for i in (0, 1)
                             for n in range(k+1) for pointer in (0, 1)])
            noisy = phase@gate
            for pointer, sign in [(0, 1), (1, -1)]:
                for b, expected in enumerate(kraus(m, phi, sign)):
                    actual = noisy[np.ix_([index(b, n, pointer) for n in range(k+1)],
                                          [index(i, n, 0) for i in (0, 1) for n in range(k+1)])]
                    kraus_error = max(kraus_error, float(np.max(np.abs(actual-expected))))
    assert max(unitary_error, energy_error, kraus_error, su_error, column_error) < 3e-13
    return dict(max_unitarity_residual=unitary_error, max_energy_commutator=energy_error,
                max_extracted_Kraus_residual=kraus_error,
                max_special_unitary_determinant_residual=float(su_error),
                max_occupied_input_column_change=column_error,
                note='Includes upper singleton endpoint sign; no hardware dynamics inferred.')


def echo_and_bound_checks():
    rows = []; max_echo = max_one = max_bound = max_ff = 0.
    for k in (2, 4, 8, 16, 32):
        m = model(k); t0, t1, w = m['t0'], m['t1'], m['w']
        c1 = float(np.sum((t0+t1)@w)); c2 = float(np.sum((t0+t1)@(t0+t1)@w))
        cross = float(np.sum(t0@t1@w))
        local_coefficient = 2*m['a0']*m['a1']/(m['a0']+m['a1'])
        for phi in (.1, .6, math.pi/2, math.pi):
            tp = t0+np.exp(1j*phi)*t1; tm = t0+np.exp(-1j*phi)*t1
            one = np.sum(tp@w); two = np.sum(tm@tp@w)
            max_one = max(max_one, abs(one-np.exp(1j*phi/2)*np.cos(phi/2)*c1))
            max_echo = max(max_echo, abs(two-(c2-4*cross*np.sin(phi/2)**2)))
            upper = 1-m['loss']-local_coefficient*np.sin(phi/2)**2
            max_bound = max(max_bound, float(np.max(np.sum(np.abs(tp), axis=0)-upper)))
            # Read energy b and undo its conditional phase BEFORE discarding it.
            ff0 = t0
            ff1 = np.exp(-1j*phi)*(np.exp(1j*phi)*t1)
            max_ff = max(max_ff, float(np.max(np.abs(ff0+ff1-(t0+t1)))))
            if phi in (.6, math.pi/2):
                delta_success = 2*cross*np.sin(phi/2)**2
                eta = delta_success/4
                shots = math.ceil(math.log(4/.05)/(2*eta*eta))
                rows.append(dict(k=k, phi=phi, C2_ideal=c2, C2_echo=float(two.real),
                    success_ideal=(1+c2)/2, success_echo=(1+float(two.real))/2,
                    success_feedforward=(1+c2)/2, difference_success=delta_success,
                    shots_each_two_arm_Hoeffding_95pct=shots,
                    min_local_contraction_coefficient=float(min(local_coefficient))))
    assert max(max_echo, max_one, max_bound, max_ff) < 3e-13
    return dict(max_echo_residual=float(max_echo), max_one_step_residual=float(max_one),
        max_positive_contraction_violation=max_bound, max_feedforward_residual=max_ff,
        proposed_tests=rows)


def spin_control_checks():
    rows = []; exact_pairs = 0
    for k in range(1, 33):
        frequencies = [(Fraction(2*e-k-1, 2)+Fraction(1, 3))**2 for e in range(1, k+1)]
        assert len(set(frequencies)) == k
        exact_pairs += k*(k-1)//2
    for k in (1, 2, 3, 4, 5):
        z = np.diag([1., -1.]); x = np.array([[0., 1.], [1., 0.]])
        i2 = np.eye(2); n = k+1; ir = np.eye(n)
        jz = np.diag(np.arange(n))-k/2*ir
        jp = np.diag(np.sqrt(np.arange(1,n)*(k+1-np.arange(1,n))), -1)
        jm = jp.T; sp = np.array([[0., 0.], [1., 0.]])
        generators = [np.kron(np.kron(z, ir), i2), np.kron(np.kron(i2, ir), x),
            np.kron(np.kron(i2, ir), z),
            np.kron(np.kron(sp, jm)+np.kron(sp.T, jp), i2),
            np.kron(np.kron(z, jz), i2), np.kron(np.kron(z, ir), z)]
        h0 = np.diag([s+j for s in (0, 1) for j in range(n) for m in (0, 1)])
        commutator = max(float(np.max(np.abs(h0@g-g@h0))) for g in generators)
        assert commutator < 1e-12
        generators = [g/np.linalg.norm(g) for g in generators]
        basis = []
        def add(a):
            a = (a+a.conj().T)/2
            for _ in range(2):
                for b in basis:a -= np.vdot(b, a).real*b
            norm = np.linalg.norm(a)
            if norm > 1e-9:basis.append(a/norm)
        for g in generators:add(g.astype(complex))
        cursor = 0
        while cursor < len(basis):
            b = basis[cursor]; cursor += 1
            for g in generators:add(1j*(g@b-b@g))
            assert len(basis) <= 15*k+8
        assert len(basis) == 15*k+8
        rows.append(dict(k=k, numerical_Lie_dimension=len(basis),
            required_special_unitary_dimension=15*k+6,
            expected_dimension_including_two_centers=15*k+8,
            max_bare_energy_commutator=commutator, rank_threshold=1e-9))
    return dict(exact_distinct_squared_frequency_pairs=exact_pairs, finite_Lie_closure=rows,
        limits='No pulse word, time bound, hardware feasibility or independent validation inferred.')


def main():
    constants = {str(a):exact_constants(a) for a in (2, 3)}
    assert constants['2']['gamma'] == '147' and constants['2']['initial_deficit'] == '6'
    profiles = []; quadrature = []
    for a, modulation in ((2, 0.), (3, 0.), (2, .4)):
        values = []
        for nodes in (128, 256):
            x, weights = np.polynomial.legendre.leggauss(nodes)
            x = (x+1)/2; weights /= 2
            f = x**a*(1-x)**a*np.exp(modulation*np.sin(np.pi*x))
            score = a*(1/x-1/(1-x))+modulation*np.pi*np.cos(np.pi*x)
            curvature = -a*(1/x**2+1/(1-x)**2)-modulation*np.pi**2*np.sin(np.pi*x)
            z = np.dot(weights, f*f)
            values.append([float(np.dot(weights, f*f*curvature**2)/(8*z)),
                           float(np.dot(weights, f*f*score**2)/(2*z))])
        assert np.max(np.abs(np.array(values[0])-values[1])) < 1e-9
        quadrature.append(dict(alpha=a, log_g_sine_amplitude=modulation,
            gamma=values[1][0], initial_deficit_coefficient=values[1][1],
            max_128_vs_256_difference=float(np.max(np.abs(np.array(values[0])-values[1])))))
        for k in (16, 32, 64, 128, 256, 512):
            m = model(k, a, modulation=modulation); ell = k+2
            profiles.append(dict(k=k, alpha=a, log_g_sine_amplitude=modulation,
                scaled_initial_deficit=ell**2*(1-m['w'].sum()),
                scaled_first_loss=ell**4*np.dot(m['w'], m['loss']),
                scaled_principal_gap=ell**4*m['gaps'][0],
                principal_overlap_fraction=m['weights'][0]/m['w'].sum(),
                scaled_fast_gap=ell**2*m['gaps'][1],
                C_at_scaled_tau_001=coherence(m, round(.01*ell**4))))
    lifetimes = []
    for k in (8, 16, 32):
        shaped, flat = model(k), model(k, flat=True)
        row = dict(k=k, shaped=lifetime(shaped),
                   flat_same_shaped_initial=lifetime(flat, shaped['w']),
                   flat_uniform_initial=lifetime(flat))
        lifetimes.append(row)
    assert [r['shaped']['useful_trial_count_including_first'] for r in lifetimes] == [89, 771, 8298]
    assert [r['flat_same_shaped_initial']['useful_trial_count_including_first'] for r in lifetimes] == [32, 109, 391]
    print(json.dumps(dict(status='PASS_finite_checks_only', numpy=np.__version__,
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        exact_rational_constants=constants, continuum_quadrature=quadrature,
        full_channel=full_channel_checks(),
        joint_unitary=joint_unitary_checks(),
        spin_control=spin_control_checks(),
        echo_and_bounds=echo_and_bound_checks(), profiles=profiles, lifetimes=lifetimes,
        limits='Synthetic model predictions; floating spectral values are not interval certified, universal proof or empirical evidence.'),indent=2))


if __name__ == '__main__':
    main()
