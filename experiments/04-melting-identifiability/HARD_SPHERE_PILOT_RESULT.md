# Hard-sphere finite-range pilot — results and baseline repair gate

2026-12-07 UTC. Executed C++17 Monte Carlo (GCC 14.2.0), no new spending. Frozen model and pilot protocol: HARD_SPHERE_PILOT_PROTOCOL.md (a2d9c5f0b1e923c9239b92407c7954b76d5512d1). Executed source calculations/hard_sphere_pilot.cpp (local SHA-256 538cc82158991a75cb288d20aa35fea8ab107727a0d201a3bcd14eda64e1327a). The originally attempted Python execution did not start due to runtime streaming restriction; C++ implements the frozen algorithm with independently documented RNG. No change to sampling design after seeing outputs.

## Benchmark and interpretation

Fernandez et al., PRL 108, 165701 (2012), https://doi.org/10.1103/PhysRevLett.108.165701, https://arxiv.org/abs/1103.2599, Table 1, N=108 at p*=10.92: v_s=0.97580(7), v_f=1.07611(8) in sigma^3/particle; p_co=10.9216(18); thermodynamic-limit p_co=11.5727(10). This is independent published evidence, not a rigorous crystallization proof. Finite-system phase conventions may differ slightly. The paper uses tethered free energies; our simple phase-initialized runs do not determine a melting point.

## All 18 chains

Columns: a=0,1,2 means beta lambda=0,.03,.06; f=0 solid initialization, f=1 fluid initialization; rep=0,1,2. Each 8000 production sweeps (800 sampled frames) after 4000 equilibration; fluid prep as frozen. Total 14400 frames. W=sum w(rij); v=V/N; B is mean squared FCC-axis Bragg amplitude. All sampled overlap/energy consistency checks passed (14,400 assertions, tol 1e-6 for total W); no formal independent code audit. Means and first/last 100-frame block volume:

| a | f | rep | W/N | v | B | v first | v last | B min | B max |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0|0|1.566271|.974176|.692775|.968036|.989973|.59981|.78091|
|0|0|1|1.571054|.972918|.701109|.973597|.978220|.61737|.77063|
|0|0|2|1.481076|.991010|.658086|1.004886|.984218|.50645|.76150|
|0|1|0|1.351469|1.158709|.014649|1.193938|1.123994|.00107|.04647|
|0|1|1|1.348918|1.180282|.013683|1.214965|1.158253|.00098|.07791|
|0|1|2|1.369561|1.201994|.012393|1.262749|1.179905|.00092|.05033|
|1|0|0|1.392482|1.001938|.625871|.997619|.994399|.49614|.72402|
|1|0|1|1.515607|.977393|.680383|.971961|.969429|.58059|.77833|
|1|0|2|1.511605|.978274|.680291|.982425|.975315|.57954|.78724|
|1|1|0|1.324618|1.176457|.014384|1.214827|1.154061|.00134|.05863|
|1|1|1|1.329477|1.156124|.013032|1.236502|1.110687|.00045|.05094|
|1|1|2|1.327780|1.184563|.013809|1.224684|1.147649|.00085|.04792|
|2|0|0|1.387403|1.000566|.627436|1.005713|1.001987|.51526|.72165|
|2|0|1|1.478529|.980694|.667546|.981047|.989869|.57537|.74586|
|2|0|2|1.489186|.981568|.672451|.989267|.984743|.57930|.76784|
|2|1|0|1.292600|1.201550|.014163|1.244346|1.163696|.00101|.04439|
|2|1|1|1.300574|1.180489|.013485|1.236395|1.146155|.00053|.05065|
|2|1|2|1.317816|1.142156|.014973|1.185086|1.127604|.00100|.05266|

Group means of W/N (s,f), v (s,f), B (s,f):
- a=0: (1.53946715,1.35664926), (.97936801,1.18032835), (.68399033,.01357524).
- a=1: (1.47323150,1.32729190), (.98586846,1.17238146), (.66218177,.01374160).
- a=2: (1.45170611,1.30366335), (.98760911,1.17473161), (.65581116,.01420689).

Delta W/N=f-s = (-.18281789,-.14593961,-.14804275), descriptive across-chain SE (.02994154,.04041630,.03314437); these are not calibrated equilibrium confidence intervals. At baseline v_f is +9.68% above published benchmark, v_s +.366%. All nine fluid chains show compression drift from first to last block. Volume acceptance only .022375-.03175 (approximately 2-3%). Order proxy separates all initial phases (min solid .49614, max fluid .07791), but absence of observed transformation is not phase equilibrium or rotation-invariant classification.

## Exploratory response — invalid as equilibrium estimate

Baseline sampled volume contrast .20096034 gives an apparent ds/k_B=2.19448693 and slope dT/dlambda=-.0833078 in k_B=1 units. REJECT as equilibrium entropy/slope because published benchmark gives p*(1.07611-.97580)=1.0953852 and fluid drift is large. Do not substitute the independent entropy to rehabilitate biased Delta W.

At beta lambda=.06, sampled first-order beta DeltaDelta g=-.01096907 per particle, Simpson TI=-.00914619, trapezoid=-.00934110. FEP forward/reverse at .03: -.00543783/-.00432880; at .06: -.01076950/-.00873414. Forward/reverse computed per chain, then averaged within phase; ESS weight-only .03 ~714-745 of 800, .06 ~486-607 of 800, ignores serial correlation. Apparent agreement in sign is suggestive but does NOT validate equilibrium free energies, since FEP and TI use under-equilibrated phase samples. No verified melting shift, no absolute coexistence free energy, no finite-size extrapolation.

## Reproduction and preservation

Build with g++ -O3 -std=c++17 calculations/hard_sphere_pilot.cpp -o pilot. Run in a scratch folder: for a in 0 1 2; do for f in 0 1; do for r in 0 1 2; do ./pilot $a $f $r; done; done; done. Seeds and all steps in source. Each CSV has sweep,W/N,v,B. Raw data and analysis code archived in hard_sphere_pilot_reproduction.zip (local SHA256 69f209452ed5ab701cdd057770bcfe5fc07404e94d5b2669374fed03751e71c6), supplied as conversation attachment, not stored in GitHub by this connector. Source and complete chain summary are retained here; archive permanence outside repository is not guaranteed. Raw data can be regenerated; bitwise identity depends on compiler/library and platform. SHA256 per raw CSV, sorted a,f,rep:
```
0 0 0 6ee71f1c1b53a604d4cb7547eddac78efe772ad730200e02e061420d807270ad
0 0 1 b524db556746ee59ed351f7ee8d42280977eba789bfd0cba569a43292e657786
0 0 2 c64736b274892328249f273f29578a874fc13ae8d5e09a3bb0878ad883e034bf
0 1 0 e37787002026a2a7c974ef5a03e551b07f85ee9631f86fe37b68223103fa5b32
0 1 1 aebe3a4e396c8adabb0334d1d44b88057b7b05d4aae925ecfd969bb29878fcc5
0 1 2 4f58a9ff8fb57bb78a9643d63a00bd8f312450a0efc03d8da9aa8607267b8dbd
1 0 0 87b832fe00b02c4d4642dd5333f0cad105b649a28ce2cd6650ec622ae66e2c5a
1 0 1 44972126e4bd3b4e191fedccfec501fb41a2239357ad1d0ca08ce6b87939cf1e
1 0 2 16ca2d3a04a3b021e0de15d730b6a5213b7ecdec7e143d9f70727e206c25eff8
1 1 0 2968b041bb3e9df0b260b47a42a2b5c2f8c866feb81c3ca1e986925a02a3ae05
1 1 1 c55d4a30c915717f5f88382527d7698d1e6d02f5ea811c8420c6a33143f7e45b
1 1 2 34f77725030c8214b5faf01b2c61fa38aac00731c7d88e5dd334809d1311dadd
2 0 0 261a6282e19a80d346c8a3c7d9237d6c9f490666943eb9ed1af0e07a9a5ce9ba
2 0 1 a4ba419718727c28ddddcd6ee08a2d0a01e5fa98db4f36cb62b1e0b351a10f7c
2 0 2 e4e6e8869b30030cb9c842b2338d3fdae3ac7b63709797b8b9393f094c04ac0d
2 1 0 81bf7fa6d15e6f3aad612d9fb27af128a600ff5b7a45511fa52b589c5bb1c2fc
2 1 1 e01f9ea1991c2bc10e10fe01ed56465ce78de886c5c4412d7290c308036daa03
2 1 2 b018cf24ff2f7fb2d8b7e5bee8afbcc0cd7a99cd6a69d62965d57af655035cce
```

## Pre-specified repair, before any repair sampling

The first pilot fails the independent volume benchmark. Keep it as a negative result. For a separate baseline-only repair, change log volume half-width .035 -> .004, fluid preparation 3000 -> 6000 sweeps at each pressure, baseline equilibration 4000 -> 30000, production 8000 -> 30000, and seeds offset by 100000. Use same N=108, p*=10.92, step .12, measurement every 10, three chains per phase. Freeze success gates: each phase pooled mean v within 1% of published benchmark; no chain first-to-last equal-third mean v change >1% of published v; no overlap of solid and fluid Bragg ranges; report acceptance and all chains; require no individual phase switch by this diagnostic. These are screening gates, not a rigorous equilibrium proof. If gate fails, do not report an equilibrium slope or continue perturbations under this protocol; improve volume/density equilibration or switch to established enhanced sampling. If passes, freeze held-out perturbation test with the same parameters and independently calibrated free energy crossing. Do not tune bump after looking at data. No publication gate upgrade. Prior art includes hard-sphere solid perturbation theory (e.g. https://arxiv.org/abs/cond-mat/9609042) and standard coexistence integration; exact static preservation is the candidate distinction, not the Monte Carlo method.
