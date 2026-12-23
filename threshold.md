# Finite certificates on both sides of the threshold

Continue [§§1–3](reduction.md). Write $E$ for expectation under $\pi$. The main difficulty in proving success by finite tests is that the constant is always an equality case. Convergence of approximating norm ratios alone would only provide a search for failures.

## 4. A tail estimate for large inputs

Assume
$$
 0\le\eta<\eta_0,\qquad
 \delta=a\beta+\log R(z^b)>0 .
$$
For given $H\ge 1$ and $D>0$, there are effectively selectable $M>2$ and $n$ such that every nonnegative sequence $v$ supported on $i>n$, with
$$
 v_i=0\quad\text{or}\quad M\le v_i\le H e^{\beta i/q},
$$
satisfies
$$
 E\min(Kv,(Kv)^p)\ge D\,E v^q . \tag{5}
$$
This distinguishes large rare entries from bounded perturbations near 1.

Put $w_i=1/((i+1)(i+2))$. By Jensen for the concave function $\min(y,y^p)$, the left side dominates the sum over $i,j$ of
$$
 \pi_j \min\{K_{ji}v_i,\ w_i^{1-p}(K_{ji}v_i)^p\}.
$$
Use finite subsets and monotonicity if necessary. Fix $i$ with $v_i>0$. Divide the summand by $\pi_i v_i^q$. By reversibility the two alternatives in the minimum become
$$
 v_i^{1-q}K_{ij},\qquad
 w_i^{1-p}v_i^{p-q} z^{(1-p)(j-i)} K_{ij}^p . \tag{6}
$$

Take $k=\min(i,\lfloor q\log(v_i)/\beta\rfloor)$, $l=i-k$ and $H'=\max(H,e^{\beta/q})$. Thus
$e^{\beta k/q}\le v_i\le H'e^{\beta k/q}$.
Use the probability generating function $G R^i$. Split the output into $j=j_1+j_2$ with independent generating functions $R^k$ and $G R^l$. Tilt the first by $h=z^b$, i.e. multiply each probability by $h^{j_1}/R(h)^k$. In the second retain only $j_2\le\theta l+C$ where $\theta=(1+\eta)/2<1$. Choose $C$ so the retained mass is at least $\kappa=(1-\eta/\theta)/2>0$. Indeed the mean is $\eta l+c$, so Markov suffices with $C>1+2c/(1+\eta/\theta)$. Denote the convolution of the two modified laws by $d_j$, of total mass at least $\kappa$.

Undoing the tilt gives both
$$
 K_{ij}\ge R(h)^k d_j,\qquad
 z^{bj} K_{ij}\ge R(h)^k z^{b(\theta l+C)}d_j.
$$
Consequently the first alternative in (6) is at least $e^{\delta k}d_j$, and the second is at least
$$
 (H')^{p-q} z^{(1-p)C}w_i^{1-p}
 \exp\{p\delta k+(1-p)\beta(1-\theta)l\}\,d_j .
$$
Here $d_j^p\ge d_j$ and $(p-q)/q+1-p=pa$. Make the first multiplier larger than $D/\kappa$ by increasing $M$ and $n$. Make the second larger than $D/\kappa$ by increasing $n$, since $k+l=i$ and the smaller exponential rate is positive. These choices are effective, for instance by checking when the exponential times $((i+1)(i+2))^{p-1}$ is increasing. Sum over $j$, then $i$. This proves (5).

## 5. Compact smoothing and the local certificate

Assume also $(1-p)\eta^2<1-q$. On mean-zero $L^2(\pi)$ the norm of $K$ is at most $\eta$. Moreover one can certify
$$
 \|K(g\,{\bf1}_{i>n})\|_2\le t_n\|g\,{\bf1}_{i>n}\|_2,\qquad t_n\longrightarrow0. \tag{7}
$$
Indeed orthogonalizing polynomials in $i$ gives an eigenbasis with eigenvalues $\eta^k$, $k\ge0$. The kernel preserves degree at most $k$ with diagonal coefficient $\eta^k$ by differentiating $G R^i$ at 1. Use self-adjointness and density (if $g$ is orthogonal to polynomials, $\sum\pi_i g_i y^i$ is analytic past 1 with all derivatives there zero). The squared Hilbert-Schmidt norm of the restricted operator in (7) is
$$
 t_n^2=(1-\eta^2)^{-1}-\sum_{i=0}^n(K_{\eta^2})_{ii},
$$
by the semigroup law. This formula uses finite coefficients only.

We construct $n$ and $\epsilon>0$ such that (1) holds whenever $E f^q=1$ and
$$
 |f_i-1|\le\epsilon\quad(0\le i\le n). \tag{8}
$$
Divide $f$ by its conditional mean on this prefix, calling the result $F$. With $\epsilon<1/2$, $F_i\le H e^{\beta i/q}$ for $H=2(1-z)^{-1/q}$. We will prove the stronger tangent estimate
$$
 E(KF)^p\ge 1+(p/q)(E F^q-1)\ge (E F^q)^{p/q}. \tag{9}
$$

Here are details permitting finite choices of the constants. Define
$$
 D_s(x)=1+s(x-1)-x^s,\qquad L_s=s(1-s)/2 .
$$
For $x,y\ge0$ one has
$$
 (x+y)^p-x^p\ \ge\ c_p\min(y,y^p)-4(x-1)^2{\bf1}_{x>2},
 \qquad c_p=p\,3^{p-1}.
$$
For $x\le2$ integrate the derivative up to $y\le1$ or rescale by $y\ge1$. For $x>2$ rescaling still works if $y\ge x$. Otherwise $4(x-1)^2$ covers $c_p y^p$. Choose $D$ in (5) such that $c_pD>p/q$. Take the resulting $M,n$ and increase $n$ below as needed.

Set $v_i=F_i-1$ when $F_i\ge M+1$, zero otherwise, and $u=F-v$. Choose $\epsilon$ small enough that the prefix stays below $M+1$. Then $u\le M+1$, $F^q\le u^q+v^q$. By the last inequality for $x=Ku$, $y=Kv$, and (5), it suffices to show
$$
 E\left[D_p(Ku)+4(Ku-1)^2{\bf1}_{Ku>2}\right]\le (p/q)E D_q(u). \tag{10}
$$
Indeed the linear terms cancel by invariance.

Write $u-1=g+l$ supported respectively on the prefix and its complement. The normalization gives $Eg=0$ and $\|g\|_\infty\le 2\epsilon/(1-\epsilon)$. Choose $\sigma>0$ small enough that
$$
 (L_p+\sigma)\eta^2 < (p/q)(L_q-\sigma).
$$
For sufficiently small $\epsilon$ the right side of (10) is at least
$$
 (p/q)\left[(L_q-\sigma)\|g\|_2^2+
 L_q(M+1)^{q-2}\|l\|_2^2\right]
$$
by the second derivative of $D_q$. The left side is at most
$$
 (L_p+\sigma)\|Kg\|_2^2+C_\sigma\|Kl\|_2^2.
$$
For clarity, choose $0<d<1/2$ with $L_p(1-2d)^{p-2}<L_p+\sigma/2$, and require $\|g\|_\infty\le d$. Where $|Kl|\le d$, Taylor's estimate and $(x+y)^2\le(1+\tau)x^2+(1+1/\tau)y^2$ give the claim for sufficiently small $\tau>0$. Else $|Ku-1|\le2|Kl|$ and $D_p(Ku)\le1+p|Ku-1|$, so $C_\sigma$ can be enlarged to at least $d^{-2}+2p/d+16$. These are effective choices. Increasing $n$ until $C_\sigma t_n^2<(p/q)L_q(M+1)^{q-2}$ proves (10) and the local certificate.

## 6. Certifying success on the rest of the domain

To test the quantum inequality, by §2 it suffices to handle finite nonnegative sequences satisfying (3) and $E f^q=1$. They obey
$$
 0\le f_i\le A r^{-i},\qquad A=(1-z)^{-1/q},\qquad
 E[{\bf1}_{i>m} f_i^q]\le B_m=\frac{(z/r^q)^{m+1}}{1-z/r^q}.
$$
Here $r=zR(z^b)>z^{1/q}$. In particular $B_m\to0$. For $m\ge n$ consider the finite compact set of vectors $(f_0,\ldots,f_m)$ satisfying the box bounds above, (3) on the prefix, and
$$
 1-B_m\le\sum_{i\le m}\pi_i f_i^q\le1,\qquad
 \max_{i\le n}|f_i-1|\ge\epsilon.
$$
Certify on this set the strict inequality
$$
 \sum_{j\le m}\pi_j\left(\sum_{i\le m}K_{ji}f_i\right)^p>1. \tag{11}
$$
This suffices by monotonicity for all remaining inputs. One finite certificate is a finite subdivision of a rational box covering the displayed domain. On each closed subbox, either exclude it by a strict violation of a domain constraint or certify (11) by interval bounds. Any strictly valid test on this compact domain admits such a subdivision by continuity, using successively finer enclosures. Work inside the nonnegative orthant.

If $\eta$ is strictly below the threshold, such a certificate exists. Otherwise take a sequence of failing vectors with $m\to\infty$ and a coordinatewise converging subsequence by the box bounds. The limit has $E f^q=1$ by the geometric tail, and differs from 1 somewhere on the first $n+1$ entries. Each fixed partial output sum using finitely many columns and rows is at most one by passing to the limit. Monotone convergence contradicts the strict inequality of §3. Dovetail the subdivisions across $m$.

For existence of a positive successful parameter, apply this same reasoning at $\eta=0$ using Jensen strictness. The strict choices for (5), (7) and (10) persist in a neighborhood of zero by continuity (use fixed slack bounds for the rates and constants in §4). The finitely many strict interval tests in (11) and domain exclusions also persist, using a common slightly enlarged starting box. Hence positive parameters succeed. The operator reduction (2) is needed only for $\eta>0$.

## 7. Certifying failure

Enumerate finite nonnegative rational inputs. Truncating the output at row $m$ leaves an upper error at most $z^{m+1}\|f\|_\infty^p$. A strict failure has a finite such certificate by continuity and the reduction in §2 when $\eta\le\eta_0$. Above $\eta_0$, §3 already gives failure. Across trials, comparisons that might involve equality are run concurrently, never as prerequisites requiring exact comparison of arbitrary real numbers. At $\eta=\eta_0$ one can run the rational failure search even if the strict parameter tests have not resolved. All trials except possibly the true threshold are thus decided. The converging enclosures in §1 follow by density of the rationals.
