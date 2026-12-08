# Configurational entropy via geometric counting: dense hard-sphere enclosure

Continuation after CUBIC_STEIN_FORCE_CERTIFICATE.md. Distinct phase-competition/entropy question. Earlier failed material gates preserved; no new spending or physical simulation.

## 1. Model and prior art

Classical hard spheres of diameter one in dimension d, free-wall center domain [0,L)^d, dimensionless coordinates in diameter units. No additional wall exclusion from the center domain. Canonical configurational integral Z_b(L,N)=(1/N!) integral dx_1...dx_N product_(i<j) 1{|x_i-x_j|>=b}, for exclusion diameter b. Grand partition Xi_b(L,z)=sum_N z^N Z_b(L,N), reduced thermodynamic pressure p_b(z)=lim_L L^-d log Xi_b(L,z), z>0 dimensionless activity. Hard-core stable finite-range thermodynamic limit and canonical-grand duality standard. Kinetic contributions omitted; entropy here uses a fixed dimensionless configurational normalization. This is an athermal interacting model, not a quantum material or proof of freezing.

Direct prior art: Friedrich et al., Algorithms for hard-constraint point processes via discretization, arXiv:2107.08848 (https://arxiv.org/abs/2107.08848), explicitly discretizes continuum partition functions and improves finite-volume graph size; Friedrich et al., A spectral independence view on hard spheres via block dynamics, https://doi.org/10.4230/LIPIcs.ICALP.2021.66, gives efficient algorithms at sufficiently low fugacity, not a dense coexistence algorithm. Jenssen, Joos, Perkins, On the hard sphere model and sphere packings in high dimensions, https://doi.org/10.1017/fms.2018.25, relates packing entropy and free energy and uses cell-model lower bounds. Lattice thermodynamics prior art https://pubmed.ncbi.nlm.nih.gov/16178607/. Candidate distinction of present calculation is explicit relative thermodynamic pressure interval based on one graph via diameter scaling, plus density-dual and restricted-region extensions. No exhaustive theorem-by-theorem novelty audit; no priority claim.

## 2. Geometric sandwich, one graph, all activities

Let h>0, delta=sqrt(d)h<1, L=mh integer m. Partition cube into m^d equal cells of side h. Their centers form a graph G_b: edges when distinct centers have distance strictly less than b. Let i_n(G) count n-vertex independent sets, and Q(w)=sum i_n(G_1) w^n. Rounding any position to its cell center moves it by <=delta/2, hence changes any pair distance by <=delta. Any admissible configuration at diameter 1+delta occupies distinct cells and rounds to independent set of G_1. Conversely all configurations using an independent set of G_1 are admissible at diameter 1-delta. Each independent set gives product cell volume h^(dn); 1/n! cancels permutations. Thus
 Z_(1+delta)(L,n) <= h^(dn)i_n(G_1) <= Z_(1-delta)(L,n).
This handles contacts with >= convention; boundary null sets do not change continuum integrals.

Let p_h(z) be thermodynamic pressure of lattice-center gas with weight zh^d, per physical d-volume. Summing above and taking limits gives p_(1+delta)(z)<=p_h(z)<=p_(1-delta)(z). Existence of lattice pressure follows from standard finite-range finite-state thermodynamics, or elementary block bounds below (limsup-liminf goes to zero as m increases at fixed h). Scaling coordinates exactly:
 p_b(z)=b^-d p_1(z b^d).
Let b_-=1-delta,b_+=1+delta. Then at a specified activity
 b_-^d p_h(z/b_-^d)<=p_1(z)<=b_+^d p_h(z/b_+^d).

Let k=ceil(1/h)-1, so separation of adjacent blocks by k empty layers ensures nearest possible occupied center separation (k+1)h>=1. For large lattice boxes, ignoring inter-block exclusions gives upper product Q; enforcing empty buffer layers gives lower product Q. Remainders near outer boundary vanish in volume fraction at fixed h,m (per-grid-site log partition <=log(1+zh^d)). Thus
 log Q(zh^d)/(L+kh)^d <= p_h(z) <= log Q(zh^d)/L^d.
Combining yields all-activity continuum pressure bounds
 p_L(z)=b_-^d/(L+kh)^d log Q(zh^d/b_-^d)
 <=p_1(z)<=
 p_U(z)=b_+^d/L^d log Q(zh^d/b_+^d).
Use same finite graph polynomial evaluated twice. For simpler bound replace both arguments by zh^d, weakening lower and upper by monotonicity. Then ratio upper/lower exactly R=[(b_+/b_-)(1+kh/L)]^d. Since true pressure positive, interval width <=(R-1)p_1(z). Shifted-activity interval at least as tight. As h->0 and L->infty, R-1=O_d(h+1/L); explicit relative error independent of z, no mixing or analyticity premise. This is an intensive pressure error, not a relative approximation to full finite-volume Xi, whose required accuracy is very different. The result offers no efficient algorithm for computing Q at high density; graph size and independent-set complexity remain severe. A relative pressure guarantee alone does not certify a pressure kink.

## 3. Canonical entropy from the same polynomial

For mu=log z, define f(rho)=sup_mu [rho mu-p_1(e^mu)] (dimensionless canonical free energy per d-volume; standard equivalence for equilibrium hard spheres). Thus p_U^*<=f<=p_L^*. For hard spheres, configurational entropy per particle with the fixed volume-unit convention is -k_B f/rho, including the ideal configurational term, not kinetic entropy. If lower pressure polynomial has asymptotic slope below rho its unrestricted conjugate is infinite; not a thermodynamic impossibility. Independent compact maximizer bracket repairs this.

For any density rho strictly below a lattice packing site density rho_*, choose disjoint small cell regions of volume v around sites separated sufficiently that any one particle in each cell is admissible. Product construction gives p_1(e^mu)>=rho_* log(1+v e^mu), including empty cells. Also p_1(e^mu)>=0 and p_1(1)<=1 (ideal gas bound). At mu=0 the exact objective >=-1. At mu<=-2/rho it is <=-2. At mu>=max(0,(2-rho_* log v)/(rho_*-rho)), the objective <=-(rho_*-rho)mu-rho_* log v<=-2. Hence maximize on compact interval [left,right] independent of any numerical coexistence benchmark; same restricted sup of upper/lower pressure envelopes bounds f. Uniform convergence on this compact follows from R->1 and p<=e^mu. Therefore systematic entropy enclosure at such densities without assuming correlation decay. For 3D any rho<sqrt(2), take FCC nearest-neighbor spacing D>1 sufficiently near 1, rho_*=sqrt(2)/D^3>rho, balls of radius <=(D-1)/2. For rho=1.0376,D=1.05, v=4pi(.025)^3/3, gives rho_*=1.2216508475 and mu bracket [-1.927525,74.814439], very conservative but finite. Kinetic, soft energetic corrections and absolute melting normalization not included.

## 4. What can and cannot be concluded about liquid configurational entropy

An equilibrium density free energy counts all admissible structures, including crystals, fluids, and mixed states. It does not decompose liquid and solid entropy. To make that separation operational at finite N, let order statistic A(X) be permutation invariant and K-Lipschitz in max displacement of matched particles, and let target set E of its values. Let E^+ be closed eta-neighborhood of E, E^- points whose eta-neighborhood is contained in E; eta=K delta/2. Same rounding argument, now with graphs G_(1+delta) and G_(1-delta), yields
 h^(dN) # {I independent in G_(1+delta), |I|=N, A(I) in E^-}
 <= Z_1(L,N; A in E)
 <= h^(dN) # {I independent in G_(1-delta), |I|=N, A(I) in E^+}.
Proof: inner cells wholly admissible for both constraints; any actual configuration rounds into outer count. If A is only defined on hard-sphere configurations extend it to grid configurations first, with same stability. E open or closed use compatible neighborhoods; boundary null cases handled by inclusion. For two disjoint operational labels, comparing lower count of one with upper count of other certifies finite-volume relative weight ordering; ratio and log give finite-volume free-energy gap bounds if both lower counts positive. At fixed finite L,N, h->0 recovers integrals provided boundary of order event has Lebesgue-null intersection with relevant configuration domain; follow dominated convergence of cell indicators away from contact/event boundaries. No assumption that a scalar structural statistic identifies true liquid/crystal Gibbs phases, no volume-uniform phase-specific relative error, no proof of nonanalyticity or melting. A two-particle separation threshold is merely a sanity test, not a bulk phase classifier. Strongly nonlocal basin labels may fail Lipschitz assumption.

## 5. Executed verification

Source calculations/configurational_count_check.py, exact Git blob dde82500aa8c48c5d5cb7826a1b039a95c95b74e, SHA256 da3e188eb39581576cb036dbff55144077daee85fc6ef337560cf785b9dc6b05. Successful stdout SHA256 6df2c5de558465332f6e4f884d4b52c699eea7624298d06417056e0c935a075a. Replay OPENBLAS_NUM_THREADS=1 python calculations/configurational_count_check.py. Exploratory floating-point checks, not interval-certified; source graph adjacency uses floating point with 1e-12 tolerance, integer recursion counts exact for constructed graph. No high-dimensional dense graph evaluated.

1D hard rods: exact infinite EOS z=p exp(p), f=rho(log(rho/(1-rho))-1). Exact finite lattice independent-set counts by binomial formula i_n=choose(m-(k0-1)(n-1),n) where h=1/k0. Log counts computed numerically by gammaln. Independent infinite-grid EOS checked as expm1(h p_h)=zh exp(-(k0-1)h p_h). 36 pressure comparisons: k0=10,20,100,200; L=4,16,64; p=.5,2,10. All pass 1e-10 tolerance; minimum margin .0027192921995107255. At p=10,L64:
|h|shifted lower|shifted upper|relative width|
|---:|---:|---:|---:|
|.1|9.4540909414|11.5053364405|.20512455|
|.05|9.7253655181|10.8095313918|.10841659|
|.01|9.9181497069|10.2563218449|.03381721|
|.005|9.9407840052|10.1875039948|.02467200|

20 conjugate comparisons at densities .2,.5,.8,.9,.95; 17 finite two-sided intervals, 3 conservative infinite uppers from insufficient maximum density of buffered graph. Compact repair tested on those three, all finite but very wide (width per particle 2.9250,17.4945,4.8984 in kBT units). At h=.005,L64, rho=.9 exact f=1.0775021196, interval [.9297063824,1.1335188440], width per particle .22645829 in kBT units. All contain exact f at tolerance. Code conservatively returns infinity even at equality of limiting slope, where actual conjugate may be finite. No claim optimal density approximation.

2D: 12 square grids m=3,4,5,6 and h=.2,.35,.5; compute independence polynomials by bitmask deletion recurrence. 12 unrestricted two-particle comparisons and 48 restricted-pair distance comparisons (4 thresholds per grid), all pass. Exact continuum reference is difference-coordinate integral with weight (L-|x|)(L-|y|)/2, evaluated by 1D quadrature; not certified quadrature. Some inner counts zero, some target regions empty; zero observed margin not exact equality proof. At m6,h=.5, unrestricted two-particle continuum integral 30.1128330588, bracket [16.5,39.375]. This is finite N=2, not phase competition evidence. No 3D many-particle enumeration or MD performed.

## 6. Dense 3D feasibility and decision

Illustrative p=11.5712 (stipulated planning pressure from earlier hard-sphere track, not independently remeasured here). Same-argument R-1 relative pressure width bound and hypothetical graph sizes:
|h|L|vertices|relative bound|absolute pressure bound at p|
|---:|---:|---:|---:|---:|
|.001|100|10^15|.04103312|.47480244|
|.0001|1000|10^21|.00404559|.04681237|
|.00001|10000|10^27|.00040399|.00467461|
These are not graph computations; they demonstrate pessimism/cost of straightforward implementation of sufficient bounds, not lower bounds on necessary computational effort. Relative guarantee removes large activity prefactor but does not solve independent-set counting at freezing densities. The compact entropy guarantee also need not be tight. Prior algorithmic work applies in specific low-fugacity regimes, not automatically at coexistence. No pressure kink, classifier, pure-phase entropy or melting prediction certified. No new spending, physical simulations, DFT, CI or manuscript readiness. This checkpoint gives an exact constructive geometric reduction with quantitative convergence and a clear entropy-classification limitation. Consolidate if no substantially more efficient dense counting or independently justified phase-specific information emerges; do not repeat routine small-grid tests.
