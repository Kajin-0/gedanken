## Phase 5: Adversarial Primary-Literature Originality Investigation

### Strict Verification Boundary & Source Access Ledger

* **External sources accessed in this session:** **None.** No live web search, arXiv retrieval, or journal PDF inspection was executed.
* **Exact texts inspected:** Only the user-supplied proof packet (**RPD-05, revision 1**, dated 2026-12-09).
* **Unaccessed primary targets (hard originality blockers):**
* **[1]** Buchholz, D'Antoni, Longo (2007), `arXiv:math-ph/0603083v2` (Appendix 9.2, eq. (9.7)) — *not visually inspected; mathematical content independently reconstructed in Phase 1*.
* **[2]** Longo, Morinelli, Preta, Rehren (2018), `arXiv:1806.04967v2` (Sections 4 & 4.1) — *not visually inspected; localization identification audited from standard AQFT in Phase 1*.
* **[3]** Falcone, Conti (2025), `arXiv:2509.11599v1` — *not accessed; only the packet's own 4-line characterization is available*.
* **[4]** Gulla, Skaar (2026), `arXiv:2610.30473` — *not accessed*.
* **[5]** Marzlin et al. (2026), `arXiv:2611.35128` — *not accessed*.
* **[6]** Fewster & Verch (2020) `arXiv:1810.06512`, Ruep (2021) `arXiv:2103.13400`, Mandrysch & Navascués (2024) `arXiv:2411.13605`, Torres et al. `Phys. Rev. D 109, 045013` — *not accessed in this session; canonical results of Fewster–Verch and Ruep are evaluated only from established domain knowledge*.



Because [3], [4], [5], and the recent 2024 measurement papers in [6] were not retrieved, **originality cannot be cleared in this review**. What can be established rigorously is a **structural subsumption analysis** showing exactly which parts of RPD-05 reduce to known mechanisms, which parts resist trivial subsumption, and the exact technical tests required once [3]–[5] are inspected.

---

### 1. Structural Subsumption Analysis of the Proof Architecture

#### 1.1 Can the Upper Bound Be Subsumed by Bounded Commutant Approximation (Exposure to [3])?

Yes—in a mathematically sharp sense. The packet concedes in Section 5 that [3] (Falcone–Conti) proves a state-specific commutant approximation bound and that Section 2 controls the same mechanism. An independent check shows that Section 2's Gaussian Jensen step does **not** require a distinct probabilistic mechanism from elementary bounded commutant approximation:

For any $f \in K'$ with $X = \Phi(f)/\Vert{}f\Vert{}$ and any truncation threshold $M > 0$, define the **bounded** commutant operator $X'_M := \Vert{}f\Vert{} X \, 1_{\vert{}X\vert{} \le M} \in \mathcal{M}'$. Then $\Vert{}X'_M\Vert{} \le M\Vert{}f\Vert{}$, while the approximation error satisfies $\Vert{}f - X'_M\Omega\Vert{}^2 = \Vert{}f\Vert{}^2 \int_{\vert{}x\vert{} > M} x^2 \, d\gamma(x) \le C \Vert{}f\Vert{}^2 M e^{-M^2/2}$. Applying the elementary bounded-commutant inequality $\Vert{}A^{1/2} f\Vert{} \le \Vert{}X'_M\Vert{}\sqrt{p_0} + \Vert{}f - X'_M\Omega\Vert{}$ at $M = \sqrt{2\log(1/p_0)}$ immediately reproduces


$$\Vert{}A^{1/2} f\Vert{}^2 \le \left(2 + o(1)\right) p_0 \log(1/p_0) \Vert{}f\Vert{}^2,$$


which is strictly tighter by a factor of $2$ than the packet's $c(p_0) = 4p_0\log(\sqrt{2}/p_0)$.

**Adversarial implication:** Every load-bearing piece of Section 2 reduces to four standard, individually known components:

1. Bounded commutant approximation of Gaussian Segal vectors $f \in K'$ (direct overlap with [3]'s stated mechanism);
2. Tomita involution $S' = J\delta^{-1/2}$ + Hadamard three-lines interpolation on $T(1 + \delta^{-1})^{-z/2}$ (standard operator interpolation);
3. Conformal modular-energy bound $\Vert{}e^{-\beta H}\delta^{-\lambda}\Vert{} \le 1$ (imported directly from [1] + [2]);
4. Elementary spectral-tail split at $K_0 \sim \log(1/p)$ + Markov inequality $\Vert{}1_{H > K_0}\psi\Vert{}^2 \le M_s K_0^{-s}$.

Consequently, if [3] already combines commutant approximation with modular/Reeh–Schlieder energy bounds (or explicitly derives bandlimited/moment decay rates for free fields), the entire Section 2 upper bound and cutoff corollary risk **direct subsumption**.

#### 1.2 Does Pure Modular Theory / Quantitative Reeh–Schlieder Subsume Section 2 Without Free-Field Gaussianity?

**No.** This is an important structural point in the packet's favor. On a general von Neumann algebra $\mathcal{M}$ with cyclic-separating vacuum $\Omega$, a bound on $\Vert{}\Delta_{\mathcal{M}}^{-\lambda}\psi\Vert{}$ alone **cannot** force $\langle\psi, A\psi\rangle \to 0$ as $p_0 = \langle\Omega, A\Omega\rangle \to 0$.

*Proof by finite-dimensional counterexample:* Take $\mathcal{M} = M_2(\mathbb{C}) \otimes I_2$, $\Omega = \sqrt{p}\,\vert{}00\rangle + \sqrt{1-p}\,\vert{}11\rangle$, and $A = \vert{}0\rangle\langle 0\vert{} \otimes I_2 \in \mathcal{M}$, so $p_0 = p$. The normalized vector $\psi = \vert{}00\rangle = p^{-1/2}(I_2 \otimes \vert{}0\rangle\langle 0\vert{})\Omega$ satisfies $\Delta_{\mathcal{M}}\psi = \psi$ (hence $\Vert{}\Delta_{\mathcal{M}}^{-\lambda}\psi\Vert{} = 1$ for every $\lambda \in \mathbb{R}$), yet $\langle\psi, A\psi\rangle = 1$ identically as $p \to 0$.

The theorem escapes this obstruction solely because $\psi$ is restricted to the **one-particle space** $\mathfrak{h}$, where every $f \in K'$ is generated by a universally Gaussian operator $\Phi(f)$ affiliated with $\mathcal{M}'$. Thus Section 2 cannot be dismissed as a trivial corollary of BDL nuclearity alone; it genuinely pairs conformal modular control with the Gaussian tail structure of free one-particle states.

#### 1.3 Can the Lower Bound Be Subsumed by Existing Local-Mode / Photon-Localization Literature (Exposure to [4], [5], [6])?

The core engine of Section 3—compactly supported spacetime-smeared complex Gaussian test functions generating a local canonical mode $b_k = (a(u_k) + a^\dagger(v_k))/\sqrt{\delta_k}$ with exponentially suppressed negative-frequency leakage $\Vert{}v_k\Vert{}^2/\Vert{}u_k\Vert{}^2 \le C e^{-ck}$, affiliated oscillator number operator $N = b_k^\dagger b_k$, and local click projection $P = 1_{N \ge 1}$—is **standard technology** in relativistic quantum information and photon localization (canonical local modes in Ruep 2021; compact spacetime smearing and negative-frequency leakage in the photon-localization program of Skaar et al. / [4]).

The specific addition in Section 3 is the **finite-codimension orthogonal dilution step** ($\psi = \sqrt{w}\psi_k + \sqrt{1-w}h$ with $\langle h, \psi_k\rangle = \langle h, H^s\psi_k\rangle = 0$), which converts an arbitrary-energy local-mode construction ($k \sim \log(1/p)$) into an exact uniform $\Omega([\log(1/p)]^{-s})$ lower bound under any fixed $H^s$ moment budget $M_s$, for both scalar and Maxwell fields. Whether [4] or [5] already performs a comparable energy-constrained scaling analysis (or already obtains $[\log(1/p)]^{-1}$ for mean energy $s = 1$) cannot be adjudicated without reading [4] and [5].

#### 1.4 Subsumption of Section 4 (Two-Level Probe)

Section 4's Jaynes–Cummings block algebra is textbook quantum optics applied to a Stone–von Neumann local mode. As noted in Phase 4, the packet itself disclaims novelty and dynamical realizability here. Relative to Fewster–Verch (2020) and Bostelmann–Fewster–Ruep (2021), it adds no physical measurement theory.

---

### 2. Literature Subsumption Matrix

| Literature Cluster | What It Establishes (Domain Knowledge / Packet Notes) | Does It Subsume RPD-05? | Verification Status |
| --- | --- | --- | --- |
| **Reeh–Schlieder (1961), Knight (1961), Licht (1963), Hegerfeldt (1974/85), Malament (1996), Halvorson–Clifton (2002)** | Qualitative impossibility: $p_0 = 0 \implies A = 0$; no strictly localized finite-particle states; instantaneous spreading of positive-energy wavepackets. | **No.** Qualitative no-go results do not yield the quantitative minimax rate $\Theta([\log(1/p)]^{-s})$ or $O(p^\alpha)$. | Established canon (not retrieved live). |
| **Białynicki-Birula (1998), Mandel (1966), Amrein (1969), Paley–Wiener localization** | Sub-exponential spatial decay limits ($\sim e^{-c r/\log^\alpha r}$) for single-photon field/energy profiles. | **No.** Bounds field/energy density tails, not supremum over all nonlinear algebraic effects $0 \le A \le I$ in $\mathcal{M}(O_R)$. | Established canon (not retrieved live). |
| **Buchholz–D'Antoni–Longo [1] (2007), Longo–Morinelli–Preta–Rehren [2] (2018)** | Conformal modular-energy bound $\Vert{}e^{-\beta H}\delta^{-\lambda}\Vert{} \le 1$; Wightman/BGL identification and Haag duality for free massless finite-helicity nets. | **Partial (import only).** Supplies the modular engine, but does not formulate or prove the single-particle detection minimax theorem (and cannot do so without the Gaussian commutant step). | Uninspected live; mathematical content verified independently in Phase 1. |
| **Fewster–Verch (2020), Ruep (2021), Mandrysch–Navascués (2024), Torres et al. (2024) [6]** | Covariant dynamical measurement schemes, canonical local modes, local Gaussian measurements, localized detector fields. | **Subsumes local-mode & probe concepts.** Does not obviously subsume the uniform $H^s$ minimax theorem (subject to checking Mandrysch–Navascués & Torres et al. directly). | **Not accessed** in this session. |
| **Falcone–Conti [3] (`arXiv:2509.11599v1`)** | State-specific commutant approximation bound for relativistic local quantum measurements. | **HIGH SUBSUMPTION RISK for Section 2.** Given Section 1.1 above, if [3] already pairs commutant approximation with energy/modular decay, Section 2's upper bound and cutoff corollary may be substantially subsumed. | **BLOCKED — not accessed.** |
| **Gulla–Skaar [4] (`arXiv:2610.30473`) & Marzlin et al. [5] (`arXiv:2611.35128`)** | Photon localization, local measurements, negative-frequency leakage ([4]); localized scalar wavepackets and vacuum diffraction ([5]). | **HIGH SUBSUMPTION RISK for Section 3 (and potentially $s=1$ scaling).** Must be inspected directly to check whether logarithmic energy vs. false-click scaling is already proved. | **BLOCKED — not accessed.** |

---

### 3. Concrete Clearance Checklist Required Before Any Novelty Claim

To resolve originality rigorously once external retrieval is permitted, four binary questions must be answered directly from the full texts of [3], [4], [5], and Mandrysch–Navascués [6]:

1. **Against [3] (`arXiv:2509.11599v1`):** Does [3] already derive an explicit decay rate in $p_0$ for energy-constrained or bandlimited one-particle states (or only an abstract inequality in terms of commutant approximation error)?
2. **Against [4] (`arXiv:2610.30473`):** Does [4] derive a matching lower bound or asymptotic trade-off between single-photon detection efficiency $\eta$, false-click rate $p_0$, and mean photon energy $\langle H \rangle$ (the $s=1$ case)?
3. **Against [5] (`arXiv:2611.35128`):** Does [5] prove quantitative $p_0 \to 0$ localization/detection trade-offs for energy-constrained scalar wavepackets?
4. **Against Mandrysch–Navascués (`arXiv:2411.13605`):** Do their local Gaussian measurement bounds already cover or bound the single-particle detection trade-off for free bosonic fields?

---

### Phase 5 Gate Verdict

* **Originality status:** **UNVERIFIED / BLOCKED.**
* Against pre-2024 canonical AQFT and photon-localization theory, the scoped minimax synthesis $F_s(p) = \Theta([\log(1/p)]^{-s})$ across all $s > 0$ for both massless scalar and source-free Maxwell fields is **not trivially subsumed** (particularly the pairing of conformal modular interpolation with one-particle Gaussian concentration and the exact fractional-moment matching lower bound).
* Against the packet's own nearest 2024–2026 prior art ([3], [4], [5], and Mandrysch–Navascués), **subsumption risk is high** for both the upper-bound mechanism and the local-mode lower construction, and clearance is strictly blocked pending live primary-source retrieval.



Reply **"Proceed"** to move to **Phase 6** (Final Adversarial Synthesis: separate formal verdicts for all four targets, ranked objection ledger with required repairs, source manifest, and strict 0–10 significance score). *(Alternatively, if you want me to run live web searches on [1]–[6] before Phase 6, explicitly instruct me to search.)*