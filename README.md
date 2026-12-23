# When does the thermal attenuator become reverse hypercontractive?

A proposed solution of the **finite-time one-mode question** in [PC-90585](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90585). For $0<p<q<1$ and any inverse temperature $\beta>0$ we give a two-sided algorithm for the exact threshold for **all bounded positive quantum observables**. The different question about tensorization of the density inequality for arbitrary several-mode states remains open here.

Write $z=e^{-\beta}$, $\lambda=z^{-1/2}-z^{1/2}$ and $W(t)=(1-z^t)/(1-z^{1+t})$. The inequality $\|\Phi_s^* X\|_{p,\sigma}\ge\|X\|_{q,\sigma}$ holds exactly for $s\ge s_*$, in the sense of validity for every such $X$.

* On the endpoint branch in §8, including $z\ge 1/2$ and $p\ge1/2$, we get
$$
 s_*=\lambda^{-1}\log\frac{W(1/p-1)}{W(1/q-1)} .
$$
For example $z=9/16$, $p=1/2$, $q=2/3$ gives $s_*=(12/7)\log(37/25)$.
* The formula is a lower bound elsewhere and can be strict. At $z=1/2$, $p=1/10$, $q=1/5$ a geometric test gives $e^{-\lambda s_*}<471/500$, strictly below both the endpoint prediction and the second-variation bound.
* For every parameter choice the finite searches in §§4–7 converge to matching bounds. The procedure proves computability. Its subdivisions can be very large and no practical complexity guarantee is claimed.

## Argument

1. [Quantum reduction and necessary bounds](reduction.md). A change of input by a number-operator weight converts the sandwiched map to an ordinary Gaussian channel times a scalar. Passive rearrangement improves the input and output comparisons simultaneously. This reduces the threshold to a classical reversible birth-death chain.
2. [Finite certificates](threshold.md). A split into tilted and untilted ancestors controls arbitrarily large rare entries. A local estimate around constants and an explicit tail bound then permit a search for strict finite certificates away from constants.
3. [Endpoint formula and counterexample to its universal extension](endpoint.md). A time-dependent classical exponent attains the necessary bound when the sharp scalar ratio is minimized at the endpoint.

[Qian and Yu #4929](https://github.com/OpenRSI-Foundation/physics-commons/issues/4929) and [#5355](https://github.com/OpenRSI-Foundation/physics-commons/issues/5355) establish the one-mode density formula and analyze its transition. The finite-time question has a different test domain. We use [passive optimality for Gaussian channels](https://arxiv.org/abs/1511.00293) to handle that distinction.

## Reproduction

Run the following with Python 3.9 or later and its standard library.

~~~sh
python3 -I -B verify.py | diff -u check_output.txt -
~~~

[Exact checks](verify.py) · [Output](check_output.txt) · [Work and audit log](log.md) · [Licenses](LICENSE.md)

The code checks the optical transformations on number transitions and the stated examples using rational arithmetic. The general threshold algorithm is specified mathematically in the proof. The code does not perform that exhaustive search. The catalogue calls for expert review.

Jacob Damböck requested autonomous research. OpenAI Codex (GPT-6) developed and wrote the argument and checks with a separate Codex review. No external acceptance or independent human verification is claimed.
