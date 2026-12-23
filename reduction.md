# The threshold for all bounded positive observables

## 1. Statement

Use the generator and the **one-mode** weighted norms of [PC-90585](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90585). Let $0<p<q<1$, $\beta>0$ and set
$$
 z=e^{-\beta},\quad \pi_i=(1-z)z^i,\quad
 a=1/q-1,\quad b=1/p-1,\quad \lambda=z^{-1/2}-z^{1/2}.
$$
At time $s$ write $\eta=e^{-\lambda s}$. Use
$$
 c=(1-\eta)z/(1-z),\quad G(x)=1/(1+c(1-x)),\quad
 R(x)=1-\eta(1-x)G(x),\qquad
 K_{ij}=[x^j]G(x)R(x)^i .
$$
Let
$$
 W(t)=\frac{1-z^t}{1-z^{1+t}},\qquad \eta_0=\frac{W(a)}{W(b)}.
$$

**Theorem.** The infimum asked for in the separate reverse-hypercontractivity question is
$$
 s_*=-\lambda^{-1}\log\eta_*,\qquad 0<\eta_*\le\eta_0<1 .
$$
The following prescription determines $\eta_*$ to arbitrary absolute precision, with rigorous upper and lower bounds. It also gives arbitrary precision for $s_*$. No optimization over operators or unbounded dimensions is required at any finite stage.

* At every trial $0<\eta<1$, run the failure search of [§7](threshold.md). When $\eta<\eta_0$ and (4) below is strict, also run the success search of §§4–6. These seek **finite certificates** for the test
$$
 \sum_j\pi_j(K f)_j^p\ \ge\
 \left(\sum_i\pi_i f_i^q\right)^{p/q}. \tag{1}
$$
* Start with bounds 0 and 1. Run both searches on all rational trials in $(0,1)$ by dovetailing, including the immediate failure test $\eta>\eta_0$. Raise the lower bound with each success and lower the upper bound with each failure. Stop once the interval is sufficiently short. Every trial strictly below or strictly above the true transition is eventually decided. Equality need never be recognized.

The prescription uses arbitrary-precision enclosures for real parameters, with the usual computability interpretation for computable inputs. It is an exact characterization, potentially very expensive. In the [endpoint range](endpoint.md) of the sharp one-mode log-Sobolev formula we also prove the closed form $\eta_*=\eta_0$.

## 2. Removing the quantum optimization

Write $N$ for the number operator, $\sigma=(1-z)z^N$, $D_t(X)=t^{N/2} X t^{N/2}$ and $\|B\|_u=(\operatorname{Tr}|B|^u)^{1/u}$. The weighted norm is $(1-z)^{1/u}\|D_{z^{1/u}}X\|_u$. In this section initially take positive matrices supported on a finite number cutoff.

The Schrödinger map at time $s$ is the thermal attenuator
$$
 \Phi_s=\mathcal A_{1+c}\mathcal L_{\eta/(1+c)},
$$
with vacuum loss $\mathcal L_v$ and quantum-limited amplifier $\mathcal A_g$. For conventions see [Beigi and Rahimi-Keshari, §2 and Appendix A](https://arxiv.org/abs/2311.09572) and [De Palma, Trevisan and Giovannetti, §II](https://arxiv.org/abs/1511.00293). Indeed on the Weyl characteristic function this composition scales the argument by $\sqrt\eta$ and multiplies by $\exp[-(1-\eta+2c)|\xi|^2/2]$. Thus the decay rate of the mean number toward $z/(1-z)$ is $\lambda$, giving exactly the two rates in the question.

On a number input $i$, vacuum loss has binomial output and amplification of $i$ has output $i+k$ with probabilities
$\binom{i+k}k(1-1/g)^k/g^{i+1}$. On a matrix unit the shift coefficients are the geometric means of the corresponding two probabilities for that same shift. These formulas yield the generating function $G R^i$ above. The matrix $K=K_\eta$ is the observable transition kernel, reversible for $\pi$ (sum $\sum_i\pi_i y^i G(x)R(x)^i$ and use symmetry in $x,y$). It has invariant law $\pi$, and $K_\eta K_\xi=K_{\eta\xi}$. On diagonal observables the quantum inequality is exactly (1).

We need the converse, since the optimizing observable need not initially be diagonal. Put
$$
 w=z^{1/p},\quad g=(1+c)/\eta,\quad v=1/(1+c),
 \quad g'=[1-w(1-1/g)]^{-1},\quad u=wg'/g,\quad
 r=1-v+vu=zR(z^b).
$$
The same shift formulas give $\mathcal L_v^*=v^{-1}\mathcal A_{1/v}$ and $\mathcal A_g^*=g^{-1}\mathcal L_{1/g}$. Further,
$$
 D_w\mathcal A_g=(g'/g)\mathcal A_{g'}D_u,\qquad
 D_u\mathcal L_v=\mathcal L_{vu/r}D_r .
$$
For example an upward shift by $k$ out of $i$ gains $w^{i+k}$, changing its geometric factor to $[w(1-1/g)]^k$ and leaving the ratio $(g'/g)u^i$. The off-diagonal formulas follow by geometric means. Consequently
$$
 D_w\Phi_s^* X=\frac{g'}{g\eta}\,\mathcal C(B),\qquad
 B=D_r X,\qquad \mathcal C=\mathcal A_{g'}\mathcal L_{vu/r}. \tag{2}
$$

For $\eta\le\eta_0$, $R(z^b)\ge z^a$ by substitution, so $d=z^{1/q}/r\le1$. The input norm uses $D_d B$. Replace $B$ by $B^\downarrow$, its eigenvalues in decreasing number order on the diagonal. This **increases weakly** the input quasi-norm. Indeed the product of the largest $k$ eigenvalues of $D_d B$ is at most that for $D_d B^\downarrow$, by the operator norm bound on the $k$th exterior power. Weak majorization of logarithms followed by the increasing convex exponential with factor $q$ proves the trace inequality (use only nonzero eigenvalues).

At the output, [De Palma, Trevisan and Giovannetti, Theorem V.3](https://arxiv.org/pdf/1511.00293#page=6) implies that $\mathcal C(B^\downarrow)$ majorizes $\mathcal C(B)$, since $\mathcal C$ is a one-mode gauge-covariant Gaussian channel. Thus the output quasi-norm **decreases weakly** by concavity of $x^p$. In infinite dimension this implication follows also by integrating the majorization inequalities for $\min(x,t)$ against $p(1-p)t^{p-2}dt$. Both weights are now aligned. The replacement observable is diagonal with entries $r^{-i}B^\downarrow_{ii}$ and still has finite support. It is enough to test (1) with
$$
 f_i\ge0,\qquad r^i f_i\ \text{nonincreasing}. \tag{3}
$$
In particular this reduction uses the positive sign of the observable.

For a general bounded $X\ge0$ use its number compressions. They converge ultraweakly with a common bound, as do their images by normality. Sandwiching with $t^{N/2}$ for $0<t<1$ gives operator-norm convergence by finite-rank approximation. The ordered eigenvalues are bounded by $\|X\|_\infty t^i$ by positivity and unitality. Dominated convergence hence gives both quasi-norm limits. This proves the reduction without differentiating a semigroup on bounded observables.

## 3. Necessary bounds and strictness

If $\eta>\eta_0$, then $R(z^b)<z^a$. Choose $h'>z^b$ below 1 still satisfying $R(h')<z^a$. Use the bounded input supported at $i$ with value $\pi_i^{-1/q}$. By reversibility the left side of (1) equals
$$
 \pi_i^{-ap}\sum_j\pi_j^{1-p}K_{ij}^p
 \ \le\ \pi_i^{-ap}(1-z)^{1-p}
 [G(h')R(h')^i]^p
 \left(\sum_{j\ge0}(z^b/h')^{jp/(1-p)}\right)^{1-p},
$$
by Hölder. This tends to zero although the right side is one.

Whenever (1) holds for bounded inputs, it holds for all nonnegative sequences by truncation, allowing infinite values. It persists as $\eta$ decreases by the semigroup law, invariance and Jensen's inequality for the concave power. Moreover at a strictly smaller parameter, (1) is strict for every nonconstant nonnegative input with finite positive right side. Indeed the extra kernel has all entries positive, so equality with finite left side would force the earlier output to be constant. Even in that case one needs to rule out nonconstant preimages. For a parameter $0<\xi<1$, if $K_\xi f=C$ is constant, invariance gives $\pi f=C<\infty$. Reversibility gives
$$
 C\sum_i\pi_i y^i=G_\xi(y)\sum_j\pi_j f_j R_\xi(y)^j
 \quad(0<y<1).
$$
Subtract the same identity for the constant input. Uniqueness of analytic power series gives $f=C$, since $R_\xi$ is nonconstant.

A second necessary bound is
$$
 (1-p)\eta^2\le 1-q. \tag{4}
$$
The centered number function is a mean-zero eigenfunction with eigenvalue $\eta$, by the generating function. Use bounded centered truncations of this function in the second variation of (1) at 1, then pass to the limit by $L^2(\pi)$ contraction. In particular (4) is strict at every trial strictly below the threshold.

At the supremum of successful parameters the inequality holds by continuity on bounded sequences (each row depends continuously in total variation, followed by dominated convergence). At $\eta=0$ the classical kernel returns the stationary mean, giving strict inequality for all nonconstant inputs of finite positive $q$ moment. The next sections also show there are positive successful parameters. Thus the computation recovers the infimum of times even with the requirement to hold at **all** later times.
