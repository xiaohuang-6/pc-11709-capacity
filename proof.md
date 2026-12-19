# Exact capacities and optimizer rigidity in open sets of generalized Pauli channels

## A sufficient test for PC-11709

Fix any complete system of mutually unbiased bases in dimension $d\ge3$. Choose one distinguished basis and write the channel multipliers as $(a,\lambda_1,\ldots,\lambda_d)$. The following is a partial answer. It gives full-dimensional sets of spectra with all multipliers distinct, including channels which preserve entanglement. It does not classify the entire admissible region.

Write
$$
 b=(1-a)/d,\qquad c=b+a,\qquad q=(c,b,\ldots,b),
 \qquad w(u)=\max\{u,-(d-1)u\}.
$$
For $0<a<1$, choose $0\le x<1$ and put
$$
 u_j=\frac{\lambda_j-xa}{1-x},\qquad r=\max_j|u_j|.
$$
The test is
$$
 a+\sum_j w(u_j)\le1,\qquad
 r^2\le \frac{a^2 b}{2c}.
 \tag{1}
$$
There is also a negative-axis version. For $-1/(d-1)\le a<0$, take $x=0$, $u_j=\lambda_j$ and require
$$
 w(a)+\sum_j w(u_j)\le1,\qquad r\le |a|.
 \tag{2}
$$

Under either test the channel $\Lambda$ exists and satisfies, in bits,
$$
 S_{\min}(\Lambda\otimes\Psi)=H(q)+S_{\min}(\Psi)
 \quad\text{for every finite-dimensional channel }\Psi,
 \qquad C(\Lambda)=\log_2 d-H(q).
 \tag{3}
$$
With strict second inequality in the applicable test, the only minimum-entropy inputs to every tensor power are products of individual distinguished basis vectors.

There is a quantitative statement for (1). Define
$$
 L=\frac{1-x}{\ln2}\left(\frac{a^2}{2c}-\frac{r^2}{b}\right).
$$
If $L>0$ and any $n$-use input $\rho$ has output entropy at most $nH(q)+\epsilon$, its trace distance to some such product is at most $\sqrt{n\epsilon/L}$, with trace distance defined as half the trace norm.

## 1. A decomposition with common minimizing inputs

Let $P_0$ denote pinching in the distinguished basis and $P_1,\ldots,P_d$ pinching in the others. Orthogonality of the traceless diagonal subspaces follows from mutual unbiasedness. Their dimensions sum to $d^2-1$, so they give an orthogonal decomposition of the traceless space for the Hilbert–Schmidt inner product.

Let $E$ have multipliers $(a,u_1,\ldots,u_d)$. The first inequality of either test expresses $E$ as a convex mixture of measure-and-prepare maps. For a positive multiplier $v$ use $P_j$ with weight $v$. For a negative multiplier use the map
$$
 X\mapsto\frac{(\operatorname{Tr}X)I-P_j(X)}{d-1}
$$
with weight $(d-1)|v|$. It measures in basis $j$ and prepares the uniform mixture of the other basis states. Use the completely depolarizing map for the spare weight. These maps have zero multiplier off the specified axis by unbiasedness.

Under (1) the given channel equals $x\Delta_a+(1-x)E$, where $\Delta_a(X)=aX+(1-a)(\operatorname{Tr}X)I/d$. Under (2) it is $E$ alone. Each constituent sends a distinguished basis projector to the same output of spectrum $q$.

## 2. The entropy bound for positive $a$

Use natural logs in this section. Let $p_i$ be the probabilities of an arbitrary input state $\omega$ in the distinguished basis, $Y=E(\omega)$ and $D=P_0(Y)$. Then $D_{ii}=b+ap_i$. Set $X=Y-D$. Orthogonality gives
$$
 \operatorname{Tr}X^2\le r^2\|\omega-P_0(\omega)\|_2^2
 \le r^2(1-\sum_i p_i^2).
$$

The entropy lost to the off-diagonal entries is bounded by
$$
 S(D)-S(Y)=D_{\rm rel}(Y\Vert D)
 \le \operatorname{Tr}(Y^2 D^{-1})-1
 =\operatorname{Tr}(X^2 D^{-1})\le b^{-1}\operatorname{Tr}X^2 .
$$
Indeed, in the two eigenbases, apply $\log(y_i/d_j)\le y_i/d_j-1$ with weights $y_i|\langle i_Y|j_D\rangle|^2$, omitting zero $y_i$. The cross terms in the trace vanish.

For the gain from diagonal mixing, $D$ is the average with weights $p_i$ of the output distributions $q^{(i)}=b\mathbf1+a e_i$. Entropy on their convex hull is strongly concave with constant $1/c$, since all coordinates are at most $c$. Equivalently, entropy plus $\|\cdot\|_2^2/(2c)$ is concave there. Thus
$$
 S(D)-H(q)\ge\frac{\sum_i p_i\|q^{(i)}\|_2^2-\|\operatorname{diag}D\|_2^2}{2c}
 =\frac{a^2}{2c}(1-\sum_i p_i^2).
$$
Combining yields $S(Y)\ge H(q)+(a^2/(2c)-r^2/b)(1-\sum_i p_i^2)$ in nats.

## 3. The negative-axis test

Here $c<b$. Orthogonality and $r\le|a|$ give
$$
 \operatorname{Tr}Y^2\le d^{-1}+a^2(1-d^{-1})=c^2+(d-1)b^2.
$$
Every eigenvalue $y$ is at least $c$, since $y^2+(1-y)^2/(d-1)$ would otherwise exceed the bound. For $c>0$ let $P$ be the quadratic interpolating $f(y)=-y\ln y$ at $c,b$ and tangent at $b$. Its quadratic coefficient is strictly negative by strict concavity. On $[c,1]$, $f(y)\ge P(y)$ by the Hermite remainder, since $f'''(y)=1/y^2>0$ and $(y-c)(y-b)^2\ge0$. Summing and using the purity bound gives
$$
 S(Y)\ge\sum_i P(y_i)\ge P(c)+(d-1)P(b)=H(q).
$$
At $c=0$, $S(Y)\ge-\ln\operatorname{Tr}Y^2\ge\ln(d-1)$ suffices. In each case a strict purity inequality gives strict entropy inequality. For $r<|a|$, saturation requires purity one at the input and zero input component off the distinguished diagonal subspace. Thus only its basis projectors can minimize.

## 4. Arbitrary companion channels

For input $\rho$ on a pair of systems, denote the first marginal by $\omega$. Since $E$ is measure-and-prepare, $(E\otimes\Psi)(\rho)$ is a convex combination of $\sigma_k\otimes\Psi(\tau_k)$ with first marginal $E(\omega)$. Concavity of the conditional entropy of the second system given the first implies
$$
 S((E\otimes\Psi)(\rho))\ge S(E(\omega))+S_{\min}(\Psi).
$$
For the depolarizing part use [King, Theorem 3, equation (26)](https://arxiv.org/pdf/quant-ph/0204172#page=8), which gives $S_{\min}(\Delta_a\otimes\Psi)=H(q)+S_{\min}(\Psi)$. Entropy concavity in the mixture now gives (3)'s minimum-entropy identity since a distinguished basis projector times a minimizer for $\Psi$ attains the bound. In the positive case the lower estimate in bits actually reads
$$
 S((\Lambda\otimes\Psi)(\rho))\ge H(q)+S_{\min}(\Psi)+L(1-\sum_i p_i^2).
 \tag{4}
$$
The negative case uses only the first inequality of this section.

Iterating proves the entropy minimum $nH(q)$. The Holevo information cannot exceed $n\log_2d-nH(q)$. Independent uniform distinguished-basis signals attain this because the channel is unital. This proves the capacity assertion without covariance assumptions.

For strict tests, apply the same reasoning with any one use first. Every minimizing input must have a pure distinguished-basis marginal on each use, so is a basis product. For (4), each marginal satisfies $\max p_i\ge\sum_i p_i^2\ge1-\epsilon/L$. The commuting local projections onto the most probable basis vectors have simultaneous success probability at least $1-n\epsilon/L$ by a union bound. The pure-state trace-distance bound proves the stated estimate.

## 5. Nontrivial interior

For every allowed $d$, take $a=4/5$, $x=1/2$ and $\lambda_j=2/5+\epsilon_j$ with distinct $|\epsilon_j|<1/(100d^2)$. Then $u_j=2\epsilon_j$, so both inequalities of (1) are strict. Small independent changes to all $d+1$ multipliers are allowed. The residual completely depolarizing weight is positive, giving full Choi rank. The normalized Choi state has overlap
$$
 \frac{1+(d-1)(a+\sum_j\lambda_j)}{d^2}
$$
with the maximally entangled vector, by the trace of the channel superoperator divided by $d^2$. This exceeds $1/d$, the largest separable overlap. Thus the channel in this open set is not entanglement breaking.

For a larger explicit qutrit example take $(0.8,0.39,0.40,0.41)$ with $x=1/2$. Then $r=0.02$ and the total measure-and-prepare weight before adding white noise is $0.86$. No two multipliers coincide. For the standard qutrit Weyl realization the four line weights per nonidentity Weyl element are $(1+3\lambda_i-\sum_k\lambda_k)/9$, including $a$ among the four multipliers. They are distinct. For any line subgroup, both nonzero parallel cosets each contain one point from each of the three other lines. Their probabilities as multisets coincide and are nonconstant, contradicting the coset ordering in [Amosov, Eq. (16)](https://arxiv.org/pdf/2103.08515#page=6) for that presentation. The example also has full shift support and misses the sparse uniform-shift case of [Ji](https://arxiv.org/abs/2608.20726).

These sufficient tests complement the instability and curvature analyses in [#3430](https://github.com/OpenRSI-Foundation/physics-commons/issues/3430), [#3451](https://github.com/OpenRSI-Foundation/physics-commons/issues/3451) and [#3455](https://github.com/OpenRSI-Foundation/physics-commons/issues/3455). They make no claim that local stability alone characterizes the remaining spectra.
