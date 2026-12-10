# Positive phase-space snapshots do not certify classical mediation

Proof packet, revision R2, 2026-12-10. Provisional mathematical evidence; no independent validation or originality clearance. This packet is self-contained. It is not a theory of classical gravity. R2 corrects the phrase "mean free energy" in Section 4 to mean energy of the free Hamiltonian; no mathematical claim changes.

## 1. Question and exact statement

Can positivity of the **joint operator-valued partial Wigner function at every time**, rather than just positivity of the mediator's scalar Wigner function, exclude entanglement generation by sequential interactions with a mediator?

**Counterexample.** Let A and B be qubits, initially in the separable state

\[
 \rho_0=\frac{I+X_A/2}{2}\otimes\frac{I+X_B/2}{2}.
\]

Let C be a quantum oscillator initially in a thermal state with finite quadrature variance \(v\geq1/2\), including its vacuum at \(v=1/2\). There is a sequence of 400 continuous conditional-displacement pulses, coupling only A to C or only B to C at any instant, such that:

1. The exact joint partial Wigner function \(W_{AB}(q,p;t)\) is a positive definite 4 by 4 operator for **every finite** \((q,p)\) and every time during all pulses.
2. The oscillator returns exactly to its initial state, uncorrelated with AB.
3. The final two-qubit state has partial-transpose eigenvalues \((-1,5,5,7)/16\), hence is entangled.
4. The oscillator mean energy stays at most \(\hbar\omega(v+\pi/400)\) in its usual free-oscillator energy accounting.

The interactions are prescribed time-dependent controls. Quadratures of C do not commute. The claim therefore refutes an inference from positive snapshots to classical mediation, **not** the standard impossibility of entanglement generation by local CP operations with classical communication/memory. No autonomous-controller, relativistic, gravitational, or finite-bandwidth implementation is asserted.

## 2. Conventions and cross-Wigner identity

Use dimensionless canonical quadratures \([q,p]=i\), \(z=(q,p)\), and

\[
 J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 D(d)=\exp[i(d_pq-d_qp)].
\]

Then \(D(d)^\dagger (q,p)D(d)=(q,p)+d\) and

\[
 D(d)D(e)=e^{-i d^TJe/2}D(d+e).
\]

The normalized thermal Wigner function is

\[
 W_v(z)=\frac{1}{2\pi v}e^{-|z|^2/(2v)}.
\]

With \(W_T(q,p)=(2\pi)^{-1}\int dy\,e^{-ipy}\langle q+y/2|T|q-y/2\rangle\), direct substitution yields

\[
 W_{D(d)\tau_vD(e)^\dagger}(z)
 =e^{-i(d-e)^TJz+i d^TJe/2}
 W_v\!\left(z-\frac{d+e}{2}\right). \tag{1}
\]

For clarity, the coordinate kernel used in the substitution is

\[
 \langle x|\tau_v|y\rangle
 =\frac{1}{\sqrt{2\pi v}}
 \exp\!\left[-\frac{(x+y)^2}{8v}-\frac v2(x-y)^2\right],
\]

and \((D(d)\psi)(x)=e^{i d_p(x-d_q/2)}\psi(x-d_q)\). These also fix all phases and normalization in (1). No oscillator truncation is used in the proof.

In the computational basis \(s=(s_A,s_B)\in\{+1,-1\}^2\), any intermediate controlled-displacement unitary has the form

\[
 U=\sum_s |s\rangle\langle s|\otimes e^{i\phi_s}D(d_s).
\]

Thus its joint partial Wigner matrix is

\[
 W_{st}(z)=(\rho_0)_{st}e^{i(\phi_s-\phi_t)}
 e^{-i(d_s-d_t)^TJz+i d_s^TJd_t/2}
 W_v\!\left(z-\frac{d_s+d_t}{2}\right). \tag{2}
\]

## 3. Exact reduction of all phase space to a finite matrix

Define diagonal, nonsingular \(F(z)\) by

\[
 F_s(z)=\exp\left[i\phi_s-i d_s^TJz
 +\frac{z\cdot d_s}{2v}-\frac{|d_s|^2}{4v}\right].
\]

Expanding the Gaussian in (2) gives the exact congruence

\[
 W(z)=W_v(z)F(z)B F(z)^\dagger,\quad
 B_{st}=(\rho_0)_{st}
 \exp\left[\frac{|d_s-d_t|^2}{8v}+\frac i2d_s^TJd_t\right]. \tag{3}
\]

Consequently positivity at **all** phase-space points is equivalent to \(B\succeq0\). There is no tail cutoff, sampling inference, or lower bound on the Gaussian density. The accumulated two-qubit phases \(\phi_s\), however large, are entirely inside the congruence. This is the leverage: small closed loops can accumulate an entangling phase while the positivity test depends only on their small instantaneous displacement.

For \(\max_s|d_s|\leq D\), write \(B=\rho_0+E\). For any entry, the real exponent is between zero and \(D^2/(2v)\) and the absolute phase is at most \(D^2/2\). Since

\[
 |e^{a+ib}-1|\leq e^a-1+|b|\quad(a\geq0),
\]

Hermiticity and the maximum absolute row-sum bound imply

\[
 \|E\|_{op}\leq C_0\,[e^{D^2/(2v)}-1+D^2/2],\quad
 C_0=\max_s\sum_t|(\rho_0)_{st}|=9/16<1. \tag{4}
\]

The eigenvalues of \(\rho_0\) are \((9,3,3,1)/16\). It suffices to use the more conservative \(C_0\leq1\) and to make the bracket smaller than \(1/16\).

## 4. Pulse sequence and a rational, uniform positivity certificate

Take \(N=100\), \(a=\sqrt{\pi/(4N)}\). Chronologically perform the four pulses

\[
 D(aZ_A,0),\quad D(0,aZ_B),\quad
 D(-aZ_A,0),\quad D(0,-aZ_B), \tag{5}
\]

and repeat the loop N times. Within a pulse, replace its amplitude by \(ta\), \(0\leq t\leq1\). Functional calculus here means a displacement conditioned on that qubit's Z eigenvalue, not a direct AB interaction.

At intermediate times the displacement is

\[
 d_s=a(s_Ax,s_By),\qquad
 (x,y)=(t,0),(1,t),(1-t,1),(0,1-t)
\]

on the four successive edges, so \(D^2\leq2a^2=\pi/200\). A completed loop resets displacement to zero. The Weyl relation gives exactly

\[
 U_{loop}=e^{i a^2 Z_AZ_B}\otimes I_C,
 \qquad U_{total}=e^{i\pi Z_AZ_B/4}\otimes I_C. \tag{6}
\]

The loop phase is independent of the oscillator state. Formula (3) includes the phases of all preceding loops, so the same bound holds during every one of the 400 pulses.

For every \(v\geq1/2\), using \(\pi<22/7\), set \(u=11/700>\pi/200\). Since \(e^u-1\leq u/(1-u)\) for \(0\leq u<1\),

\[
 e^{D^2/(2v)}-1+D^2/2
 <\frac{u}{1-u}+\frac u2
 =\frac{22979}{964600}<\frac1{16}. \tag{7}
\]

The exponential inequality follows by comparing its power series term by term to the geometric series. Equations (3)--(7) prove strict positivity for every finite z and every time, with a rational matrix margin at least \(1/16-22979/964600\) before the phase-space congruence. No claim of a positive lower bound uniform over z is made.

The thermal mean energy with respect to the free oscillator Hamiltonian, counting its zero point, is \(\hbar\omega v\). Its reduced state is an equal mixture of displaced thermal states because qubit computational populations are unchanged. The added dimensionless energy is \(|d_s|^2/2\leq a^2=\pi/400\), proving the energy statement. No thermodynamic free-energy bound is claimed. Total controller work/cost has not been optimized or bounded by this stored-energy statement. There are finitely many pulses; no infinitesimal or infinite-time limit is needed.

## 5. Exact final entanglement

The gate \(e^{i\pi ZZ/4}\) maps the four product X-basis states to four orthogonal maximally entangled states (local basis rotations convert them to a Bell basis). The output is Bell diagonal with eigenvalues \((9,3,3,1)/16\). Its partial-transpose eigenvalues are \((-1,5,5,7)/16\); equivalently the greatest Bell weight is \(9/16>1/2\). This proves a negative partial transpose with margin \(1/16\), without inferring entanglement from oscillator revivals, Wigner negativity, or a sampled witness.

The construction persists for general \(\rho_r=(I+rX)/2\) on each qubit, \(\sqrt2-1<r<1\): the final state is entangled, initial minimum eigenvalue \((1-r)^2/4>0\), and enough small loops make (4) smaller than that eigenvalue. No assertion of optimal pulse count. More generally the same continuity argument applies to any full-rank two-qubit input and any fixed ZZ phase. These are consequences of the same construction, not independent discoveries.

## 6. Where the classical-process inference fails

A genuinely classical mediator with state lambda and only local CP instruments (including arbitrary classical memory and adaptive control) preserves separability of \(\rho_{AB}(\lambda)\) in every branch when initially separable. Each A-local or B-local update acts on one factor of a separable decomposition; integration/summing over classical branches preserves that property. Therefore such a process cannot realize (6) on the specified input. This is the standard LOCC argument, not a new theorem.

The Wigner evolution of (5) has no positive extension to the entire cone of operator-valued classical densities. An explicit ordinary local intervention reveals this. At the beginning reset A to \(|+\rangle\) (or filter with \(|+\rangle\langle+|\), which succeeds with probability 3/4 on the specified initial A state). B and C remain as before. After the first nonzero A displacement, at \(z=0\) the A partial-Wigner block is

\[
 \frac{W_v(0)}2
 \begin{pmatrix} e^{-a^2/(2v)}&1\\1&e^{-a^2/(2v)}\end{pmatrix}, \tag{8}
\]

whose smaller eigenvalue is negative. Tensoring with B cannot repair it. The input after the intervention had a positive joint partial Wigner function. Thus even positivity, before asking for complete positivity, fails for the represented update on admissible alternative inputs. The construction is an actual quantum process with a special positive trajectory, not an operational classical mediator.

In particular, positivity of snapshots does not specify positive path probabilities for arbitrary interventions. One cannot insert a classical measurement of both oscillator quadratures without changing the quantum process. This distinction is the result's intended consequence.

## 7. Evidence, priority boundary, and remaining questions

All-time positivity and entanglement above are analytic. The companion deterministic check additionally tests the cross-Wigner identity against coordinate-kernel quadrature and the pulse word in a truncated oscillator representation. Finite truncation and numerical grids are diagnostics only. No experimental data or independent referee report exists.

The Weyl loop/geometric phase gate and positive scalar Wigner states are established ingredients. Relevant lineages include geometric trapped-ion/bus gates; information-theoretic mediator witnesses; quasiprobability negativity of transformations rather than states; hybrid CP dynamics; and entanglement distribution without entangled mediators. Exact closest-proof comparison for this *all-time operator-valued* positivity construction is incomplete. No first/new/unique claim is made.

This packet does not adjudicate the Aziz--Howl gravity controversy, refute a published sufficient CP kernel condition, or show that any specific open-system approximation is inconsistent. A paper's state-positivity criterion may come with stronger dynamical hypotheses absent here. Those must be checked before claiming a collision or defect. The meaningful residual, if any, is the explicit finite-resource separation between positive hybrid snapshots and intervention-consistent classical mediation. Its originality and significance require adversarial comparison. A foundational classical-gravity problem remains unsolved.
