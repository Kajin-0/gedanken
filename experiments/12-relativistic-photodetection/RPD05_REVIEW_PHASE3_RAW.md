## Phase 3: Matching Lower Bound Reconstruction

Every step of Section 3 (dilation reduction, compact Gaussian Fourier smearing, both mass shells, Maxwell transversality, truncation-error decay, Stone–von Neumann local oscillator affiliation, the $P\psi_k = \psi_k$ orthogonality check, and energy-moment mixing) has been independently reconstructed from first principles.

---

### 1. Massless Dilation Scaling ($R \to 1$)

Let $U_D(R)$ be the unitary dilation operator on $\mathcal{F}_+(\mathfrak{h})$ implementing $x \mapsto R x$. For both the neutral massless Klein–Gordon field ($d_\phi = 1$) and the source-free Maxwell field strength ($d_F = 2$), $U_D(R)\Omega = \Omega$, $U_D(R)\mathcal{M}(O_1)U_D(R)^{-1} = \mathcal{M}(O_R)$, and $U_D(R) U(a) U_D(R)^{-1} = U(Ra)$, hence $U_D(R) H U_D(R)^{-1} = R H$. Setting $A_R = U_D(R) A_1 U_D(R)^{-1} \in \mathcal{M}(O_R)$ and $\psi_R = U_D(R)\psi_1$ gives:


$$\langle \psi_R, H^s \psi_R \rangle = \langle \psi_1, U_D(R)^{-1} H^s U_D(R)\psi_1 \rangle = R^{-s} \langle \psi_1, H^s \psi_1 \rangle.$$


Therefore $F_s(p; R, M_s) = F_s(p; 1, R^s M_s)$, and reducing to $R = 1$ with energy scaling $k \mapsto k/R$ (moment factor $R^{-s}$) is exact.

---

### 2. Compact Fourier Smearing, Mass Shells, and Maxwell Transversality

Take real $\chi \in C_c^\infty(O_1)$ with $0 \le \chi \le 1$ and $\chi \equiv 1$ on the closed Euclidean 4-ball $\overline{B_a(0)} = \{t^2 + \vert{}\mathbf{x}\vert{}^2 \le a^2\}$ (which fits strictly inside $O_1 = \{\vert{}t\vert{} + \vert{}\mathbf{x}\vert{} < 1\}$ for any $0 < a < 1/\sqrt{2}$). For real $k \ge 1$, write


$$f_k(t, \mathbf{x}) := \chi(t, \mathbf{x}) g_k(t, \mathbf{x}) = g_k(t, \mathbf{x}) + e_k(t, \mathbf{x}), \qquad g_k(t, \mathbf{x}) := e^{-\frac{k}{2}(t^2 + \vert{}\mathbf{x}\vert{}^2)} e^{i k(t - z)}, \quad e_k := (\chi - 1) g_k.$$


With $\hat{f}(p_0, \mathbf{p}) := \int_{\mathbb{R}^4} d^4x \, f(t, \mathbf{x}) e^{i(p_0 t - \mathbf{p}\cdot \mathbf{x})}$, the uncut Gaussian transform is


$$\hat{g}_k(p_0, \mathbf{p}) = \left(\frac{2\pi}{k}\right)^2 \exp\!\left(-\frac{(p_0 + k)^2 + \vert{}\mathbf{p} + k \mathbf{e}_z\vert{}^2}{2k}\right).$$

#### 2.1 Field Smearing and Polarization Weight

With the convention $\phi(x) = \int \frac{d^3p}{(2\pi)^{3/2}\sqrt{2r}}\big(e^{-ip\cdot x} a(\mathbf{p}) + e^{ip\cdot x} a^\dagger(\mathbf{p})\big)$ ($r = \vert{}\mathbf{p}\vert{}$) and the gauge-invariant Maxwell electric field component $E_x = F_{01}$:

* Smearing with $f_k = \operatorname{Re} f_k + i \operatorname{Im} f_k$ yields $B_k = a(u_k) + a^\dagger(v_k)$, where the annihilation shell evaluates $\overline{\hat{f}_k(-r, -\mathbf{p})}$ (resonating at $\mathbf{p} = k\mathbf{e}_z$) and the creation shell evaluates $\hat{f}_k(+r, \mathbf{p})$ (suppressed).
* For Maxwell $E_x = F_{01}$ with both helicities $\lambda = \pm 1$, the transverse polarization sum gives

$$r^2 \sum_{\lambda = \pm 1} \vert{}\epsilon_{\lambda, x}(\mathbf{p})\vert{}^2 = r^2\left(1 - \frac{p_x^2}{r^2}\right) = r^2 - p_x^2 = p_y^2 + p_z^2 \ge 0.$$



This matches the gauge-invariant field-strength two-point function $\langle \Omega, F_{01}(x) F_{01}(y)\Omega\rangle$ identically.
* Thus for both fields ($\alpha = 0$, $w(\mathbf{p}) = 1$ for scalar; $\alpha = 1$, $w(\mathbf{p}) = r^2 - p_x^2$ for Maxwell):

$$\Vert{}u_k\Vert{}^2 = \int_{\mathbb{R}^3} \frac{d^3p}{(2\pi)^3 2r} w(\mathbf{p}) \vert{}\hat{f}_k(-r, -\mathbf{p})\vert{}^2, \qquad \Vert{}v_k\Vert{}^2 = \int_{\mathbb{R}^3} \frac{d^3p}{(2\pi)^3 2r} w(\mathbf{p}) \vert{}\hat{f}_k(+r, \mathbf{p})\vert{}^2.$$



#### 2.2 Uncut Resonant, Opposite-Shell, and High-Energy Tail Bounds

1. **Resonant lower bound ($p_0 = r$):** On $B_k := \{\vert{}\mathbf{p} - k\mathbf{e}_z\vert{} \le \sqrt{k}\}$ (for $k \ge 4$), the reverse triangle inequality gives $\vert{}r - k\vert{} \le \sqrt{k}$, so the Gaussian exponent is at most $2$, $r \le 2k$, and $\int_{B_k} \frac{d^3p}{2r} \ge \frac{\operatorname{Vol}(B_k)}{4k} = \frac{\pi}{3} k^{1/2}$. For Maxwell, $p_z \ge k - \sqrt{k} \ge k/2$ on $B_k$, so $r^2 - p_x^2 \ge p_z^2 \ge \frac{1}{4} k^2$. Multiplying by $\vert{}\hat{g}_k\vert{}^2 \ge 16\pi^4 e^{-2} k^{-4}$ yields:

$$\Vert{}u_k^{\mathrm{uncut}}\Vert{}_{\mathrm{scalar}}^2 \ge c_{\mathrm{sc}} k^{-7/2}, \qquad \Vert{}u_k^{\mathrm{uncut}}\Vert{}_{\mathrm{Max}}^2 \ge c_{\mathrm{Max}} k^{-3/2}.$$


2. **Opposite shell ($p_0 = -r$):** Since $(r+k)^2/k \ge k + r^2/k$ and $w(\mathbf{p}) \le r^{2\alpha}$,

$$\Vert{}v_k^{\mathrm{uncut}}\Vert{}^2 \le C k^{-4} e^{-k} \int_0^\infty r^{1+2\alpha} e^{-r^2/k} dr = C'_\alpha k^{-3+\alpha} e^{-k}.$$



Infrared integrability at $r = 0$ holds cleanly ($r^{1+2\alpha} dr$ is regular).
3. **High-energy resonant tail ($r > 2k$, any $s > 0$):** Here $r - k > r/2$, so $\frac{(r-k)^2 + \vert{}\mathbf{p}-k\mathbf{e}_z\vert{}^2}{k} \ge \frac{r^2}{2k} \ge k + \frac{r^2}{4k}$. Integrating $r^{1+2\alpha+s} e^{-r^2/(4k)} dr$ via $u = r^2/(4k)$ yields

$$\int_{r > 2k} \frac{d^3p}{(2\pi)^3 2r} w(\mathbf{p}) r^s \vert{}\hat{g}_k(-r, -\mathbf{p})\vert{}^2 \le C_{s,\alpha} k^{-3+\alpha+s/2} e^{-k}.$$



On $r \le 2k$, $r^s \le (2k)^s$, so $\Vert{}H^{s/2} u_k^{\mathrm{uncut}}\Vert{}^2 \le 2^s k^s \Vert{}u_k^{\mathrm{uncut}}\Vert{}^2 + C_{s,\alpha} k^{-3+\alpha+s/2} e^{-k}$.

#### 2.3 Truncation Error $e_k = (\chi - 1) g_k$

On $\operatorname{supp}(e_k) \subseteq \{t^2 + \vert{}\mathbf{x}\vert{}^2 \ge a^2\}$, splitting $e^{-\frac{k}{2}(t^2+\vert{}\mathbf{x}\vert{}^2)} \le e^{-\frac{a^2}{4} k} e^{-\frac{1}{4}(t^2+\vert{}\mathbf{x}\vert{}^2)}$ (for $k \ge 1$) absorbs every polynomial factor $(1+\vert{}\mathbf{x}\vert{})^N$ generated by spatial derivatives of $g_k$ into $L^1(\mathbb{R}^4)$. By the Leibniz rule, for every spatial multi-index $\vert{}\gamma\vert{} \le N$:


$$\Vert{}\partial_{\mathbf{x}}^\gamma e_k\Vert{}_{L^1(\mathbb{R}^4)} \le C_N k^N e^{-\frac{a^2}{4} k}.$$


Because $e_k$ and all its derivatives decay Gaussianly at infinity, integration by parts in $\mathbf{x} \in \mathbb{R}^3$ has zero boundary terms and yields the bound **uniformly in all $(p_0, \mathbf{p}) \in \mathbb{R}^4$** (hence on both mass shells $p_0 = \pm r$):


$$\vert{}\hat{e}_k(\pm r, \pm \mathbf{p})\vert{} \le C'_N k^N e^{-\frac{a^2}{4} k} (1 + r)^{-N}.$$


The weighted $H^{s/2}$ squared norm of the error is bounded by $C k^{2N} e^{-\frac{a^2}{2} k} \int_0^\infty r^{1+2\alpha+s}(1+r)^{-2N} dr$:

* **IR ($r \to 0^+$):** $r^{1+2\alpha+s}$ is strictly integrable for all $s \ge 0$ and $\alpha \in \{0, 1\}$.
* **UV ($r \to \infty$):** Integrability requires $1 + 2\alpha + s - 2N < -1$, i.e., $N > (s+2)/2$ (scalar) and $N > (s+4)/2$ (Maxwell). Choosing an integer $N > (s+4)/2$ covers both fields and both $s$ and $s = 0$ simultaneously.

Combining uncut and error terms via the triangle inequality, for all sufficiently large $k \ge k_0$:


$$\Vert{}u_k\Vert{}^2 \ge c k^{-7/2 + 2\alpha}, \qquad \frac{\Vert{}v_k\Vert{}^2}{\Vert{}u_k\Vert{}^2} \le C e^{-c k} \quad \left(\text{any } 0 < c < \frac{a^2}{2}\right), \qquad \frac{\langle u_k, H^s u_k \rangle}{\Vert{}u_k\Vert{}^2} \le C_s k^s.$$

**Verdict on Item 2:** **PASS.** Every scaling exponent, Maxwell factor, and IR/UV cutoff estimate checks out.

---

### 3. Local CCR, Stone–von Neumann Affiliation, and the $\ker(N)$ / $P\psi_k = \psi_k$ Audit

Write $B_k = \Phi(h_1) + i \Phi(h_2)$, where $h_1, h_2 \in K$ are the real-smearing one-particle vectors of $\operatorname{Re} f_k$ and $\operatorname{Im} f_k$ (for scalar $\phi$ or Maxwell $E_x = F_{01}$). Then $u_k = h_1 - i h_2$, $v_k = h_1 + i h_2$, and


$$\delta_k := \Vert{}u_k\Vert{}^2 - \Vert{}v_k\Vert{}^2 = 4\operatorname{Im}\langle h_1, h_2 \rangle > 0 \qquad (k \ge k_0).$$


Define $\tilde{h}_j := \sqrt{2/\delta_k}\, h_j \in K$ ($j = 1, 2$), $Q := \Phi(\tilde{h}_1)$, $P_0 := \Phi(\tilde{h}_2)$, and $b := B_k/\sqrt{\delta_k} = \frac{Q + i P_0}{\sqrt{2}}$.

1. **Regular local CCR representation:** Since $\operatorname{Im}\langle \tilde{h}_1, \tilde{h}_2\rangle = 1/2$, the Weyl unitaries $e^{i s Q} = W(s\tilde{h}_1) \in \mathcal{M}$ and $e^{i t P_0} = W(t\tilde{h}_2) \in \mathcal{M}$ satisfy $e^{i s Q} e^{i t P_0} = e^{-i s t} e^{i t P_0} e^{i s Q}$ and depend strongly continuously on $(s, t) \in \mathbb{R}^2$. On the separable Fock space $\mathcal{F}_+(\mathfrak{h})$, Stone–von Neumann yields a unitary $V : \mathcal{F}_+(\mathfrak{h}) \to \mathcal{H}_{\mathrm{osc}} \otimes \mathcal{K}_{\mathrm{mult}}$ with

$$V Q V^{-1} = Q_{\mathrm{osc}} \otimes I, \qquad V P_0 V^{-1} = P_{\mathrm{osc}} \otimes I, \qquad V \{e^{isQ}, e^{itP_0}\}'' V^{-1} = \mathcal{B}(\mathcal{H}_{\mathrm{osc}}) \otimes I \subseteq V \mathcal{M} V^{-1}.$$



Hence $N := V^{-1}(N_{\mathrm{osc}} \otimes I)V$ is affiliated with $\mathcal{M}$ and $P := 1_{N \ge 1} \in \mathcal{M}$.
2. **Exact domain identification (closing an implicit step in the packet):** Define $b_{\mathrm{SvN}} := V^{-1}(a_{\mathrm{osc}} \otimes I)V$ with domain $\mathcal{D}(N^{1/2})$. For the 1D harmonic oscillator, $C_c^\infty(\mathbb{R})$ is dense in $H^1(\mathbb{R}) \cap L^2(\mathbb{R}, x^2 dx)$, so $\mathcal{D}(N_{\mathrm{osc}}^{1/2}) = \mathcal{D}(Q_{\mathrm{osc}}) \cap \mathcal{D}(P_{\mathrm{osc}})$ strictly, whence $\mathcal{D}(N^{1/2}) = \mathcal{D}(Q) \cap \mathcal{D}(P_0)$. Since the finite-particle core $\mathcal{F}_{\mathrm{fin}}(\mathfrak{h})$ lies inside $\mathcal{D}(Q) \cap \mathcal{D}(P_0)$, $b_{\mathrm{SvN}}$ and $b_{\mathrm{SvN}}^*$ agree identically with $b = (a(u_k) + a^\dagger(v_k))/\sqrt{\delta_k}$ and $b^\dagger = (a^\dagger(u_k) + a(v_k))/\sqrt{\delta_k}$ on $\mathcal{F}_{\mathrm{fin}}(\mathfrak{h})$.
3. **Vacuum false-click bound:** Since $\Omega \in \mathcal{F}_{\mathrm{fin}}(\mathfrak{h}) \subset \mathcal{D}(N^{1/2})$ and $1_{N \ge 1} \le N$,

$$p_0 = \langle \Omega, P \Omega \rangle \le \langle \Omega, N \Omega \rangle = \Vert{}N^{1/2}\Omega\Vert{}^2 = \Vert{}b_{\mathrm{SvN}}\Omega\Vert{}^2 = \Vert{}b\Omega\Vert{}^2 = \frac{\Vert{}v_k\Vert{}^2}{\delta_k} =: \nu \le C e^{-c k}.$$


4. **High-priority check — $P\psi_k = \psi_k$ without thermal/global-number assumptions:**
* $b^\dagger \Omega = \frac{1}{\sqrt{\delta_k}} a^\dagger(u_k)\Omega = \frac{u_k}{\sqrt{\delta_k}}$ is strictly a nonzero one-particle vector in $\mathfrak{h}$, with $\Vert{}b^\dagger \Omega\Vert{}^2 = \Vert{}u_k\Vert{}^2/\delta_k = (\delta_k + \Vert{}v_k\Vert{}^2)/\delta_k = 1 + \nu$. Thus $\psi_k := b^\dagger\Omega/\sqrt{1+\nu} = u_k/\Vert{}u_k\Vert{} \in \mathfrak{h}$ is normalized.
* Because $\ker(N) = \ker(b_{\mathrm{SvN}})$, for **every** $\xi \in \ker(N)$,

$$\langle \xi, b^\dagger \Omega \rangle = \langle \xi, b_{\mathrm{SvN}}^* \Omega \rangle = \langle b_{\mathrm{SvN}} \xi, \Omega \rangle = 0.$$


* Hence $\psi_k \in (\ker N)^\perp = \operatorname{Ran}(1_{N \ge 1}) = \operatorname{Ran}(P)$, proving $P\psi_k = \psi_k$ and $\eta_k = \langle \psi_k, P\psi_k \rangle = 1$ **identically**—with no assumption that $N$ is the global number operator or that $\Omega$ restricted to the local mode is thermal.



**Verdict on Item 3:** **PASS.** The algebraic mechanism is completely airtight once $\mathcal{D}(N^{1/2}) = \mathcal{D}(Q) \cap \mathcal{D}(P_0)$ is noted.

---

### 4. Energy-Moment Accounting & Mixing State

1. **Smoothness / domain inclusion:** Since $f_k = \chi g_k \in C_c^\infty(O_1)$ is Schwartz, $\hat{f}_k$ decays faster than any inverse power of $r$, so $\psi_k = u_k/\Vert{}u_k\Vert{} \in \bigcap_{m > 0} \mathcal{D}(H^m)$ (in particular $\psi_k \in \mathcal{D}(H^s)$ for every $s > 0$).
2. **Low-energy partner $h$:** For any fixed $M_s > 0$ and $s > 0$, the ball $\{\vert{}\mathbf{p}\vert{} \le (M_s/2)^{1/s}\}$ has positive Lebesgue measure, so $\mathcal{H}_{\mathrm{low}} := \operatorname{Ran}(1_{[0, (M_s/2)^{1/s}]}(H))$ is infinite-dimensional. Imposing $\langle h, \psi_k \rangle = 0$ and $\langle h, H^s \psi_k \rangle = 0$ imposes at most two linear constraints, so a unit vector $h \in \mathcal{H}_{\mathrm{low}}$ always exists.
3. **Normalization, moment, and click probability:** For $\psi = \sqrt{w}\psi_k + \sqrt{1-w} h$ with $w = \min\!\left(\frac{1}{2}, \frac{M_s R^s}{2 C_s k^s}\right)$:
* $\Vert{}\psi\Vert{}^2 = w + (1-w) = 1$.
* Because $h \in \mathcal{D}(H^{s/2})$ and $\psi_k \in \mathcal{D}(H^s)$, the form-expectation cross term is $\langle H^{s/2} h, H^{s/2}\psi_k \rangle = \langle h, H^s \psi_k \rangle = 0$, giving

$$\Vert{}H^{s/2}\psi\Vert{}^2 = w\Vert{}H^{s/2}\psi_k\Vert{}^2 + (1-w)\Vert{}H^{s/2} h\Vert{}^2 \le \frac{M_s}{2} + \frac{M_s}{2} = M_s.$$


* Because $P\psi_k = \psi_k$ and $\langle h, \psi_k \rangle = 0$, the cross click $\langle h, P\psi_k \rangle = 0$, so $\eta = w + (1-w)\langle h, Ph\rangle \ge w$.


4. **Asymptotic scaling:** For $p$ sufficiently small, choosing $k = \frac{1}{c}\log(C/p) \ge k_0$ gives $p_0 \le \nu \le p$ and

$$F_s(p) \ge w \ge \frac{M_s R^s c^s}{2^{s+1} C_s} [\log(1/p)]^{-s},$$



matching the upper bound's exact dependence on $p$, $R$, and $M_s$.

---

### Phase 3 Gate Verdict & Minor Notes

* **Matching lower bound for scalar and Maxwell fields:** **PASS.** No mathematical error or unbridgeable domain gap found.
* **Minor expositional sharpenings noted for final report:**
1. Explicitly state $0 < a < 1/\sqrt{2}$ so $\overline{B_a(0)} \subset O_1$.
2. Replace informal "select $k \ge k_0$ proportional to $\log(C/p)/c$" with explicit "$k = c^{-1}\log(C/p)$" (proportionality constant less than $1$ would violate $C e^{-ck} \le p$).
3. Explicitly note $\mathcal{D}(N^{1/2}) = \mathcal{D}(Q) \cap \mathcal{D}(P_0)$ to rigorously equate the Fock-core operators $b, b^\dagger$ with the Stone–von Neumann oscillator operators.



Reply **"Proceed"** to move to **Phase 4** (audit of the optional two-level Jaynes–Cummings probe construction and algebraic vs. dynamical locality).