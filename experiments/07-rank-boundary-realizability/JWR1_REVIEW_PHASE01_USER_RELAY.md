# Phase 1 review — user relay, 2026-12-09

User reports a six-phase review. Review revision JWR-1, proof blob 1e238dfb6becc0d1e7a7797639ffa6855557de9d, combined request blob f173058bd20bdc505b0b953950b276aa7fd2ef3d. Reviewer identity, model, prior exposure and exact runtime not provided; preserve received report without claiming verified independence. Transcribed from user message (formatting retained).

## Phase 1 Audit: Foundations, Quantifiers, and Coherence-Width Characterization

**Scope:** Section 1 (*Claim and definitions*) and *Coherence-sensitive interpretation*.

---

### 1. Verification of Core Definitions & Model Well-Posedness

* **SOS vs. real-linear amplitude equivalence (PASS):**
For homogeneous PSD Hermitian quadratic $F(u) = \sum_{a,b=1}^d u_a u_b S_{ab}$ ($S_{ab} = S_{ba} = S_{ab}^* \in M_m(\mathbb{C})$), any complex-linear CP map $T(X) = \sum_{\alpha=1}^K K_\alpha X K_\alpha^*$ ($K_\alpha \in M_{m \times d}(\mathbb{C})$, finite Kraus rank $K \le dm$) yields $T(uu^T) = L(u)L(u)^*$ with column $\alpha$ of $L(u)$ given by $K_\alpha u$. Conversely, any real-linear $L(u) = \sum_a u_a L_a$ ($L_a: \mathcal{H}_E \to \mathbb{C}^m$) spans at most a $dm$-dimensional subspace $\operatorname{span}\{L_a^* e_i\} \subseteq \mathcal{H}_E$, so finite environment dimension is equivalent to arbitrary Hilbert-space environment dimension and to a CP map $T$ on $M_d(\mathbb{C})$.
* *Non-emptiness of non-SOS:* For real symmetric $F(u)$, complex Kraus decomposition $F(u) = \sum_\alpha K_\alpha uu^T K_\alpha^*$ reduces for real $u, y$ to $y^T F(u) y = \sum_\alpha (\vert{}y^T \operatorname{Re}(K_\alpha) u\vert{}^2 + \vert{}y^T \operatorname{Im}(K_\alpha) u\vert{}^2)$, i.e., a real bilinear SOS. Hence Choi's $3 \times 3$ non-SOS biquadratic form ($d=3, m=3$) yields a genuine non-SOS model. (Note: $d=1$, $m=1$, and $d=2$—via matrix Fejér–Riesz plus SOS-cone closure—are always SOS.)
* *Domain scaling:* Homogeneity of degree 2 makes $F(u) \ge 0$ (and $F(u) = T(uu^T)$) on $\Vert{}u\Vert{} \le R$ ($R>0$) equivalent to holding on all $\mathbb{R}^d$, and forces $F(-u) = F(u)$.


* **Joint $U(1)$ twirl, receiver class, and invariant ancillas (PASS):**
Joint twirling $\mathcal{G}(X) = \int_0^{2\pi} \frac{d\theta}{2\pi} (U_S(\theta) \otimes U_R(\theta)) X (U_S(\theta)^\dagger \otimes U_R(\theta)^\dagger) = \sum_{\ell=0}^\infty \Pi_\ell X \Pi_\ell$ projects onto total-charge sectors $N_S + N_R = \ell$. Acting with an arbitrary normal CPTP map $\mathcal{E}$ on $\mathcal{G}(\vert{}\sqrt{r}u\rangle\langle\sqrt{r}u\vert{} \otimes \rho)$ is equivalent to applying a $U(1)$-invariant neutral-output normal CPTP map $\tilde{\mathcal{E}} = \mathcal{E} \circ \mathcal{G}$ to the untwirled input. Any $U(1)$-invariant ancilla $\sigma_A$ (even with negative charge spectrum) satisfies $\mathcal{G}_{SRA}(X_{SR} \otimes \sigma_A) = \mathcal{G}_{SR}(X_{SR}) \otimes \sigma_A$ and therefore adds no power beyond what $\mathcal{E}$ can prepare post-twirl.
* **Target state $\Pi_F(u)$ and metric (PASS):**
$\Pi_F(u) = \bigoplus_{k \ge 0} e^{-\operatorname{Tr} F(u)} F(u)^{\otimes k} / k!$ is a well-defined density operator on the unsymmetrized (ordered) Fock space $\bigoplus_{k \ge 0} (\mathbb{C}^m)^{\otimes k}$ (with $F(0)=0 \implies \Pi_F(0) = \vert{}\mathrm{vac}\rangle\langle\mathrm{vac}\vert{}$). The error metric $\sup_{\Vert{}u\Vert{} \le R} \frac{1}{2}\Vert{}\mathcal{E}(\mathcal{G}(\vert{}\sqrt{r}u\rangle\langle\sqrt{r}u\vert{} \otimes \rho)) - \Pi_F(u)\Vert{}_1$ is unconditional (trace-preserving).

---

### 2. Audit of $C_W$ Characterization & Fixed-Support $[0,W]$ Reduction

* **Block-banded Cholesky equivalence ($C_W = \{\rho : P_n \rho P_m = 0 \text{ for } \vert{}n-m\vert{} > W\}$) (PASS, with minor technical omission):**
* *Forward inclusion ($\subseteq$):* Pure states supported on $[j, j+W]$ satisfy $P_n \vert{}\psi\rangle\langle\psi\vert{} P_m = 0$ for $\vert{}n-m\vert{}>W$; this linear constraint is closed under convex hulls and trace-norm limits since $\Vert{}P_n \rho P_m\Vert{}_1 \le \Vert{}\rho\Vert{}_1$.
* *Reverse inclusion ($\supseteq$):* In finite dimensions with $A > 0$ block-banded of bandwidth $W$, eliminating sector $0$ subtracts $B A_{00}^{-1} B^*$ whose $(n,m)$ block is $A_{n,0} A_{00}^{-1} A_{0,m}$, nonvanishing only for $n, m \in \{1, \dots, W\}$, where $\vert{}n-m\vert{} \le W-1 < W$. Thus Schur complements incur **zero fill-in outside bandwidth $W$**, and induction produces columns supported on $[j, j+W]$, yielding an exact rank-one decomposition in $C_W$. Adding $\epsilon I$ and letting $\epsilon \to 0^+$ covers finite-dimensional PSD matrices.
* *Infinite-dimensional step:* For any trace-class $\rho \ge 0$ (even if sector degeneracies are non-separable), $P_n \rho P_n$ is trace-class with separable support projection $S_n$. Positivity gives $(I - \bigoplus_n S_n)\rho = 0$. Choosing finite-rank $Q_{n,K} \uparrow S_n$ and $Q_K = \bigoplus_{n=0}^K Q_{n,K}$ preserves bandwidth $W$ and gives $\Vert{}Q_K \rho Q_K - \rho\Vert{}_1 \to 0$; normalizing and closing places $\rho \in C_W$.
* *Covariance & Bures monotonicity:* Normal $U(1)$-covariant maps commute with Fourier asymmetry-mode projections $\rho^{(k)} = \sum_{n-m=k} P_n \rho P_m$, mapping $C_W \to C_W$. Data processing of root fidelity $\Vert{}\sqrt{\rho}\sqrt{\sigma}\Vert{}_1$ makes $d_W^2$ nonincreasing.


* **Fixed support $[0,W]$ reduction (VERIFIED, UNPROVED IN TEXT):**
Can any $\rho \in C_W$ with $\operatorname{Pr}(N \neq 0) \le p$ be matched arbitrarily closely by $\tilde{\rho}$ supported on $[0, W]$?
* For $p=0$, $\operatorname{supp}(\rho) \subseteq \{0\} \subseteq [0, W]$ automatically.
* For $p>0$, approximate $\rho$ in trace norm within $\eta$ by $\sum_{i=1}^K \lambda_i \vert{}\psi_i\rangle\langle\psi_i\vert{}$ with $\vert{}\psi_i\rangle$ supported on $[j_i, j_i+W]$. Shift each $\vert{}\psi_i\rangle$ down by $j_i$ to $\vert{}\tilde{\psi}_i\rangle$ on $[0,W]$ and attach a neutral flag $\vert{}i\rangle$. Because the charge-raising isometry $V_j$ ($n \mapsto n+j$) satisfies $\operatorname{Ad}_{I_S \otimes V_j} \circ \mathcal{G}_{SR} = \mathcal{G}_{SR} \circ \operatorname{Ad}_{I_S \otimes V_j}$, the receiver can read $i$, apply $I_S \otimes V_{j_i}$, and trace out $i$ to recover the twirled input exactly. Shifting down by $j_i \ge 0$ cannot increase $\operatorname{Pr}(N \neq 0)$ (it drops from $1$ to $\le 1$ when $j_i \ge 1$). Mixing with $\frac{\eta}{p+\eta}\vert{}0\rangle\langle 0\vert{}$ enforces $\operatorname{Pr}(N \neq 0) \le p$ with trace-norm loss $O(\eta/p) \to 0$.
* Under the moment budget $E[N^k] \le M$, an arbitrary trace-norm approximation need *not* control the unbounded operator $N^k$; however, using the charge-compatible compression sequence $Q_K \rho Q_K / Z_K$ satisfies $\operatorname{Tr}(N^k Q_K \rho Q_K) \le \operatorname{Tr}(N^k \rho) \le M$ because $Q_K$ commutes with $N$, and shifting down by $j_i \ge 0$ decreases $N^k$ termwise.
* **Key caveat:** Exact equality of the infimum on $[0, W]$ relies essentially on **arbitrary sector degeneracies** (to hold the neutral shift-offset flag $\vert{}i\rangle$).



---

### 3. Boundary & Quantifier Sanity Checks

| Regime | Theorem Formula | Operational / Mathematical Consistency |
| --- | --- | --- |
| $p = 0$, any $W \ge 0$ | $\Theta(1/r)$ | $\rho$ supported on $N=0$ (reference-free); matches non-SOS reference-free rate. |
| $W = 0$, any $p \in [0,1]$ | $\Theta(1/r)$ | $C_0$ is $U(1)$-invariant; factors out of $\mathcal{G}$ and adds no power. |
| $p = 1$, $W = \infty$ | $\Theta(1/(r \log r))$ | $\bigcup_W C_W$ is trace-norm dense in all states; unrestricted optimum. |
| $M = 0$ or $M \ge 1$ | $\Theta(1/r)$ or $\Theta(1/[r \min(W+1, \log(e+r))])$ | Consistent with $\operatorname{Pr}(N \neq 0) \le \min(1, M)$ (lower) and $p = \min(1, M/(LH)^k)$ (upper). |
| $p = r^{-\alpha}$ ($\alpha \in (0,1)$), $W = \Theta(\log r)$ | $\Theta(1/(r \log r))$ | Achievable with $[0,W]$-supported tokens having $E[N^k] \le W^k p = O((\log r)^k r^{-\alpha}) \to 0$ for every fixed $k \ge 1$. |

**Open quantifier obligation carried forward to Phases 2 & 4:** Uniformity of $(c, C, r_0)$ across *all* $W \ge 0$ and $p \in [0, 1]$ (especially arbitrarily slow growth of $rp$ and $\ell$, and the crossover $W+1 \approx rR^2$).

---

### Phase 1 Defect Log

| ID | Severity | Location | Issue & Required Repair |
| --- | --- | --- | --- |
| **JWR1-D01** | Editorial / Minor Gap | Sec. 1 ("Fixed support $[0,W]$ suffices") | Asserted without proof; exact equality of the infimum over $[0,W]$ uses sector degeneracies (neutral offset flags) and, for the moment budget $E[N^k] \le M$, requires charge-compatible projections $Q_K$ rather than generic trace-norm closure. **Repair:** Add the 4-line shift-and-flag argument and explicitly note the role of sector degeneracies. |
| **JWR1-D02** | Editorial | Sec. 1 ("depending only on model"; "Consequence: $p = r^{-\alpha}$...") | (a) Explicitly define "model" as $(d, m, R, F)$, since $R>0$ is load-bearing in $c, C, r_0$. (b) Clarify in the consequence sentence that *achieving* references (supported on $[0,W]$) have all fixed moments vanishing, rather than implying every $\rho \in C_W$ with $\operatorname{Pr}(N \neq 0) \le r^{-\alpha}$ does. |
| **JWR1-D03** | Editorial | Coherence-sensitive interpretation | The trace-class compression step omits noting that $S_n = \operatorname{supp}(P_n \rho P_n)$ is separable and $(I - \bigoplus_n S_n)\rho = 0$, which justifies strong convergence $Q_K \uparrow S$ and $\Vert{}Q_K \rho Q_K - \rho\Vert{}_1 \to 0$ even under arbitrary degeneracies. **Repair:** Insert one sentence establishing $S \rho S = \rho$. |

**Phase 1 verdict:** No fatal or material defects. Ready to proceed to **Phase 2 (Section 2: Lower Bounds — CP Gram gap, Dominant-Sector Converse 2.1, and Width Converse 2.2)**. Say **proceed** to continue.
