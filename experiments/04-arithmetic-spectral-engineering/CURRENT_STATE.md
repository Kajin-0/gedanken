# Experiment 04 — Arithmetic spectral engineering and photonic resource bounds
Date: 2026-12-06. Status: exploratory checkpoint; GO for one gated theory task, NO-GO for manuscript or fabrication.
Scope: a separate research branch; Experiments 01–03 are unchanged. This record consolidates the conversation's Phases I–IV and locally inspected source/data, not a claim of independent replication or priority.

## Scientific question
For passive coherent optical resonator filters, what tradeoff between stopband bandwidth, worst-case rejection, passband width and physically specified optical delay/storage resources is provable, and does an arithmetic delay construction provide a measurable advantage under matched resources? Arithmetic is a motivating construction, not a required conclusion. No result here requires RH.

## Model and conventions
N ideal, stable, normalized all-pole stages with fixed real field feedback 0<r_i<1, round-trip delays tau_i>0, aligned carrier phases, no interstage reflections, no dispersion. Frequency f in Hz, tau in seconds. Normalization is to on-resonance transmission, not absolute throughput. Physical drop-port realization, loss, coupling, causal reference delay and storage energy must be separately specified before interpreting a bound as a physical resource theorem.
H(f)=product_i (1-r_i)/(1-r_i exp(-2 pi i f tau_i)).
T=|H|^2=product_i [1+A_i sin^2(pi f tau_i)]^(-1), A_i=4r_i/(1-r_i)^2.
R=-10 log10 T; higher R is better. R_min=inf over a specified finite stopband.
Prime reference: p_i first N primes, tau_i=tau0 ln p_i, tau0=10 ps, r_i=p_i^(-1/2). The finite product is meaningful at sigma=1/2; the infinite Euler product is not convergent there.

## Claim ledger (analytically derived in the stated model; priority unestablished)
C01: A logarithmic prime aperture x_i=L ln p_i has distinct positive pairwise baselines: equality implies p_j p_k=p_l p_i, so the two ordered pairs coincide. For equal amplitude N emitters, infinite-spatial-frequency mean normalized intensity is 1/N, variance is (N-1)/N^3 for unique baselines and (N-1)(2N-1)/(3N^3) for an equally spaced array. Ratio (2N-1)/3. Generic continuous random arrays also have unique baselines; finite field of view, clustering and near collisions matter.
C02: The cascade impulse response is C sum_{n in S_P} n^(-sigma) delta(t-tau0 ln n), with C=product(1-r_i), r_i=p_i^(-sigma), S_P integers supported on selected primes. Each round-trip occupation vector has a distinct ideal delay by unique factorization. This is not a resolution guarantee and does not establish factoring speedup. Prime-delay transmission-line/Euler product prior art has been identified provisionally.
C03: Rationally independent delays (including log primes) give infinite-frequency mean power product_i (1-r_i)/(1+r_i) by torus equidistribution. Generic random delays share this property. No arithmetic-specific asymptotic mean-power advantage.
C04: Let delta_i=f tau_i-round(f tau_i), w_i=4 ln(1+A_i). Since sin^2(pi delta_i)>=4 delta_i^2 and log is concave, R(f)>=(10/ln10) sum_i w_i delta_i^2. Over a band, minimize the weighted distance piecewise over nearest-integer cells. For an unconstrained cell minimum f*=sum w_i tau_i m_i/sum w_i tau_i^2, the squared distance is sum_{i<j} w_i w_j (tau_i m_j-tau_j m_i)^2/sum_i w_i tau_i^2. Clamp to the cell endpoints if necessary. With prime delays, the common tau0 cancels and pairwise terms are ln^2(p_i^{m_j}/p_j^{m_i}). This is a lower bound on rejection, not a guarantee of tightness. Secants of the concave function z -> ln(1+A sin^2(pi sqrt(z))), 0<=z<=1/4, provide refined piecewise quadratic bounds (analytical inequalities; implementation not outward-rounded).
C05: No exact nonzero simultaneous resonance for log-prime delays. Dirichlet approximation gives arbitrarily late near-recurrences; any finite stable nondispersive cascade has sup_{f>=f_min} T=1, including rationally dependent cases by recurrence. No unlimited-bandwidth rejection claim.
C06: Fourier expansion gives R(f)=-20 sum log10(1-r_i)-(20/ln10) sum_i sum_{k>=1} (r_i^k/k) cos(2 pi k f tau_i). The infinite-frequency mean Rbar=-20 sum log10(1-r_i) is independent of all positive delays (no rational-independence assumption needed). For any interval of width B>0, R_min <= Rbar + [20/(pi B ln10)] sum_i Li_2(r_i)/tau_i. Proof: integrate each cosine, bound endpoint sine difference by 2, and use min<=mean. An upper limit, not a constructive optimum. For fixed r_i and tau_i>=tau_min one obtains a design-independent weaker bound by replacing each tau_i with tau_min. Standard Fourier/Jensen/Bode-type mathematics is prior-art territory, not a novelty claim.

## Exploratory numerical checkpoint (local CSV/source inspected, not independently rerun in this checkpoint)
Phase I: 32 emitters, lambda=1550 nm, span 200 lambda; peak unwanted intensity: log-prime -6.86 dB, Riemann-zero -8.65 dB, median random -7.24 dB, best jittered -8.75 dB. At 64 emitters random designs outperformed arithmetic designs. Stop aperture optimization unless a specific falsifiable hypothesis changes.
Phase II: six rings, 512 random delay designs with matched delay budget/endpoints and fixed feedback; prime rejection 26.55,21.33,17.05,16.43 dB over 25 GHz to 250,500,1000,2000 GHz. Best random 27.65,22.65,21.94,17.26 dB. Normalized response only; not a proven engineering advantage.
Phase III: 515 designs x 4 bands=2060 geometry evaluations. Coarse geometric lower bound too loose (11–17 dB for prime case). Refined selected enclosures within 0.01 dB in floating point; Spearman ~0.70–0.74 against exact sampled objective. No numerical interval certification claim.
Phase IV: 25–2000 GHz training, 2000–3000 GHz held-out band; endpoints, sum of delays, feedback and passband FWHM within +/-2% matched within each N; 0.1 ps minimum delay gap. Best random 128 per N, 4 starts per optimized strategy, ~400 evaluations per run, local exchange refinement.
N | prime | best random | lattice | direct | hybrid | best refined | uniform mean upper limit (dB)
6 |16.42|16.01|16.81|18.14|18.53|18.7462|33.9941
8 |19.09|21.92|20.71|24.44|23.30|24.5019|38.7721
12|29.76|26.58|24.58|30.85|29.99|31.8952|46.0237
12-ring refined enclosure [31.8952246922,31.9047752467] dB; FWHM 4.178699597 GHz; delays in ps:
[6.931471805599453,11.000922425706626,16.10585786671344,19.44007688129538,23.943724803420803,25.648566699410953,28.262529188088536,29.45072817957735,31.418895679083477,33.69438214920711,34.3466616679049,36.10917912644224].
Sum 296.3529964724503 ps; max adjustment from prime 0.0696042525 ps. Uniform upper limit 46.0237 dB, design-specific 45.5656 dB. Held-out rejection 22.6649 dB vs prime 26.8157 dB and direct 25.5373 dB. Nominal 31.90 dB is not a global optimum. 128 draws of independent 0.1% relative delay errors with perfect carrier retuning: 5th-percentile sampled rejection prime 26.63, direct 27.18, refined 27.67 dB. No tolerance claim beyond this perturbation model.
Data/source provenance: prior session files arithmetic_photonics_benchmark.py, arithmetic_photonics_scale_test.py, arithmetic_ring_benchmark.py, arithmetic_rejection_bounds.py, arithmetic_inverse_design.py, arithmetic_inverse_refinement.py and associated CSVs/plots. A full local archive is being preserved separately; do not infer that those files are already committed here. The phase-IV zip alone excludes the early phase data. Review scripts and rerun before relying on reported performance. The numerical checkpoint is exploratory, not certified.

## Closed directions / negative results
- No consistent superiority of prime aperture arrays; do not resume generic array comparisons.
- No asymptotic mean-power or mean-log-rejection advantage unique to primes.
- No exact critical-line zeta realization by a finite Euler product.
- No superiority of lattice surrogate over direct optimization demonstrated; do not sweep more delay seeds without a specific hypothesis.
- No 40 dB target for six/eight rings or 60 dB target for these fixed-feedback families: ruled out by C06 within stated constraints. 40 dB not ruled out for twelve rings.
- No priority, manuscript, physical-device feasibility, or optimized-conventional-filter superiority claim.

## Single active objective (O1, resource law; predeclared)
Determine whether a physically interpretable, finite-band necessary bound on R_min at fixed N, total round-trip delay, minimum delay, central passband FWHM and an independently specified excess group-delay or stored-energy resource is materially stronger than C06. Start with exact normalized all-pole model; derive carrier excess group delay and its relation to feedback. Distinguish group delay from energy storage, absolute insertion loss and reference-plane delay; use a physical passive port realization before calling a bound architecture-independent. Explicitly identify which resource is actually bounded. No claim of generality to arbitrary passive scattering systems without proof. Do not add rings, optimize more random seeds, broaden to arbitrary photonic architectures or change the target band in O1.

### Gates and stopping rules
G0 reproduce: rerun retained numerical baseline with pinned environment and document exact checks; compare the 12-ring 31.895 dB lower enclosure to archived data (<=0.02 dB discrepancy), check all delay constraints, verify C01–C06 with derivations/counterexamples; correct errors rather than hiding them. Numeric enclosures remain nonformal unless outward-rounded.
G1 prior art: focused primary-source comparison of Bode/Fano-type bounds, delay-bandwidth/storage bounds, Jensen/log-magnitude identities, and multiring/Vernier filter synthesis. Record exact statements, assumptions, mapping to our model and collisions. If equivalent bound already exists, mark it known, do not relabel it.
G2 theorem: derive one resource-dependent bound, prove assumptions and limiting cases (single ring, weak/strong feedback, bandwidth limit, reference-plane changes). If no meaningful physical resource can be normalized or bound is merely C06 rewritten, close O1 as negative/known.
G3 significance: compare against C06 on the frozen 6/8/12-ring cases; require at least 1 dB tighter necessary upper bound in at least one predeclared case without adding an unjustified constraint, or a qualitatively new impossibility/counterexample not captured by C06. Threshold is a research decision, not statistical significance. No optimization unless the theorem passes G1/G2 and defines a measurable prediction.
G4 decision: GO for a single next validation only on passing G0–G3; otherwise freeze results, state why and stop. No manuscript until an independent novelty/physical-validity review passes. No spending, desktop/VPS/Codex work required for O1.

## Governance
One active objective. Preserve exact statements, assumptions, source, results, negative results, and literature collisions before any new branch of inquiry. Change this checkpoint only on a concrete result, contradiction, or decision gate. Do not silently revise earlier claims; append dated correction with rationale. Existing experiments remain untouched. This branch is exploratory and not merged into main. 

## 2026-12-06 — G0/G1 audit and O1 disposition (supersedes previous active-status line)
**Status: FROZEN / NO-GO for continued optimization or manuscript on current evidence.** One bounded resource-law candidate was evaluated in the course of G1. It is known in substance and quantitatively noncompetitive; the G3 gate fails for this candidate. This is not an impossibility theorem for all tighter bounds or architectures. Reopen only on a specific mathematically distinct candidate, concrete error, or substantive new evidence. No new optimization, hardware or publication claims.

### G0 — PASS for frozen baseline (not global optimization replay)
Archive SHA-256: 460341313bcbf6e4b90088bd105eef9d2114378583553536262292376be58ac2 (gedanken_experiment_04_checkpoint_2026-12-06.zip, preserved separately; not uploaded to GitHub). All 19 payload hashes match the manifest and local originals. Python 3.13.5, numpy 2.3.5, scipy 1.17.0, pandas 2.2.3. Reproducible verifier: [verify_frozen_filters.py](verify_frozen_filters.py), with frozen winning inputs embedded, optional original archive for the full audit. Local execution with archive passed 48 design constraints (42 Phase IV + 6 refinements), independently bracketed all training minima and checked holdout consistency, and replayed six original enclosures with maximum discrepancy 1.208e-13 dB. This is not a rerun of the optimization search or all early-phase simulations.

Independent enclosure: Fourier series implies abs(R''(f)) <= M=2(10/ln10) pi^2 sum_i A_i tau_i^2, using consistent frequency/time units. For a uniform grid of spacing h, piecewise-linear interpolation error <= M h^2/8; hence min(sample R)-M h^2/8 <= min_continuous R <= min(sample R). h=0.01 GHz. The archived winner enclosures and independent brackets overlap, all within 0.02 dB. Not outward-rounded interval arithmetic.

N | independent training R_min enclosure (dB) | holdout enclosure (dB) | FWHM (GHz)
6 | [18.755354219,18.755363677] | [8.856393077,8.856402535] | 5.844957138
8 | [24.508876496,24.508888943] | [7.846230416,7.846242863] | 5.052005128
12 | [31.904716083,31.904734003] | [22.672479922,22.672497843] | 4.178699597

C01–C06 analytical review: C01 follows by averaging distinct cosine frequencies; C02 by geometric-series convolution and unique factorization; C03 by uniform torus averaging; C04 by sin(pi d)>=2d for 0<=d<=1/2 and log concavity; the refinement uses concavity of sin^2(pi sqrt(z)) on [0,1/4] (derivative proportional to sinc(2pi sqrt(z)), decreasing on [0,pi]), followed by monotone concave log. C05 uses simultaneous recurrence (commensurate cases repeat exactly; incommensurate cases have arbitrarily late approximate recurrence). C06 follows by absolutely convergent Fourier series and endpoint sine bound. No contradictions found in these model-specific derivations. The above does not independently verify priority.

### G1 — known-theory boundary
- H. W. Bode, Relations Between Attenuation and Phase in Feedback Amplifier Design (1940), https://doi.org/10.1002/j.1538-7305.1940.tb00839.x; J. Bechhoefer, Kramers-Kronig, Bode, and the meaning of zero (2011), https://arxiv.org/abs/1107.0071, Section III Eq. (4) and Section V pure-delay example, full text inspected. Minimum-phase logarithmic magnitude fixes phase via Hilbert transform; taking the zero-frequency slope yields the weighted attenuation identity below. Pure reference delays and all-pass contributions are not determined by magnitude. This is a direct known-theory collision, not a new resource theorem.
- R. M. Fano, Theoretical limitations on the broadband matching of arbitrary impedances (1950), https://www.sciencedirect.com/science/article/pii/0016003250900068 ; MIT thesis https://hdl.handle.net/1721.1/12909. Abstract/metadata inspected; Fano's log-reflection integrals concern matching a prescribed load, not normalized drop-port transmission. Do not equate the two without mapping physical ports and load conditions.
- D. A. B. Miller, Fundamental Limit to Linear One-Dimensional Slow Light Structures, PRL 99 203903 (2007), https://doi.org/10.1103/PhysRevLett.99.203903. Abstract inspected: bounds number of delayed bits by length in wavelengths and maximum relative dielectric contrast. Distinct spatial/material resources, not the present lumped-delay model. Full theorem comparison not completed.
- O. Schwelb, Transmission, Group Delay, and Dispersion in Single-Ring Optical Resonators and Add/Drop Filters (2004), https://doi.org/10.1109/JLT.2004.827666; W. Bogaerts et al., Silicon microring resonators (2012), https://doi.org/10.1002/lpor.201100017. Abstracts inspected: ring transmission, phase/group delay, circulating field, coupling/loss are established. No novelty for basic ring physical model.
- Wavelength Tunable Matched-Pair Vernier Multi-Ring Filters Using Derivative-Free Optimization Algorithms (2020), https://ieeexplore.ieee.org/abstract/document/9007434. Abstract indexed: O-band silicon filter with 52 dB out-of-band extinction and FSR >100 nm. Different architecture/constraints; not a matched comparison. No engineering superiority claim.
- C06 constant mean follows also from elementary Jensen/unit-circle log averaging: for 0<r<1, mean ln|1-r exp(i theta)|=0. No new Bode/Jensen claim.
Access limitation: several full primary articles are paywalled or not retrievable; only the Bode/Bechhoefer collision was inspected at equation level. This audit supports a negative disposition for the tested candidate, not exhaustive novelty clearance.

### O1 resource candidate — known Bode-type sum rule, exact in retained model
Let omega=2pi f; excess delay G=-d(arg H)/d omega at omega=0 for the reference transfer H as defined above, with no added pure propagation delay. Direct differentiation gives G=sum_i tau_i r_i/(1-r_i). Use the nonnegative Fourier representation R(f)=(20/ln10)sum_i sum_{k>=1}(r_i^k/k)[1-cos(2pi k f tau_i)]. Tonelli and integral_0^infty (1-cos(a f))/f^2 df=pi|a|/2 yield exact identity:
integral_0^infty R(f)/f^2 df = (20 pi^2/ln10) G.
f in Hz and G in seconds. At f=0 the integrand has finite limit; at infinity R is bounded. This is the zero-frequency slope of classical minimum-phase Bode gain-phase relation, with our Fourier sign and dB convention. No RH/primes required.
For 0<a<b, R>=0 and R>=R_min on [a,b] imply
R_min <= (20 pi^2/ln10) G/(1/a-1/b).
Equivalently, G >= (ln10/(20 pi^2)) R_min(1/a-1/b). A pure transit delay changes measured group delay without changing R; subtract the reference delay, and do not apply equality to arbitrary non-minimum-phase devices.
Physical realization example (not architecture-independent): lossless symmetric traveling-wave add-drop ring with two identical directional couplers, real through amplitude sqrt(r), cross amplitude magnitude sqrt(1-r), half round-trip transit each. Resonant drop power is unity; drop transfer differs from H_i by constant phase and exp(-i omega tau_i/2). Circulating powers after first and second coupler are P_in/(1-r) and r P_in/(1-r) respectively. With energy per unit length P/v_g in a nondispersive ring, U_i/P_in=(tau_i/2)(1+r)/(1-r)=tau_i/2+tau_i r/(1-r). Ideal reflection-free cascade on resonance passes P_in at every drop port, so total ring energy divided by input power is sum_i tau_i/2+G. This excludes interconnect energy, loss, dispersion and other architectures. For r->0, excess delay and rejection vanish, while direct half-trip energy remains; for r->1, G diverges and the identity remains valid for each r<1. A pure added transit delay is an explicit counterexample to using arbitrary measured delay as an equality resource.
Frozen winners, same stopband 25–2000 GHz:
N | G (ps) | ring U/P (ps, ideal symmetric model) | C06 design-specific upper limit (dB) | Bode-type upper limit (dB)
6 |75.296576|126.846336|33.759280|163.415099
8 |94.177515|174.615537|38.443575|204.392137
12|125.185209|273.361707|45.565614|271.687699
The Bode-type bound is much weaker than even the uniform C06 limits (33.994,38.772,46.024 dB). The weighted integral is dominated by near-carrier attenuation; it cannot provide a tight far-detuned stopband constraint in these cases. Measured excess delay may still be informative for other specifications; this does not rule out a mathematically different joint resource bound.

### Gate decision
G0 PASS (frozen designs, not optimization re-execution; float enclosures).
G1 direct collision for basic gain-phase resource identity; wider prior-art clearance incomplete.
G2 exact model-specific physical interpretation and candidate bound derived; known in substance.
G3 FAIL: 0/3 frozen cases improve C06 by >=1 dB, no qualitatively distinct new impossibility established.
G4 NO-GO for tested O1; freeze. Do not convert this negative result into another arbitrary parameter sweep. No publication or fabrication. No external compute expenditure. Existing Experiments 01–03 and main unchanged. No manuscript/CI validation claim.
