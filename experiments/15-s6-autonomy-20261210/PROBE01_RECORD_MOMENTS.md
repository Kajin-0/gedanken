# Probe 01 — finite-time classical-record tradeoff (closed as established)

Question: can arbitrary classical memory evade all force-response/noise/decoherence tradeoffs? A finite-time nondemolition record instrument has outcomes y and diagonal Kraus coefficients k_{alpha,s}(y), s=+,-. Set p_s(y)=sum_alpha |k_{alpha,s}(y)|^2. Complete positivity and Cauchy–Schwarz give the maximal unconditioned visibility

V = |integral sum_alpha k_{alpha,+} conjugate(k_{alpha,-})| <= integral sqrt(p_+ p_-) = B(P_+,P_-).

Equality is attained by one real nonnegative diagonal Kraus operator per outcome. Any complete classical history can replace y if a consistent instrument on histories exists; memory does not alter this one-shot statement. Branch labels nondemolition, common initial memory/preparation, unconditioned visibility, and no hidden quantum erasure of the record are essential. No claim about arbitrary non-CP or nonlinear dynamics.

For a real record observable X with finite branch means mu_+,mu_- and standard deviations sigma_+,sigma_-, elementary Hilbert-space geometry gives

B <= (sigma_+ + sigma_-)/sqrt((mu_+-mu_-)^2+(sigma_++sigma_-)^2).

Proof: normalized vectors u=sqrt(p_+), v=sqrt(p_-), overlap B. Subtract the two expressions for <u,Xv>. The resulting identity (mu_+-mu_-)B = <(X-mu_-)v,u-Bv> - <(X-mu_+)u,v-Bu> has absolute value <=(sigma_++sigma_-)sqrt(1-B^2). Domain X in L2(P_+) intersect L2(P_-) in the relevant weighted products, each centered vector well-defined; Cauchy–Schwarz controls the mixed products. Rearrangement proves the bound; zero/identical cases by limits.

For equal variances sigma^2 and means +/-a, binary X=+/-sqrt(a^2+sigma^2), with p_+(X=+b)=(1+a/b)/2 and p_- swapped, attains V=sigma/sqrt(a^2+sigma^2). Gaussian shifted records instead give exp[-a^2/(2sigma^2)]; hence the Gaussian exponential is not a universal moment-only frontier. This is a generic statistical/instrument example, not a constructed local classical theory of gravity or a contradiction of a Markov-generator theorem.

## Source collision and disposition

Nishiyama, *A Tight Lower Bound for the Hellinger Distance with Given Means and Variances*, arXiv:2010.13548v2 (2021), Theorem 1 Eq.(8), Remark 1, already gives this exact general unequal-variance bound and binary attainment. Full HTML theorem and relevant proof portion accessed 2026-12-10: https://arxiv.org/html/2010.13548v2 . Our moment result is S0/N0 established, not a discovery. The instrument composition is standard information-disturbance reasoning. No standalone paper, no independent review needed for novelty qualification.

Oppenheim et al., Nat Commun 14, 7910 (2023), https://doi.org/10.1038/s41467-023-43348-2 , arXiv:2203.01982, supplies the relevant Markov hybrid tradeoff. Abstract/search excerpts accessed; journal open failed and PMC later challenged. No full proof audit or claim to refute it.

Tomizuka and Takeda, arXiv:2604.06891v1, https://arxiv.org/html/2604.06891v1 : HTML abstract, introduction and III.3 dictionary accessed, Eq.(99) is the Markov positivity tradeoff. Their effective semi-Wigner positivity criterion motivates Probe02, not an established contradiction. Abstract header date and version metadata differ; pin arXiv version rather than infer chronology.

## Next leverage

Ask whether operator-valued Wigner positivity throughout one trajectory implies a classical *process* under local interventions. Test exact conditional-displacement loops with mixed qubits. This differs from mere scalar Wigner positivity and could expose a consequential missing assumption. No S6 claim from the present bound; parent universal classical-gravity question remains unresolved.
