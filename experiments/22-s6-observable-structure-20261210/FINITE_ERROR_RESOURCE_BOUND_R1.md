# Finite-energy approximation requires divergent cut resources — working R1

2026-12-11 UTC. Complete proposed scoped derivation, awaiting hostile review and exact closest-priority clearance. This extends the ordinary-oscillator thermal-flow proof to an operational finite-error statement. It does not extend it to arbitrary continuous-time drives, open channels, initialized-only auxiliaries or nonuniform spatial geometry. Natural logarithms; trace-norm errors below are full, not half, trace norm.

## 1. Additional premises and resource being bounded

Use finite d-level data and ordinary positive-frequency oscillator auxiliaries on Z as in THERMAL_FLOW_PROOF_R1.md. Work in the vacuum incomplete tensor-product Hilbert space, with one chosen data vacuum and all oscillator vacua. Let K be the nonnegative sum of oscillator energies; finite data carry zero reference energy. The target S is the right data shift and identity on the full auxiliary algebra. It is a unitary on this Hilbert space.

For this quantitative theorem assume every circuit gate fixes its local vacuum up to a phase (which can be removed). This ensures the infinite finite-depth circuit U is a unitary in the same vacuum representation. It is an extra premise; the earlier exact algebraic theorem does not need it. It is enough instead to specify a well-defined global unitary U with the stated circuit factorization and finite-output probe properties.

At a fixed cut factor U=(U_L tensor U_R)V as in the earlier proof. Let a finite interval I contain the support of V, with n data sites and m>=1 oscillator modes, minimum frequency omega_*>0, and D=d^n. Suppose

    ||V^dag K_I V-K_I||<=B<infinity.                 (F1)

The norm is that of the bounded extension of the quadratic-form difference. A sufficient gate-level premise is a bounded absolute energy kick b_G per original gate: finite-word factorization bounds B by the sum of b_G over that word, counting inverses and repetitions. The inverse has the same kick norm. B is a finite-cut calibration resource, not net work of an infinite drive, battery energy, run time, or controller description length.

For E>0 define

    epsilon_E=||U(.)U^dag-S(.)S^dag||_(diamond,E),

where the supremum includes all input/reference states with mean K<=E, and the norm on outputs is full trace norm. Degeneracy of the global zero-energy data sector causes no difficulty; the conditional-entropy Hamiltonians used below are on finite reference regions and have finite ground degeneracy.

## 2. A coherent energy-rescaling lemma

For any two unitaries U,S on a common Hilbert space with K>=0 admitting a ground state, assume epsilon_E<=sqrt(2). Set W=S^dag U, q=sqrt(1-epsilon_E^2/4), and fix a pure ground state rho0. For every state rho of mean energy <=E, purification and the pure-state trace-distance formula give

    |Tr(W rho)|>=q.

Apply the same inequality to (rho+rho0)/2. Writing z=Tr(W rho), z0=Tr(W rho0), and using |z|,|z0|<=1 yields

    Re(z conjugate(z0))>=2q^2-1=1-epsilon_E^2/2>=0.

Since z0!=0, theta=arg z0 is one common phase, independent of rho. Dividing by |z0|<=1 and using the displayed nonnegative lower bound proves

    Tr rho A<=epsilon_E^2,
    A=(U-exp(i theta)S)^dag(U-exp(i theta)S)>=0.     (F2)

For a state rho' of mean energy E'>E, mix it with rho0 with weight p=E/E'. Positivity of A and (F2) give Tr(rho' A)<=epsilon_E^2 E'/E. The E'<=E case is already (F2). For any purification of rho', the half trace distance between U and S outputs is bounded by the norm of their phase-aligned vectors, hence by

    epsilon_E sqrt(max(1,E'/E)).                   (F3)

This is a self-contained lemma in the established energy-constrained channel-norm framework, not a claimed new norm or general statement for noisy channels. Ancilla-assisted testing is load bearing in the short proof. A classical rare-event mixture argument alone would give the weaker linear E'/E scaling.

## 3. A finite probe and its information deficit

Prepare the maximally mixed data state and oscillator Gibbs states at beta on I, purify each site locally, and prepare the vacuum outside I. This is a normal finite-energy input with E_beta<=m/beta. Only finitely many output sites differ from the vacuum because the gates preserve the vacuum and have strict finite depth/range. Use all physical outputs on each side of the cut, and only the finite references R_L,R_R belonging to I. Write

    chi(U)=1/2 [I(R_L:P_R)-I(R_R:P_L)].

Half-circuit output unitaries leave these mutual informations unchanged. V acts only in I, so the earlier finite-region Gibbs proof applies literally, with

    |chi(U)|<=2 sqrt(m beta B)+3 beta B.             (F4)

There is no appeal here to an infinite-energy input, divergent half-chain entropy or a thermodynamic-limit subtraction. The target gives chi(S)=log d: exactly one locally purified data factor crosses the cut, all auxiliaries return, and references outside I are pure/absent.

By (F3), the two full probe outputs have half trace distance at most

    t=epsilon_E sqrt(max(1,m/(beta E))).             (F5)

Their reference marginals are identical. Thus the difference of each mutual information equals minus the difference of S(R_side|P_other_side). The reference energy is <=m/beta. An upper bound on maximum entropy of a finite reference with at most n data sites and m modes at energy x is

    F(x)=log D+m[1+log(1+x/(m omega_*))].

Indeed discard correlations, use the entropy g(N)<=1+log(1+N) of each oscillator, and apply concavity to the energy allocation, replacing frequencies by their minimum. Zero-energy finite data add log D.

For 0<t<1/2, put delta=t/(1+2t). Winter, arXiv:1507.07775v6, Meta-Lemma17, with epsilon=t and epsilon'=2t, gives the following common upper bound on each conditional-entropy difference:

    C(t,beta)=(4t+4delta){log D+m[1+log(1+1/(beta omega_* delta))]}
          +(1+2t) h(2t/(1+2t))+2h(delta),           (F6)

where h is the binary entropy in nats. The same bound works if actual trace distance is smaller than t. It involves energy of the conditioned finite reference, not energy or dimension of the physical output half. The theorem permits finite ground degeneracy; alternatively the finite-data part can be separated by conditional-entropy chain rules. The factor 1/2 in chi cancels the sum of the two common bounds.

Combining (F4)--(F6) proves the explicit resource/error constraint

    log d<=2 sqrt(m beta B)+3 beta B+C(t,beta)        (F7)

for every beta>0 for which t in (F5) is below 1/2. If epsilon_E=0, take t down to zero at fixed beta. This is a conditional experimentally meaningful discrimination inequality: all geometry, frequencies, channel error convention and the calibrated finite-word kick B must be specified. It is not a numerical laboratory prediction or an efficient entropy-estimation protocol.

## 4. Divergence rate at fixed geometry

Fix d>=2, a common finite I (hence m,n), omega_*, and E>0. Consider any sequence of such circuits with epsilon=epsilon_E decreasing to zero and bounds B=B_epsilon. Then B must diverge. Otherwise choose a fixed beta so small that the first two terms of (F7) stay below log(d)/4 uniformly; (F5) tends to zero and (F6) tends to zero, a contradiction.

Set x=log d and

    a=min{x^2/[256(m+1)],x/24}>0.

Choose beta=a/B. For B large, t=epsilon sqrt(mB/(aE)), and 2 sqrt(ma)+3a<=x/4. Thus C>=3x/4. This already gives an explicit implicit lower bound through (F6). A simple asymptotic consequence is

    liminf_(epsilon->0) epsilon^2 B log^2(1/epsilon)/E
       >=(a/m) [3x/{4(24m+4)}]^2 >0.              (F8)

Here is the constant audit. Along any subsequence with B>E epsilon^-2, the scaled quantity tends to infinity. On the remaining subsequences B<=E epsilon^-2 and eventually B>=aE/m, so t>=epsilon. If t>=1/4 then the scaled quantity again diverges. For t<1/4, delta is between (2/3)t and t, and L=log(1/epsilon) gives

    log D+m[1+log(1+B/(a omega_* delta))]<=3m L+O(1).

Furthermore (1+2t)h(2t/(1+2t))+2h(delta)<=4tL+O(t), since t>=epsilon. Therefore C(t,a/B)<=(24m+4)tL+O(t). On a subsequence with finite scaled limit, tL is bounded, so O(t) vanishes. Combining C>=3x/4 with the formula for t proves (F8), including the stated constant. Frequencies, data dimension and E enter finite offsets and the threshold of the asymptotic regime; (F7) is the usable finite-parameter statement.

Thus fixed circuit geometry cannot uniformly approximate the forbidden data shift with bounded cut energy kicks. This is a lower bound up to logarithms, not an exact optimal constant or a closed classification of approximate bosonic QCAs. Growing spatial depth/range/reference dimension can evade the fixed-geometry corollary and is explicitly represented by (F7).

## 5. Open obligations

Check the global-unitary representation, finite-probe localization, phase lemma and Winter import independently; compare established energy-constrained unitary discrimination and resource bounds. The source proves continuity, not this circuit obstruction. No independent adversarial review, novelty clearance, formal proof, S6 result, universal physical implementability, or battery-energy lower bound is claimed. The corresponding statement for merely asymptotically unit energy gain without uniform B remains the earlier exact no-go; it does not supply this uniform finite-error bound.
