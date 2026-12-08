# Gaussian force residual and controlled Wick expansion for cubic anharmonicity

2026-12-08 UTC (December 7 local). Extends MATCHED_STRAIN_FISHER_CERTIFICATE.md. Aim: avoid high-dimensional boundary-block integration. No new spending, DFT, MD, actual material data or melting prediction.

## 1. Setting and exact cubic cancellation

Homogeneous periodic scalar gradient model, N sites, n=N-1 fluctuation coordinates, M=dN oriented bonds. Harmonic whitening yields U with rows v_e, U^T U=I_n, P=UU^T an orthogonal projection. Write y=Ux, common diagonal c=P_ee=n/M. Each orientation class has sum of v_e equal zero. Thus U^T annihilates all vectors constant within orientation classes. Translation symmetry in zero-sum displacement gauge implies E x=0 and orientation-wise constant local bond moments, also under the interpolation below. Same argument for the small regular directed graphs tested; equal leverage and per-class conservation are assumptions, not true for every heterogeneous graph.

Dimensionless actual potential V(z)=||z||²/2+gamma sum(y_e³)/3+tau sum(y_e⁴)/4 in harmonic coordinates z, zero imposed strain. tau>0, rho=gamma²/tau<3, a=1-rho/3>0, Hess V>=aI. This remains a classical scalar fixed-network model, not a physical solid/liquid Hamiltonian. Zero strain only in this checkpoint; no actual stress minimization or thermal expansion prediction.

Choose Gaussian covariance rI with r=2/(1+sqrt(1+12 tau c)), i.e. r+3 tau c r²=1. In scaled coordinates z=sqrt(r)x let g=gamma r^(3/2), t=tau r². Gaussian Wick polynomials h3(y)=y³-3cy, h4(y)=y⁴-6cy²+3c². Exact identity:
 V(sqrt(r)x)=||x||²/2+mu+W(x),
 W=W3+W4, W3=(g/3)sum h3(y_e), W4=(t/4)sum h4(y_e),
 mu=n(r-1)/2+3 t M c²/4.
Conservation sum y_e=0 removes cubic linear Hermite part, and the choice r cancels the quadratic quartic contribution using sum y_e²=||x||². With standard normal measure gamma0 in x, E0 W=0. Dimensionless harmonic-relative free energy per site F=J+H(1)/N, where H(s)=-log E0 exp(-sW), J=[n(r-1-log r)/2+3t M c²/4]/N. J is optimized Gaussian variational upper bound, H(1)<=0. At interpolation s in [0,1], normalized density P_s proportional to exp(-||x||²/2-sW); Hessian lower k_s=1-s+s r a>0. Coercivity ensures polynomial differentiation and IBP, including one-sided endpoint at s=0. Constant terms do not affect the law.

Define S_j=N^-1 sum_(e,f) P_ef^j (entrywise powers, not matrix trace). S2=n/N by projection, S3,S4 nonnegative by Schur product positivity, |S_j|<=c^(j-2)S2 for j>=2. Gaussian Wick pairing (orthogonal chaos) gives
 Var_0 W/N = V2 = (2/3)g² S3+(3/2)t² S4,
 E0||grad W||²/N = I0 = 2g² S3+6t² S4.
Cubic mean and linear Hermite component vanish, but cubic variance is generally positive: no claim cubic energy cancels entirely.

## 2. Cheap exact variational deficit certificate

For actual scaled density P_1, relative entropy D(gamma0||P_1)=-H(1) since E0 W=0. Relative Fisher information is E0||grad W||². Bakry-Emery logarithmic Sobolev inequality (Hess>=r a I) implies D<=I/(2ra). Therefore
 J-I0/(2ra) <= F <= J.
No perturbative truncation, no acoustic gap, and no multidimensional anharmonic integration needed. Standard LSI applied to a Gaussian trial, not a new functional inequality. Can intersect with previous BL bound L_BL=-(n/N)log E_{X~N(0,1)} exp[-gamma sqrt(c) X³/3-tau c X⁴/4]. At tau=0 use harmonic exact result. At rho>=3 strong convexity absent, this LSI certificate does not apply. The target is a mathematical interval on specified model free energy, not measured force error or real-material uncertainty.

## 3. Controlled second-order expansion with explicit extensive remainder

Gaussian OU generator L=Delta-x dot grad has -L W3=3W3, -L W4=4W4. Set psi=W3/3+W4/4, A=grad psi dot grad W. Integration by parts against P_s yields E_s W=-s E_s A. Also E0 A=Var0 W. Integrate H'(s)=E_s W:
 H(1)=-Var0 W/2 - integral_0^1 s(E_s A-E0 A) ds.
Differentiate E_s A: -Cov_s(A,W). By Poincare/Cauchy-Schwarz with curvature k_s,
 |Cov_s(A,W)|<=k_s^-1 (E_s||grad A||² E_s||grad W||²)^(1/2).
The following explicit bound avoids any unknown interacting expectation.

Since P_s is centered and k_s-strongly log-concave, Harge convex domination by centered Gaussian of covariance k_s^-1 I gives E_s|y_e|^(2j)<=(2j-1)!! (c/k_s)^j. See Harge 2004, A convex/log-concave correlation inequality for Gaussian measure and an application to abstract Wiener spaces; strong convexity means density relative to that Gaussian is log-concave. Let v=c/k_s, f3(y)=g(y²-c), f4(y)=t(y³-3cy), F_j=U^T f_j(y). Then grad W=F3+F4, grad psi=F3/3+F4/4. Projection contraction, U^T 1=0, and Gaussian moment domination imply
 ||grad W||_(L²(P_s)) <= sqrt(M) D_W,
 D_W=|g|sqrt(3)v+t[sqrt(15)v^(3/2)+3c sqrt(v)].
For derivatives of the scalar f_j define
 D3=2|g| 3^(1/4) sqrt(v),
 D4=3t[105^(1/4)v+c],
 bounding their L4 norms. Let h=(P f_j)_e. It is centered by translation symmetry and annihilation of vectors constant within each orientation class (not simply by E y=0 for a nonlinear polynomial). Its gradient is U^T [P_ef f'_j(y_f)]_f. Thus ||grad h||_4 <= sqrt(c) D_j since sum_f P_ef²=c and U^T contraction; Minkowski in L² of squared gradient. LSI implies centered L4-Poincare ||h||_4<=sqrt(3/k_s)||grad h||_4: differentiate ||h||_p² from p=2 to 4, use Ent(|h|^p)<=(p²/(2 k_s)) E |h|^(p-2)||grad h||², Holder, and initial ordinary Poincare bound. Explicitly derivative <=||grad h||_p²/k_s, integrate two units of p. Polynomial integrability justifies, or truncate and pass to limit. Hence ||(P f_j)_e||_4<=sqrt(3c/k_s)D_j.

Differentiate A. Since Hess W_j=U^T diag(f'_j) U, the product rule gives grad A=U^T[ f'_psi (P f_W)+f'_W(P f_psi)] (entrywise products, f_psi=f3/3+f4/4 and f_W=f3+f4). Holder L4×L4 and projection contraction give
 ||grad A||_2<=sqrt(M) D_A,
 D_A=2 sqrt(3c/k_s)(D3+D4)(D3/3+D4/4).
Exchange nonnegative integrals in the remainder:
 |F-(J-V2/2)| <= R,
 R=(M/(2N)) integral_0^1 (1-s²) D_W(s) D_A(s)/k_s ds.
This is a one-dimensional explicit integral, valid at finite amplitude for the stated strongly convex periodic class, not a claim of convergent cumulant series. One can bound the integrand factors other than (1-s²) at k_s=min(1,r a) to obtain an elementary, looser certified constant. For fixed rho in [0,3), tau->0, g=O(sqrt(tau)), t=O(tau), k_s bounded away from zero uniformly in N, and c<=1. Thus R=O(tau^(3/2)) uniformly in volume for fixed d; rho=0 gives O(tau³). This is a rigorous leading correction under cubic scaling and true second-order quartic correction for the symmetric case. No assertion of O(tau²) remainder for asymmetric fixed rho; evenness in gamma alone does not prove such a uniform rate. Final interval is intersection of [J-I0/(2ra),J], [J-V2/2-R,J-V2/2+R], and the earlier BL lower bound. Numerical quadrature of R is not interval-certified; the formulas are exact inequalities.

## 4. Cost and thermodynamic limit

On cubic torus side L, covariance kernel P_ij(x)=inverse DFT[(e^(ik_i)-1) conjugate(e^(ik_j)-1)/sum_l |e^(ik_l)-1|²], zero k=0 term. S_j=sum_(i,j,x) P_ij(x)^j. Evaluate with d² FFTs on N sites (O(d² N log N) arithmetic, O(N) arrays at fixed d) instead of integrating N-1 anharmonic coordinates. The limit S_j exists for j>=2: individual fixed lattice Fourier coefficients converge by bounded Riemann-integrable symbols (single singular point); total squared norms converge by Parseval and projection trace (or Riemann sums of squared symbols). Extend centered torus coefficients by zero to Z^d. Pointwise and norm convergence imply strong l² convergence, hence l^j power sums converge for j>=2 by uniform l²/l-infinity bounds and Cauchy-Schwarz. Previous matched-strain theorem establishes F bulk limit at zero strain. Thus inequalities pass to bulk with limiting S_j. No quantified numerical finite-L-to-infinite-L error here. Values below refer to finite L, not a numerically certified bulk interval. Uniform elementary bound S_j<=c^(j-2) S2 available if no Fourier calculation or finite-size certificate; generally less tight. FFT accuracy also not interval-certified.

## 5. Executed numerical tests and failed computational gate

Executed source calculations/cubic_stein_check.py, local and verified remote Git blob 223d15257f298a9644f8f5a350d246174d81d2d4; SHA256 ffe2e63811c55260392e5a53e60384bdcc47d099215bb669625a2420f5590c51. Successful stdout SHA256 955386b8fe47a26d5de3b95dfee06f30919769e1957743c6c0bfffc2f3b3a90a. Replay OPENBLAS_NUM_THREADS=1 python calculations/cubic_stein_check.py. Initial larger 64/40 and 28/20 quadrature order run hit 200 s timeout during 5-site tournament, partial stdout SHA256 a869d4d83fcda3c68967487304fb18cc6285592496a9b75f8e9ed52382b43bce; do not count incomplete run as passed. Rerun reduced GH orders to 40/28 (cycles 3/4) and 16/12 (5-site tournament), FFT max L64 instead of128, and Stein identity tolerance 1e-5 rather than 1e-6; observed residual much below either tolerance. Exploratory checks, not preregistered or interval-certified. No failed inequality observed in completed partial rows.

Completed 18 graph/coupling comparisons (three graphs, six pairs), 54 interpolation identity checks (s=.25,.5,1), 18 Gaussian variance checks (two identities per case), 4 FFT projection-trace tests L=8,16,32,64. Max two-order quadrature discrepancy/site 1.369775848303334e-9, max Stein identity residual/site 4.966322700306058e-11, max variance identity error/site 2.42861286636753e-17. Min margin inside intersection of Fisher and Stein intervals (no BL in this small-graph intersection) 3.190926332359288e-5; max observed fraction of Fisher deficit bound .22163659235745864. These are floating-point sanity checks, not rigorous integration error bounds.

|L|S2|S3|S4|
|---:|---:|---:|---:|
|8|.998046875|.10164331666299045|.04653219657842847|
|16|.999755859375|.1025208600113762|.046765644762024744|
|32|.999969482421875|.10262737854338574|.04679488549102944|
|64|.9999961853027346|.10264061060301706|.04679854040055063|

Finite L64 (262144 sites), illustrative three independent scalar components at 1687 K, 3 kBT conversion, units meV/site. All values analytical interval evaluations, not actual interacting 3D integration:
|tau|rho|old BL-Gaussian width|Fisher width|2R Stein width|intersection width|
|---:|---:|---:|---:|---:|---:|
|.000001|1|.000121144|.000067146|.0000013421|.0000013421|
|.0001|1|.01211117|.00671417|.001432885|.001432885|
|.001|1|.12081772|.06710355|.05261196|.04119791|
|.005|1|.59759504|.33467595|.75050130|.33467595|
|.01|1|1.17914738|.66727375|2.49635352|.66727375|
|.05|1|5.29870144|3.25806464|47.08618941|3.25806464|
|.1|1|9.34403112|6.34098527|172.38235071|6.34098527|
|.05|0|.06964188|.13309573|1.03381926|.06964188|
|.05|2.5|15.07415522|31.38278476|1134.95965960|15.07415522|

For tau=.05,rho=1, J=5.19950764, second-order center=4.51905730 meV/site, rigorous-formula Fisher interval [1.94144301,5.19950764] before numerical uncertainty. Center is not guaranteed accurate to 0.50 meV; remainder huge. Earlier 0.50 meV planning target passes at tau=.005,rho=1 with Fisher but fails at .01 and .05; the weak-coupling result does not solve moderate coupling. At rho=2.5 the old BL bound wins. At rho=0 previous even model wins at .05. No claimed Si coupling, no measurement of any material force constants, no actual three-dimensional anharmonic or stress minimizer integral.

## 6. Prior art and decision

Direct prior art: Bakry-Emery LSI/relative Fisher (https://www.math.cmu.edu/cna/2010CNASummerSchoolFiles/lecturenotes/savare_lecture4.pdf); Harge convex Gaussian domination (https://www.sciencedirect.com/science/article/abs/pii/S076444420102122X; 2004 extended convex/log-concave inequality); Gaussian variational and non-Gaussian variational anharmonic nuclei (https://doi.org/10.1103/PhysRevB.110.134111); Wick/cumulant perturbation established, as are harmonic gradient Fourier kernels and Gaussian OU identities. No claim of novelty of these tools or of generic second-order cumulant expansion. Candidate distinction explicit volume-uniform remainder and force-deficit formula using periodic gradient conservation and projection structure. Priority of specific combination not established; literature search limited, not exhaustive.

Positive: efficient weak-coupling enclosure and controlled leading correction without gap or many-dimensional quadrature. Negative: direct constants too conservative to meet moderate-coupling gate, previous block cost remains prohibitive, strain-dependent correction not developed here. This does not constitute a melting solution. Recommend consolidate this restricted anharmonic track rather than repeat graph examples or routine inequality refinements. If further work, return to a genuinely distinct physical question about phase competition or seek an independent, quantitatively meaningful non-Gaussian correction mechanism; no manuscript submission or physical prediction on this checkpoint. No new spending, DFT, MD, CI or material validation.
