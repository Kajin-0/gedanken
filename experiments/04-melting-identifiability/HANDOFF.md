# Live handoff — Experiment 04

## Resume immediately

Branch: research/melting-identifiability. Latest science derivation commit: fcfcfe492c599eb470eb14ee9ae9bd23a7827193; synchronized CURRENT_STATE.md commit f335698fb8dc9e7e8c27591042c11f7ce3ae8221. This handoff commit is documentation, not additional scientific validation. Fetch live HEAD before writing; read local AGENTS.md, RESEARCH_CHARTER.md, CURRENT_STATE.md and relevant RESEARCH_LOG.md entries. User requires continuous incremental persistence and context-independent recovery.

## Mission

Necessary and sufficient microscopic information for equilibrium melting; sharp lower/upper information bounds under physically realistic constraints, or genuinely significant analytical principle. No empirical melting calibration or new spending. No publication-volume objective. Pressure/free energy is not itself melting; independently justify phase selection and latent heat. No material or manuscript readiness.

## Latest result

COLD_SNAPSHOT_TRANSITION_THEOREM.md; frozen COLD_SNAPSHOT_PROTOCOL.md; calculations/cold_snapshot_check.py and cold_snapshot_results.txt (raw stdout). Nearest-neighbor decorated Potts q=10,g=8,E=.5J, lambda=0 vs J, fixed local energy <=2.5J. Exact thermodynamic-limit unique first-order transitions with latent heat >=J D_q>0; theta=kBT*/J values .70123156793 and 1.24789304212, relative separation 77.9573%. Full independent equilibrium snapshots on fixed periodic L>=3 torus at b=J/(kBTcal). Models coincide conditional on no active excited mismatched bond. Exact active-energy gaps 4.5J,5.5J; p0~288L^2 exp(-4.5b), p1/p0~exp(-b). When m p0->c, optimal Bayes risk exp(-c)/2, randomized minimax risk 1/(1+exp(c)). Sharp asymptotic sample counts at error alpha: log(1/(2alpha)) exp(4.5b)/(288L^2) and log((1-alpha)/alpha) exp(4.5b)/(288L^2). Binary temperature tolerance below half separation equivalent to discrimination. Exact counting of 21147 partitions represents 10^9 visible spins on 3x3; 80-digit numerical checks pass, not interval-certified. At b8, ~5.33e12 snapshots gives equal-prior error near 5%, not finite-n 5% guarantee. Source and stdout remote verified; no actual sampled trajectory or material experiment. Earlier model reused, inverse Ising cold learning strong prior art, novelty of exact transition inference combination not cleared. No large-volume or warm/active observation theorem. This closes weak-latent-heat and unbounded-interaction loopholes for this lattice statistical example, NOT continuum melting.

## Preserved obstructions

- Prior pressure modulus Theta(delta^min(1,Tc/T)) in isolated calibration cavity; unbounded repulsion needed for sharp sublinear case, finite cap restores Lipschitz; dense void acquisition and phase selection unresolved.
- Static shell-invisible continuum perturbations conditional on coexistence and persistence; no independent continuum phase proof.
- NVT fixed-volume response passed screen; NPT volume convergence and phase normalization failed. No repeating failed protocol without new mechanism.
- Silicon 10 K gate failed because qualified data unavailable; no certified material prediction.
- Exact lattice models are order-disorder analogues. Earlier weak transition instability not a robust physical melting result.
- Spectral and anharmonic results supporting or separate research; geometric counting prohibitive, local entropy reconstruction insufficient. Routine extensions suspended.
- No CI, physical, manuscript, or breakthrough certification. Preserve prior failures.

## Next decisive investigation

Do not repeat decorated-lattice parameter sweeps. Seek a continuum rare-event information bound for finite-range smooth bounded-force perturbations preserving robust equilibrium solid/liquid phase competition, or a stronger phase-selective relative free-energy normalization certificate with independently controlled excluded configurations. First audit closest primary literature (inverse Gibbs learning, perturbation theory and phase coexistence); define observation/noise class, resource caps, phase assumptions, target and freeze quantitative gates. Prove what is unconditional separately from phase-persistence assumptions. Stop or redirect if novelty absorbed, inputs unavailable, or no credible quantitative significance. Review after three substantive checkpoints without reducing a central obstruction.

## Checkpoint rule

Save each substantive proof/attempt, numerical protocol and exact output, negative findings, dated log, update CURRENT_STATE.md and HANDOFF.md; fetch resulting remote commit and files to verify. Preserve unfinished work before end of turn. This navigation layer is not a substitute for derivations or log.
