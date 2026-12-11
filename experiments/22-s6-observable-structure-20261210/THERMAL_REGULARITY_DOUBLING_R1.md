# Thermal regularity is spectral doubling — working R1

2026-12-11 UTC. Proposed proof, not an originality claim. This identifies the precise spectral premise used in GENERAL_SPECTRAL_REGIMES_R1.md. It does not classify all spectra outside that premise.

Let h>=0 have compact resolvent, a nonempty finite-dimensional ground eigenspace, and finite Z(beta)=Tr exp(-beta h) for every beta>0. Set N(E)=Tr 1_[0,E](h). The following conditions are equivalent:

1. For some beta0,C0>0, beta Tr(h exp(-beta h))/Z(beta)<=C0 for 0<beta<=beta0.
2. For some E0,D<infinity, N(2E)<=D N(E) for all E>=E0.

These are uniform bounds, not merely bounds along a subsequence. Condition 2 is the standard doubling property of the cumulative spectral counting function; it is not being introduced as a new mathematical notion.

## 1 implies 2

Choose a=max(1,2C0), beta=a/E, and E large enough that beta<=beta0. Under the Gibbs distribution, Markov's inequality gives Pr(h>E)<=C0/a<=1/2. Therefore

    N(E)>=sum_(E_n<=E) exp(-beta E_n)>=Z(beta)/2.

Also N(2E)<=exp(2a) Z(beta), since every term below 2E contributes at least exp(-2a) to Z. Consequently

    N(2E)/N(E)<=2 exp(2a).

## 2 implies 1

Take E=1/beta>=E0. Split the trace for Z(beta/2) into [0,E] and intervals (2^k E,2^(k+1) E], k>=0. Iterating doubling yields

    Z(beta/2)<=N(E) C_D,
    C_D=1+sum_(k>=0) D^(k+1) exp(-2^(k-1))<infinity.

Meanwhile Z(beta)>=exp(-1)N(E). With E_u=Tr(h exp(-u h))/Z(u), monotonicity of E_u gives

    (beta/2) E_beta
       <=integral_(beta/2)^beta E_u du
       =log[Z(beta/2)/Z(beta)]<=log(e C_D).

Thus beta E_beta<=2 log(e C_D) uniformly. Differentiation of Z at positive beta is legitimate because finite Z(beta/2) dominates the needed energy moments. This completes the equivalence.

## Consequence and boundary

The thermal-flow obstruction proved in the companion files therefore holds for every local spectrum with eventual doubling, including irregular examples not possessing an exact Weyl coefficient. The implication is useful because it specifies which state-counting information the energy constraint actually needs. An arbitrary finite partition function is insufficient. The stretched-exponential constructive countermodels are non-doubling, but non-doubling alone has not been proved sufficient for trivialization. No dichotomy for all compact-resolvent Hamiltonians is claimed.
