# The phase volume of exponentially many hard sphere collisions

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. A quantitative question motivated by Burago and Ivanov [1], with two partial bounds for review.

## 1. The quadratic scale

Take $n$ labeled, identical spheres of unit mass and unit **diameter** in three dimensions. Sample centers uniformly in the cube $[-2n,2n]^3$, independently before conditioning on no overlap. Independently sample the combined velocity uniformly on the Euclidean unit sphere in $\mathbb R^{3n}$. Remove the cube: the spheres fly freely and undergo frictionless, perfectly elastic binary collisions in all of space. Let $N$ count collisions over the entire future, and set
$$
 p_n=\Pr\{N\ge 2^{\lfloor n/2\rfloor}\}.
$$
We ask whether **there exists a constant $c>0$ such that $p_n\le e^{-cn^2}$ for all sufficiently large $n$**.

Our bounds, with absolute positive constants, are
$$
 \exp(-C n^2)\ \le\ p_n\ \le\
 \exp(-c_1 n^2/\log n).
$$
Using the recent preprint bound of Shelley [4] in the upper estimate replaces $\log n$ by $\log\log(4n)$. The two proofs below are independent. The lower estimate uses a timed sequence with exact feedback in a tangent cone and an explicit perturbation scale. The upper estimate reduces probability to a deterministic collision bound on smaller systems. Neither estimate decides the question.

\newpage

## 2. What is being measured?

Burago and Ivanov [1, §1, question 2] ask about the measure of initial conditions with many collisions, suggesting energy and cube normalizations. They leave the threshold and the desired bounds open. We specify these choices and ask for the quadratic exponent suggested by our construction. Their Theorem 1.1 supplies the benchmark count. The planar analogue of the exponential **existence** result is now addressed in [5].

The issue is physical as well as geometric: worst case histories might require a precision in the preparation of each particle growing exponentially with the number of particles. We ask about their aggregate probability, including histories that need no special preparation individually. A bound on total impulse [6] does not count very weak hits.

For a contacting pair $ij$, put $e=x_j-x_i$ and let $h$ have entries $-e,+e$ there and zero elsewhere. Thus $|h|^2=2$. A hit with $h\cdot V<0$ sends
$$
 V\longmapsto V-(h\cdot V)h .
$$
Ignore the null exceptional set for the hard sphere flow (including simultaneous hits and grazings). We use the standard almost everywhere existence and preservation of Lebesgue measure, as in [2, §2]. For our whole-future event, a common positive speed rescaling merely changes the clock, including for the exceptional set. By polar integration we can therefore use a uniform velocity **ball** of any positive radius in place of the stated sphere. This also transfers the almost everywhere convention to the fixed energy law.

Throughout, $X,V$ are full configuration and velocity vectors. All lengths and operator norms are Euclidean. Logs are natural.

\newpage

## 3. Time grid for the upper bound

Use the unit velocity ball. Let $R=4n^2$. For all $t\ge0$ along a regular history,
$$
 |Y(t)|\le R,\qquad Y(t)=X(t)-tV(t).
$$
Indeed $Y$ is constant in free flight. At each hit the change of $|Y|^2$ is $-2tX\cdot\Delta V\le0$, since $X\cdot h=1$ and kinetic energy is conserved. Initially $|X|\le2n\sqrt{3n}$. This is also the time-reversed form of the virial comparison in [2, Lemma 3.2].

Set $\delta=2^{-n/8}$. Divide $[0,1]$ into equal intervals of length at most $\delta$ using $\lceil1/\delta\rceil$ pieces. After 1 use left endpoints $s=(1+\delta)^j$, $j\ge0$, and right endpoints $(1+\delta)s$. Ignore hits at grid endpoints, a null set by measure preservation and countability.

If a pair hits anywhere in an interval, at the left endpoint it belongs to the shell
$$
 1\le |x_i(s)-x_j(s)|\le1+\eta,\qquad \eta=2R\delta.
$$
Up to time 1 this follows from the speed bound. Thereafter use $r=x_j-x_i$. For a hit at time $t$,
$$
 |r(s)|\le s/t+2Rs\int_s^t u^{-2}\,du
 \le 1+2R\delta,
$$
since $(r(u)/u)'=-(Y_j-Y_i)/u^2$ between hits, and positions are continuous. Intermediate collisions with third particles need not be excluded.

\newpage

## 4. Phase volume at one endpoint

At a fixed time $s$, measure preservation bounds any event probability by its volume in
$$
 |V|\le1,\quad |Y|=|X-sV|\le R
$$
divided by the initial allowed phase volume. The shear $(X,V)\mapsto(Y,V)$ has determinant one. Throughout this section factors of size $\exp(O(n\log n))$ cost little. The initial position volume is at least $10^{-3n}$: assign one small cube of side $1/10$ per label along a line with spacing two. The initial velocity volume cancels when we average over $V$.

For any specific tree on $k$ specified labels the probability that **every edge** lies in the shell at $s$ is at most
$$
 e^{O(n\log n)}\eta^{k-1}.
$$
Fix $V$ and integrate the positions. Each root or unconstrained label costs at most $(2R)^3$ from its translated box. Each other vertex given its parent costs at most $30\eta$ from the shell volume for $\eta\le1$. This proof uses no independence at time $s$. The number of choices of labeled trees for all $k\le n$ is at most $e^{O(n\log n)}$, by listing vertices and edges.

We also need a late-time estimate. If there is even one such edge, then for that pair $|v_i-v_j|\le(2+2R)/s$. Integrate $Y$ in the box and bound the velocity volume using $[-1,1]^3$ per label except one, whose velocity lies in a ball of the stated radius. The velocity normalizer is at least $(2/\sqrt{3n})^{3n}$ by an inscribed cube. Thus the probability of any shell edge is at most $e^{O(n\log n)}s^{-3}$.

\newpage

## 5. From many hits to a large tree

Let $M(k)$ bound the number of hits in a finite isolated history of $k$ spheres in three dimensions. Suppose for $k\ge2$ that
$$
 \log M(k)\le A k F(k)
$$
where $F\ge1$ is nondecreasing and $F(n)=O(\log n)$.

For grid starts $s\ge T=2^{n^2}$, sum the last bound of §4. The series is geometric, bounded by $e^{O(n\log n)}T^{-3}/(1-(1+\delta)^{-3})$. All earlier starts together give only $O(n^2/\delta)$ intervals. If no late interval has a hit and the threshold is reached, some earlier interval has at least $2^{n/4}$ hits for all large $n$.

Make the graph of pairs **actually colliding during that interval**. One connected component accounts for at least $2^{n/4}/n$ hits. During the interval that component evolves in isolation, even if it was influenced from outside just before it. Hence its size $k$ satisfies
$$
 k\ge b n/F(n)
$$
for a constant $b>0$. Here one may extend the isolated motion to a regular full history whenever required for the deterministic bound. At each of the countably many starts, the marginal of each labeled subsystem is absolutely continuous, so exceptional continuations are null.

Every edge in a spanning tree is in the shell at the same grid start. Union bounding §4 over starts and trees gives
$$
 p_n\le e^{O(n\log n)}
 \left(T^{-3}+\eta^{b n/F(n)-1}\right)
 \le e^{-c_2 n^2/F(n)}
$$
for large $n$. In the last step $\log\eta=-(\log 2)n/8+O(\log n)$.

\newpage

## 6. Inputs and the missing factor

Burdzy [3, Theorem 1.1] gives the hypothesis of §5 with $F(k)=1+\log k$. The fixed radius convention changes only the length and time units. If a momentum or energy normalization is imposed, translate the velocities to the center of mass frame and rescale time; zero relative energy gives no hits.

Taking Shelley's preprint [4, Theorem 1] as input gives the stronger version with $F(k)=1+\log\log(4k)$. We have kept this implication separate from the published bound. In particular, we do not need an estimate for the measure of expansion cones in that work.

An exponential deterministic bound $M(k)\le D^k$ in dimension three would give an affirmative answer immediately by §5 with $F=1$. This is a special case of a question in [4, §18]. A negative answer here would thus also rule out that deterministic bound. The reverse implication is not proved: histories giving a very large maximum might occupy a negligible phase volume.

### Other exponential thresholds

For any fixed $\gamma>0$, a threshold $e^{\gamma n}$ leads to the same upper orders, with constants depending on $\gamma$. Use $\delta=e^{-\gamma n/3}$. Some interval must carry at least $e^{\gamma n/2}$ hits unless the late event occurs. The lower construction below also works unchanged for $\gamma<(\log 2)/2$. With a threshold larger than the maximum count the upper estimate would of course be vacuous.

The only loss depending on $F$ in our argument comes from converting the high count to a lower bound on the number of participating spheres. Replacing a tree by all possible near contacts without proving independent volume constraints would not justify eliminating this loss.

\newpage

## 7. A cone with feedback

We now prove the lower bound. The spine and leaves follow the contact pattern of [1, Fig. 1]. We choose weights so that later hits act back on earlier edges with exactly the strengths required for a periodic pattern on the inner levels. This avoids a separate vanishing scale ratio at every level.

Put $L=\lfloor n/2\rfloor-1\ge2$. Take $L+2$ spine vertices $P_0,\ldots,P_{L+1}$ with edges $A_j=P_jP_{j+1}$ for $0\le j\le L$. Attach one leaf edge $B_j$ at $P_{j+1}$ for $0\le j<L$. This uses $2L+2$ spheres. Write
$$
 \beta=1/16,\quad w=1/32,\quad v=w\beta=1/512,
$$
$$
 \alpha_j=\begin{cases}
 v/(1-\beta^2)=1/510&0\le j<L-1,\\
 v& j=L-1,\\
 0&j=L ,
 \end{cases}
 \qquad u_j=\beta-2w\alpha_j\quad(j<L).
$$
Define the weight of two incident edges by
$$
 W(A_j,B_j)=u_j,\qquad W(B_j,A_{j+1})=w,
 \qquad W(A_j,A_{j+1})=v .
$$
Weights are symmetric; nonincident edges have weight zero. We require the two unit rays out of the shared vertex to have dot product $-2W$. Thus the full contact vectors $h$ of §2 at this packing have Gram matrix $2I-2W$, putting zeros on the diagonal of $W$.

\newpage

## 8. Realization in ordinary space

Put $P_0$ at the origin. Alternate two planar unit steps of dot product $2v$ along the spine. For a step $p$ followed by $q$, choose the unit leaf ray $\ell$ so that
$$
 \ell\cdot p=2u_j,\qquad \ell\cdot q=-2w,
$$
alternating the sign of its third component. The planar projection has length at most
$$
 \sqrt{((2\beta)^2+(2w)^2)/(1-2v)}<0.15
$$
by inversion of the two by two Gram matrix. This realizes the required rays since the backward spine ray is $-p$.

Nonconsecutive spine vertices have distance at least $\sqrt2$ by positivity of the step dot products. A leaf and any other spine vertex besides its parent have horizontal separation at least $0.85$ and vertical separation at least $\sqrt{1-0.15^2}$. Two leaves on opposite sides have at least twice that vertical separation. Two on the same side have horizontal separation at least $\sqrt2-0.30$. Thus all nonedges have distance greater than $1.1$.

Call the configuration $Q$. If there is a spare sphere put it at $(-n,0,0)$, choosing the steps as $(1,0,0)$ and $(2v,\sqrt{1-4v^2},0)$. All centers lie well inside the sampling cube. The spare sphere is initially at rest in the reference path.

The tangent cone uses the linear gaps $g_e=h_e\cdot y$ at displacement $y$ from $Q$. Reflecting in face $e$ with incoming gap slope $-a$ changes that slope to $+a$, and subtracts $2W(e,f)a$ from the slope at every other edge $f$.

\newpage

## 9. The clock on each edge

Write $H_j=2^{-j}$ and $a_0=1$, $a_{j+1}=\alpha_j a_j$ for $j<L$. For scaled time $0<\tau<1$ prescribe the following zeros, with the indicated magnitude of incoming and outgoing gap slopes:
$$
\begin{array}{c|c|c}
 \text{edge} & \text{zero times in }(0,1) & \text{speed}\\ \hline
 A_j &(k+1/2)H_j & a_j\\
 B_j & kH_j & \beta a_j
\end{array}\qquad (k\in\mathbb Z).
$$
Each $B_j$ also has zeros at the two endpoints for specifying the profile. We will cut both endpoints off. In particular $B_0$ has no interior hit.

Consider two consecutive zeros of $B_j$. There are kicks from $A_{j+1}$ at the quarter and three-quarter times, and from $A_j$ at the midpoint. These are all the neighbors. The sum of the weights times the incoming speeds is
$$
 2w a_{j+1}+u_j a_j=\beta a_j.
$$
So the total slope drop is twice the starting speed. The drops are symmetric in time. Starting from zero with the indicated positive slope gives a concave profile that returns to zero with the negative slope of the same magnitude. It is strictly positive between the zeros.

More explicitly, on the first quarter of an interval of length $H$ with outgoing speed $a$, the gap is $a$ times elapsed time. On the middle half it is at least $aH/4$ by concavity, and the last quarter is the mirror of the first. We use this margin for all the profiles.

\newpage

## 10. The spine clocks

For $A_j$, $1\le j\le L$, the midpoint between its hits is alternately a hit of $A_{j-1}$ or $B_{j-1}$. Their weighted inputs are identical:
$$
 v a_{j-1}=w\beta a_{j-1}.
$$
For $j<L$ the midpoint also sees $B_j$, and the two quarter points see $A_{j+1}$. The balance for $1\le j<L$ is
$$
 v a_{j-1}+u_j\beta a_j+2v a_{j+1}
 =(1-\beta^2)a_j+\beta^2 a_j=a_j .
$$
For $A_L$ only the preceding level remains, with $v a_{L-1}=a_L$. As in §9 the drops are symmetric, now with just a midpoint drop in the terminal case. Use half of these symmetric arches at the two time boundaries; their midpoint lies on the boundary and no kick there is needed.

The sole $A_0$ hit is at $1/2$. Prescribe speed one on each side of this hit just adjacent to it, and include the two $A_1$ kicks at $1/4,3/4$. This gives positive outer slopes in magnitude $1-2v a_1$ and no other zero. The same first and last quarter estimate applies on the two half arches.

For clarity, the initial intercept and right slope on the full clock are
$$
\begin{aligned}
 A_j:\ &\big(a_j H_j(1-v\alpha_j)/2,\ -a_j(1-2v\alpha_j)\big),\\
 B_j:\ &\big(0,\ \beta a_j\big).
\end{aligned}
$$
These formulas follow by integrating the slopes back from the first hit of the spine edge, or forward from the endpoint zero for the leaf.

\newpage

## 11. Lift and count

Realize those intercepts and slopes by a displacement and velocity in configuration space. On the rooted tree set the root entries to zero. From parent to child add the prescribed scalar times the corresponding unit ray, independently for the two vectors. This realizes every projection, since no child has two parents. Each path sum of absolute coefficients is at most three by geometric decay. The reference displacement and velocity have norm $O(\sqrt n)$ throughout: reflections conserve speed and the clock length is at most one.

Write $d=2^{-L-1}$. Use only the closed clock interval
$$
 [\tau_0,\tau_1]=[d/2,1-d/2].
$$
Every time $rd$ with $1\le r<1/d$ has one spine hit, say $A_j$, determined by the power of two dividing $r$. Precisely the existing leaves $B_k$ with $k>j$ also hit then. All pairs at one time are vertex-disjoint, so those reflections commute and do not change one another's gaps or slopes. The prescribed gaps are thus realized by piecewise linear motion and orthogonal reflections. This is a reference with ties only; no such ties are counted as actual physical hits.

The number of prescribed hits with multiplicity is
$$
 J=\sum_{j=0}^{L}2^j+\sum_{j=0}^{L-1}(2^j-1)
 =3\cdot2^L-L-2\ge2^{L+1}.
$$
The last inequality is $2^L\ge L+2$ for $L\ge2$. It holds also for odd $n$ with the spare sphere because $L+1=\lfloor n/2\rfloor$. The least hit speed is $a_L\ge 512^{-L}$; all the leaf speeds are larger.

\newpage

## 12. Stability in the physical configuration space

Let $y_*(\tau)$ be the cone trajectory. Use the physical positions $X=Q+\sigma y$ and physical time $t=\sigma(\tau-\tau_0)$, so $V=y'$. Choose
$$
 \sigma=2^{-50n},\qquad \rho=2^{-12n}.
$$
In the two full configuration spaces allow all initial errors
$$
 |X(0)-Q-\sigma y_*(\tau_0)|\le\sigma^2,\qquad
 |V(0)-y_*'(\tau_0)|\le\sigma .
$$
We prove stability for sufficiently large $n$, restricting as usual to regular data. Positions start strictly separated: all cone gaps at $\tau_0$ are at least $a_Ld/4$ by §§9–11, and the scaled position error is at most $\sigma$. Nonedges stay clear throughout by §8 since the scaled displacements are $O(\sqrt n)$ by energy and elapsed time.

On a free flight keep the two vectors
$$
 b=y-\tau V,\qquad V .
$$
For the reference, a hit applies the same orthogonal reflection $S=I-hh^\top$ to both: the point of impact lies in the reflecting plane. At a real hit use the actual contact vector $\widehat h$ and $\widehat S=I-\widehat h\widehat h^\top$. Then
$$
 V^+=\widehat S V^-,\qquad
 b^+=\widehat S b^-+(I-\widehat S)y .
$$
This affine formula avoids multiplying an error in hit time by a further inverse normal speed on every bounce. Compare the use of intercepts and slopes in [7, §7.1].

\newpage

## 13. Uniform error along a matching prefix

For a packing edge $ij$, let $D=y_j-y_i$. The scaled squared-distance gap is
$$
 G=\frac{|X_j-X_i|^2-1}{2\sigma}
   =h\cdot y+\frac{\sigma}{2}|D|^2.
$$
At a real hit $\widehat h\cdot y=\sigma |D|^2/2$ and $|\widehat h-h|=O(\sigma\sqrt n)$. Consequently
$$
 \|\widehat S-S\|=O(\sigma\sqrt n),\qquad
 |(I-\widehat S)y|=O(\sigma n).
$$
Both flight vectors have norm $O(\sqrt n)$ throughout. Comparing §12 with the cone update, each hit adds at most $O(n\sigma)$ to the sum of the two vector errors, since the ideal update is orthogonal. This holds whenever the labels so far match, allowing any order within each tied group. The comparison inside a group uses the reference line after applying just the corresponding subset of reflections at the central clock time.

Thus on every such prefix the errors in the two flight vectors are $O((J+1)n\sigma)$. On its current free line the actual $G$ and its derivative differ from the linear reference gap and slope by at most
$$
 E=2^{-30n}
$$
for large $n$, uniformly even on extrapolating the line anywhere in $[\tau_0,\tau_1]$. Indeed the two quadratic corrections are bounded by $O(n\sigma)$ there, and $J\le 3\cdot2^L$. The bound concerns affine flight data compared by label, not pointwise velocity errors between asynchronous hits.

\newpage

## 14. Why a prefix cannot fail

Put a window of radius $\rho$ around each group time. They are disjoint, since $\rho\ll d$. Outside the windows every reference gap is at least $a_L\rho$ by the quarter estimates. The initial and final endpoint zeros of the leaves are at distance at least $d/2$ from the cut interval. Thus $E\ll a_L\rho$ excludes any hit before the first window or between completed windows.

Suppose the next window is centered at $z$. At $z$ all the partial reference lines of its group have the same position. Every nonmember gap there is at least $a_Ld/4$ by the grid spacing and the quarter estimates. Partial slopes have magnitude $O(\sqrt n)$, so this margin dominates $O(\sqrt n)\rho+E$ throughout the window. No nonmember can enter, even during a partial group.

For a member still to hit, the incoming reference line has gap $a(z-\tau)$ with $a\ge a_L$. Other members use disjoint pairs, so cannot affect that line or its corresponding physical pair. By §13 the actual extrapolated gap has opposite signs at the window endpoints and strictly negative derivative throughout. It therefore has one root in the window. Taking the earliest root among the unhit members is legitimate; ties are excluded on regular data. After the hit the derivative is positive, and remains so until the window ends by convexity and disjointness.

This proves the induction through every window, including the first and last. All $J$ events occur as separate positive-impulse encounters for almost every allowed perturbation. Nothing is required of the subsequent dynamics beyond the standard regularity convention.

\newpage

## 15. Paying for the preparation

Use a uniform velocity ball of radius $10n$, by §2. It contains the entire initial velocity neighborhood by the path bounds in §11. The position neighborhood lies in the initial cube product and satisfies the hard core constraint. If $\kappa_{3n}$ is the unit ball volume, independence of the two draws gives
$$
 p_n\ \ge\
 \frac{\kappa_{3n}\sigma^{6n}}{(4n)^{3n}}
 \left(\frac{\sigma}{10n}\right)^{3n}.
$$
Here we used an **upper** bound on the allowed initial position volume. Using $\kappa_{3n}\ge(2/\sqrt{3n})^{3n}$, the log of the displayed bound is $-450(\log 2)n^2-O(n\log n)$. This proves the lower estimate. The constant is not optimized.

### Scope and checks

The two arguments apply to a dilute initial preparation, then free expansion. They do not predict collision statistics under confinement, or the largest count at a single fixed packing. They concern the full future, although the lower bound uses only a very short physical interval. A fixed observation deadline would require accounting for the speed rescaling.

The accompanying exact calculation checks the clock, including feedback into the slower levels of the construction in the sense of lower frequency. The floating point calculation instead searches every physical pair for the next forward contact, starting with perturbed positions and velocities. These finite checks are independent of the probabilistic upper estimate and do not establish asymptotic stability by themselves.

The unresolved question is whether histories of this size can occupy more than $\exp(-cn^2)$ of phase space for every positive $c$, along a subsequence. A single high count or a positive volume without an asymptotic estimate does not address this.

\newpage

## 16. Sources and relation to earlier work

[1] D. Burago and S. Ivanov, [Examples of exponentially many collisions in a hard ball system](https://arxiv.org/abs/1809.02800v2), §1 pp. 2–3, Lemmas 2.2 and 3.1, §3. [Journal article](https://doi.org/10.1017/etds.2020.54). The phase volume question, cone transfer and contact pattern.

[2] R. Denlinger, [Virial estimates for hard spheres](https://arxiv.org/abs/1605.00607v3), §2 and Lemma 3.2. Measure preservation and the Illner–Pulvirenti comparison.

[3] K. Burdzy, [An improved upper bound on the number of billiard ball collisions](https://arxiv.org/abs/2107.10362v2), Theorem 1.1, [Communications in Mathematical Physics (2022)](https://doi.org/10.1007/s00220-021-04278-6).

[4] A. Shelley, [The number of hard ball collisions in fixed and growing dimension](https://hexagonmath.org/2612.01653v1), preprint (2026), Theorem 1, §§17–18. Maximum counts, triangular construction and remaining deterministic questions.

[5] H. Qiu, [Example of exponentially many collisions of identical hard disks in the plane](https://arxiv.org/pdf/2610.14282v2), Theorem 1, preprint (2026).

[6] D. Serre, [Hard Spheres Dynamics: Weak Vs Strong Collisions](https://doi.org/10.1007/s00205-021-01610-1), [preprint](https://arxiv.org/abs/2002.09157v1), Theorem 1.1. Bounds on cumulative velocity changes.

[7] A. Shelley, [Billiard Ball Computers](https://hexagonmath.org/2612.04254v3), preprint (2026), §7. Related methods of controlling long collision schedules.

[8] D. Duncan, [Hard-ball collisions beyond a single packing](https://doi.org/10.5281/zenodo.24597215) (2026). Finite examples and the distinction between tangent and moving systems.
