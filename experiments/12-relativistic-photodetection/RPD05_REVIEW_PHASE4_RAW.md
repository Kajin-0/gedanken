## Phase 4: Optional Ancillary Two-Level Probe Audit

Section 4 replaces the ideal local spectral projection $P = 1_{N \ge 1} \in \mathcal{M}$ with a Jaynes–Cummings unitary $U$ coupling the Stone–von Neumann local mode $b = b_k$ to a two-level ancilla $\mathbb{C}^2 = \operatorname{span}\{\vert{}g\rangle, \vert{}e\rangle\}$. Every algebraic step and physical-scope boundary has been audited independently.

---

### 1. Unitary Construction and Algebra Membership ($U \in \mathcal{M} \otimes M_2(\mathbb{C})$)

Using the Stone–von Neumann equivalence $V : \mathcal{F}_+(\mathfrak{h}) \to \mathcal{H}_{\mathrm{osc}} \otimes \mathcal{K}_{\mathrm{mult}}$ from Phase 3, where $V\mathcal{N}_b V^{-1} = \mathcal{B}(\mathcal{H}_{\mathrm{osc}}) \otimes I_{\mathcal{K}_{\mathrm{mult}}} \subseteq V\mathcal{M}V^{-1}$, define on $\mathcal{H}_{\mathrm{osc}} \otimes \mathbb{C}^2$ the generator

$$G_{\mathrm{osc}} := a_{\mathrm{osc}} \otimes \vert{}e\rangle\langle g\vert{} + a_{\mathrm{osc}}^\dagger \otimes \vert{}g\rangle\langle e\vert{}.$$

1. **Exact block decomposition and self-adjointness:** The Hilbert space $\mathcal{H}_{\mathrm{osc}} \otimes \mathbb{C}^2$ splits into the orthogonal direct sum of the one-dimensional subspace $\mathbb{C}\vert{}0, g\rangle$ and the two-dimensional excitation blocks $\mathcal{V}_n := \operatorname{span}\{\vert{}n, e\rangle, \vert{}n+1, g\rangle\}$ ($n \ge 0$). On $\mathbb{C}\vert{}0, g\rangle$, $G_{\mathrm{osc}} = 0$; on each $\mathcal{V}_n$,

$$G_{\mathrm{osc}} \vert{}n, e\rangle = \sqrt{n+1}\,\vert{}n+1, g\rangle, \qquad G_{\mathrm{osc}} \vert{}n+1, g\rangle = \sqrt{n+1}\,\vert{}n, e\rangle,$$

so $G_{\mathrm{osc}}\vert{}_{\mathcal{V}_n} = \sqrt{n+1}\,\sigma_x$. As an orthogonal direct sum of bounded finite-dimensional self-adjoint operators, $G_{\mathrm{osc}}$ is essentially self-adjoint on the finite-excitation core and exponentiates uniquely to the unitary $U_{\mathrm{osc}} = e^{-i(\pi/2)G_{\mathrm{osc}}} \in \mathcal{B}(\mathcal{H}_{\mathrm{osc}}) \otimes M_2(\mathbb{C})$:

$$U_{\mathrm{osc}} \vert{}0, g\rangle = \vert{}0, g\rangle, \qquad U_{\mathrm{osc}} \vert{}m, g\rangle = \cos\!\left(\frac{\pi}{2}\sqrt{m}\right)\vert{}m, g\rangle - i \sin\!\left(\frac{\pi}{2}\sqrt{m}\right)\vert{}m-1, e\rangle \quad (m \ge 1).$$

2. **Membership in $\mathcal{M} \otimes M_2(\mathbb{C})$:** Writing $U_{\mathrm{osc}}$ as a $2\times 2$ block matrix over $\mathcal{B}(\mathcal{H}_{\mathrm{osc}})$, its $(e, g)$ block is $U_{eg} = -i S^\dagger \sin\!\left(\frac{\pi}{2}\sqrt{N_{\mathrm{osc}}}\right)$ (where $S^\dagger$ is the unilateral shift $S^\dagger \vert{}m\rangle = \vert{}m-1\rangle$ for $m \ge 1$, $S^\dagger\vert{}0\rangle = 0$). Tensoring with $I_{\mathcal{K}_{\mathrm{mult}}}$ and conjugating back by $V^{-1}$ yields a unitary $U \in \mathcal{N}_b \otimes M_2(\mathbb{C}) \subseteq \mathcal{M} \otimes M_2(\mathbb{C})$.

---

### 2. Induced Effect $A_b$ and Click-Probability Bounds

Preparing the probe in $\vert{}g\rangle$, applying $U$, and measuring $I \otimes \vert{}e\rangle\langle e\vert{}$ induces the local effect $A_b = U_{eg}^\dagger U_{eg} \in \mathcal{N}_b \subseteq \mathcal{M}$. Since $S S^\dagger = 1_{N_{\mathrm{osc}} \ge 1}$ and $\sin(0) = 0$,

$$A_b = \sin^2\!\left(\frac{\pi}{2}\sqrt{N}\right).$$

Although $A_b$ vanishes at even-square excitation numbers ($N = 4, 16, 36, \dots$), checking every eigenvalue $n \in \mathbb{N}_0$ confirms the exact two-sided operator sandwich:

$$1_{N=1} \;\le\; A_b \;\le\; 1_{N \ge 1} = P.$$

1. **Vacuum false-click rate:** Directly from $A_b \le P \le N$ and $\Omega \in \mathcal{D}(N^{1/2})$,

$$p_0(A_b) = \langle \Omega, A_b \Omega \rangle \le \Pr_{\mathrm{vac}}(N \ge 1) \le \langle \Omega, N \Omega \rangle = \nu.$$

2. **Signal click probability $\eta_k$ (audited without any Gaussian or thermal assumption on $\Omega$):** Expand $V\Omega = \sum_{n=0}^\infty \vert{}n\rangle \otimes \phi_n$ with $\phi_n \in \mathcal{K}_{\mathrm{mult}}$, $\sum_n \Vert{}\phi_n\Vert{}^2 = 1$, and $\nu = \sum_n n\Vert{}\phi_n\Vert{}^2$. Because $V\Omega \in \mathcal{D}(a_{\mathrm{osc}}^\dagger \otimes I)$,

$$V \psi_k = \frac{V(b^\dagger \Omega)}{\sqrt{1+\nu}} = \frac{1}{\sqrt{1+\nu}} \sum_{m=1}^\infty \sqrt{m}\,\vert{}m\rangle \otimes \phi_{m-1}.$$

Only the $n = 0$ vacuum component maps into the $m = 1$ sector (no cross-terms from $n \ge 1$), so

$$\Pr_{\psi_k}(N=1) = \Vert{}1_{N=1}\psi_k\Vert{}^2 = \frac{\Vert{}\phi_0\Vert{}^2}{1+\nu} = \frac{\Pr_{\mathrm{vac}}(N=0)}{1+\nu}.$$

Since $\Pr_{\mathrm{vac}}(N=0) = 1 - \Pr_{\mathrm{vac}}(N \ge 1) \ge 1 - \nu$, the sandwich $A_b \ge 1_{N=1}$ yields

$$\eta_k = \langle \psi_k, A_b \psi_k \rangle \ge \frac{1 - \nu}{1 + \nu}.$$

This is exact and requires no assumption on the reduced state of $\Omega$ on $\mathcal{N}_b$.
3. **Mixing state and third orthogonality constraint:** Unlike $P\psi_k = \psi_k$, the vector $A_b \psi_k$ generally differs from $\psi_k$ and does not remain inside the global one-particle space $\mathfrak{h}$. However, for any $h \in \mathcal{H}_{\mathrm{low}} \subset \mathfrak{h}$, $\langle h, A_b \psi_k \rangle = \langle h, P_1 A_b \psi_k \rangle$. Imposing the three linear conditions $\langle h, \psi_k \rangle = 0$, $\langle h, H^s \psi_k \rangle = 0$, and $\langle h, P_1 A_b \psi_k \rangle = 0$ leaves a codimension-at-most-3 subspace of the infinite-dimensional space $\mathcal{H}_{\mathrm{low}}$, so a unit vector $h$ exists. Since $A_b \ge 0$, the cross click vanishes and

$$\eta = \langle \psi, A_b \psi \rangle \ge w \eta_k \ge w \frac{1-\nu}{1+\nu}.$$

For sufficiently small $p$ (so $\nu \le p \le 1/2$), $(1-\nu)/(1+\nu) \ge 1/3$ (and approaches $1$ as $p \to 0^+$), preserving the $\Omega([\log(1/p)]^{-s})$ lower bound.

---

### 3. Algebraic Locality vs. Physical Dynamical Realizability

The packet explicitly disclaims dynamical realizability and Fewster–Verch probe construction. An adversarial audit confirms why that disclaimer is strictly necessary and identifies the exact mathematical and physical gaps:

| Criterion | Section 4 Construction ($U \in \mathcal{M}(O_R) \otimes M_2(\mathbb{C})$) | Physical / Fewster–Verch Dynamical Realization |
| --- | --- | --- |
| **Algebraic simplification over $P = 1_{N \ge 1}$** | Genuine but modest: replaces a non-polynomial spectral projection $1_{N \ge 1}$ with the exponential of a generator bilinear in the local quadratures $(Q, P_0)$ and Pauli operators. (Note: any projection $P \in \mathcal{M}$ already admits the trivial two-level dilation $(I-P)\otimes I_2 + P\otimes\sigma_x \in \mathcal{M}\otimes M_2(\mathbb{C})$.) | Requires a covariant local interaction Lagrangian $\mathcal{L}_{\mathrm{int}}(x)$ supported in $O_R$ between two relativistic QFTs (system + probe), generating a causal scattering automorphism. |
| **Causality / Sorkin obstruction** | Applying $U$ across an extended double cone $O_R$ as an instantaneous state update generally enables Sorkin-type superluminal signaling between causally ordered external regions. | Guaranteed impossible-measurement free by Fewster–Verch (2020) / Bostelmann–Fewster–Ruep (2021) causal scattering rules. |
| **Rotating-wave approximation (RWA)** | Relies on exact excitation-conserving coupling $b \otimes \vert{}e\rangle\langle g\vert{} + b^\dagger \otimes \vert{}g\rangle\langle e\vert{}$ at $\pi$-pulse strength ($O(1)$ coupling). | Any local Hermitian field coupling $\chi(x)\phi(x) \otimes \sigma_x$ includes counter-rotating terms ($b^\dagger\otimes\vert{}e\rangle\langle g\vert{} + b\otimes\vert{}g\rangle\langle e\vert{}$) that drive vacuum excitations; enforcing exact RWA at strong coupling violates microcausality. |
| **Parameter dependence ("fixed" readout)** | **Minor phrasing defect:** Section 4 calls this a "fixed two-level ancillary readout." While the ancilla dimension ($\mathbb{C}^2$) and pulse area ($\pi/2$) are fixed, the coupled mode $b = b_k$ (and therefore $U = U_k$) varies with $p$, with carrier frequency scaling as $k \sim R^{-1}\log(1/p) \to \infty$ and Gaussian spacetime width shrinking as $R/\sqrt{k} \to 0$. | A physical detector with fixed bandwidth, gap, or spatial profile cannot track $k \to \infty$ without diverging energy and control resources. |

---

### Phase 4 Gate Verdict

* **Ancillary two-level probe construction (as an algebraic-locality lemma):** **PASS (with MINOR REVISION on phrasing).**
* Every operator-algebraic and probabilistic step is mathematically sound.
* Required minor clarifications: (1) replace "fixed two-level ancillary readout" with "fixed-dimension ($\mathbb{C}^2$) ancillary readout with fixed pulse area $\pi/2$ coupled to the $p$-dependent mode $b_k$"; (2) explicitly note $p \lt 1$ (e.g., $p \le 1/2$) so $1 - \nu \gt 0$ in the asymptotic lower bound.
* Physical significance remains strictly algebraic (no physical detector realizability demonstrated).

Reply **"Proceed"** to move to **Phase 5** (adversarial primary-literature originality investigation and subsumption analysis).
