# A quadratic control-budget threshold for passive-response predictability

**Standalone proof packet — revision R2 — 9 December 2026**

## Claim and scope

Set $h=\gamma/2>0$. A plant has a bounded self-adjoint Hamiltonian $J$ on a complex Hilbert space, an isometric finite-dimensional port embedding $A$, $P=AA^*$, and passive propagator $D(t)=\exp[t(-iJ-hP)]$. Its initial vector $x$ has norm at most one. An initially empty ideal finite-dimensional receiver has zero drift. A measurable Hermitian control $K(t)$ acts only on the port and receiver; it is extended by zero elsewhere. Write $C_p(J,x)$, suppressing its dependence on $A,\gamma,\kappa,B$, for the supremum of terminal receiver norm over all finite durations, all finite receiver dimensions, and all such controls satisfying $\|K\|\le\kappa$ a.e. and $\int\|K\|^p\le B$, with fixed $B,\kappa>0$. Peak-only means no integral constraint. No feedback, postselection, gain or reexcitation is allowed. The passive data are $r(t)=A^*D(t)A$ and $q(t)=A^*D(t)x$.

**Proposition 1.** For $1\le p<2$, the capture value is uniformly continuous in the metric $\delta+\eta$, where $\delta=\|\|r_1-r_2\|_{op}\|_{L^2(0,\infty)}$ and $\eta=\|q_1-q_2\|_{L^2(0,\infty)}$. Plants have the same port dimension $d$, loss rate $\gamma$ and resource parameters $\kappa,B,p$ (as applicable), but may otherwise differ. For every fixed $p\ge2$ (and peak-only), no uniform modulus exists even on scalar real half-line Jacobi chains with strictly positive bonds, any prescribed positive Hamiltonian norm ceiling and unit initial vectors. The negative result uses moving pairs with identical initial passive responses and impulse-response differences tending to zero; their optimized values have a nonzero limiting gap. It does not assert pointwise discontinuity, fixed port-localized initialization, or optimality of a subquadratic Hölder exponent.

## 1. Positive bound

Write $k(t)=\|K(t)\|$. All controlled propagators are contractions by differentiation of the squared norm. Passive energy balance gives $\|q_j\|_2^2\le1/\gamma$ and $\|r_j\|_{L^2(op)}^2\le d/\gamma$ by summing the bounds for the $d$ port columns.

For a common finite protocol, let $(X_1,M_1)$ be the first trajectory and $z_1=A_1^*X_1$. Let $u_1$ be the port component of $-iK(z_1,M_1)$, so $\|u_1(t)\|\le k(t)$. In plant 2 form the trial state

$$\widetilde X_2(t)=D_2(t)x_2+\int_0^tD_2(t-s)A_2u_1(s)ds,\qquad \widetilde M_2=M_1.$$

Its port discrepancy from $z_1$ is $e=q_2-q_1+(r_2-r_1)*u_1$. The trial equation differs from the controlled plant-2 equation by the forcing $iK(e,0)$, embedded locally. Duhamel and pairing with an arbitrary terminal unit receiver vector $v$ give

$$|\langle v,M_2(T)-M_1(T)\rangle|\le|\langle f,q_2-q_1\rangle|+|\langle f,(r_2-r_1)*u_1\rangle|,$$

where $f$ is the port projection of the control applied to the backward adjoint column, up to an immaterial phase. Thus $\|f(t)\|\le k(t)$. Zero-extend $f,u_1$ outside $[0,T]$ and the causal kernels outside $[0,\infty)$.

The Laplace transform $R_j(s)=A_j^*(s+iJ_j+hP_j)^{-1}A_j$ satisfies, with $w=(s+iJ_j+hP_j)^{-1}A_j b$,

$$\operatorname{Re}\langle b,R_j(s)b\rangle=(\operatorname{Re}s)\|w\|^2+h\|R_j(s)b\|^2.$$

Hence $I-2hR_j(s)$ is contractive and $\|R_2-R_1\|\le1/h$. Plancherel and exponential regularization give the same boundary multiplier bound on the imaginary axis: the kernels are in $L^2$, regularized Fourier transforms converge in $L^2$, and an a.e. convergent subsequence preserves the bound. Thus convolution by $r_2-r_1$ maps $L^2$ to $L^2$ with norm at most $2/\gamma$. Young's inequality applied to the operator norm of the kernel gives an $L^{4/3}\to L^4$ bound $\delta$. Vector-valued Riesz–Thorin interpolation on the Hilbert-space-valued $L^p(\mathbb R;\mathbb C^d)$ spaces has interpolation constant one and gives $L^p\to L^{p'}$ norm at most $\delta^{\alpha}(2/\gamma)^{1-\alpha}$, $\alpha=4/p-2$, for $4/3\le p<2$. For $p\le4/3$ use $\|k\|_{4/3}^2\le B^{3/2}\kappa^{2-3p/2}$ instead. Since $\|k\|_2\le\sqrt{B\kappa^{2-p}}$, the resulting value estimate is

$$|C_{p,1}-C_{p,2}|\le\sqrt{B\kappa^{2-p}}\eta+\begin{cases}B^{3/2}\kappa^{2-3p/2}\delta,&1\le p\le4/3,\\ B^{2/p}(2/\gamma)^{1-\alpha}\delta^\alpha,&4/3\le p<2.\end{cases}$$

Take the supremum over unit $v$, then use the same admissible protocols in both plants; attainment of the supremum is unnecessary. If both passive data agree exactly, the comparison identity gives identical outcomes for every finite protocol even without an integral budget. Thus the value is a function of the exact data, and the negative result below concerns its uniform conditioning rather than non-identifiability from identical exact data.

## 2. Quadratic budget saturation

For initial norm $s=\|x\|$, energy balance gives $\|X(T)\|^2+\|M(T)\|^2+\gamma\int_0^T\|z\|^2=s^2$. The receiver's radial derivative is bounded above by $k\|z\|$: the receiver-only Hermitian block contributes zero real radial derivative, and the derivative is zero a.e. on the zero set of the absolutely continuous norm. Therefore $\|M(T)\|\le\sqrt B\|z\|_2$ at $p=2$, and

$$C_2\le s\sqrt{B/(B+\gamma)}.$$

If $D(t)$ is strongly stable on the whole plant and $s>0$, put $c=\sqrt{B(B+\gamma)}/s$. Precompute the solution of

$$X'=(-iJ-(h+cm)P)X,\qquad m'=c\|A^*X\|^2,\quad X(0)=x,\ m(0)=0.$$

Local Lipschitz well-posedness and the invariant $\|X\|^2+m^2+(\gamma/c)m=s^2$ ensure global existence, $m\ge0$ and boundedness. Set $b(t)=-cA^*X(t)$, and prescribe the Hermitian exchange matrix $K=\left(\begin{smallmatrix}0&ib\\-ib^*&0\end{smallmatrix}\right)$ on the port and one memory mode. Uniqueness verifies the actual linear controlled trajectory is $(X,m)$; the pulse is computed in advance, not applied by measurement feedback. Its norm is $c\|z\|$, cost through any time is $cm\le B$, and peak is at most $cs=\sqrt{B(B+\gamma)}$. The case $s=0$ is trivial.

To prove $X(t)\to0$, write for $t\ge S$ the difference from $D(t-S)X(S)$ as a passive forced trajectory with port source $u=-cmz$ and zero initial data. Its energy inequality gives $\|X(t)-D(t-S)X(S)\|^2\le\gamma^{-1}\int_S^t\|u\|^2$. Since $u\in L^2$ by bounded $m$ and energy balance, first let $t\to\infty$ and then $S\to\infty$. Strong stability gives the result, and the invariant yields $C_2=s\sqrt{B/(B+\gamma)}$ whenever the prescribed pulse fits the cap. Complete absorption of just one passive initial state is not sufficient for this saturation proof.

## 3. Negative construction

For a finite symmetric measure $\mu$ on a compact real set let the tail space be $L^2(\mu)$, $H$ multiplication by $E$, and $v=v_0\mathbf 1$ the positive constant function with scalar value $v_0>0$ and $v_0^2=h(1-\varepsilon^2)/I_\mu$ (so $\|v\|^2=v_0^2\mu(\mathbb R)$), where $I_\mu=\int h/(h^2+E^2)d\mu$ and $0<\varepsilon<1$. Define on $\mathbb C\oplus L^2(\mu)$

$$J_\varepsilon=\begin{pmatrix}0&\varepsilon v^*\\\varepsilon v&\varepsilon^2 H\end{pmatrix},\quad a=(1,0),\quad x_\varepsilon=(\varepsilon,i(h-iH)^{-1}v).$$

Here $v^*$ is the tail inner-product functional, with conjugate-linear first argument. Symmetry gives $\langle v,(h-iH)^{-1}v\rangle=h(1-\varepsilon^2)$ and $\|x_\varepsilon\|=1$. Direct substitution gives $(-iJ_\varepsilon-hP)x_\varepsilon=-h\varepsilon^2x_\varepsilon$, hence $q_\varepsilon(t)=\varepsilon e^{-h\varepsilon^2t}$ in both models and $\gamma\|q_\varepsilon\|_2^2=1$.

Use as reference the atomic probability measure with weights $2^{-j}/2$ at each of $\pm h/j$, $j\ge1$. Use as comparison Lebesgue measure on $[-W,W]$. Both have infinite support. Polynomials are dense in their $L^2$ spaces; hence $v$ is cyclic for $H$, and the port is cyclic for $J_\varepsilon$ by induction on $H^kv$ using the block matrix. Real Gram–Schmidt on the cyclic sequence gives scalar half-line Jacobi matrices with positive bonds and no disconnection. Both norms tend to zero since $\|J_\varepsilon\|\le\varepsilon\|v\|+\varepsilon^2\|H\|$, with uniformly bounded $\|v\|$. No computability or effective-coordinate claim is needed for the stability theorem.

For both plants $r(t)=\langle a,D(t)a\rangle$ obeys $\|r\|_2^2\le1/(2h)$. The Schur complement at Laplace parameter $h$ gives $R(h)=1/(2h+\varepsilon^2 L)$, $L=\langle v,(h+i\varepsilon^2H)^{-1}v\rangle\in[0,\|v\|^2/h]$ by symmetry. Thus

$$\|r-e^{-ht}\|_2^2\le1/h-2R(h)\le\varepsilon^2\|v\|^2/(2h^3).$$

The pair has $\delta=O(\varepsilon)$ and $\eta=0$. Its common $q$ varies with $\varepsilon$ and has no strongly convergent $L^2$ limit as $\varepsilon\downarrow0$.

The reference Hamiltonian is compact because the tail eigenvalues tend to zero and the port perturbation has finite rank. The compact generator $G=-iJ-hP$ has countable spectrum and no imaginary-axis eigenvector: the real-part identity forces a putative eigenvector to be orthogonal to $a$, then it is a $J$-eigenvector, contradicting cyclicity. The same real-part argument for $G^*=iJ-hP$ gives $\sigma_p(G^*)\cap i\mathbb R=\varnothing$. The contractive semigroup is therefore strongly stable by the Arendt–Batty theorem [1]. In the pulse from Section 2, set $\Phi(t)=\int_0^t(h+cm(s))ds$. Variation of constants in $z'=-(h+cm)z-i\varepsilon\langle v,X_{tail}\rangle$, with $\Phi'(t)\ge h$, gives $|z(t)|\le\varepsilon e^{-ht}+\varepsilon\|v\|(1-e^{-ht})/h\le\varepsilon\max(1,\|v\|/h)\le\sqrt2\varepsilon$ since $I_\mu\ge1/(2h)$ for the atomic probability measure. Thus any fixed positive peak cap fits eventually, and at $p=2$ the reference value equals $m_*=\sqrt{B/(B+\gamma)}$.

## 4. Uniform continuum obstruction

For any admissible protocol at any finite $T$, the uncontrolled bulk equation gives

$$X_{tail}(T)=e^{-i\varepsilon^2HT}\left[X_{tail}(0)-i\varepsilon\int_0^T e^{i\varepsilon^2Ht}v z(t)dt\right].$$

Write $\tau=\varepsilon^2t$, $Z(\tau)=z(\tau/\varepsilon^2)/\varepsilon$ on $[0,\varepsilon^2T]$ and zero otherwise, and $Z_0(\tau)=e^{-h\tau}$ on $[0,\infty)$ and zero otherwise. For $\mathcal F Z(E)=\int e^{iE\tau}Z(\tau)d\tau$, the residual bulk norm squared is exactly $v_0^2\int_{-W}^W|\mathcal F Z_0-\mathcal F Z|^2dE$. Put $f=2\arctan(W/h)/\pi$, $\ell=\sqrt\gamma\|Z\|_2=\sqrt\gamma\|z\|_2$, and $m=\|M(T)\|$. Since $\|\mathcal F Z_0\|_{L^2(-W,W)}^2=(2\pi/\gamma)f$, Plancherel and the reverse triangle inequality yield

$$m^2+\ell^2+\frac{1-\varepsilon^2}{f}(\sqrt f-\ell)_+^2\le1.$$

This holds for all local Hermitian controls and arbitrary finite receiver dimensions, not merely exchange pulses. For $p=2$ also $m\le\sqrt{B/\gamma}\ell$. Set $b=B/\gamma$; choose $W$ large enough that $f>1/(1+b)$. The universal saturation point $(m_*,\ell_*)=(\sqrt{b/(1+b)},1/\sqrt{1+b})$ violates the residual inequality. For $\varepsilon\le1/4$ replace its residual coefficient by the smaller fixed $15/(16f)$; the resulting closed feasible subset of $[0,1]^2$ excludes the unique universal saturation point. Compactness yields a strict fixed gap below $m_*$, uniform in $\varepsilon$. No finite-horizon approximation or limit of optimal controls is assumed.

For $p>2$ or peak-only, fix any $W>0$ (for example $W=h$), independently of $\varepsilon$. Take any fixed quadratic budget $Q$ in the reference pulse. Its peak is $O(\varepsilon)$ and its $p$-cost is at most $Q\,[\sqrt{2}\varepsilon\sqrt{Q(Q+\gamma)}]^{p-2}\to0$. Since $Q$ is arbitrary, reference $C_p\to1$ (also for peak-only). In the continuum, even removing all resource constraints, minimization over $\ell$ gives $m^2\le1-af/(1+a)$ with $a=(1-\varepsilon^2)/f$. This is uniformly below one for $\varepsilon\le1/4$. This completes the threshold classification.

For $h=1,\gamma=B=2,W=10$, $f>0.93$, $\sqrt f>0.964$, and $a\ge15/16$. If $m\ge0.68$, then $\ell\ge m$ and the loss-plus-residual lower bound $g(\ell)=\ell^2+(15/16)(0.964-\ell)_+^2$ is increasing for $\ell\ge0.68$: its minimizer is $(15/31)\cdot0.964<1/2$, and the function is convex. The energy left side is at least $2(0.68)^2+(15/16)(0.964-0.68)^2=1+83/200000$, impossible. Reference probability is $1/2$, continuum probability is at most $0.4624$. With the cap fitted, the gap is at least $0.0376$. This is a mathematical example, not a measurement or numerical solution of the continuum optimum.

## 5. Scope and literature to challenge

The distinction is the uniform threshold for the optimized value measured against only the passive linear impulse and initial-state responses. The proof uses standard passivity, convolution interpolation, spectral realization and semigroup stability. Quantum-memory branching-ratio efficiencies [2], exact transfer-function identification [3], bilinear generalized $\mathcal H_2$ output error [4], and model-order reduction with nonzero initial states [5] are established. The latter two use richer bilinear Gramians or special reduced models, not merely these passive data. The formula $B/(B+\gamma)$ is a fluence-budget optimum rather than a fixed cavity cooperativity branching ratio. The distinction between the passive impulse-response $L^2$ metric and frequency-uniform transfer error also fits the established robust-feedback perspective in which a feedback-relevant topology, such as the gap metric, is important [6]. In the present model the Section 1 comparison directly gives $|C_{2,1}-C_{2,2}|\le\sqrt B\eta+B\,\operatorname*{ess\,sup}_{\omega}\|R_2(i\omega)-R_1(i\omega)\|_{op}$. The quadratic negative example is consistent with this estimate: a small passive $L^2$ error does not control a uniform transfer error. No equivalence with the gap metric or novelty claim for this robust-control principle is made. No claim of general priority is made; the closest-prior-art comparison remains open to challenge. Neither an experimentally realistic state-preparation procedure nor a fixed nonzero bandwidth or lower bound on bonds is claimed.

### References

1. W. Arendt and C. J. K. Batty, *Tauberian theorems and stability of one-parameter semigroups*, Trans. Amer. Math. Soc. 306 (1988), 837–852. https://doi.org/10.1090/S0002-9947-1988-0933321-3
2. A. V. Gorshkov et al., *Photon storage in Lambda-type optically dense atomic media. I. Cavity model*, Phys. Rev. A 76, 033804 (2007), Eqs. (9)–(14). https://arxiv.org/abs/quant-ph/0612082
3. M. Guţă and N. Yamamoto, *System identification for passive linear quantum systems*, IEEE Trans. Autom. Control 61 (2016), Theorem 3.1. https://arxiv.org/abs/1303.3771
4. M. Redmann, *Bilinear systems — a new link to H2-norms, relations to stochastic systems and further properties*, SIAM J. Control Optim. 59 (2021), Corollary 4.3. https://arxiv.org/abs/1910.14427
5. M. Redmann and I. Pontes Duff, *Model order reduction for bilinear systems with non-zero initial states — different approaches with error bounds*, Int. J. Control, Theorem 4.5. https://arxiv.org/abs/2107.04269

6. T. T. Georgiou and M. C. Smith, *Optimal robustness in the gap metric*, IEEE Trans. Autom. Control 35 (1990), 673–686. https://experts.umn.edu/en/publications/optimal-robustness-in-the-gap-metric/

## Referee task

Act as an adversarial mathematical referee. Reconstruct Proposition 1 and the quadratic saturation law using this standalone packet; check the exact comparison identity, matrix multiplier interpolation, prescribed-pulse construction and strong stability, cyclic realization, matched passive data, residual continuum inequality, all fixed-resource quantifiers and the order of limits. Attempt to falsify the result, not to improve or generalize it. Compare the exact scoped claims against genuinely closest primary literature; distinguish actual source access from inference. Return PASS / MAJOR REVISION / REJECT, exact fatal/material/editorial objections with locations, unchecked obligations, and an assessment of the actual significance and originality. No repository access or project history is necessary. Stop when the report is complete.
