# Phase 5 review — user relay, 2026-12-09

Source: direct user message. Transcribed with Markdown formatting retained. Six-phase review of JWR-1, proof blob 1e238dfb6becc0d1e7a7797639ffa6855557de9d, combined request f173058bd20bdc505b0b953950b276aa7fd2ef3d. Reviewer explicitly reports recall-only literature comparisons and no primary-source retrieval. Reviewer model, identity, prior exposure and independence not supplied. Source report preserved separately from adjudication.

## Phase 5 Audit: Moment-Law Corollary & Independent Prior-Art Assessment

**Scope:** Section 5 (*Moment-law corollary and interpretation*, including explicit far-bad and moment inequalities) and Section 6 (*Review targets and literature* — independent comparison, reduction tests, and significance).

---

### 1. Section 5: Fixed-$k$ Moment Budget & Explicit Inequalities (PASS)

* **Lower bound ($q_0 \le \min(1, M)$):** Because $N \in \mathbb{Z}_{\ge 0}$, $\mathbf{1}_{N \neq 0} \le N^k$ pointwise for every integer $k \ge 1$, giving $q_0 = \Pr(N \neq 0) \le \min(1, \mathbb{E}[N^k]) \le \min(1, M)$. Combining Sections 2.1 ($j=0$) and 2.2 ($d_W = 0$) yields the claimed lower bound with constants independent of $k$.
* **Upper bound & budget compliance:** With $x = r\min(1, M)$, $H = \log(e+x) \ge 1$, $L \ge 1$ (from Sec. 4), and $p = \min(1, M/(LH)^k)$ ($p=0$ if $M=0$):
* Since $(LH)^k \ge 1$, both $p \le \min(1, M)$ and $p \ge \min(1, M)/(LH)^k$ hold for all $M \ge 0$ (verified separately on $M < 1$ and $M \ge 1$).
* When active ($\ell \ge \ell_0$), $w = \lfloor L\ell \rfloor \le L\log(sp) \le L\log(e+r\min(1,M)) = LH$, so $\mathbb{E}[N^k] = \frac{p}{w+1}\sum_{j=0}^w j^k \le p w^k \le p(LH)^k \le M$; the reference-free fallback has $N=0$ a.s.


* **Uniform moment comparison inequality:**
* Since $(LH)^k \ge 1$, $e + \frac{x}{(LH)^k} \ge \frac{e+x}{(LH)^k}$, proving $\log\!\left(e + \frac{x}{(LH)^k}\right) \ge \max(1, H - k\log(LH))$ exactly for all $x \ge 0$.
* Using $\log H \le \sqrt{H}$ (valid for all $H > 0$, since $\min_{u>0}(u - 2\log u) = 2 - 2\log 2 > 0$), setting $H_0 = \max(2, 4k\log L, 16k^2)$ gives $k\log(LH) \le H/4 + H/4 = H/2$ whenever $H \ge H_0$, and ratio $\ge 1/H_0$ on $1 \le H < H_0$. Hence $\log(e+rp) \ge c_{k,L} H$ uniformly for all $x \ge 0$ with $c_{k,L} = 1/H_0$, and $r_0$ requires no dependence on $k$.


* **Explicit far-bad integration (end of Sec. 5):**
* For $G \sim \mathcal{CN}(0, I_d)$ ($\operatorname{Re} G_j, \operatorname{Im} G_j \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, 1/2)$), $X = \Vert{}G\Vert{}^2 \sim \operatorname{Gamma}(d, 1)$ (shape $d$, rate $1$).
* On far-bad, $g^2 = X > N^{1/16} \ge (e^{\ell/4}/d)^{1/16} = d^{-1/16} e^{\ell/64} = x_\ell$, and $(1+g)^{40} \le 2^{40}(1+X^{20})$ absorbs all three error terms ($\tau^{-1}\Vert{}v\Vert{}^2, N^{3/4}, \Vert{}v\Vert{}^2$) since $N < g^{32}$.
* Exponential Markov with tilt $e^{(X-x)/2}$ yields the exact stated constant $2^{40}[2^d + 2^{d+20}\Gamma(d+20)/\Gamma(d)] e^{-x_\ell/2}$; combined with $1/P_B \le C_d e^{\ell/8}$ (for $d \ge 2$, $\ell \ge 1$), the bound $\frac{C}{s}\exp(\ell/8 - x_\ell/2) = O(1/(s\ell))$ holds uniformly even under arbitrarily slow growth of $\ell$.


* **Regime corollaries:** Equivalence $r\min(1,M) \to \infty \iff rM \to \infty$ (as $r \to \infty$), endpoint recovery at $p = r^{-\alpha}$ ($W \ge c\log r$), and intermediate scaling $\Theta(1/(r\log\log r))$ at $p = (\log r)^a/r$ all check out.

---

### 2. Section 6: Independent Prior-Art Comparison & Concrete Reduction Tests

> **Access-level disclosure:** No live web/arXiv retrieval was performed in this review. All literature comparisons below rely strictly on training-corpus knowledge (unverified against primary PDFs in this session). In particular, I have **no primary-text access** to `arXiv:2603.13954` (Klep, Magron, and Schötz, March 2026) and do not assert or infer its theorem statements, constants, or novelty boundaries.

| Closest Primary Literature | Access Level | Closest Result / Mechanism | Concrete Reduction Test (Subsumes JWR-1?) |
| --- | --- | --- | --- |
| **Bartlett, Rudolph, Spekkens, Turner** (2009), `arXiv:0812.5040` (cited Sec. IV.B) | Recall only (exact sec. locator unverified) | Phase communication with bounded-size $U(1)$ QRF of width $W$; error $O(1/W^2)$ (optimal) or $O(1/W)$ (flat). | **No.** Does not address bright-signal conversion to neutral-output Poisson states, non-SOS obstructions, multiplicative $1/(r(W+1))$ scaling with $\log r$ ceiling, or rare-token probability $p$. |
| **Marvian & Spekkens** (2014), `arXiv:1312.0680` (cited Props. 1, 4, 18) | Recall only (Prop. numbers unverified) | Fourier modes of asymmetry; $U(1)$-covariant channels preserve bandwidth $C_W$. | **No.** Supplies the $C_W$ monotonicity background (explicitly treated as known in JWR-1), but yields neither the Bures converse $\epsilon + d_W^2 \ge c_F/[r(W+1)]$ nor the $\log(e+rp)$ rarity barrier. |
| **Miyadera & Loveridge** (`arXiv:2006.14247`); **Tajima–Shiraishi–Saito** (PRL 2018) | Recall only (locators unverified) | WAY / QRF size-accuracy trade-offs for *non-covariant* channels governed by reference QFI / variance $\Delta N^2$. | **No — directly separated.** The target map $\vert{}\sqrt{r}u\rangle \mapsto \Pi_F(u)$ is *already $U(1)$-invariant* (SOS requires zero reference). Worse, JWR-1's achieving rare-token family ($p=r^{-\alpha}, W=\Theta(\log r)$) has **vanishing QFI and vanishing all fixed moments** $\mathbb{E}[N^k] \to 0$ yet attains the unrestricted $\Theta(1/(r\log r))$ rate, proving variance/QFI QRF bounds cannot govern this task. |
| **Jenčová** (`arXiv:1512.07016`, cited Thm. 4); **Buscemi** (2012) | Recall only (Thm. 4 locator unverified) | Operational equivalence of Le Cam deficiency (channel randomization error) and worst-case Bayes risk. | **No.** Frames $\epsilon_*(r,W,p)$ as one-sided Le Cam deficiency between experiments, without providing coherent-to-Poisson conversion rates. |
| **Combes et al.** (`arXiv:1309.6620`); **Tsang** (Quantum 2021) | Recall only (locators unverified) | Postselection no-go in metrology; Poisson quantum state formalism for weak-source optics. | **No.** Contextualize the unconditional metric and ordered marked Poisson model, not non-SOS conversion trade-offs. |
| **Lasserre & Netzer** (`arXiv:math/0510456`); **Klep, Magron & Schötz** (`arXiv:2603.13954`, cited Thms. 1–2) | Recall only for Lasserre–Netzer; **no access** to `2603.13954` | High-degree / factorial-weighted SOS perturbations of nonnegative polynomials on compact domains. | **No (structural obstruction, subject to direct verification of `2603.13954`).** See reduction analysis below. |

#### Why Factorial-Weighted SOS Approximation Does Not Reduce to JWR-1

1. **Upper-bound gap (missing Fock-space contractivity & multi-mark positivity):** A degree-$D$ factorial-weighted SOS decomposition $\sum_\alpha P_\alpha(u) P_\alpha(u)^* \approx e^{r\Vert{}u\Vert{}^2} F(u)$ does **not** enforce the physical CPTP contraction $B^* B \le r I$ on the $\sqrt{n!} r^{-n/2}$-rescaled Fock coefficient operator. Algebraic SOS approximations can achieve fast decay in $D$ using large canceling high-degree coefficients that violate contractivity (and JWR-1's lower bound proves no contractive realization can beat $\Omega(1/(r\log r))$ even at $D = \infty$). Moreover, matching the one-mark block alone does not construct a CPTP multi-mark Poisson state $\Pi_F(u)$ across all $k \ge 0$.
2. **Lower-bound gap (infinite degree & joint $(r, W)$ scaling):** Section 2.1 allows arbitrary unbounded charge support (infinite degree), where finite-degree SOS lower bounds do not apply; Section 2.2 involves an *infinite* sum of shifted degree-$W$ polynomials across total-charge sectors $\ell$ coupled by the coherent state $\vert{}\sqrt{r}u\rangle$, requiring joint $U(1)$ orthogonality, Fock contractivity on $[1,2]$, and Gaussian polynomial damping to extract the joint $1/[r(W+1)]$ scaling.
3. **Unchecked prior-art boundary:** If an existing (unaccessed) task-aware coherent-channel approximation paper already proves the *known-phase* $\Theta(1/(r\log r))$ endpoint (using similar spectral-chart and momentum-filter machinery), that would narrow JWR-1's incremental novelty to the *joint $(W, p)$ and moment-budget* converse/achievability layer—still non-trivial and unsubsumed, but requiring clear attribution of the known-phase baseline.

---

### Phase 5 Defect Log (Cumulative: `D13`–`D14`)

| ID | Severity | Location | Issue & Required Repair |
| --- | --- | --- | --- |
| **JWR1-D13** | Editorial | Sec. 5 ("For desired improvement factor $H_r$ up to order $\log r$ ... sufficient with sufficiently large model-dependent constants subject to feasible $p \le 1$") | For sufficiency, $rp \ge \exp(C H_r) - e$ with $p \le 1$ restricts $H_r \le \frac{1}{C}\log(e+r)$ (a sufficiently small model-dependent multiple of $\log r$, not an arbitrary multiple). Similarly, $p = (\log r)^a/r$ requires $r$ large enough that $p \le 1$. **Repair:** Qualify explicitly as $H_r \le c_1 \log(e+r)$ for sufficiency and $r$ large enough that $(\log r)^a/r \le 1$. |
| **JWR1-D14** | Editorial | Sec. 5 ("with $L \ge 1$ as above") | Sec. 4.1 chooses $L$ "sufficiently large" without explicitly fixing $L \ge 1$, which is load-bearing in Sec. 5 for $(LH)^k \ge 1$ and $4k\log L \ge 0$. **Repair:** Enforce $L \ge 1$ explicitly in Sec. 4.1. |

**Phase 5 verdict:** Section 5 passes mathematically with no fatal or material defects. Literature reduction checks confirm no obvious subsumption, with explicit non-access flagged for `arXiv:2603.13954` and any unpublished/unaccessed known-phase coherent-to-Poisson baseline.

---

All five audit phases are complete. Ready for **Phase 6 (Final Standalone Adversarial Referee Report for JWR-1)**? Say **proceed** to generate the full report.
