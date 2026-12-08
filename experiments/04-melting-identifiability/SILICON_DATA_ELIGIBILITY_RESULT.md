# Silicon data eligibility audit — material prediction NO-GO

2026-12-08 UTC. Protocol SILICON_DATA_ELIGIBILITY_PROTOCOL.md frozen at 21ea9916ddb9614a0b6aa58fddce539e01e3c3f1 before this session's metadata and access audit. No fitting, new spending, DFT, particle simulation, or residual calculation on unacquired data.

## 1. Frozen budget and eligibility

Planning entropy lower bound 3.2 kB/atom is stipulated, not certified. With kB=8.617333262145e-5 eV/K, 10 K corresponds to 2.7575466438864 meV/atom; rounded-down allocated budget 2.75. Reference normalization .50; sampling/quadrature .75; finite size .50; electronic/model .75; pressure/nuclear/entropy/other .25. No term independently bounded by this allocation. Eligibility requires paired energies on identical configurations or executable reference potential, common electronic convention, trajectory-group holdout independent of training, appropriate ensembles near coexistence, finite-size control, and certified tails or tilted expectations. No relaxed gates.

## 2. Public dataset evidence

- Bartok et al. Si PRX GAP, ColabFit DOI 10.60732/8e9bc5b0, original DOI 10.17863/CAM.65004, https://materials.colabfit.org/id/DS_u9wd92plbetq_0, HF https://huggingface.co/datasets/colabfit/Si_PRX_GAP. Catalog lists 2231 configs, 162365 atoms, CASTEP, PW91/PBE, energy/stress, GPL-3.0. Explicit original training dataset, not independent validation of the published GAP. HF default split called train. Catalog metadata cannot establish paired target-reference labels or equilibrium trajectory independence. Primary paper PRX 8,041048 DOI 10.1103/PhysRevX.8.041048, PDF https://wrap.warwick.ac.uk/id/eprint/112164/1/WRAP-machine-learning-general-purpose-silicon-Kermode-2018.pdf, page images 8 and 15 inspected. Main fitting settings PW91, ultrasoft pseudopotentials, 250 eV cutoff, k-point spacing .03 inverse Angstrom, .05 eV electronic smearing. Authors describe remaining numerical error of a few meV/atom dominated by k-point sampling. Diamond-liquid NPH coexistence 432 atoms at 0,4,8 GPa. Existing method reproduces DFT phase diagram, not exact physical Hamiltonian. Do not treat individual energy numerical error as certified differential error; cancellation unknown.
- Cubuk et al. Si JCP 2017, DOI 10.60732/68b1a5ad, https://materials.colabfit.org/id/DS_paehju6qhaym_0, HF https://huggingface.co/datasets/colabfit/Si_JCP_2017. 1110 64-atom configs (71040 atoms), diamond/beta-tin/R8/liquid, VASP PAW PBE, 300 eV cutoff, reported k-point energy convergence .5 meV/atom, CC-BY-4.0. Solid MD at 300,600,900 K, liquid up to 2500 K, zero-pressure relaxations and random distortions, thinned 100/20 frames at 300/higher temperatures. This is not a matched near-melting canonical solid/liquid sample. Thinning is not proof of independence. HF catalog lists default ~1.12k rows and curated dataset count 1110; raw count not verified. Candidate stress-test holdout only, not a free-energy sample. Different electronic functional, software and pseudopotential prevent treating raw labels across the two datasets as matched energy corrections. No phase-specific energy alignment allowed.
- Dorner et al. PRL 121,195701 (2018), DOI 10.1103/PhysRevLett.121.195701, https://arxiv.org/pdf/1808.01826, page 4 image inspected. At RPA correction stage reports 20 crystal and 60 liquid configurations with stated errors below .5 meV/atom, at N=64. Reports ~5 K difference between SCAN/HSE starting references. These are statistical/numerical results, not certified worst-case errors; raw paired configurations, tails, tilted ensembles and exact model errors not recovered. The solid/liquid RPA correction ensemble is the appropriate kind of data sought, but not available in inspected publication as raw data. No claim a repository cannot exist.

Access attempt: ColabFit direct JCP parquet link redirected to human-check. Cambridge repository item open failed in web tool; search metadata identifies XML/extended XYZ training files. Both HF repository co/ directories list co_0.parquet (3.41 MB JCP, 5.9 MB GAP); curl -fL --connect-timeout 5 --max-time 12 on https://huggingface.co/datasets/colabfit/{Si_JCP_2017,Si_PRX_GAP}/resolve/main/co/co_0.parquet returned exit 6 DNS resolution failure in container. Web opens of both binary URLs failed; container download attempt on JCP URL twice rejected as not previously viewed despite failed web open. No bypass, no raw bytes obtained, no checksums or trajectory group validation. This is environment/access failure, not a claim the public repositories are broken. No residual accuracy or overlap test actually run. Both candidates also fail or cannot establish frozen thermodynamic eligibility from metadata alone.

## 3. Retrospective quantitative tests (executed arithmetic, not blind prediction)

Use planning slope s=3.2 kB, not certified across a bracket. Dorner explicitly notes that beta-tin structural proxy at V=18 Angstrom^3/atom shifts by about .190 eV for SCAN vs PBE, qualitatively predicts Tm ordering but implies ~650 K shift vs actual calculation roughly half. With our stipulated slope, proxy gives .190/s=689.0182634670504 K; calculated shift 1842-1449=393 K; residual 296.018 K or 81.62841689526448 meV/atom, ~29.7 times the total 2.75 meV planning budget. Do not claim independent discovery of proxy failure. Fixed-volume static energy difference is not a free-energy correction.

Recent MTP example, "A unified moment tensor potential for silicon, oxygen, and silica", npj Comput Mater (2024), DOI 10.1038/s41524-024-01390-8, search excerpt reports Si 1485+-5 K vs cited DFT-GGA 1492 K. The full article open/find failed here; use only reported central values, not full-method validation. Difference 7 K =1.9302826507204798 meV/atom tangent-equivalent with assumed slope, while difference from experiment 1687 K is 202 K =55.702442206505275 meV/atom. Training included some AIMD configurations around experimental melting per search excerpt; not a blind benchmark. Distinguish surrogate-to-DFT agreement from physical accuracy. RPA core treatment changes central Tm 95 K =26.196693116920798 meV/atom tangent-equivalent, ~9.53x total budget or ~34.9x .75 meV model allocation. This is a method spread, NOT a rigorous lower bound on exact model error. No common probability distribution across model predictions assumed. Published numerical +/- intervals are not guaranteed enclosures.

| method | published central Tm K | absolute difference from 1687 K | tangent-equivalent gap meV/atom | multiples of 2.75 budget |
|---|---:|---:|---:|---:|
|PBE|1449|238|65.6296101|23.8653|
|HSE|1813|126|34.7450877|12.6346|
|SCAN|1842|155|42.7419730|15.5425|
|RPA|1735|48|13.2362239|4.81317|
|RPA core|1640|47|12.9604692|4.71290|
|MTP 2024|1485|202|55.7024422|20.2554|

These equivalent gaps only express local planning sensitivity, not actual free energies at experimental T or model-error decomposition. Executed replay:
```python
k=8.617333262145e-5
s=3.2*k
print(1000*s*10, .190/s, 1842-1449,1000*(.190-(1842-1449)*s))
for name,T in [('PBE',1449),('HSE',1813),('SCAN',1842),('RPA',1735),('RPAcore',1640),('MTP',1485)]:
    d=abs(T-1687)
    print(name,d,1000*d*s,1000*d*s/2.75)
print(95*s*1000,7*s*1000,202*s*1000)
```
No statistical confidence claim. No interval-certified arithmetic.

## 4. Alternative research resources and decision

2026 "Incongruent melting and phase diagram of SiC from machine learning molecular dynamics", DOI 10.1038/s41524-026-01976-4, Zenodo DOIs 10.5281/zenodo.14648292 and 10.5281/zenodo.15066527: reported data/scripts include pure Si configurations 1000–3000 K plus SiC decomposition studies. Candidate for future compound work, not verified raw data or proof of paired equilibrium samples. Incongruent melting is a distinct multicomponent problem; do not substitute single-phase equality without chemical equilibrium. 2023 high-accuracy thermodynamic study DOI 10.1038/s41524-022-00956-8, data DOI 10.18419/darus-3239 includes several elemental solid free-energy databases (Nb/Ni/Al/Mg), not by itself matched solid/liquid silicon. ML-assisted melting, upsampling and phase free-energy corrections substantial direct prior art.

Frozen data gate: FAIL/NOT ESTABLISHED (no paired eligible canonical holdout; raw access failure). No tested residuals, no actual silicon prediction, no evidence that 10 K is impossible in principle. Stop 10 K physical-material claim under current available data/compute. Retain existing mathematical results without claiming originality or manuscript readiness. Distinguish three levels: (i) interpolation fidelity to specified DFT, (ii) converged coexistence of that Hamiltonian, (iii) accuracy relative to physical Hamiltonian. Success at (i)/(ii) cannot certify (iii). Do not run more synthetic moment tests or fit static proxies to these six published temperatures. A future restart requires accessible paired solid/liquid trajectories plus independent phase normalization and electronic error budget, or a clearly different high-significance theoretical question. No CI or new spending. 
