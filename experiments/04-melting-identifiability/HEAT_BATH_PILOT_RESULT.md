# Exact conditional volume pilot and geometric mixing obstruction

2026-12-07 UTC. Frozen protocol HEAT_BATH_PILOT_PROTOCOL.md, ba5e372f1e47b97fa84e7f75450fb7147ccef513. Baseline hard spheres N=108, p=10.9216, both phases, two fresh paired seeds per method and phase, original .12 position step, one volume update per sweep. 12000 equilibration and 24000 production sweeps per chain, 600 observations/chain (40-sweep spacing). Eight chains completed, 192000 production sweeps and 4800 frames; all recorded overlap and volume-cutoff checks passed. Initial attempt at streaming execution did not start; ordinary execution completed. No protocol changes, no excluded chains, no new spending. Exact conditional sampler tested at x=0 only.

## Numerical results

m=0 conventional log-volume update, m=1 heat bath; f=0 crystal, f=1 fluid. CPU seconds measured within production loop, not total wall time. ESS estimates classical split-Rhat/initial-positive monotone sequence as in prior NPT analysis; two replicas and small ESS mean comparison is a pilot, not definitive efficiency ranking.

|m f r|mean W/N|mean V/N|mean Q6|mean Vmin/N|volume drift %|local acc|volume acc|CPU s|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|000|1.57641226|.97155270|.46178967|.97067259|.687462|.167169|.233417|2.25880|
|001|1.55147799|.97659259|.45836794|.97559933|-.975726|.173409|.232250|2.28375|
|010|1.33766475|1.08677576|.08578443|1.08582905|1.244082|.193627|.212125|2.32623|
|011|1.34589455|1.06941486|.09841442|1.06847020|.822163|.177559|.217417|2.20008|
|100|1.55591269|.97622075|.45946472|.97527914|-.170499|.173147|1|2.98710|
|101|1.51659262|.98226077|.45291831|.98133916|-.881736|.177698|1|3.03708|
|110|1.35506404|1.07897462|.08369767|1.07811281|.277270|.183655|1|3.04597|
|111|1.35416594|1.07255533|.08800161|1.07161089|.447548|.179418|1|2.93404|

| group | pooled mean v | baseline error % | V split Rhat | V ESS | CPU s | V ESS/CPU s | W ESS | Q6 ESS | Vmin ESS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|00|.9740726465|-.177019|1.062551|21.748768|4.54255|4.787788|45.7093|43.1509|21.8357|
|01|1.0780953075|.184489|1.379582|5.206739|4.52631|1.150328|292.5461|30.4033|5.1590|
|10|.9792407630|.352609|1.028258|21.691368|6.02418|3.600717|43.4170|48.3002|21.7061|
|11|1.0757649756|-.032062|1.053430|33.914494|5.98001|5.671311|239.9773|88.2950|33.1045|

Volume mean benchmark and sampled Q6 separation gates pass for both methods. Minimum crystal Q6 .37199373 (conventional), .38545979 (heat bath); maximum fluid Q6 .18654803 and .16551476 respectively. Primary ESS/CPU ratio .7520627108071636 crystal and 4.930170398767839 fluid; requires >=2 in BOTH, so FAIL. Low ESS, short chains, only two replicas. No validated equilibrium volume or phase free energy, no new melting estimate. Drift for conventional fluid chain 010 1.244082%; not a frozen pilot gate but retained. All heat-bath volume proposals accepted; scalar sampling correctness does not guarantee particle mixing.

## Geometric variance diagnostics

|group|corr(V,Vmin)|Var(v)|Var(vmin)|Var(v-vmin)|Var(v-vmin)/Var(v)|
|---|---:|---:|---:|---:|---:|
|00|.99828821|.000249460457|.000248660478|8.53319013e-7|.0034206584|
|01|.99780214|.000210432083|.000209071410|9.24211009e-7|.0043919682|
|10|.99824840|.000250539018|.000250623499|8.77842084e-7|.0035038139|
|11|.99706284|.000143166215|.000142731203|8.40055182e-7|.0058676915|

These are descriptive finite-sample statistics; excess variance is NOT identical to E Var(V|s), since conditional mean excess can vary with s. Vmin ESS similar to V ESS. Perfect update acceptance mostly refreshes a small fast degree of freedom.

## Conditional variance and reversible sweep obstruction

Use reduced volume V=physical volume/sigma^3, p=beta P sigma^3. Periodic cubic nonoverlapping hard spheres imply Vmin(s)>=N/sqrt(2) by repeating the cell in infinite space and the sphere-packing bound; enforce the common geometric cutoff as in code. For fixed fractional coordinates s, baseline conditional excess Y=V-Vmin has density proportional to (Vmin+y)^N exp(-p y), y>=0. Log density derivative <= -a with a=p-sqrt(2)>0. Integrating f(y+t)<=f(y)exp(-at) gives survival S(y)<=f(y)/a and hazard >=a. Inverse cumulative hazard is 1/a-Lipschitz; if E,E' are independent unit exponentials, Y=H^{-1}(E), Var(Y)=E[(H^{-1}(E)-H^{-1}(E'))^2]/2<=Var(E)/a^2=1/a^2. Thus E Var(V|s)<=1/(p-sqrt(2))^2 uniformly in N. Applies to unrestricted hard-sphere ensemble or common fixed s-only basin with volume lower cutoff; arbitrary volume-dependent phase restrictions not covered.

Define A as any reversible position kernel (or repeated identical reversible particle kernel) preserving volume, and B as exact conditional volume heat bath, both preserving same stationary measure. Randomize the order of a positional sweep and volume update: P=(AB+BA)/2, reversible. For centered volume F, AF=F, B is conditional-expectation projection. Then <F,(I-P)F>=<F,(I-B)F>=E Var(V|s). Rayleigh quotient implies right spectral gap <= E Var(V|s)/Var(V) <= [a^2 Var(V)]^{-1}. If spectral integrated autocorrelation formula is applicable (otherwise divergent variance remains possible), tau_int=integral (1+t)/(1-t) d nu_F(t) >=2 Var(V)/E Var(V|s)-1 >=2a^2 Var(V)-1 by Jensen, where nu_F is normalized spectral measure. This is a lower bound in randomized-order sweep units, not a measured IACT for deterministic-order pilot, not a theorem about all NPT algorithms, not a mixing time bound for arbitrary observable, not proof that coupled moves are efficient.

At fixed pressure in a mechanically stable phase where compressibility and mean specific volume are bounded below away from zero, Var(V)=O(N) with matching Omega(N) if compressibility and mean specific volume remain finite as well. In reduced variables, Var(V)=-d<E V>/dp; physical Var(V_phys)=kBT*kappa_T*<V_phys>. Therefore reversible one-position-sweep/one-volume-heat-bath dynamics has gap O(1/N) upper bound and volume tau_int Omega(N) lower bound under extensive volume variance. No conclusion for finite-size critical or nonergodic cases beyond variance-dependent bound. With p=10.9216, a=9.5073864376, conditional variance bound .01106312213; empirical total V variance in heat-bath crystal/fluid 2.92228711 and 1.66989074 yields illustrative conditional fractions <=.37858%/.66251%, and hypothetical reversible lower bounds 527.29/300.88 sweeps. Pilot estimates not reliable equilibrium variances; do not apply to actual deterministic-order pilot as measured autocorrelation.

Known tools: Gibbs conditional expectation and Dirichlet-form variational bounds are prior art (e.g. https://pmc.ncbi.nlm.nih.gov/articles/PMC9303935/). No originality claim for the specific hard-sphere specialization until targeted audit. Positive insight is why the sampler alone cannot solve collective geometry. This is ancillary to melting research, not a reason to start a long sampler-development program.

## Next scientific decision

Retire conditional-volume optimization as primary path: frozen gate failed. Preserve NVT response; no equilibrium melting claim. Independent phase weights needed. Prefer established phase-switch/lattice-switch Monte Carlo (Wilding and Bruce PRL 85,5138, DOI 10.1103/PhysRevLett.85.5138; DL_MONTE lattice-switch tutorial https://dl_monte.gitlab.io/dl_monte-tutorials-pages/tutorial7.html), or independently normalized Einstein crystal plus fluid TI. First review exact phase conventions, feasibility and cost; define a small falsifiable absolute normalization benchmark against published N=108 unperturbed pressure before any perturbed endpoint. If free-energy calibration cannot be performed reliably with available compute, pause physical witness and prioritize rigorous theory/novelty audit rather than repeating inadequate simulations. No actual melting claim, no CI certification. Do not alter frozen bump.

## Reproduction

Source calculations/heatbath.cpp (executed local and remote Git blob 08372ad5c87b2d2ecb6c29b8c83ffdf99129a3d7), compile g++ -O3 -std=c++17 heatbath.cpp -o hb. Run eight combinations ./hb m f r 2>log_m_f_r.txt in scratch; m,f,r each 0,1. Analysis calculations/analyze_heatbath.py uses same prior split_stats dependency in calculations/analyze_npt_anchored.py, portable dependency path substituted and local replay compared byte-identical JSON to executed original analysis. Source analysis original blob d49f8af658bae43e5b64486445f0075cd4bcdf4a; portable blob ee6bf25cfaebb8625ae714bc5e36b5c3deebc276. Full local archive heatbath_pilot_reproduction.zip SHA256 ba01dcebf50318a429fa9a891599466cec8f1a61fa31b9b7ddf952a9c9c7786e, includes all eight CSVs, logs, code, summary and SHA256SUMS; raw archive provided separately as conversation download, not committed bytes. Summary SHA256 148cddca09a890ed8185f67bf56b715a8fe9e0d11f3c3b38e86edefc13b6986a. Raw checksums:
```
f18d5fd64753367755e5f296b12a487685e423bc3c25da791fc9bc5b03d1fba6 hb_0_0_0.csv
05a91c9b3348121e26410ccd44770b4a153e642a5b823de1d9356e76b41bf658 hb_0_0_1.csv
ba26aeb1ce9c23c0b6c9191e9dc02506b6f90ad0b56ff53961e36859a8437cdc hb_0_1_0.csv
aab0ec259dc967290c648fbc5b05547ef7944486e6d7df83e07cd70cf2a23f48 hb_0_1_1.csv
4f96326b7ebb7964b0410ddbe707676056b44ed532cb19b4089fa5c4f875ccd4 hb_1_0_0.csv
f6457778daba6ef85ea36452996c238e90a2baecd174ab9f85edc60e8817552d hb_1_0_1.csv
d367177ca082865d71083480e49aa61aba818b866ed362751e6c6c41e6a5a811 hb_1_1_0.csv
287e4f745122b4249765b6d4c1428387445f3a986a10e84935a348fb7a236b73 hb_1_1_1.csv
```
