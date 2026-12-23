# Closed form on the endpoint branch

Continue [§§1–3](reduction.md). We give a range where the upper bound on the critical transmissivity is exact and an example where **both** elementary bounds are strict.

## 8. An explicit criterion

Let
$$
 g(x)=x\log(x/z)+(1-x)\log((1-x)/(1-z)),\qquad
 k_t(x)=\sqrt z\left[(x/z)^t+(x/z)^{1-t}-1-x/z\right].
$$
Suppose the following scalar test holds at $T=1/p$:
$$
 \frac{k_T(x)}{g(x)}\ge\frac{k_T(1)}{\beta}
 \qquad(0<x<1), \tag{12}
$$
using continuity at $z$. Then
$$
 \boxed{\quad s_*=\lambda^{-1}\log\frac{W(1/p-1)}{W(1/q-1)}\quad}.
$$
This criterion is the endpoint branch of [Qian and Yu #4929](https://github.com/OpenRSI-Foundation/physics-commons/issues/4929) and [#5355](https://github.com/OpenRSI-Foundation/physics-commons/issues/5355). For convenience we include the facts needed from the scalar analysis.

For $x<z$, $k_t''/g''$ decreases up to $z$. Indeed it is proportional to
$(1-x)[(x/z)^{t-1}+(x/z)^{-t}]$ there. Thus $k_t/g$ is at least its value at $z$ by integration from $z$ twice. On $z\le x<1$ the ratio $k_t(x)/g(x)$ divided by $k_t(1)/\beta$ is decreasing in $t>1$. To see this set $u=\log(x/z)$. Apart from a positive factor independent of $t$, the series for $k_t(x)/(t(t-1))$ is
$$
 \sum_{j\ge1}\frac{(u/2)^{2j}}{(2j)!}
 \sum_{i=0}^{j-1}(2t-1)^{2i}.
$$
The logarithmic derivative of the inner sum increases with $j$ since the weighted mean of $i$ increases. Hence the logarithmic derivative of the series increases with $u$ by positive covariance. Take limits at zero after removing the double zero. This proves (12) throughout $1<t\le T$.

The branch includes a neighborhood of $t=1$ for each $\beta$. In the limit from above the sign test reduces to
$(x-z)\log(x/z)-(1-z)g(x)\ge0$. This expression vanishes to second order at $z$, vanishes at 1 and has second derivative $(z-x^2)/(x^2(1-x))$. It is strictly positive in between, and the second derivative at $z$ is positive. Near 1 the derivative of the normalized ratio is uniformly negative for $t$ in a compact interval starting at 1, by the divergence of $g'$ and regularity of $k_t/(t-1)$. Compactness away from 1 gives the assertion.

For example (12) always holds when $z\ge1/2$ and $p\ge1/2$. Indeed at $t=2$ both terms of $(1-x)[x/z+(z/x)^2]$ are decreasing for $x\ge z$. Then $k_2''/g''$ decreases, so $k_2'/g'$ and finally $k_2/g$ decrease there by taking successive weighted averages starting at $z$. Apply the ordering in $t$.

## 9. Interpolation after the diagonal reduction

Use bounded sequences $f$ bounded below by a strictly positive constant. Write $F=K_{e^{-\lambda s}} f$. For a moving exponent $d\in[p,q]$ put $t=1/d$, $Z=E F^d$, $v_i=\pi_i F_i^d/Z$ and $x_i=v_{i+1}/v_i$. The backward generator is
$$
 (\mathcal B F)_i=\sqrt z(i+1)(F_{i+1}-F_i)+z^{-1/2}i(F_{i-1}-F_i)
$$
with no lower term at zero. This follows by differentiating $G R^i$ at time zero. Equivalently the row probabilities of jumps by $\pm1$ have the displayed first-order rates, whose sum accounts for the full first-order mass off the diagonal. The semigroup law gives the same backward equation at positive times. Boundedness above and away from zero and the summability of $\pi_i(1+i)$ justify differentiation of the mean. For example, bound the small-time off-diagonal mass by $1-G(0)[R'(0)]^i$ using the event of zero immigration and one output per ancestor, giving $O((1+i)\Delta s)$ for a time increment $\Delta s$.

Pairing the two directions of each edge in the generator yields
$$
 \frac{d}{ds}\log Z^{1/d}
 =\sum_{i\ge0}(i+1)v_i k_t(x_i)
    - t'(s)\,D(v\Vert\pi). \tag{13}
$$
Indeed $F_{i+1}/F_i=(x_i/z)^t$ and the weight of the reverse edge is $x_i/z$ times the forward weight.

Set $U_i=\sum_{j\ge i}v_j$. By convexity of $k_t$, using $U_{i+1}=\sum_{j\ge i}v_j x_j$,
$$
 \sum_{j\ge0}(j+1)v_j k_t(x_j)
 \ge \sum_i U_i k_t(U_{i+1}/U_i)
 \ge \frac{k_t(1)}{\beta}\sum_i U_i g(U_{i+1}/U_i)
 =\frac{k_t(1)}{\beta}D(v\Vert\pi).
$$
The last equality is the entropy chain rule for deciding whether to continue at each count, or follows by telescoping the logarithms. Tails decay geometrically here.

Choose $t'=k_t(1)/\beta$ starting at $1/q$. Equation (13) is nonnegative. Direct differentiation gives
$$
 \frac{d}{ds}\log W(t-1)=\lambda .
$$
Thus the time to $1/p$ yields precisely $\eta_0$. Approximate general bounded nonnegative sequences by adding a constant tending to zero. Now apply §§2–3 at $\eta_0$. This use of interpolation takes place on a classical chain and avoids applying an unbounded quantum generator to general observables.

## 10. The second-variation bound is always strict

Take $Y_i=i-z/(1-z)$ so $K Y=\eta Y$ and $E Y^3=z(1+z)/(1-z)^3>0$. For $f=1+\epsilon Y$ with small positive $\epsilon$ compare the two sides of (1). At $\eta=\sqrt{(1-q)/(1-p)}$ the quadratic terms agree. The coefficient of $\epsilon^3$ in left minus right is
$$
 \frac{p(1-q)}{6}\big[(2-p)\eta-(2-q)\big]E Y^3<0.
$$
Indeed $(1+u)/\sqrt u$ decreases strictly on $(0,1)$, applied to $u=1-p,1-q$. Termwise expansion with a fourth-order remainder is valid since the arguments stay above $1/2$ and the fourth moment is finite. Bounded truncations inherit a strict failure. The closedness in §3 therefore gives $\eta_*<\sqrt{(1-q)/(1-p)}$.

### A rational trial strictly below both bounds

Take $z=1/2$, $p=1/10$, $q=1/5$, $\eta=471/500$. This is strictly below both $\eta_0$ and $\sqrt{(1-q)/(1-p)}$. Yet for $x=(23/20)^5$ and $f_i=x^i$,
$$
 \frac{\|Kf\|_{p,\pi}}{\|f\|_{q,\pi}}
 =\frac{G(x)(2-23/20)^5}{(2-R(x)^{1/10})^{10}}<1 .
$$
Here the classical norms are weighted by $\pi$. All geometric series converge. To check the strict inequality use $R(x)<(107242/100000)^{10}$ and replace the tenth root by that upper bound. The [rational check](verify.py) also verifies the comparison. The sequence is unbounded, but truncating to increasingly many entries gives bounded violations by monotone convergence. Consequently $\eta_*<471/500$. This example explains the need for a method beyond the two simple necessary conditions.
