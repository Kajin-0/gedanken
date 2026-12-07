# Finite-amplitude shell-invisible thermodynamics and coexistence obstruction

2026-12-07. Exploratory conditional theorem, not a publication or priority claim. Builds on WEAK_INTERACTION_AND_CURVATURE.md but uses a different, shrinking-notch family. No external computation expenditure.

## 1. Scope

Three-dimensional classical monatomic particles with a hard core of radius b>0 (minimum allowed pair separation b), stable finite-range baseline pair potential v0 whose negative part is bounded by M and supported within radius L. Assume a periodic FCC reference with nearest-neighbor distance d>b and fixed reference density rho0 in the interior of admissible densities. Its squared shell distances in units d^2 are integers. If it is a global baseline T=0 enthalpy minimizer at the stated pressure, it stays one; fixed-density energy minimization at rho0 is sufficient for the zero-temperature result. Baseline crystallization or solid-liquid coexistence existence is NOT proved. Assume standard thermodynamic limits and the hypotheses of the Lebowitz-Penrose positive-type Kac theorem for v0. The class is deliberately narrower than the earlier stable tempered class. Neither actual Coulomb compounds nor quantum particles are covered.

## 2. Shrinking-notch construction

Let phi be nonnegative radial smooth compactly supported in the unit ball with integral over R^3 equal to one and nonnegative Fourier transform. Such a phi is obtained by convolving a nonnegative radial smooth bump supported in the half-unit ball with its reflection, then normalizing. Write phi also for its radial profile. Let x=r/d and h_R(r)=R^-3 phi(x/R), R>=2. Integral h_R d^3r=d^3. Let p be a C-infinity even notch profile equal to one on [-1/2,1/2], zero outside (-1,1), and 0<=p<=1. Choose eps_R=(1/4)R^-1/4, q_eps(y)=1-sum over integers m of p((y-m)/eps). Supports are disjoint. Set w_R(r)=h_R(r) q_eps(x^2). Then 0<=w_R<=h_R, and w_R vanishes in a neighborhood of every FCC shell and at the origin. Ground-state energy and all static local derivatives at the reference (strain/displacement of any fixed finite order) remain identical, assuming these baseline derivatives exist; nonnegative lambda preserves stability and the reference minimizer. Each perturbation is smooth and compactly supported.

The chain rule gives ||w_R||_inf=O(R^-3), d||w_R'||_inf=O(R^-2/eps)=O(R^-7/4), d^2||w_R''||_inf=O(R^-1/eps^2)=O(R^-1/2). For full spatial Hessian the w'/r term is also bounded: explicitly differentiating q(|x|^2) gives 2 delta_ij q' + 4 x_i x_j q'', hence the same estimates; phi is smooth radial. These are perturbation norms, not norms of a hard-core potential itself.

Deficit: h_R-w_R>=0. Substitute y=x^2 and note the radial volume element yields
    D_R/d^3 = 2 pi R^-3 integral_0^(R^2) sqrt(y) phi(sqrt(y)/R) [1-q_eps(y)] dy.
The integrand weight before the bracket is bounded by R ||phi||_inf, and the union of notch intervals within [0,R^2] has length <=2 eps (R^2+2). Thus D_R=O(d^3 eps). No renormalization of w_R is needed. For any fixed lambda>=0, interaction differences from baseline vanish in uniform C2, but their integrals converge to lambda d^3.

## 3. Uniform finite-amplitude pressure comparison (no crystal RDF assumption)

Let beta=1/(k_B T), z be the grand canonical activity including the thermal wavelength (units inverse volume), and p_GC=(k_B T/V) log Xi. For an allowed configuration, hard-core packing bounds the number of particles within L of an inserted particle by a constant n_L (e.g. (1+2L/b)^3 by disjoint balls of radius b/2). Hence its baseline insertion energy is >=-C, C=M n_L. Any nonnegative extra potential can only improve this lower bound. For two sequential allowed insertions, total insertion energy >=-2C; forbidden insertions have Boltzmann factor zero.

The grand canonical two-point factorial density is z^2 times the expectation of the two-particle insertion Boltzmann factor in the original ensemble, obtained directly by expanding the grand partition sum. Therefore rho^(2)(x,y)<=z^2 exp(2 beta C), uniformly in V, R, and the interpolation between the two nonnegative added potentials (free boxes, with thermodynamic limit). This is an elementary hard-core insertion bound, not a general canonical Ruelle estimate.

Interpolate v_t=v0+lambda[w_R+t(h_R-w_R)], 0<=t<=1. Differentiate pressure with respect to t:
    dp_GC/dt = -lambda/V E_t sum_{i<j}(h_R-w_R)(r_ij).
Using the factorial density bound and the integral D_R,
    0 <= p_w(T,mu)-p_h(T,mu) <= (lambda/2) z^2 exp(2 beta C) D_R.
The same holds in the thermodynamic limit. For fixed T>0, mu and lambda, the right side vanishes; locally uniform on compact positive-temperature/chemical-potential sets with bounded z. The constant grows severely as T->0; it is NOT uniform in T. This avoids assuming annular decorrelation, controlling coexistence fluctuations, or exchanging lambda and R limits. The result is finite amplitude at any fixed nonnegative lambda under the model assumptions.

## 4. Thermodynamic limit

Lebowitz & Penrose (1966), J. Math. Phys. 7, 98–113, DOI https://doi.org/10.1063/1.1704821, establishes the positive-Fourier Kac limit: canonical free-energy density tends to the convex envelope of f0(T,rho)+lambda d^3 rho^2/2. Since f0 is already the equilibrium convex free-energy density and lambda>=0, the envelope is the function itself. Standard equivalence with the grand pressure gives
    p_infty(T,mu)=sup_rho [mu rho-f0(T,rho)-lambda d^3 rho^2/2].
One can justify this pressure limit from canonical pointwise convergence: the lower pressure bound follows by testing a fixed density, and the upper follows from the Fourier lower bound on the conventional positive-type Kac interaction energy per volume, lambda d^3 rho^2/2 - lambda h_R(0)rho/2, in a periodic box (then thermodynamic limit). The error vanishes uniformly over hard-core bounded densities. Use ensemble equivalence and boundary-condition independence under the stated short-range/tempered assumptions. The pressure comparison in section 3 gives exactly the same limiting pressure for the shell-notched family.

By convex conjugacy, the limiting canonical free energy at interior admissible densities is f_infty=f0+lambda d^3 rho^2/2. In detail, p_R converge locally uniformly as finite convex functions; at an interior density with finite supporting chemical potential for f_infty, choose two chemical potentials on either side of the supporting set with limiting subgradients strictly bracketing rho. Then maximizers of mu rho-p_R lie in that compact interval for large R, and uniform convergence gives convergence of the conjugates. This requires interior density and usual thermodynamic equivalence; no claim at close packing or vacuum endpoints.

Thus for fixed T>0, lambda>0, interior rho,
    lim_R [f_w(T,rho)-f0(T,rho)] = lambda d^3 rho^2/2 > 0.
This is a finite-amplitude free-energy discontinuity in the uniform C2 interaction-perturbation topology with exact all-order static crystalline equivalence. It is NOT yet a discontinuity of a single melting temperature. Ordinary Kac thermodynamics is established prior art; candidate contribution is its extension to a shrinking-notch family with exact reference static invisibility and the resulting noncommuting limits.

## 5. Negative result: density-jump preemption in the limiting equilibrium theory

Suppose at some fixed positive T the baseline has a solid/liquid tie line on rho in [rho_-,rho_+] with 0<rho_-<rho_+, f0=mu0 rho-P0. This is a conditional input, not a crystallization proof. Write a=lambda d^3>0. Then f_infty=mu0 rho-P0+a rho^2/2 on that interval. It is strictly convex, not affine. The pressure is differentiable in mu there, with unique density
    rho(mu)=(mu-mu0)/a,
    P(mu)=P0+(mu-mu0)^2/(2a)=P0+a rho^2/2.
Hence the baseline single coexistence pressure is replaced in the limiting equation of state by an interval
    P_- = P0+a rho_-^2/2, P_+ = P0+a rho_+^2/2,
    width = a(rho_+^2-rho_-^2)/2.
The unique equilibrium density varies continuously across this interval. Strict convexity of f_infty precludes a macroscopic density jump in the limiting equation of state. It does not establish disappearance of crystalline order, absence of first-order transitions at each finite R, absence of equal-density transitions, microstructure/domain sizes, or microscopic phase morphology. The baseline mixed-phase free energy participates in the limit; comparing only homogeneous phase branches is insufficient. This is a negative result for using this particular family to prove a simple finite-amplitude shift of the equilibrium melting point. Do not interpret it as proof that all perturbations preempt melting.

## 6. Noncommuting zero-temperature and weak-interaction limits

At the reference interior density rho0, assume baseline ground-state energy per volume e0(rho0) exists, is attained in the thermodynamic limit by the reference crystal, and f0(T,rho0)->e0(rho0) as T->0. Assume the corresponding zero-temperature free-energy limits for each fixed R (standard ground-state limit; must be justified if changing model). For each R the reference is untouched and nonnegative perturbations cannot lower any energy, so e_w,R(rho0)=e0(rho0). The positive-T result then gives
    lim_T->0 lim_R->infty [f_w,R(T,rho0)-f0(T,rho0)] = a rho0^2/2,
    lim_R->infty lim_T->0 [f_w,R(T,rho0)-f0(T,rho0)] = 0.
The limits fail to commute by a finite amount even though every local static lattice derivative is unchanged. A thermodynamic-limit-first order is implicit throughout. No claim of a finite-temperature discontinuity for a fixed R; no quantum ground-state equivalence.

## 7. Numerical check of the notch deficit

Executed in Python with NumPy/SciPy, dimensionless d=1. To simplify the radial quadrature use the compact polynomial profile phi(t) proportional to (1-t)^6 (35t^2+18t+3) for 0<=t<=1, normalized by its spatial integral. This is a numerical envelope example, not the smooth-convolution construction used in the theorem. The notch p is one for |u|<=1/2, zero for |u|>=1, and logistic(1/t-1/(1-t)) for t=2|u|-1 in (0,1). Its integral is exactly 1.5 by symmetry. The quadrature splits each notch at its plateau boundaries, 64 Gauss-Legendre nodes per piece, handles half notches at y=0,R^2. Computed D_R/d^3 and D_R/(d^3 eps_R):

| R | eps_R | deficit | deficit/eps |
|---:|---:|---:|---:|
| 4 | .1767766953 | .2554399431 | 1.4449865275 |
| 8 | .1486508894 | .2217038524 | 1.4914397977 |
| 16 | .125 | .1873504850 | 1.4988038797 |
| 32 | .1051120519 | .1576510522 | 1.4998380240 |
| 64 | .0883883476 | .1325806107 | 1.4999783815 |
| 128 | .0743254447 | .1114879546 | 1.4999971417 |

Replay:
```python
import numpy as np
from scipy.special import roots_legendre, expit
from scipy.integrate import quad
from math import pi
z,wt=roots_legendre(64)
norm=4*pi*quad(lambda t:t*t*(1-t)**6*(35*t*t+18*t+3),0,1,epsabs=1e-13)[0]
def notch(u):
    t=2*np.abs(u)-1
    out=np.ones_like(t)
    mask=(t>0)&(t<1)
    out[t>=1]=0
    tt=t[mask]
    out[mask]=expit(1/tt-1/(1-tt))
    return out
for R in [4,8,16,32,64,128]:
    eps=.25*R**(-.25)
    n=np.arange(1,R*R)
    val=0.
    for lo,hi in [(-1,-.5),(-.5,.5),(.5,1)]:
        u=(lo+hi)/2+(hi-lo)/2*z
        y=n[:,None]+eps*u[None,:]
        t=np.sqrt(y)/R
        phi=(1-t)**6*(35*t*t+18*t+3)/norm
        val+=eps*(hi-lo)/2*np.sum(wt[None,:]*np.sqrt(y)*phi*notch(u)[None,:])
    for j,ls in [(0,[(0,.5),(.5,1)]),(R*R,[(-1,-.5),(-.5,0)])]:
        for lo,hi in ls:
            u=(lo+hi)/2+(hi-lo)/2*z
            yy=j+eps*u
            t=np.sqrt(yy)/R
            val+=eps*(hi-lo)/2*np.sum(wt*np.sqrt(yy)*(1-t)**6*(35*t*t+18*t+3)/norm*notch(u))
    deficit=2*pi/R**3*val
    print(R,eps,deficit,deficit/eps)
```
These are numerical sanity checks on the deficit scaling only, not simulation evidence for melting or for the Kac limit. An initial exploratory calculation used a bump with p(0)=1 but nonflat derivatives, which fails exact all-order invisibility; it was rejected and replaced by the plateau notch above.

## 8. Literature boundary and next scientific decision

Lebowitz-Penrose (1966) is direct prior art for the conventional Kac limit and convexification; no novelty claimed for either. Ruelle, Commun. Math. Phys. 18, 127–159 (1970), https://doi.org/10.1007/BF01646091, establishes general grand canonical correlation bounds; our simple hard-core insertion estimate is elementary. Sturgeon-Laird (2000) and inverse thermodynamic design remain prior art. A targeted full search for shell-notched Kac constructions, fine-scale oscillatory perturbations, zero-T noncommutation and phase preemption is still required; no priority clearance.

GO for the finite-amplitude free-energy obstruction as a distinct result, not yet a manuscript. The repulsive long-range path does not by itself yield a shifted unique melting point: do not spend further cycles assuming it does. Next: pursue short-range force/curvature constrained witness and rigorous finite-amplitude two-sided free-energy certificate; explore an alternative negative/compensated tail only if ground-state and phase stability can be proved. Seek actual coexistence data, or a precisely specified model with provable phase transition, and develop a quantum extension separately. No numerical material validation or CI certification.
