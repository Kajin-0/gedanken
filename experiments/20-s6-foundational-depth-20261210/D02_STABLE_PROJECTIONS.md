# Positive autonomous dilation of faithful replacement and projection laws

Provisional complete construction D02, 2026-12-10. Same model as D01: finite S, fixed normal environment independent of rho, self-adjoint H>=0, no finite mean-energy assumption. This realizes one-time channel semigroups, not Markov process tensors under interventions. The scalar Cauchy dephasing mechanism and channel-order mathematics are established ingredients; originality of this application is unresolved.

## 1. A finite cyclic lift of a channel projection

Let P be a CPTP map with P^2=P. Suppose for some integer N>=2, N P-Id is completely positive. Then

    Psi=(N P-Id)/(N-1)

is CPTP. Fix any finite Kraus isometry W:S->S tensor C^r for Psi. In S+B, take mutually orthogonal environment flags: one initial bath vector0 and N-1 copies of C^r. Thus dim B=1+(N-1)r. Define isometries V_0 psi=psi tensor0 and V_n psi as W psi in bath flag n for 1<=n<=N-1. Their ranges C_n are mutually orthogonal. On C=direct sum C_n define a unitary R by R V_n=V_(n+1 mod N); take R=I on C^perp. Its distinct N root-of-unity spectral projections on C are P_k, each rank d.

The pinching E_R(X)=sum_k P_k X P_k on C equals N^-1 sum_(n=0)^(N-1) R^n X R^-n. For input X=V_0 rho V_0^dag,

    Tr_B E_R(X)=[rho+(N-1)Psi(rho)]/N=P(rho).                  (1)

This is a finite unitary/isometric construction, not a claim that the original physical channel is unitary or that the environment returns.

## 2. Positive direct-integral Hamiltonian

Let x_0,...,x_(N-1) be independent real Cauchy variables with scale gamma/2, gamma>0. Use E=B tensor L2(R^N,dx) with normalized initial vector

    eta=|0> tensor sqrt(product_k [(gamma/2)/(pi(x_k^2+(gamma/2)^2))]).

Set m(x)=min(0,x_0,...,x_(N-1)), and define fiber Hamiltonians

    H(x)=sum_k [x_k-m(x)]P_k on C, and 0 on C^perp.            (2)

Each H(x) is a finite nonnegative matrix, measurable in x. Its direct integral is self-adjoint and nonnegative on the maximal multiplication domain. Vectors of compact x support lie in that domain and are dense, so no improper state or nonexistent generator is used. The initial eta is a normal unit vector, although it is outside the energy form domain.

On the initial active subspace, the common scalar m(x) cancels from conjugation. For k!=l, the Cauchy Fourier identity gives E exp[-it(x_k-x_l)]=exp(-gamma|t|). Partial trace over the continuous label therefore yields, exactly,

    E_x[U_x(t) X U_x(t)^dag]=e^-gamma|t| X+(1-e^-gamma|t|) E_R(X).

Using (1), the observed S map for every t>=0 is

    T_t=e^-gamma t Id+(1-e^-gamma t)P=exp[gamma t(P-Id)].      (3)

No fresh bath, clock or control sequence appears. Continuity at t=0 follows from the strongly continuous unitary group, even though the reduced map has a dissipative right derivative. For N>=2, each initial system vector has equal spectral weight1/N in each P_k, by Fourier orthogonality of the cyclic code. Since x_k-m(x)>=(x_k-x_l)_+ and the Cauchy difference has infinite first positive moment, every normalized system input has infinite mean total energy. This is the precise singular resource, not a physical finite-energy thermal model.

## 3. Any faithful replacement target

For P_sigma(rho)=sigma Tr rho, its unnormalized Choi matrix is sigma tensor I in the output-first convention of D01. Let |I>> be the vectorized identity. If sigma>0, the rank-one Schur complement says

    N J_P-|I>><<I|>=0 iff N>=<<I|J_P^-1|I>>=Tr(sigma^-1).

Thus any integer N>=Tr(sigma^-1) supplies the construction, including irrational spectra and nonuniform sigma. This is an exact threshold for this **channel-order step**, not optimal ancillary dimensions or every conceivable Hamiltonian dilation. A rank-deficient sigma cannot satisfy it; independently, exact replacement then exponentially depletes a nonzero positive population and is ruled out by the known semibounded long-time theorem. Consequently, within the replacement family, **a stable normal autonomous dilation exists exactly when sigma is faithful** (the one-dimensional trivial case is harmless).

The earlier rational Fourier-slot construction, checked in check_reset_lift.py, is a different explicit finite lift and remains preserved. The present channel-order route is cleaner and covers all faithful spectra directly; it does not retroactively turn those finite checks into a proof of this construction.

## 4. Broader projection laws and scope

For a finite-dimensional CPTP projection P preserving a faithful state, its unital dual E=P^* has a fixed-point algebra: for A in its range, E(A^dag A)-A^dag A>=0 has zero expectation in a faithful invariant state, hence is zero. The multiplicative-domain equality gives bimodularity and closure of the range under products. Standard finite-dimensional algebra decomposition therefore yields a direct sum of noiseless left factors and faithful reset states on right factors. In that form the Choi support contains |I>>, so some finite N P-Id is CP and (3) applies. Conversely, N P-Id CP implies P(I/d)>=(1/N)I/d, a faithful invariant state. These are standard conditional-expectation facts, not new structural algebra claims.

The exact parent problem still exceeds this class. Arbitrary faithful-invariant-state generators need not be projections or have a single decay rate; D01 already supplies faithful laws with a local obstruction. Trotter products of separate constructions do not automatically give one fixed self-adjoint positive H. Noncommuting Hamiltonian drift is also not silently appended as a driven operation. The resulting distinction is genuine but scoped: lower spectral boundedness alone permits some exact nonunital relaxation, while finite mean-energy regularity forbids all exact dissipative laws. Independent priority/correctness review is pending.
