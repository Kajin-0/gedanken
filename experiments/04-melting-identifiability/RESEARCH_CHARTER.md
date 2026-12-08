# Research charter — microscopic information and equilibrium melting

Adopted following the strategic review and user's approval to return to the core goal, 2026-12-08 UTC. This is internal research governance, not public manuscript content. Existing chronological provenance and failed validation gates remain intact.

## Mission

Develop a foundational mathematical understanding of the necessary and sufficient microscopic information for equilibrium melting, limitations of analytical/reduced-order prediction, and controlled falsifiable consequences without empirical melting-temperature calibration. Aim for fundamentally significant research, not publication volume, routine generalizations, or incremental accumulation. The full Hamiltonian, exact formal partition function, closed form, computability, tractable algorithm and compressed information are different objectives. Define pressure, composition, phase selection and existence of congruent melting; allow set-valued transitions and decomposition/preemption where relevant. No claim every material has unique Tm.

## Primary research target

For an explicitly defined admissible Hamiltonian class H, observation map I, measurement resolution delta, pressure and unique isolated transition, characterize minimax error inf_F sup_H |F(I(H))-Tm(H)| (noisy observations require a specified noise model; transition sets require a metric). Seek matching lower/upper asymptotic rates under physically meaningful resource constraints. An inability to infer Tm from restricted information is a valid major outcome if robust and nontrivial. Pressure or free-energy bounds alone are not melting certificates; phase selection, transversality and entropy gap are independent gates.

## Priority and acceptable discoveries

1. Sharp fundamental information bounds with physically relevant constraints: finite range, energy/force/curvature, realistic finite-temperature observations, robust latent heat and independently supported phases. Avoid only unbounded couplings or arbitrarily weak transitions.
2. Constructive phase-selective free-energy information with controlled accuracy and materially better work/measurement complexity than existing methods.
3. A genuinely new collective principle or invariant with quantitatively falsifiable cross-model implications.
4. Independent spectral free-energy theorem only if physical realization or priority can be advanced; explicitly separate it from melting if necessary.

Suspend routine anharmonic, entropy and geometric counting extensions, failed NPT optimization, silicon 10 K prediction absent qualified independent data. No new spending. No empirical Tm fitting. Do not modify frozen other repository tracks.

## Mandatory gates

Problem definition; closest primary literature and substantive novelty distinction; complete proof with explicit hypotheses; adversarial counterexample/assumption audit; nontriviality (no hiding target in hypotheses); physical interpretation with no analogue-to-material conflation; quantitative relevance or fundamental lower bound; executable reproducibility and independent checks as applicable; falsifiable physical consequences; publication integrity. No submission until all applicable gates pass. Pure theorem proof does not require experiment, but physical implications must remain conditional unless validated. No unsupported priority claims, author-identifying details or repository-internal references in public manuscripts. AIRR is a possible destination, not a research objective.

Heuristic strategic evaluation proposed in review: significance 25%, originality 20%, mathematical rigor 20%, generality/physical relevance 15%, falsifiability 10%, quantitative prediction 5%, tractability 5%. 85/100 is a prioritization heuristic, not proof of merit or override of any mandatory gate. Current publication status NO-GO.

## Anti-churn

Every substantive checkpoint must name the uncertainty reduced, distinction from prior work, load-bearing assumptions, quantitative consequences, limitations and next decisive test. After three consecutive checkpoints without resolving a previously identified obstruction, explicitly review and redirect or consolidate. Stop a branch earlier upon direct collision, inaccessible load-bearing information, quantitatively useless bound with no credible stronger mechanism, or resource failure. A new spin-off requires an independently important question. Do not relax frozen validation thresholds after seeing outcomes. Append UTC-dated positive/negative results and corrections to RESEARCH_LOG.md, synchronize CURRENT_STATE.md, retain scripts/raw outputs/hashes, check current remote before writes and verify persistence afterward. CI claims only if actually verified.

## Present status

Primary frontier: finite-temperature microscopic information sufficiency and sharp ambiguity under physical constraints, with a second route through phase-specific normalization. The sharp temperature-transfer pressure modulus is an intermediate information theorem, not a breakthrough in melting. Its sharp lower witness uses unbounded admissible repulsion and free-cavity observations; future work must confront realistic bounded resources and independently established phase competition, not repeat toy examples. Preserve all prior failures.
