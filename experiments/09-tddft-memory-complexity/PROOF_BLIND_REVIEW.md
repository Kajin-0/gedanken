# Proof-blind verification brief — microscopic oscillator-strength convergence
Prepared 2026-12-09 EST. Question and assumptions only. This is not a review receipt. Give only this brief to a fresh owner-authorized frontier context before it reads the existing derivation or diagnostics. Save that reconstruction before comparison. If the reviewer has seen the earlier proof, disclose exposure. Same model in a fresh context is not independent external verification. No agent has been launched by preparing this file.

## Model
Periodic L=4j+2 site ring, N=L/2 spinless fermions, hopping set to 1:
H=V U-K, U=sum_i n_i n_(i+1), K=sum_i(c_i^dag c_(i+1)+c_(i+1)^dag c_i), V>0.
For nonzero q=2pi m/L define G(q)=4 sin²(q/2), D_q=sum_i exp(iqi)n_i/sqrt(L G(q)). Let g be the exact fixed-number ground state, Omega_n=E_n-E_g>0, c=<g|K|g>/L. Consider reciprocal retarded response chi(z,q)=sum_n 2 Omega_n |<n|D_q|g>|²/(z²-Omega_n²). Define the detuning probability nu by masses 2 Omega_n |<n|D_q|g>|²/c at y=(Omega_n²-V²)/(2V). Justify normalization and reciprocity rather than assuming them.

## Task
Prove or falsify all of the following, without assuming a uniform interacting many-body spectral gap or taking L to infinity before V.
1. Vc->2 uniformly for sufficiently large rings.
2. Joint V,L->infty, uniformly over all nonzero q, nu converges weakly (bounded Lipschitz metric) to the centered semicircle with variance 4 cos²q, point mass at zero when cos q=0.
3. Uniform second moment E_nu y²=4 cos²q+O(V^-1), with constants on a rectangle V>=V0,L>=L0 independent of both. If this rate is false, find the strongest justified weaker result, in particular joint convergence of second moments.
Explicitly account for q=pi, q approaching zero, fixed small rings versus joint limits, and rare low/high energy oscillator strength. Do not infer convergence of unbounded moments merely from weak convergence. State every imported theorem and verify its hypotheses. Construct a counterexample to any unjustified simplification. Record complete derivation, exact quantifiers, and unresolved steps before consulting the existing campaign proof. Numerical tests alone are not a uniform proof.

## Output and stop
Return exact model/assumptions, proof or counterexample, source locators and actual access levels, fatal/material concerns, and scope-limited verdict for each obligation. Distinguish derivation, finite tests, and conjecture. Stop on a decisive counterexample, a complete reconstruction, or an explicit access/mathematical blocker. No spending, publication, manuscript drafting, or unrequested scope expansion. Only after checkpoint should the existing proof be exposed for comparison.
