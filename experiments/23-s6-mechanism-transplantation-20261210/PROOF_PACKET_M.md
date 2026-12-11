# An autonomous polynomial logarithm cannot implement the radix matched swap

Revision M, 2026-12-11 UTC, third allocation of SAME ninth campaign. All previous75files remain immutable. Informal candidate proof, no independent validation, no originality/significance clearance, no S6. This targets an ENDPOINT, not J's ladder factorization or L's block-preserving pulse ensemble.

## 1. Precisely which endpoint and controls

Let d>=2, H_A=H_B=ell²(N_0). On C^d tensor H_A tensor H_B define the basis-permutation involution

    P_d |r,x,n> = |n mod d, floor(n/d), dx+r>,    0<=r<d.        (M1)

This is J's matched swap for the radix identification W_d|r,x>=|dx+r>. Let W_2 denote the TWO-mode polynomial Weyl algebra: finite complex sums of normally ordered monomials in a_A,a_A*,a_B,a_B*. The representation is its usual faithful action on finite-Fock vectors. A matrix-polynomial operator means an element of M_d(W_2), of ANY finite degree, not a polynomial approximation on a cutoff.

**M1 (centralizer rigidity).** If T in M_d(W_2) commutes with P_d on finite-Fock vectors, T is diagonal in the physical |r,x,n> basis. It need not be scalar; symmetric polynomials of dx+r and n are examples. No self-adjointness assumption is needed for this algebraic claim.

**M2 (autonomous endpoint obstruction).** No self-adjoint Hamiltonian extending any such finite-polynomial action on the finite-Fock span can obey exp(-itH)=e^(i phi) P_d for t!=0. This remains true after adding ANY fixed finite number of extra bosonic modes and finite-dimensional matter, provided the full finite-Fock span is a GRAPH CORE and the endpoint is P_d tensor IDENTITY on all these extra factors. This is an exact operator endpoint condition for arbitrary states, not a prepared ancilla condition.

M2 does NOT exclude a time-ordered finite polynomial pulse sequence, a different encoding/matched gate, a whole spatial circuit bypassing P_d, a nonpolynomial microscopic interaction, or a physically inequivalent tensor factorization. It excludes a large autonomous replacement of this particular J gate, including hiding its control in a polynomial clock that must return on its full algebra.

## 2. Fock difference coefficients and a fractional-root obstruction

For an integer h define the polynomial

    F_h(z)=product_(j=1)^h (z+j),                 h>0,
    F_0(z)=1,
    F_h(z)=product_(j=0)^(-h-1) (z-j),           h<0.             (M3)

A finite Weyl polynomial with fixed number shift h has amplitude polynomial(z) times sqrt(F_h(z)) on sufficiently large number states. Proof: each normally ordered monomial with that shift has this minimal raising/lowering factor times a falling-factorial polynomial. Sum the finitely many terms. This also proves uniqueness of the coefficient polynomial from infinitely many number states.

Use the encoded first number m=dx+r. A fixed encoded shift k has output residue r'=(r+k) mod d and physical A shift h_r(k)=(k+r-r')/d=floor((k+r)/d). Thus, for fixed r,k,l, the coefficient of T from |m,n> to |m+k,n+l>, written in encoded coordinates, is

    C_(r,k,l)(x,n) sqrt(F_(h_r(k))(x)) sqrt(F_l(n)),           (M4)

with C a polynomial in x,n. There are only finitely many k,l. If T commutes with the encoded ordinary SWAP, its (k,l) coefficient at (m,n) equals its (l,k) coefficient at (n,m). Set n=dy+s and square the equality. For sufficiently large nonnegative integers x,y this gives

    C_(r,k,l)(x,dy+s)^2 F_(h_r(k))(x) F_l(dy+s)
       = C_(s,l,k)(y,dx+r)^2 F_(h_s(l))(y) F_k(dx+r).         (M5)

Both sides are polynomials in complex variables x,y, so equality on the full sufficiently large integer grid implies a polynomial identity. Squaring complex amplitudes is legitimate; no positivity or absolute-value polynomial claim is used.

Suppose l>0. Choose s=0. The left factor F_l(dy) has a SIMPLE zero at y=-1/d, from dy+1. Its other roots are distinct. The right factor F_(h_0(l))(y) has only INTEGER roots, hence none at -1/d. The remaining F factors depend only on x, and the C factors are squared. If either side is nonzero, the multiplicity of the irreducible divisor dy+1 is therefore ODD on the left and EVEN on the right, impossible in C[x,y]. Thus C_(r,k,l)(x,dy)=0, which implies C_(r,k,l)=0 by injectivity of the substitution. This holds for every r,k.

For l<0 choose s=1, allowed because d>=2. Now F_l(dy+1) again has a simple dy+1 factor. F_(h_1(l))(y) has only integer roots, so the same odd/even divisor argument applies. ALL nonzero B shifts l vanish.

Finally commutation with SWAP says the (k,0) coefficient equals the (0,k) coefficient at exchanged inputs. For k!=0 the latter has a nonzero second shift and was just proved zero. Only k=l=0 remains. This is exactly diagonality in |r,x,n>, proving M1. Negative/fractional roots here are algebraic divisors used after an exact polynomial identity; no negative occupation is asserted physical.

## 3. Self-adjoint realizations and additional returned matter

If H is self-adjoint and exp(-itH)=e^(i phi)P_d, the spectral theorem implies P_d preserves D(H) and commutes with H there. Finite-Fock vectors lie in D(H) by the stated realization hypothesis and P_d permutes that span. Hence its polynomial restriction commutes on the finite span, and M1 makes that restriction diagonal.

A real diagonal polynomial action on the complete occupation basis has a unique self-adjoint closure: the direct-sum multiplication operator with its maximal square-summability domain, whose finite basis span is a graph core. Thus no different self-adjoint extension can turn it into a nondiagonal endpoint. Its propagator is diagonal and cannot equal P_d. This proves M2 without assuming generic polynomial essential self-adjointness or a fictitious common domain. Stability/compact resolvent would further restrict H and cannot evade the obstruction; no unstable construction is proposed.

For extra bosonic/finite matter, expand the finite polynomial in linearly independent normally ordered extra-mode monomials and finite-matrix units. Commutation with P_d tensor I forces EACH two-mode matrix-polynomial coefficient to commute with P_d, so M1 applies to each. The resulting operator is a direct sum over the active labels |r,x,n>, acting only on extra factors within each block. A self-adjoint realization must respect this decomposition if finite-Fock vectors are a core (this additional CORE hypothesis is imposed for the extra-matter statement). Indeed the block projections preserve the core and commute with the symmetric operator; graph-core closure makes them commute with the self-adjoint H. Its propagator cannot change active labels. Extra modes returned as full identities therefore do not supply this autonomous polynomial gate.

The core condition excludes exotic self-adjoint extensions that couple disjoint formal blocks through domains at infinity. Such an extension would itself be an additional physical premise, not a finite polynomial controller specified by its formal expression. The extra-matter statement does not assert uniqueness for arbitrary operator-valued diagonal polynomial blocks without that condition.

## 4. Sharpness and meaning

d=1 is different: the ordinary mode SWAP has a positive coercive quadratic beam-splitter generator (J's ordinary-swap formula). The fractional divisor -1/d has become an integer and the proof no longer gives a mismatch. J supplies the other sharp comparison: for d>=2 a nonpolynomial finite-band self-adjoint generator DOES implement P_d. The result therefore detects an arithmetic distinction of this endpoint that a generic finite-bandwidth argument misses.

This is not the earlier assertion that b*b=dN+R has no polynomial factor. We did not postulate any oscillator ladder, CCR, invariant-shell graph, pulse angle or spectrum. The exact endpoint's polynomial centralizer itself is too small. Whether this specific rigidity statement is already implicit in generalized-Bose/Hilbert-hotel theory remains a priority question; no new/first language is warranted. The full spatial router with time-dependent polynomial controls remains OPEN.
