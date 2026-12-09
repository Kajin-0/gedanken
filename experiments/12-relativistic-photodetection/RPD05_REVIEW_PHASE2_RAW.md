## Phase 2: Upper Bound & Cutoff Corollary Reconstruction

Every step of Section 2 (from the Gaussian commutant endpoint through the spectral-moment bound $F_s(p)$ and cutoff corollary $F_{\mathrm{cut}}(p; E)$) has been independently reconstructed and stress-tested for sign errors, variance-convention mismatches, unbounded-operator domain loopholes, and fractional-moment edge cases.

---

### 1. Gaussian Commutant Endpoint

#### 1.1 Normalization, Commutation, and Spectral Measure

With canonical commutation relations $[a(f), a^\dagger(g)] = \langle f, g\rangle$ and $\Phi(f) = a^\dagger(f) + a(f)$:

* **Vacuum distribution:** On the finite-particle core, $\Phi(f)$ is symmetric and every finite-particle vector is analytic, so $\Phi(f)$ is essentially self-adjoint. Since $[i t a^\dagger(f), i t a(f)] = +t^2\Vert{}f\Vert{}^2$, the BCH identity gives

$$\langle \Omega, e^{i t \Phi(f)} \Omega \rangle = e^{-\frac{1}{2} t^2 \Vert{}f\Vert{}^2}.$$



Hence for $f \neq 0$, $X := \Phi(f)/\Vert{}f\Vert{}$ has exact standard normal law $\gamma = \mathcal{N}(0, 1)$ in $\Omega$ (no factor-of-$2$ variance mismatch), and $X\Omega = f/\Vert{}f\Vert{}$.
* **Strong commutation:** For $f \in K'$ and $g \in K$, $\operatorname{Im}\langle f, g\rangle = 0$ implies $W(t f) W(g) = W(g) W(t f)$ for all $t \in \mathbb{R}$. Thus $e^{i t X} \in R(K)' = \mathcal{M}'$ for all $t \in \mathbb{R}$, so $X$ is affiliated with $\mathcal{M}'$ and every spectral projection $1_S(X)$ lies in $\mathcal{M}'$.
* **Measure domination:** Since $A \in \mathcal{M}$ and $1_S(X) \in \mathcal{M}'$ commute and $0 \le A \le I$, we have $0 \le 1_S(X) A 1_S(X) \le 1_S(X)$. Thus $\nu(S) := \langle \Omega, A 1_S(X)\Omega \rangle$ is a finite positive Borel measure satisfying $0 \le \nu \le \gamma$ and $\nu(\mathbb{R}) = p_0$.

#### 1.2 Second-Moment Identification for Unbounded $X$

The packet invokes "joint spectral calculus" for unbounded $X$. A more elementary, domain-explicit proof confirms the identity holds without qualification:

* Let $P_n := 1_{[-n, n]}(X) \in \mathcal{M}'$. Then $X P_n \in \mathcal{M}'$ is bounded and commutes with $A^{1/2} \in \mathcal{M}$, giving

$$\int_{[-n, n]} x^2 \, d\nu(x) = \langle \Omega, A X^2 P_n \Omega \rangle = \Vert{}A^{1/2}(X P_n \Omega)\Vert{}^2.$$


* Because $\int_{\mathbb{R}} x^2 \, d\gamma(x) = 1 < \infty$, $\Omega \in \mathcal{D}(X)$ and $X P_n \Omega = P_n(X\Omega) \to X\Omega = f/\Vert{}f\Vert{}$ strongly as $n \to \infty$. By monotone convergence on the left and continuity of bounded $A^{1/2}$ on the right,

$$\int_{\mathbb{R}} x^2 \, d\nu(x) = \frac{\Vert{}A^{1/2} f\Vert{}^2}{\Vert{}f\Vert{}^2}.$$



#### 1.3 Jensen Inequality, Monotonicity Threshold, and $p_0 = 0$

* **Exponential tilt:** For $p_0 > 0$ and $t \in (0, 1/2)$, applying Jensen's inequality to $y \mapsto e^{t y}$ under the probability measure $\nu/p_0$ and using $\nu \le \gamma$ yields

$$\exp\!\left(\frac{t}{p_0} \int_{\mathbb{R}} x^2 \, d\nu\right) \le \frac{1}{p_0} \int_{\mathbb{R}} e^{t x^2} \, d\gamma(x) = \frac{1}{p_0 \sqrt{1 - 2t}}.$$



At $t = 1/4$, $\sqrt{1 - 2t} = 1/\sqrt{2}$, yielding $\int x^2 \, d\nu \le 4 p_0 \log(\sqrt{2}/p_0) = c(p_0)$. (By Neyman–Pearson, the sharp Gaussian tail behaves as $2 p_0 \log(1/p_0)$, so $t = 1/4$ is valid with a factor-$2$ slack.)
* **Monotonicity check on $(0, 1/2]$:** Differentiating $c(p) = 4p\log(\sqrt{2}/p)$ gives

$$c'(p) = 4\log\!\left(\frac{\sqrt{2}}{e p}\right).$$



Numerically, $\sqrt{2}/e \approx 0.52026 > 0.5$. Thus $c'(p) > 0$ on $(0, 1/2]$, confirming $c(p_0) \le c(p)$ uniformly for $0 < p_0 \le p \le 1/2$.
* **Zero false-click case ($p_0 = 0$):** Because $K$ is standard, $K'$ is standard and $\Omega$ is cyclic for $\mathcal{M}' = R(K')$, hence separating for $\mathcal{M}$. Thus $\Vert{}A^{1/2}\Omega\Vert{}^2 = p_0 = 0 \implies A^{1/2} = 0 \implies A = 0$, so $\Vert{}A^{1/2} f\Vert{}^2 = 0 \le c(p)\Vert{}f\Vert{}^2$ trivially.

**Verdict on Item 1:** **PASS.**

---

### 2. Tomita Decomposition and Complex Interpolation

#### 2.1 Sign Audit of $S' = J\delta^{-1/2}$

Let $S_K : x + i y \mapsto x - i y$ ($x, y \in K$) be the closed Tomita involution of $K$ with polar decomposition $S_K = J \delta^{1/2}$ ($J^2 = I$, $J\delta^{1/2}J = \delta^{-1/2}$).

* For any $f \in K'$ and $x, y \in K$, $\langle x, f\rangle, \langle y, f\rangle \in \mathbb{R}$, so

$$\langle f, S_K(x + i y)\rangle = \langle f, x - i y\rangle = \langle x + i y, f\rangle$$



(verified identically in both physics and mathematics inner-product conventions). Hence $S_{K'} = S_K^*$.
* For $u \in \mathcal{D}(\delta^{1/2})$ and $v \in \mathcal{D}(S_K^*)$, $\langle u, S_K^* v\rangle = \langle v, J\delta^{1/2} u\rangle = \langle \delta^{1/2} u, J v\rangle$. Thus $v \in \mathcal{D}(S_K^*) \iff J v \in \mathcal{D}(\delta^{1/2}) \iff v \in \mathcal{D}(\delta^{-1/2})$, and

$$S' := S_{K'} = S_K^* = \delta^{1/2} J = J \delta^{-1/2}, \qquad \Vert{}S'\psi\Vert{} = \Vert{}\delta^{-1/2}\psi\Vert{}.$$


* **Cross-check with Phase 1:** A nonzero bandlimited vector has real-analytic Cauchy data and cannot vanish on $O_R$, so it lies outside $K'+iK' = \mathcal{D}(\delta^{-1/2})$; this matches the blowup $\beta(\lambda) = R\tan(\pi\lambda) \to \infty$ as $\lambda \to \frac{1}{2}^-$ found in Phase 1.

#### 2.2 Parallelogram Identity and Endpoint Bound

For $\psi \in \mathcal{D}(S') = K' + iK'$, setting $f = (\psi + S'\psi)/2$ and $g = (\psi - S'\psi)/(2i)$ yields $f, g \in K'$, $\psi = f + i g$, and


$$2(\Vert{}f\Vert{}^2 + \Vert{}g\Vert{}^2) = \Vert{}\psi\Vert{}^2 + \Vert{}S'\psi\Vert{}^2 = \Vert{}\psi\Vert{}^2 + \Vert{}\delta^{-1/2}\psi\Vert{}^2.$$


For $T := A^{1/2}\vert{}_{\mathfrak{h}} : \mathfrak{h} \to \mathcal{F}_+(\mathfrak{h})$, Cauchy–Schwarz gives


$$\Vert{}T \psi\Vert{}^2 \le (\Vert{}T f\Vert{} + \Vert{}T g\Vert{})^2 \le 2(\Vert{}T f\Vert{}^2 + \Vert{}T g\Vert{}^2) \le 2 c(p)(\Vert{}f\Vert{}^2 + \Vert{}g\Vert{}^2) = c(p)(\Vert{}\psi\Vert{}^2 + \Vert{}\delta^{-1/2}\psi\Vert{}^2).$$


The factors of $2$ cancel cleanly.

#### 2.3 Hadamard Three-Lines Interpolation

Let $B := 1 + \delta^{-1}$. Since $\delta > 0$ is self-adjoint, $\sigma(B) \subseteq [1, \infty)$, and $B^{-1/2}$ maps $\mathfrak{h}$ boundedly onto $\mathcal{D}(B^{1/2}) = \mathcal{D}(\delta^{-1/2})$ with $\Vert{}B^{1/2}\psi\Vert{}^2 = \Vert{}\psi\Vert{}^2 + \Vert{}\delta^{-1/2}\psi\Vert{}^2$. Thus $\Vert{}T\Vert{} \le 1$ and $\Vert{}T B^{-1/2}\Vert{} \le \sqrt{c(p)}$.

For arbitrary unit vectors $\phi \in \mathfrak{h}$, $\eta \in \mathcal{F}_+(\mathfrak{h})$, let $\mu_{\eta,\phi}(\cdot) := \langle T^*\eta, E_B(\cdot)\phi\rangle$ on $[1, \infty)$ (total variation $\le 1$). On the closed strip $S = \{0 \le \operatorname{Re} z \le 1\}$,


$$F(z) := \langle \eta, T B^{-z/2}\phi\rangle = \int_{[1, \infty)} b^{-z/2} \, d\mu_{\eta,\phi}(b)$$


satisfies:

1. **Uniform boundedness on $S$:** $\vert{}b^{-z/2}\vert{} = b^{-\operatorname{Re}z/2} \le 1 \implies \vert{}F(z)\vert{} \le 1$.
2. **Continuity on $S$ and holomorphicity on $0 < \operatorname{Re} z < 1$:** Immediate from dominated convergence and Fubini–Morera.
3. **Boundary norms:** $\vert{}F(iy)\vert{} \le \Vert{}T\Vert{} \le 1$ and $\vert{}F(1 + iy)\vert{} \le \Vert{}T B^{-1/2}\Vert{} \le \sqrt{c(p)}$ since $B^{-iy/2}$ is unitary.

By the Hadamard three-lines theorem (valid regardless of whether $c(p) < 1$ or $c(p) \ge 1$), $\vert{}F(2\lambda)\vert{} \le c(p)^\lambda$ for all $\lambda \in [0, 1/2]$, giving $\Vert{}T B^{-\lambda}\Vert{} \le c(p)^\lambda$. Since $(1+x)^{2\lambda} \le 1 + x^{2\lambda}$ for all $x \ge 0$ and $0 \le 2\lambda \le 1$, and $\mathcal{D}(B^\lambda) = \mathcal{D}(\delta^{-\lambda})$, spectral calculus yields


$$\Vert{}T \psi\Vert{}^2 \le c(p)^{2\lambda} \Vert{}B^\lambda \psi\Vert{}^2 \le c(p)^{2\lambda}\left(\Vert{}\psi\Vert{}^2 + \Vert{}\delta^{-\lambda}\psi\Vert{}^2\right), \qquad 0 \le \lambda \le \frac{1}{2}.$$

**Verdict on Item 2:** **PASS.** No domain, analyticity, or sign defects.

---

### 3. Cutoff Corollary $F_{\mathrm{cut}}(p; E)$

Combining Item 2 with Phase 1's modular bound gives, for any normalized bandlimited $\psi = 1_{[0, E]}(H)\psi$ and $0 < p \le 1/2$:


$$\Vert{}T \psi\Vert{}^2 \le c(p)^{2\lambda}\left(1 + e^{2\beta E}\right).$$

* **Verification of packet's claim:** Using the packet's imported $\lambda \in (0, 1/4)$ and $\beta = 2R\tan(2\pi\lambda)$, for any fixed $\alpha \in (0, 1/2)$ pick $\lambda \in (\alpha/2, 1/4)$. Then $p^{2\lambda-\alpha}[\log(\sqrt{2}/p)]^{2\lambda} \to 0$ as $p \to 0^+$, so $F_{\mathrm{cut}}(p; E) = O(p^\alpha)$ (in fact $o(p^\alpha)$) holds as stated.
* **Major Sharpness Critique (Consequence of Phase 1):** Because Item 2 holds up to $\lambda = 1/2$ and Phase 1 proved the sharp conformal bound $\Vert{}e^{-R\tan(\pi\lambda)H}\delta^{-\lambda}\Vert{} \le 1$ on the **entire** interval $0 < \lambda < 1/2$, the exact same proof immediately yields:

$$F_{\mathrm{cut}}(p; E) \le c(p)^{2\lambda}\left(1 + e^{2 R E \tan(\pi\lambda)}\right) \qquad \forall\, \lambda \in \left(0, \frac{1}{2}\right).$$



Consequently, $F_{\mathrm{cut}}(p; E) = O(p^\alpha)$ holds for **every** $\alpha \in (0, 1)$, not merely $\alpha \in (0, 1/2)$. Optimizing $\lambda = \frac{1}{2} - \sqrt{\frac{RE}{\pi\log(1/c(p))}}$ as $p \to 0^+$ gives the sub-polynomial refinement

$$p \;\le\; F_{\mathrm{cut}}(p; E) \;\le\; C \, p \log(1/p) \exp\!\left(4\sqrt{\frac{RE}{\pi}\log(1/p)}\right) = p^{1 - o(1)},$$



where the trivial lower bound $F_{\mathrm{cut}}(p; E) \ge p$ comes from the scalar effect $A = p I \in \mathcal{M}$.
* **Impact:** The packet's stated corollary is mathematically **true**, but its Section 5 claim that the sharp cutoff exponent remains open is **materially overstated**—the sharp exponent $\alpha_{\mathrm{sharp}} = 1$ already drops out of the packet's own interpolation once the sharp $SU(1,1)$ bound replaces the non-sharp $\lambda < 1/4$ import.

---

### 4. Spectral-Moment Upper Bound $F_s(p)$ & Limiting Cases

Evaluating the packet's explicit parameter choices ($\lambda = 1/8$, $\beta = 2R\tan(\pi/4) = 2R$, $L = \log(1/p)$, $K_0 = L/(16\beta)$) for $0 < p \le 1/2$ (so $L \ge \log 2 > 0$):

1. **Low/high energy split:** Write $\psi = \psi_< + \psi_>$ with $\psi_< = 1_{[0, K_0]}(H)\psi$ and $\psi_> = 1_{(K_0, \infty)}(H)\psi$. Then $\Vert{}\psi_<\Vert{} \le 1$.
2. **High-energy tail (arbitrary $s > 0$, including $0 < s < 1$):** Since $E^s > K_0^s$ on $(K_0, \infty)$ for every $s > 0$,

$$\Vert{}T \psi_>\Vert{}^2 \le \Vert{}\psi_>\Vert{}^2 = \int_{(K_0, \infty)} d\mu_\psi(E) \le \frac{1}{K_0^s}\int_{[0, \infty)} E^s \, d\mu_\psi(E) = \frac{\Vert{}H^{s/2}\psi\Vert{}^2}{K_0^s} \le M_s \left(\frac{16\beta}{L}\right)^s.$$



This requires only $\psi \in \mathcal{D}(H^{s/2})$ (the exact form domain of $H^s$), with no finite-mean-energy ($s \ge 1$) requirement.
3. **Low-energy output:** Since $2\lambda = 1/4$ and $2\beta K_0 = L/8 > 0$, we have $1 + e^{L/8} < 2 e^{L/8}$ and

$$\Vert{}T \psi_<\Vert{}^2 \le \left[4 e^{-L}(L + \log\sqrt{2})\right]^{1/4} \cdot 2 e^{L/8} = 2\left[4(L + \log\sqrt{2})\right]^{1/4} e^{-L/8}.$$


4. **Combination:** By $\Vert{}T\psi_< + T\psi_>\Vert{}^2 \le 2\Vert{}T\psi_<\Vert{}^2 + 2\Vert{}T\psi_>\Vert{}^2$ and $\Vert{}T\psi\Vert{}^2 \le 1$:

$$F_s(p) \le \min\!\left(1, \; 4\left[4(L + \log\sqrt{2})\right]^{1/4} e^{-L/8} + 2 M_s\left(\frac{16\beta}{L}\right)^s\right).$$



Every numerical constant matches the packet verbatim.

#### Limiting-Case Stress Tests

* **Fractional moments $0 < s < 1$:** For any fixed $s \in (0, 1)$, $L^{1/4} e^{-L/8} = o(L^{-s})$ as $L \to \infty$, so $F_s(p) = O(L^{-s})$ holds without anomaly.
* **Small-moment constraint $0 < M_s < 1$:** Because $\sigma(H) = [0, \infty)$ has no mass gap, the feasible set remains infinite-dimensional even for $M_s \ll 1$ and $s \to 0^+$; for fixed $(s, M_s)$, $2 M_s (32R/L)^s \to 0$ as $p \to 0^+$.
* **Large $s$:** Crossover to the $L^{-s}$ regime requires $L \gtrsim 8 s \log(L/(32R))$, which is consistent with fixed-$s$ asymptotics.
* **Domain omission (minor):** The displayed bound requires $0 < p \le 1/2$ (for $c(p_0) \le c(p)$ and $L > 0$), which should be stated explicitly beside the inequality rather than left implicit from an earlier paragraph.
* **Constant non-sharpness:** Using the sharp conformal bound $\beta = R\tan(\pi\lambda)$ in the limit $\lambda \to 0^+$ with weighted Cauchy–Schwarz tightens the asymptotic prefactor from $2 M_s (32 R)^s$ to $M_s (\pi R)^s$ (improvement by $2(32/\pi)^s \approx 2 \cdot 10.19^s$), without altering the $L^{-s}$ scaling.

---

### Phase 2 Gate Verdict

* **Upper bound $F_s(p) = O([\log(1/p)]^{-s})$ for all $s > 0$ (scalar & Maxwell):** **PASS** (one minor presentation note: state $0 < p \le 1/2$ explicitly at the final bound).
* **Cutoff corollary $F_{\mathrm{cut}}(p; E) = O(p^\alpha)$ for $\alpha \in (0, 1/2)$:** **PASS on correctness / MINOR REVISION on framing** (true as stated, but artificially restricted to $\alpha < 1/2$ by the non-sharp BDL import; the sharp conformal bound already yields $\alpha \in (0, 1)$ and $F_{\mathrm{cut}}(p;E) = p^{1-o(1)}$).

Reply **"Proceed"** to move to **Phase 3** (independent reconstruction of the matching lower bound, including compact Fourier smearing, Maxwell transversality, Stone–von Neumann local mode, and the critical $\ker(N)$ / $P\psi_k = \psi_k$ audit).