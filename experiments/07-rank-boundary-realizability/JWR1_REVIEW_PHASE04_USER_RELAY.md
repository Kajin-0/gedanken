# Phase 4 review — user relay, 2026-12-09

Source: user-provided Pasted text(20261209-164503).txt. Complete 89-line report retrieved; line endings normalized. Six-phase review of JWR-1, proof blob 1e238dfb6becc0d1e7a7797639ffa6855557de9d, combined request f173058bd20bdc505b0b953950b276aa7fd2ef3d. Reviewer model, identity, prior exposure and independence not supplied. Preserve source separately from adjudication.

## Phase 4 Audit: Joint Upper Bound (Sections 4.1–4.5 & Explicit Far-Bad Integration)

**Scope:** Resource-adapted scale $\ell$, parameter hierarchy, near/middle good and bad gates, far gate (all-outcome contraction, fine alignment, residual phase, conditional independence), and far-bad Gamma integration.

---

### 1. Section 4.1: Resource-Adapted Scale $\ell$, Hierarchy, and Global Feasibility (PASS)

* **Uniform regime reduction:** Setting $s = r/5$ and $\ell = \min(W/L, \log(sp))$ (with reference-free fallback for $p=0$ or $\ell < \ell_0$) yields $\ell \asymp \min(W+1, \log(e+rp))$ uniformly on $\ell \ge \ell_0$ since $sp \ge e^{\ell_0} \ge 1$ implies $\log(e+5sp) = \log(sp) + O(1)$. The supplied reference $(1-p)\vert{}0\rangle\langle 0\vert{}\otimes\vert{}0\rangle\langle 0\vert{}_{\mathrm{flag}} + p\vert{}R_w\rangle\langle R_w\vert{}\otimes\vert{}1\rangle\langle 1\vert{}_{\mathrm{flag}}$ lies in $C_W$ (using neutral degeneracy in sector $0$) with $\operatorname{Pr}(N \neq 0) = p\frac{w}{w+1} \le p$.
* **Orbit conditioning & sign symmetry:** Because the 5-way passive beamsplitter is $U(1)$-covariant and the Leg 1 orbit POVM is $U(1)$-invariant, the orbit $[z]$ is independent of the twirl angle $\phi$; conditional on $[z]$, Legs 2–5 and the token retain the exact joint $U(1)$ twirl. Choosing $j^* = \arg\max_j \vert{}z_j\vert{}$ (deterministic tie-break) and setting $v_0 = \operatorname{Re}(e^{-i\arg z_{j^*}} z)$ depends strictly on $[z]$. On both middle-good and far-good events, $\vert{}z_{j^*}\vert{} \ge \Vert{}z\Vert{}/\sqrt{d}$ dominates $g = \Vert{}G\Vert{}$, guaranteeing $\sigma = \operatorname{sign}(v_{j^*}) \in \{\pm 1\}$ and $\vert{}a - a_0\vert{}^2 + \Vert{}b\Vert{}^2 = \Vert{}\sigma v - v_0\Vert{}^2 \le C_d^2 g^2$.
* **Global cap/$P_0$ feasibility:** With $\eta = \beta = 1/8$ and $sp \ge e^\ell$, the near/middle cap-to-$P_0$ ratio satisfies

$$\frac{C T^2/s}{p P_B/(w+1)} \le C'(1+\ell)^{1-k/2} e^{(2\eta+\beta-1)\ell} = C'(1+\ell)^{1-k/2} e^{-5\ell/8} \le 1$$



uniformly across all $r, W, p$ with $\ell \ge \ell_0$ (including arbitrarily slow growth of $sp$ or $W$).
* **Acyclic constant selection:** Checking all constraints across Sections 4.1–4.5 confirms strict acyclicity:

$$(\eta=1/8, \, \beta=1/8, \, \delta=1/32) \;\longrightarrow\; (C_0, D) \;\longrightarrow\; A \;\longrightarrow\; L \;\longrightarrow\; \ell_0,$$



with $c C_0^2 > 3/8$, $c_{\mathrm{sign}} D^2 > 1/4$, $A > \max(2 C_d C_0 \sqrt{d}, D\sqrt{d})$, $L$ giving Chernoff exponent $M > 3/4$ for $C_* = \max((A+C_0)^2, 4D^2+C_d^2 C_0^2)$, and $\ell_0$ handling all finite-onset inequalities ($T > A\sqrt{\ell}$, $c\sqrt{\ell_0} \ge 1$, $\mathrm{cap}/P_0 \le 1$, far contractions).

---

### 2. Sections 4.2 & 4.3: Near/Middle Good and Bad Coarse Outcomes (PASS)

* **Near good ($\Vert{}z\Vert{} \le A\sqrt{\ell}$, $g \le C_0\sqrt{\ell}$):** Smoothly truncated $F_e(y) = \chi(y/\sqrt{\ell})F(y)$ satisfies $F_e(v)/s = F(u)$ with global derivative bounds $O(\ell), O(\sqrt{\ell}), O(1)$. Exact cancellation of $p/(w+1)$ leaves decoder truncation $\le C\frac{\ell}{s P_B}e^{-M\ell/2} = O(1/(s\ell))$; centered symmetric homodyne noise $\mathbb{E}[\Vert{}\xi\Vert{}^2] = O(1/\ell)$ and Poisson Hessian $O(1/s + \ell/s^2) = O(1/s)$ yield $O(1/(s\ell))$.
* **Middle good ($A\sqrt{\ell} < \Vert{}z\Vert{} \le T$, $g \le C_0\sqrt{\ell}$):**
* Choosing $A > D\sqrt{d}$ forces $a_0 > D\sqrt{\ell}$, so carrier attenuation $\lambda = D\sqrt{\ell}/a_0 < 1$ puts the tapped magnitude in $[\frac{1}{2}D\sqrt{\ell}, \frac{3}{2}D\sqrt{\ell}]$ and total mean $\le C_*\ell$.
* After fixed-$w$ decoding, measuring carrier homodyne $\hat{\sigma} = \operatorname{sign}(q_{\mathrm{car}})$ alongside the $(d-1)$-mode transverse filter yields $\operatorname{Pr}(\hat{\sigma} \neq \sigma) \le e^{-c D^2 \ell}$ and independent symmetric transverse noise on the ideal state, with truncation perturbation $O(T^2 e^{-M\ell/2}/(s P_B)) = O(1/(s\ell))$ and wrong-sign cost $O(T^2 e^{-c D^2 \ell}/s) = O(1/(s\ell))$.
* Using $L_{\mathrm{sym}}$ linearity, Sec. 3.7 radial-count identities, and unnormalized outer Gaussian integration $\mathbb{E}[\mathbf{1}_{\text{good,mid}}\Vert{}b\Vert{}^j] \le C_d^j \mathbb{E}[g^j] = C_j$ (no division by gate probability) yields ideal intensity error $O(1/(s\ell))$.
* **4th-moment cutoff verification:** Although $a^2 \le 4T^2$, independence of $n$ and $Y$ gives $a^2 \operatorname{Pr}(\Vert{}Y\Vert{} > T) \le 4T^2 \cdot \mathbb{E}[\Vert{}Y\Vert{}^4]/T^4 \le C\ell^2/T^2 = O(1/\ell)$, matching the stated cutoff loss $\frac{C}{s}(\ell^2/T^2 + \operatorname{poly}(T)e^{-c T^2}) = O(1/(s\ell))$.
* One-mark to Poisson error is $O(T^4/s^2) = O(e^{(4\eta-1)\ell}/s) = O(e^{-\ell/2}/s) = O(1/(s\ell))$.


* **Near/Middle bad coarse ($g > C_0\sqrt{\ell}$, $\Vert{}z\Vert{} \le T$):**
* Flag probability $p$ cancels identically in $p \cdot (C T^2/s)/P_0 = C T^2(w+1)/(s P_B)$ using only contraction/success $\le 1$.
* **Crucial structural check:** Both $\Pi_F(u)$ and every protocol output (near, middle, far) are block-diagonal in total mark number (zero vacuum-nonvacuum coherence), so $\frac{1}{2}\Vert{}\rho - \vert{}\mathrm{vac}\rangle\langle\mathrm{vac}\vert{}\Vert{}_1 = \operatorname{Pr}_\rho(\text{nonvac})$ holds **linearly** (without a square root!). Integrating over $g^2 \sim \operatorname{Gamma}(d,1)$ gives $\frac{C}{s}\operatorname{poly}(\ell)e^{(3/8 - c C_0^2)\ell} = O(1/(s\ell))$ with explicit $1/s$ prefactor.



---

### 3. Sections 4.4 & 4.5: Far Gate (Good & Bad Coarse Outcomes) (PASS)

* **Geometry & rejection impossibility on good far:** On $\Vert{}z\Vert{} > T$, $N = \Vert{}v_0\Vert{}^2 \in [T^2/d, \Vert{}z\Vert{}^2]$. On good far ($g \le N^\delta$, $\delta = 1/32$), $\Vert{}v_0\Vert{} > (R+1)\sqrt{s}$ forces $\Vert{}v_0\Vert{}/(R+1) < \Vert{}v_0\Vert{}^{1/16}$, impossible for $\ell \ge \ell_0(R,d)$. Relative alignment error $O(N^{\delta - 1/2}) = O(N^{-15/32}) \ll \rho N^{-1/8} = \rho\sqrt{\tau}$ places $\sigma u$ inside the chart and ensures $S_e(a_{\mathrm{phys}}, b_{\mathrm{phys}}) = S(u)$ exactly.
* **All-outcome contraction of $K_y = A_y/\sqrt{s}$:** On every accepted coarse chart ($N \le s(R+1)^2$) and every accepted fine chart outcome $y$,

$$\Vert{}K_y\Vert{} \le \frac{C}{\sqrt{s}}\left(\tau^{-1/2} + \frac{1}{N\tau}\right) \le C'(R+1)^{1/4} s^{-3/8} = o(1) \le 1$$



(absorbing the $\sqrt{2}$ complexification factor), guaranteeing physical passive synthesis on *all* outcomes.
* **Occupied error (fine alignment, Euler bias cancellation, and fine-bad $1/s$ pullout):**
* Invariantly setting $\hat{\theta}_2 = \arg(e_0 \cdot Z_2)$ and $y = \operatorname{Re}(e^{-i\hat{\theta}_2} Z_2)/\sqrt{s}$ aligns $y$ to $+\sigma u$ automatically without knowing $\sigma$, giving $e = y - \sigma u = \operatorname{Re}(\xi) + O(\Vert{}\xi\Vert{}^2/a_0)$ on fine-good ($g_f \le N^\delta$).
* **Key stress test passed:** Although $e$ has nonzero bias $\mathbb{E}[e] = O(1/(s a_0))$, Euler's identity $D^2 L(u)[e, u] = 0$ kills the linear term in $A_y(\sigma u) - L(\sigma u)$ identically! Cross terms in $\mathbb{E}[\mathbf{1}_{\text{good}} e e^T]$ incur $O(s^{-1} N^{-1/2})$, matching the Laplacian $-\frac{1}{2} D^2 L[I/(2s)] + \frac{\Delta L}{4s} = 0$ exactly (the $\mathcal{CN}(0, I_d)$ convention $\operatorname{Cov}(\operatorname{Re} G) = \frac{1}{2}I_d$ is consistent across Sections 3.1, 3.6, 4.4, and 5).
* Remainder $R$ gives $a_0 \mathbb{E}[\mathbf{1}_{\text{good}} \Vert{}R\Vert{}] \le \frac{C}{s \sqrt{N}\tau^{3/2}} = \frac{C}{s N^{1/8}}$; quadratic term $\mathbb{E}[\mathbf{1}_{\text{good}}\Vert{}H_y\Vert{}_1^2] \le \frac{C a_0^2}{s N^{1/2}} \le \frac{C_R}{s N^{1/2}}$.
* On **fine-bad** ($g_f > N^\delta$), every accepted $y$ satisfies $\Vert{}A_y(\sigma u)\Vert{} \le C a_0$, so $\Vert{}\Pi_{A_y A_y^*} - \Pi_{LL^*}\Vert{}_1 \le 2\Vert{}A_y A_y^* - LL^*\Vert{}_1 \le C a_0^2 = C N/s$; this pulls out the essential $1/s$ factor, giving $\frac{C}{s}\operatorname{poly}(N)e^{-c N^{2\delta}} = O(1/(s\ell))$ even under arbitrarily slow growth of $\ell$.


* **Residual error (no token, cap vs. $P_B$, phase growth, conditional independence):**
* Global cap $Q_y \le C a_0^2 \tau = C N^{3/4}/s \le C(R+1)^{3/2} s^{-1/4}$ is uniformly dominated by $P_B \ge c\ell^{(d-1)/2} s^{-\beta}$ ($\beta = 1/8 < 1/4$, $\ell \le \log s$) on all accepted coarse charts and all outcomes.
* On good far, $J = 1 + B\Vert{}v_b\Vert{} + \Vert{}v_b\Vert{}^2 \le C N^{2\delta} = C N^{1/16}$ satisfies $J/\sqrt{N} = o(1)$, yielding phase-replacement error $\le C(N^{3/4}/s)(J^2/N) \le C N^{4\delta - 1/4}/s = C N^{-1/8}/s = O(1/(s\ell))$.
* At $\theta = 0$, telescoping $T(\hat{a}, Y_{\mathrm{phys}}) - T(a_{\mathrm{phys}}, b_{\mathrm{phys}})$ using independence of Leg 4 and Leg 5 gives transverse error $O(1/(s\ell))$ and radial error $O((a_0\tau)/(s a_{\mathrm{phys}}) + \tau/s) = O(1/(s N^{1/4})) = O(1/(s\ell))$.
* Because Occupied (Legs 2–3) and Residual (Legs 4–5) are individually $U(1)$-invariant, their outputs are independent of $\phi$, hence conditionally independent given $[z]$; order-preserving interleaving merges them into $\Pi_{LL^* + S} = \Pi_F(u)$ with trace-norm contraction.


* **Far bad coarse outcomes (Sec. 4.5 & explicit Sec. 5 integration):**
* Accepted far-bad ($g > N^\delta$): occupied nonvacuum $\le C N^{1/4}\Vert{}v\Vert{}^2/s$, residual $\le C N^{3/4}/(s P_B)$, target $\le C\Vert{}v\Vert{}^2/s$. Since $N < g^{32}$ and $\Vert{}v\Vert{} \le \sqrt{d}g^{16} + g$, all terms fold into $\frac{C}{s} e^{\beta\ell}(1+g)^{40}$ on $X = g^2 > d^{-1/16} e^{\ell/64} =: x_\ell$. Exact exponential-Markov evaluation for $X \sim \operatorname{Gamma}(d,1)$ yields $\frac{C_d}{s} \exp(\ell/8 - x_\ell/2) = O(1/(s\ell))$ uniformly even for arbitrarily slow $\ell$.
* Rejected far ($a_0 > R+1$): forces $g > \sqrt{s}$, yielding target error $\frac{C R^2}{s}\mathbb{E}[X \mathbf{1}_{X>s}] \le \frac{C' R^2}{s} e^{-s/2} = O(1/(s\ell))$.



---

### Phase 4 Defect Log (Cumulative: `D10`–`D12`)

| ID | Severity | Location | Issue & Required Repair |
| --- | --- | --- | --- |
| **JWR1-D10** | Editorial / Minor Gap | Sec. 4.3 & 4.5 (triangle inequality through vacuum) | Uses $\frac{1}{2}\Vert{}\rho - \vert{}\mathrm{vac}\rangle\langle\mathrm{vac}\vert{}\Vert{}_1 \le \operatorname{Pr}_\rho(\text{nonvac})$ linearly (rather than $\sqrt{\operatorname{Pr}}$). Valid strictly because both $\Pi_F(u)$ and every protocol output are block-diagonal in total mark number (zero vacuum-nonvacuum coherence), which is never stated explicitly. **Repair:** Add one sentence noting mark-number block-diagonality eliminates vacuum-nonvacuum coherence. |
| **JWR1-D11** | Editorial / Minor Gap | Sec. 4.4 ("Fine alignment leg2 to $e_0$"; "on fine chart") | Omits the explicit $U(1)$-invariant alignment formula ($\hat{\theta}_2 = \arg(e_0 \cdot Z_2)$, $y = \operatorname{Re}(e^{-i\hat{\theta}_2} Z_2)/\sqrt{s}$, vacuum fallback on $e_0 \cdot Z_2 = 0$), the automatic $\sigma$-alignment across Legs 2 and 5 without knowing $\sigma$, and the explicit fine-chart acceptance radius (e.g., $\Vert{}y - a_0 e_0\Vert{} \le 2\rho a_0 \sqrt{\tau}$). **Repair:** State these formulas and the acceptance radius explicitly. |
| **JWR1-D12** | Editorial | Sec. 4.1–4.2 (notation reuse & constant ordering) | Reuses $M$ for both the decoder Chernoff exponent (from $L$) and wrong-sign exponent (from $D$), as well as the moment budget in Sec. 5; also implicitly relies on $c\sqrt{\ell_0} \ge 1$ to guarantee $a \ge 1$ for Sec. 3.7. **Repair:** Rename the decay exponents (e.g., $M_{\mathrm{dec}}, M_{\mathrm{sign}}$) and state the acyclic constant order $(\eta,\beta,\delta) \to (C_0,D) \to A \to L \to \ell_0$ upfront. |

**Phase 4 verdict:** Section 4 passes adversarial audit with no fatal or material defects.

Ready to proceed to **Phase 5 (Section 5: Moment-Law Corollary & Section 6: Independent Prior-Art Comparison and Reduction Tests)**? Say **proceed** to continue.
