"""Deterministic diagnostics for analytic constitutive/TE results, not a material fit."""
import hashlib
import json
import math
from pathlib import Path
import numpy as np

ZETA3 = 1.2020569031595942854
nodes, weights = np.polynomial.legendre.leggauss(256)


def quad(fn, lo, hi):
    x = lo + (nodes+1)*(hi-lo)/2
    return float((hi-lo)/2 * (weights @ fn(x)))


def discrete_work(field, dt, b, gamma=1., D=1.):
    """Exact propagation/work integral for each constant input interval."""
    d0, d1 = D*b/gamma, D*(1-b/gamma)
    x = y = w = 0.
    r = math.exp(-gamma*dt)
    h = -math.expm1(-gamma*dt)
    for e in field:
        w += d0*(e*x*dt+e*e*dt*dt/2)
        w += d1*(e*y*h/gamma+e*e*(dt/gamma-h/gamma**2))
        x += e*dt
        y = y*r+e*h/gamma
    return w, x, y


partial_residual = 0.
spectral_residual = 0.
pulses = []
for b in [0., .2, 1., 1.5, 3.]:
    for xi in [.01, .1, 1., 10.]:
        direct = (xi+b)/(xi*(xi+1))
        partial = b/xi+(1-b)/(xi+1)
        partial_residual = max(partial_residual, abs(direct-partial))
        theta = (nodes+1)*math.pi/4
        ac = float((weights/2) @ (xi/(xi*xi+np.tan(theta)**2)))
        spectral = b/xi+(1-b)*ac
        spectral_residual = max(spectral_residual, abs(spectral-direct))
        assert abs(direct-partial) < 1e-11
        assert abs(spectral-direct) < 1e-10
        if b > 1:
            assert direct > 1/xi
    for tau in [.05, .5, 2.]:
        w, x, y = discrete_work([1., -1.], tau, b)
        bracket = 2*tau-3+4*math.exp(-tau)-math.exp(-2*tau)
        formula = (1-b)*bracket
        assert abs(w-formula) < 1e-13 and abs(x) < 1e-14
        if b > 1: assert w < 0
        if b < 1: assert w > 0
        pulses.append({'b_over_gamma':b, 'gamma_tau':tau, 'work_over_D_E0_squared':w})
    samples = np.sin(2*math.pi*(np.arange(1024)+.5)/1024)
    w, x, y = discrete_work(samples, 2/1024, b)
    assert abs(x) < 1e-13
    if b > 1: assert w < 0
    if b < 1: assert w > 0

domains = []
for qc in [1e-3, 1e-2, .1, 1., 10.]:
    # d=1: ideal-reflection integral restricted to q<=qc.
    integral = quad(lambda q:q*q/np.expm1(2*q), 0., qc)
    relative = 4*integral/ZETA3
    bound = qc*qc/ZETA3
    assert relative <= min(1., bound)+1e-12
    domains.append({'d_qc':qc, 'ideal_reflection_passive_domain_fraction':relative,
                    'analytic_quadratic_bound':bound})


def fshape(q, kappa):
    return np.zeros_like(q) if kappa is None else q*q/(q*q+kappa*kappa)


def rzero(q, kappa):
    f = fshape(q, kappa)
    kz = np.sqrt(q*q+f)
    return (q-kz)/(q+kz)


def zero_pressure(kappa, temp=.1):
    return -temp/(2*math.pi)*quad(
        lambda q:q*q*rzero(q, kappa)**2/(np.exp(2*q)-rzero(q, kappa)**2),0.,20.)


def nonzero_pressure(kappa, gamma, temp=.1):
    result = 0.
    for n in range(1,31):
        xi = 2*math.pi*n*temp
        def fn(q):
            f = fshape(q,kappa)
            eps = 1+f/(xi*xi)+(1-f)/(xi*(xi+gamma))
            vac = np.sqrt(q*q+xi*xi)
            mat = np.sqrt(q*q+xi*xi*eps)
            r = (vac-mat)/(vac+mat)
            return q*vac*r*r/(np.exp(2*vac)-r*r)
        result += quad(fn,0.,20.)
    return -temp/math.pi*result

completion_reports = []
relative_residual = 0.
for kappa in [.1, 1., 10.]:
    eta = 1/(kappa*kappa)
    expected = (1-math.sqrt(1+eta))/(1+math.sqrt(1+eta))
    observed = float(rzero(np.array([1e-7]), kappa)[0])
    assert abs(observed-expected) < 1e-10
    p0 = zero_pressure(kappa)
    assert p0 < 0 and zero_pressure(None) == 0
    convergence = []
    for gamma in [1., .1, .01, .001, .0001]:
        diff = nonzero_pressure(kappa,gamma)-nonzero_pressure(None,gamma)
        convergence.append({'gamma':gamma,'nonzero_TE_pressure_difference':diff,
                            'total_TE_pressure_difference':p0+diff})
        for q in [.01, 1., 10.]:
            f = q*q/(q*q+kappa*kappa)
            for omega in [.1, 1., 10.]:
                s = -1j*omega
                epsd = 1+1/(s*(s+gamma))
                epsf = 1+f/(s*s)+(1-f)/(s*(s+gamma))
                observed_ratio = abs((epsf-epsd)/(epsd-1))
                expected_ratio = f*gamma/omega
                relative_residual = max(relative_residual,abs(observed_ratio-expected_ratio))
                assert abs(observed_ratio-expected_ratio) < 1e-11
    # The proof holds at fixed kappa; no convergence relative to a vanishingly
    # weak static magnetic signal is uniform in kappa. Test the observed
    # first-order gamma convergence without imposing such a stronger claim.
    last_ratio = abs(convergence[-1]['nonzero_TE_pressure_difference'] /
                     convergence[-2]['nonzero_TE_pressure_difference'])
    assert .099 < last_ratio < .101
    completion_reports.append({'kappa':kappa,'static_small_q_reflection':observed,
                               'limiting_TE_zero_pressure':p0,
                               'last_decade_nonzero_remainder_ratio':last_ratio,
                               'last_remainder_relative_to_zero_term':abs(convergence[-1]['nonzero_TE_pressure_difference']/p0),
                               'convergence':convergence})

# A microscopic minimal-coupling Hamiltonian checks the distinction between
# finite-q magnetic stiffness and uniform transport. Units e=m=hbar=Omega0=1.
nb = 16
lower = np.diag(np.sqrt(np.arange(1, nb)), 1)
xop = (lower+lower.T)/math.sqrt(2)
pop = 1j*(lower.T-lower)/math.sqrt(2)
position_eig, position_vec = np.linalg.eigh(xop)
h0 = np.diag((np.arange(nb)[:,None]+np.arange(nb)[None,:]+1).ravel())
microscopic = []
for u in [.01, .1, 1.]:
    q = math.sqrt(2*u)
    target = 1+math.expm1(-u)/u
    poisson = math.exp(-u)
    mass = 0.
    for n in range(100):
        mass += poisson/(n+1)
        poisson *= u/(n+1)
    assert abs(mass+target-1) < 1e-14
    assert 0 < target <= min(1., u/2)
    curvature_sum = 0.
    amplitude = 1e-3
    for fun in [np.cos, np.sin]:
        profile = (position_vec*fun(q*position_eig)) @ position_vec.T
        linear = np.kron(profile,pop)
        quadratic = .5*np.kron(profile@profile,np.eye(nb))
        ep = np.linalg.eigvalsh(h0+amplitude*linear+amplitude**2*quadratic)[0]
        em = np.linalg.eigvalsh(h0-amplitude*linear+amplitude**2*quadratic)[0]
        curvature_sum += (ep+em-2)/amplitude**2
    assert abs(curvature_sum-target) < 3e-6
    microscopic.append({'u':u,'zero_atom_fraction_formula':target,
                         'summed_positive_excitation_mass':mass,
                         'direct_cos_plus_sin_ground_energy_curvature':float(curvature_sum),
                         'absolute_curvature_residual':abs(curvature_sum-target)})

# A gapped magnetic dipole has a signed zero atom but nonnegative cyclic work.
sx = np.array([[0.,1.],[1.,0.]],dtype=complex)
sz = np.diag([1.,-1.]).astype(complex)
delta, coupling, field_stiffness = 1., .5, 1.
cpara = 2*coupling**2/delta
paramagnetic = []
for duration in [.5,2.,10.]:
    steps = 2048
    dt = duration/steps
    psi = np.array([1.,1.],dtype=complex)/math.sqrt(2)
    for k in range(steps):
        amplitude = .8*math.sin(math.pi*(k+.5)/steps)**2
        h = -delta*sx/2-coupling*amplitude*sz
        normh = math.sqrt(delta*delta/4+coupling*coupling*amplitude*amplitude)
        psi = math.cos(normh*dt)*psi-1j*math.sin(normh*dt)/normh*(h@psi)
    w = float(np.real(psi.conj()@(-delta*sx/2)@psi)+delta/2)
    assert -1e-12 <= w <= delta+1e-12
    paramagnetic.append({'cyclic_A_duration':duration,'final_material_work':w,
                         'norm_residual':abs(np.linalg.norm(psi)-1)})
for amplitude in [.01,.1,1.,10.]:
    shift = -math.sqrt(delta*delta/4+coupling*coupling*amplitude*amplitude)+delta/2
    full = field_stiffness*amplitude*amplitude/2+shift
    assert shift < 0
    assert full >= (field_stiffness-cpara)*amplitude*amplitude/2-1e-13
for xi in [.01,.1,1.,10.]:
    sigma = -cpara/xi+cpara*xi/(xi*xi+delta*delta)
    full = field_stiffness/xi+sigma
    assert sigma < 0 and full > 0

report = {'status':'PASS: deterministic finite constitutive, TE and microscopic diagnostics',
          'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'numpy':np.__version__,
          'units':'diagnostics D=epsilon0=gamma_baseline=omega_p=c=d=kB=hbar=1; pressure T=.1 where stated',
          'partial_fraction_max_residual':partial_residual,
          'signed_spectral_reconstruction_max_residual':spectral_residual,
          'square_pulse_checks':pulses,
          'smooth_shape_zero_area_step_diagnostics':5,
          'passive_domain_fraction_checks':domains,
          'relative_optical_difference_max_residual':relative_residual,
          'passive_completion_TE_examples':completion_reports,
          'gapped_atom_minimal_coupling_checks':microscopic,
          'gapped_atom_basis_dimension':nb*nb,
          'gapped_paramagnet_cyclic_work_checks':paramagnetic,
          'paramagnet_zero_atom':-cpara,
          'complete_field_plus_matter_zero_atom':field_stiffness-cpara,
          'quadrature':{'Gauss_Legendre_order':256,'q_cutoff':20,'nonzero_Matsubara_terms':30},
          'limits':'No interval certificates, actual-metal/temperature fit, full-k surface model, measured force, entropy differentiation, or independent review. Finite quadrature supports but does not prove uniform/domain theorems. Smooth-pulse admissibility and exact bounds are analytic.'}
print(json.dumps(report,indent=2))
