# Phase 2 review — user relay, 2026-12-09

Transcribed from user-provided Pasted text(20261209-162909).txt, line endings normalized. Six-phase review, JWR-1 proof blob 1e238dfb6becc0d1e7a7797639ffa6855557de9d, combined request f173058bd20bdc505b0b953950b276aa7fd2ef3d. Reviewer identity, model, prior exposure and independence not provided. Preserve source separately from adjudication.

## Phase 2 Audit: Lower Bounds (CP Gram Gap, Dominant-Sector Converse, Width Converse)

**Scope:** Section 2 preamble, Section 2.1, and Section 2.2.

---

### 1. Section 2 Preamble: Non-SOS CP Gram Gap & One-Mark Reduction (PASS)

* **CP Gram gap compactness:** For any CP map $T: M_d(\mathbb{C}) \to M_m(\mathbb{C})$, its Choi matrix $C_T = \sum_{a,b} \vert{}a\rangle\langle b\vert{} \otimes T(\vert{}a\rangle\langle b\vert{}) \ge 0$ satisfies $\operatorname{Tr}(C_T) = \sum_{a=1}^d \operatorname{Tr}(T(e_a e_a^T))$. Uniform approximation $\Vert{}F(w) - T(ww^T)\Vert{}_{\mathrm{op}} \le \delta$ on unit real $w$ bounds $\operatorname{Tr}(C_T) \le \sum_a \operatorname{Tr}(F(e_a)) + dm\delta$. Compactness of the trace-bounded PSD cone in $M_{dm}(\mathbb{C})$ yields a convergent subsequence $C_{T_k} \to C_\infty \ge 0$ with $T_\infty(ww^T) = F(w)$ for all real $w$, contradicting non-SOS.
* **Infinite-environment Choi realization:** Writing $A'(0) = \sum_{a=1}^d w_a \psi_a$ with $\psi_a \in \mathbb{C}^m \otimes \mathcal{H}_E$, the map $T(X) = \sum_{a,b} X_{ab}\operatorname{Tr}_E(\psi_a\psi_b^*)$ has Choi matrix $C_T = \operatorname{Tr}_E\big((\sum_a \vert{}a\rangle\otimes\psi_a)(\sum_b \langle b\vert{}\otimes\psi_b^*)\big) \ge 0$ regardless of $\dim \mathcal{H}_E$, and $T(ww^T) = \operatorname{Tr}_E(A'(0)A'(0)^*)$.
* **One-mark amplitude & norm bounds:** Using the Stinespring isometry $W$, total-charge flag isometry $U_{\mathrm{twirl}} = \sum_\ell \Pi_\ell \otimes \vert{}\ell\rangle_{\mathrm{flag}}$, one-mark projection $P_1$, and $A(t) = \sqrt{r} V[\vert{}tw\rangle \otimes f]$, we get $\operatorname{Tr}_E(A(t)A(t)^*) = r P_1 \sigma(tw/\sqrt{r}) P_1$. By the variational characterization of half trace distance, $\vert{}\operatorname{Tr}(P_1(\sigma - \Pi_F))\vert{} \le \epsilon$, giving $\Vert{}A(t)\Vert{}^2 \le B_0^2 t^2 + r\epsilon$, hence $\Vert{}A(t)\Vert{} \le B_0\vert{}t\vert{} + \sqrt{r\epsilon}$ and $\Vert{}A(0)\Vert{} \le \sqrt{r\epsilon}$ without losing a $\sqrt{2}$ factor. Meanwhile $\Vert{}r P_1 \sigma P_1 - t^2 e^{-t^2 \operatorname{Tr} F(w)/r} F(w)\Vert{}_1 \le 2r\epsilon$. Linearity of $A'(0)$ in $w$ holds because $\left.\frac{d}{dt}\right\vert{}_{t=0}\vert{}tw\rangle = \sum_{a=1}^d w_a \vert{}e_a\rangle$.

---

### 2. Section 2.1: Dominant-Sector Converse (PASS)

* **Exact analytic norm identity:** For complex $z = x + iy$, the holomorphically extended coherent vector $\vert{}zw\rangle_{\mathrm{hol}} = e^{-z^2/2}\sum_{n\ge 0} \frac{z^n}{\sqrt{n!}}\vert{}w^{\otimes n}\rangle$ satisfies

$$\Vert{} \vert{}zw\rangle_{\mathrm{hol}} \Vert{}^2 = e^{-\operatorname{Re}(z^2)} e^{\vert{}z\vert{}^2} = e^{(x^2+y^2)-(x^2-y^2)} = e^{2(\operatorname{Im} z)^2},$$



giving $\Vert{}E_j(z)\Vert{} \le \sqrt{r q_j} e^{(\operatorname{Im} z)^2}$. For $V_j(z)$ (built from $f_j = (P_j \otimes I_{E_0})f$), term $n$ carries the unique orthogonal total-charge flag $\vert{}j+n\rangle_{\mathrm{flag}}$, so

$$\Vert{}V_j(z)\Vert{}^2 = e^{-\operatorname{Re}(z^2)} \sum_{n\ge 0} \frac{\vert{}z\vert{}^{2n}}{n!}\Vert{}v_n\Vert{}^2 = e^{2(\operatorname{Im} z)^2}\Vert{}V_j(\vert{}z\vert{})\Vert{}^2.$$



Thus $\Vert{}V_j(z)\Vert{} = e^{(\operatorname{Im} z)^2}\Vert{}V_j(\vert{}z\vert{})\Vert{}$ is **exact**, and for real $\vert{}z\vert{} \le \sqrt{r}R$ gives $\Vert{}A(z)\Vert{} \le e^{(\operatorname{Im} z)^2}(B_0\vert{}z\vert{} + b + 2\sqrt{r q_j})$.
* **Ellipse-2 Chebyshev & Bernstein estimates:** With $M = e + r q_j \in [e, e+r]$ and $H = \sqrt{\log M} \ge 1$, the scaled Bernstein ellipse $E_2(H)$ has semi-major axis $\frac{5}{4}H \le \frac{5}{4}\sqrt{\log(e+r)} \le \sqrt{r}R$ (uniformly for $r \ge r_0(R)$) and semi-minor axis $\frac{3}{4}H$. Hence $e^{(\operatorname{Im} z)^2} \le M^{9/16}$ and for $b \le 1$, $\Vert{}A(z)\Vert{} \le C_F M^{17/16} \le C_F M^2$. Contour integration gives $\Vert{}c_n\Vert{} \le 2 C_F M^2 2^{-n}$, tail $\tau \le 2C_F M^2 2^{-D}$, and derivative tail (using $\vert{}T_n'(0)\vert{} \le n$) $d_0 \le 2 C_F M^2 (D+2)2^{-D}/H$.
* **Polynomial quotient $Q(t) = (P(t)-P(0))/t$:** Degree $\le D-1$. On $h \le \vert{}t\vert{} \le H$ ($h = H/(8D) < H/2$), $\Vert{}Q(t)\Vert{} \le B_0 + (2b+2\tau)/h$. Complex Bernstein interior inequality on $[-H/2, H/2]$ gives $\Vert{}Q'(t)\Vert{} \le \frac{(D-1)S}{H\sqrt{3/4}} \le \frac{2DS}{H}$, so comparing $(-h,h)$ to $\pm h$ yields $S \le B_0 + (2b+2\tau)/h + S/4$, hence $S \le \frac{4}{3}(B_0+4) \le 2(B_0+4)$ when $b, \tau \le h$.
* **Quantifier ordering & uniformity:** Choosing $D = \lceil K_0 \log M \rceil + D_0$ ($K_0 \log 2 > 3$) and $t = \kappa H / D \le \kappa$ ($\kappa \le 1/8$), fixing $(\kappa, \zeta)$ first against $(B_0, g_F)$ (with $\zeta \le 1$ so $b \le \zeta t \implies b \le h, 1$), then fixing $D_0$ large enough makes $\tau/h, \tau/t, d_0$ arbitrarily small **uniformly for all $M \ge e$** (including bounded $M$). Finally $r_0$ makes the target exponential mismatch $< g_F/4$, contradicting the CP Gram gap and forcing $\epsilon \ge c'/(r \log M)$.

---

### 3. Section 2.2: Width Converse (PASS)

* **Bures distance & finite-mixture purification:** For $q = \operatorname{Pr}_\rho(N \notin [j, j+W]) < 1$, projecting $\rho$ onto $[j, j+W]$ and normalizing produces $\sigma \in C_W$ with Uhlmann root fidelity $\ge \sqrt{1-q}$, giving $d_W^2 \le 2(1-\sqrt{1-q}) \le 2q$ (and trivially at $q=1$). Approximating $\sigma \in C_W$ by a finite mixture $\sigma_\eta = \sum_{i=1}^M \lambda_i \vert{}\psi_i\rangle\langle\psi_i\vert{}$ purified on neutral $E_0$ as $g = \sum_i \sqrt{\lambda_i}\vert{}\psi_i\rangle \otimes \vert{}i\rangle$, Uhlmann yields a purification $f$ of $\rho$ with $\Vert{}f - g\Vert{} = \delta$. Crucially, because the receiver does **not** access $E_0$, the coordinates $(i, \ell)$ remain mutually orthogonal after applying $V$.
* **Low/high split, Vandermonde recovery, and Chebyshev extrapolation:** In block $(i,\ell)$, $e^{t^2/2}A_g(t)$ is $t^{n_{\min}} Q_{i,\ell}(t)$ with $n_{\min} = \max(0, \ell-j_i-W)$ and $\deg Q_{i,\ell} \le W$.
* Low ($n_{\min} \le W+1$): $P(t)$ has $\deg P \le 2W+1$.
* High ($n_{\min} \ge W+2$): For $t \in [1,2] \subseteq [-\sqrt{r}R, \sqrt{r}R]$ ($r_0 \ge 4/R^2$), $t^{2n_{\min}} \ge 1$ gives $\sum \Vert{}Q_{i,\ell}(t)\Vert{}^2 \le \Vert{}e^{t^2/2}A_g(t)\Vert{}^2 \le C_F^2$. Lagrange interpolation at $W+1$ nodes in $[1,2]$ expresses $Q_{\mathrm{high}}(t) = \bigoplus Q_{i,\ell}(t)$ as a finite linear combination of $W+1$ Hilbert vectors, establishing a well-defined degree-$\le W$ vector polynomial.
* Affine map $[1,2] \to [-1,1]$ ($s = 2t-3$) sends $t=0$ to $s=-3$. Phase-rotating $\langle \phi, Q_{\mathrm{high}}(t_0)\rangle$ to be real and applying real Chebyshev extremality yields $\Vert{}Q_{\mathrm{high}}(t)\Vert{} \le C_F \vert{}T_W(-3)\vert{} \le C_F (3+\sqrt{8})^W < C_F 6^W$ on $[0, 1/6]$ (since $3+\sqrt{8} \approx 5.828 < 6$). Multiplying by $t^{n_{\min}} \le t^2 6^{-W}$ gives $\Vert{}H_{\mathrm{high}}(t)\Vert{} \le C_F t^2$ on $[0, 1/6]$.


* **Gaussian polynomial damping & Bernstein bound:** For $W+1 \le rR^2$, $H = \sqrt{W+1} \le \sqrt{r}R$, so $[-H,H]$ lies inside the ball. Orthogonality gives $\Vert{}P(t)\Vert{} \le e^{t^2/2}(B\vert{}t\vert{}+b)$ on $[-H,H]$. With $R_K(t) = (1 - t^2/(2K))^K$ ($K=W+1$), $0 \le R_K \le e^{-t^2/2}$ on $[-H,H]$ yields $\Vert{}P_R\Vert{} \le B\vert{}t\vert{}+b$; Bernoulli gives $1-t^2/2 \le R_K e^{t^2/2} \le 1$ on $\vert{}t\vert{} \le 1/6$, bounding low damping error by $\frac{t^2}{2}(B\vert{}t\vert{}+b)$. Analyticity of $e^{t^2/2}A_g(t)$ and $n_{\min} \ge 2$ on $\mathcal{H}_{\mathrm{high}}$ ensure $P_R(0)=A_g(0)$ and $P_R'(0)=P'(0)=A_g'(0)$ (linear in $w$). Setting $D := 4W+3$ gives $t = \frac{\kappa H}{D+1} = \frac{\kappa}{4\sqrt{W+1}} \le \frac{1}{32} < \frac{1}{6}$ and $(D+1)/H = 4\sqrt{W+1} \ge 4 > 1$, so all five error terms in $\Vert{}A(t)-tA_1\Vert{}$ fold into $C_F(b + (D+1)t^2/H)$.
* **Crossover $W+1 > rR^2$:** Section 2.1 with $q_j \le 1$ gives $\epsilon \ge c/(r\log(e+r))$, which dominates $c_F/(r(W+1))$ whenever $r R^2 \ge \frac{c_F}{c}\log(e+r)$ (uniform for $r \ge r_0(R,F)$). Since $d_W^2 \ge 0$, the Bures converse $\epsilon + d_W^2 \ge c_F/[r(W+1)]$ holds for all $W \ge 0$.
* **Joint & moment combination:** Max of Sec. 2.1 ($j=0, q_0 \le p$) and Sec. 2.2 ($d_W=0$) yields the claimed lower bound; for $E[N^k] \le M$ ($k \ge 1$), $q_0 = \operatorname{Pr}(N \neq 0) \le \min(1, E[N^k]) \le \min(1, M)$ directly gives the moment lower bound.

---

### Phase 2 Defect Log (Cumulative: `D04`–`D06`)

| ID | Severity | Location | Issue & Required Repair |
| --- | --- | --- | --- |
| **JWR1-D04** | Editorial | Sec. 2.1 ("$\Lambda^2 t^2/r$"; "$C_F$ reuse") | (a) $\Lambda$ is undefined in Sec. 2.1; if imported from Sec. 3.4 ($\Lambda = \max_{\Vert{}w\Vert{}=1}\Vert{}F(w)\Vert{}_{\mathrm{op}}$), the bound $\operatorname{Tr}(F(w))\Vert{}F(w)\Vert{}_{\mathrm{op}} \le B_0^2 \Lambda$ misses a factor of $m$ relative to $\Lambda^2$. (b) The same symbol $C_F$ absorbs a factor of $2$ between $\Vert{}c_n\Vert{} \le 2C_F M^2 2^{-n}$ and $\tau \le C_F M^2 2^{-D}$, $d_0 \le C_F M^2 (D+2)2^{-D}/H$. **Repair:** Replace $\Lambda^2$ with $B_0^2 \Lambda$ (or define $\Lambda = B_0^2$) and retain/relabel the factor of $2$. |
| **JWR1-D05** | Editorial / Minor Gap | Sec. 2.2 ("degree $D \le 4W+3$ ... $t = \kappa H/(D+1)$") | If $D$ denotes the exact degree $\deg(P_R)$ rather than the fixed cap $D := 4W+3$, then $P \equiv 0$ yields $D \le 0$ and $t = \kappa\sqrt{W+1}$, violating $t \le 1/6$ for large $W$ and breaking the Chebyshev/Bernoulli regime. Also $\zeta \le 1$ must be stated explicitly so $b \le \zeta t \implies b \le h, t, 1$. **Repair:** Set $D := 4W+3$ explicitly and enforce $\zeta \in (0,1]$. |
| **JWR1-D06** | Editorial | Sec. 2.2 (Chebyshev $6^W$ and $P'(0)=A_g'(0)$) | Omits the load-bearing arithmetic verification $3+\sqrt{8} < 6$ (with complex phase rotation reducing to real Chebyshev extremality) and the justification that analyticity of $e^{t^2/2}A_g(t)$ plus $n_{\min} \ge W+2 \ge 2$ gives $P'(0)=A_g'(0)$. **Repair:** Add 2–3 lines making both steps explicit. |

**Phase 2 verdict:** Both lower-bound proofs pass adversarial checking with no fatal or material flaws.

Ready to start **Phase 3 (Section 3: Constructive Lemmas 3.1–3.7)**. Say **proceed** to continue.
