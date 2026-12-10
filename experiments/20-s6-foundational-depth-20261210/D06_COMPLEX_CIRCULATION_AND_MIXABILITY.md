# Complex circulation: an exact classical-subclass boundary

2026-12-10, 20:56 UTC. This is a transported consequence of an established probability theorem and a new parent-question discriminator, not a universal quantum-bath no-go. No priority clearance or independent validation. All times/frequencies use hbar=1.

## 1. A minimal complex-spectrum test

Keep qutrit populations fixed and multiply rho_01, rho_12 and rho_20 by

    z(t)=exp[-gamma t-i mu t], t>=0,

with conjugates on reversed edges. Here gamma>0 and mu is real. Let U=diag(1,exp(2pi i/3),exp(4pi i/3)). The generator equals

    a(Ad_U-Id)+b(Ad_(U^dag)-Id),
    a=gamma/3+mu/sqrt(3), b=gamma/3-mu/sqrt(3).

Thus a,b>=0, equivalently gamma>=sqrt(3)|mu|, is sufficient for a CPTP semigroup. It is also necessary: the conditional Choi matrix on the two-dimensional diagonal traceless subspace has eigenvalues proportional to gamma+sqrt(3)mu and gamma-sqrt(3)mu. Equivalently, the circulant channel's three probabilities are the inverse three-point Fourier transform of (1,z,z*); their initial derivatives are a,b. Nonnegative probabilities for all small positive t require both rates nonnegative.

The sum of the three oriented coherence frequencies is 3mu. Adding any finite diagonal system Hamiltonian adds a gradient E_j-E_k, whose cycle sum is zero. Nonzero circulation is therefore a dissipative complex-mode test, not removable coherent drift. At |mu|=gamma/sqrt(3) there is just one unitary jump; at strict inequality the two jump directions are present. D01 does not exclude these cases: their total jump intensity is scalar.

## 2. Correct inverse object for a commuting static bath

Assume conditional bath Hamiltonians H_0,H_1,H_2 strongly commute, the initial state is normal and fixed, and H=sum_j |j><j| tensor H_j. Their joint spectral probability law supplies random real energies E_j. Define

    X_01=E_0-E_1, X_12=E_1-E_2, X_20=E_2-E_0.

Every X has Cauchy location mu and scale gamma, by uniqueness of characteristic functions and the negative-time conjugate extension. They obey X_01+X_12+X_20=0 almost surely. No independence of the gaps is assumed or implied by the three one-dimensional marginal characteristic functions.

Writing X_e=mu+gamma Z_e gives three standard Cauchy marginals with

    Z_01+Z_12+Z_20=-3mu/gamma almost surely.                 (1)

Theorem4.2 of Puccetti--Rigo--Wang--Wang, arXiv:1704.02660v2, states that n standard Cauchy variables admit a joint law with constant sum C if and only if |C|<=n log(n-1)/pi. This is an imported established theorem; its full technical proof has not been independently reconstructed here. Applying it at n=3 proves the exact criterion

    commuting static realization exists iff |mu|/gamma<=log(2)/pi. (2)

For sufficiency, take the joint mix supplied by that theorem. On L2 of its probability measure, set E_0=0, E_1=-X_01, E_2=-X_01-X_12. Then E_2-E_0=X_20. Replace every energy by E_j-min(E_0,E_1,E_2). These measurable finite-almost-sure multiplication functions are nonnegative and self-adjoint on their maximal domains, with dense bounded-energy cutoffs. The constant initial wavefunction1 is a unit vector and a normal pure state. The common pointwise floor changes no energy difference, so the reduced channels are exactly the target. A singular joint probability measure is allowed; no density with respect to Lebesgue measure is required. This is a positive-H construction, without finite-energy or efficient/local realization claims.

For necessity, the joint spectral theorem gives exactly (1); the same imported theorem excludes every proposed joint law outside (2). The endpoint is included. The distinction between an n-center (average) and a constant sum has been kept: the factors of3 cancel in (2).

## 3. A finite quantile-bound certificate for one excluded instance

Choose gamma=1, mu=3/10. Complete positivity holds since 3mu^2=27/100<1. The elementary quantile bound in Proposition3.3/Corollary3.4 and Example4.1 of the same primary source requires any three-Cauchy average center c to satisfy, for alpha in(0,1/3),

    |c|<= log[sin(2pi alpha)/sin(pi alpha)]/[pi(1-3alpha)].

At alpha=1/100 the right side is log[2cos(pi/100)]/[(97/100)pi], at most log2/[(97/100)pi]. The strict elementary bounds log2<7/10 and pi>3 give an upper bound 70/291<3/10. This is an exact rational obstruction to the commuting static subclass for this instance, not a floating-point fitting failure. The companion script checks the rational comparisons and the CP rates' squared inequality. The sharp threshold is supplied by the full imported mixability theorem, not proved by this one finite dual certificate.

## 4. What this changes, and what remains unresolved

The two relevant thresholds differ:

    log2/pi approximately0.220636 < 1/sqrt(3) approximately0.577350.

The classically excluded interval is physically admissible as a GKLS one-time law. A quantum bath with noncommuting conditional Hamiltonians might still realize it; D05 demonstrates why a commuting-model obstruction cannot be promoted without proof. The exact positive-H existence question for mu/gamma=3/10 is a concrete remaining parent test. The pure one-direction endpoint is a particularly sparse-noise test.

Conversely, nonzero circulation below log2/pi really is possible even with static commuting energies and a positive completion. Cauchy locations are not finite means; their nonadditivity under dependent summation invalidates an initially tempting claim that all static frequencies must be Hamiltonian gradients. The correct object is a joint marginal-feasibility problem, not separately chosen Cauchy fits or an assumed unique multivariate Fourier inverse. No claim is made that general classical time-dependent noise is ruled out; the Poisson representation already provides it. No process-tensor or quantum-regression claim is made.

This reframing narrows the unresolved complex-spectrum obstruction without declaring failure of the broad parent question. Reopening lever: a positive noncommutative joint-marginal analogue, an explicit conditional-H construction in the excluded interval, or a necessary operator-valued inequality that survives noncommutation. Repeating static energy sampling cannot answer that question.
