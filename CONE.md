# Regularity from small angles between intense vorticity lines

## 1. Main result

**Theorem.** Let $u$ solve the three-dimensional unforced incompressible Navier–Stokes equations with viscosity one on $\mathbb R^3$ in the Leray–Hopf class, with solenoidal $H^1$ data. Put $w=\operatorname{curl}u$ and $f=|w|$. Suppose that for some $W\ge1$, $\rho>0$, almost everywhere on $0<t<T$ and the indicated pairs,
\[
  |w(x,t)\times w(y,t)|\le 10^{-6} f(x,t) f(y,t)
  \qquad\text{if } f(x,t), f(y,t)>W,\ |x-y|<\rho .                 \tag{1}
\]
Then $u$ is smooth at positive times up to and including $T<\infty$. In particular the original whole-space $H^1$ problem PC965 has an affirmative answer for every $0<\beta<1/2$, including when its alignment hypothesis is imposed only above a fixed vorticity threshold. The numerical constant is chosen for convenience. This includes every spatial modulus tending uniformly to zero on the intense pairs. The axis can vary from time to time with no temporal restriction.

The argument combines the low-magnitude entropy estimate from Titov [2, §1] with the absolute-vorticity-flux idea and the limiting regularity theorem of Lei, Ren and Tian (LRT) [1]. We introduce a supremum over fluxes through **translated, tilted slabs**. A large flux forces its normal to have a definite projection on the intense directions. At any such slab we can change the normal on going to a larger scale with coefficient exactly one. This uses a truncated cone between two oblique planes, without having to propagate any chosen direction in time.

Work up to a possible first breakdown time $T_*\le T$. Let $0<t_0<T'<T_*$, with $t_0$ fixed. All bounds are uniform in $T'$ unless specified. On this smooth interval (1) holds at every indicated pair by continuity. The initial strong solution is unique among Leray–Hopf solutions on its lifespan. We will obtain local scale-invariant energy and pressure bounds up to $T_*$, then apply LRT to the limit of a blow-up sequence.

For any fixed $H<\infty$ define
\[
 M(t)=\|f(t)\|_2,\qquad Z_H(t)=\|\mathbf 1_{f\le H}\nabla w(t)\|_2.
\]
We have
\[
 \sup_{t\le T'}\int (\sqrt{1+f^2}-1)
       +\int_0^{T'}(M^2+Z_H^2)\,dt\le C_H .                         \tag{2}
\]
Indeed the Hessian of $\sqrt{1+|w|^2}-1$ is bounded below by $(1+H^2)^{-3/2}$ times the identity on $f\le H$. The gradient has size at most one, hence the stretching cost is at most $\int f|\nabla u|\le M^2$. Energy bounds $\int M^2$. The entropy is at most $f^2/2$ and transport integrates to zero by spatial cutoff on compact strong intervals. Pass to initial time by $H^1$ continuity. In particular $\int_{B_1(x)}f$ is bounded for all centers and times.

## 2. The slab functional

Choose $\chi\in C_c^\infty(\mathbb R^2)$ radial, between zero and one, equal to one on the unit disc and supported in the disc of radius two. Choose $\psi\in C_c^\infty((1/2,1))$ nonnegative, with integral one, $\psi\le4$ and $\psi\ge1$ on $[5/8,7/8]$. We apply $\chi$ in any Euclidean two-plane. For a unit vector $e$ put $P_e=I-e\otimes e$ and write
\[
 \phi_{e,r}(Y)=\chi(P_eY/r)\psi(e\cdot Y/r),\qquad
 J_e(x,r,t)=\frac1r\int \phi_{e,r}(y-x)\,\Psi(w(y,t)\cdot e)\,dy ,
\]
where $\Psi$ is the convolution of $|\cdot|$ with an even smooth probability supported in $(-W,W)$. Thus $|q|\le\Psi(q)\le|q|+W$, $\Psi(q)=|q|$ outside $[-W,W]$, $|\Psi'|\le1$, and $0\le\Psi''\le C/W$.

For $\eta=1/100$ or $0$, set
\[
 A_\eta=\max\{1,\ \sup r^\eta J_e(x,r,t)\},                         \tag{3}
\]
where $x,e$ are unrestricted, $0<r\le1$ and $t_0\le t\le T'$. These suprema are finite at each fixed $T'$ by smoothness. Let $A=A_\eta$. Whenever $r\le1/32$, we have
\[
 \int_{B_{3r}(x)} f(t)\le 96 A r^{1-\eta}.                         \tag{4}
\]
Indeed apply the three coordinate tests at radius $32r$ and centers $x-24r e_j$. Each weight is at least one on $B_{3r}(x)$. This also gives $\int_{B_s}f\le C A s^{1-\eta}$ for all $s\le1$, using (2) at radii bounded below.

If
\[
             J_e(x,r,t)\ge \tfrac14 A r^{-\eta},                   \tag{5}
\]
then, for small enough $r$ independent of $T'$, throughout $B_{12r}(x)$ there holds
\[
       f>W\quad\Longrightarrow\quad |w\cdot e|\ge c f,\qquad
                           c=1/4096 .                              \tag{6}
\]
In fact $\phi_{e,r}$ is supported in $B_{3r}$ and bounded by four. Low points and smoothing cost at most $CWr^2$ in $J_e$, which we take below $1/16$. Thus (4) shows that some intense direction has projection strictly above $1/3072$ in absolute value, since $4\cdot96/3072=1/8<1/4-1/16$. Call that unit direction $a$, with sign chosen so $a\cdot e>0$. For $24r<\rho$ each intense direction in $B_{12r}$ is within $2\cdot10^{-6}$ of $\pm a$ by (1). This proves (6) and determines the same sign choice using the projection onto $e$.

Throughout the proof use $H=W/c$. All constants are allowed to depend on $W$ and on the fixed geometry. In particular (2) applies with this value of $H$.

## 3. Changing normal without loss

At a time $s$ satisfying (5), let $q=w\cdot e$ and $F=\Psi'(q)w$. On $B_{12r}$,
\[
 \begin{split}
 F\cdot e&\ge0,\qquad 0\le\Psi(q)-F\cdot e\le C W,\\
 |\operatorname{div}F|&\le C\mathbf 1_{f\le H}|\nabla w| .
 \end{split}                                                       \tag{7}
\]
The second line follows from $\operatorname{div}w=0$, (6) and the support of $\Psi''$. At every intense point,
\[
                 F\cdot a\ge0,\qquad |P_a F|\le(F\cdot a)/4 .      \tag{8}
\]
This follows from the preceding sign choice and convexity of $\Psi$. We claim that
\[
            J_e(x,r,s)\le J_a(x,8r,s)+C r^{3/2} Z_H(s)+C W r^2 .   \tag{9}
\]

Translate $x$ to zero. Put $R=8r$, $z=Y\cdot a$. For any $b\in[r/2,r]$ and $d\in[R/2,R]$ integrate $\operatorname{div}F$ over
\[
  \mathcal D=\{e\cdot Y>b,\ -4r<z<d,\ |P_aY|<4r+z/4\}.
\]
This domain lies inside $B_{12r}$. Its face on $e\cdot Y=b$ contains the full support of $\chi(P_eY/r)$ in that plane, since $|Y|\le\sqrt5 r$ there on the support. Its outward normal is $-e$. The upper face lies on $z=d$ and has transverse radius at most $6r<R$. At intense points the outward flux on the bottom is nonpositive by (8). On the curved side the outward normal is proportional to $P_aY/|P_aY|-a/4$, so the same is true. Other points on these two faces cost at most $C W r^2$ in total. The divergence theorem, (7) and the bound $\operatorname{vol}(\mathcal D)\le C r^3$ give
\[
 \int_{e\cdot Y=b}\chi(P_eY/r)\Psi(q)\,dS
 \le\int_{z=d}\chi(P_aY/R)\Psi(w\cdot a)\,dS
                   + C r^{3/2}Z_H(s)+CWr^2 .
\]
Here we discarded the additional incoming flux on the first plane using $F\cdot e\ge0$. On the upper face we used $F\cdot a\le\Psi(w\cdot a)$ and enlarged to the full weighted plane. The domain is convex and the face decomposition is valid up to surface-null edges. Averaging independently in $b,d$ with probability densities $\psi(b/r)/r,\psi(d/R)/R$ proves (9).

## 4. Fixed-normal time estimate and a first power bound

Fix $x,r,e$ throughout each time comparison. On times satisfying (5), write $u_e=u\cdot e$. The scalar vorticity equation gives
\[
 (\partial_t-\Delta)\Psi(q)=
 -\operatorname{div}(u\Psi(q)-u_e\Psi'(q)w)
 -\Psi''(q)\big(|\nabla q|^2+u_e w\cdot\nabla q\big).
\]
By (6) and completing the square the final term is at most $C_W|u|^2$ on the support of the cutoff. Consequently for
$J^\sharp=\max\{J_e,A r^{-\eta}/4\}$, whenever $s\le t$,
\[
 J^\sharp(x,r,t)-J^\sharp(x,r,s)\le C_W
 \int_s^t\!\int_{B_{3r}(x)}
 \left(\frac{f+W}{r^3}+\frac{|u|(f+W)}{r^2}
                         +\frac{|u|^2}{r}\right).                 \tag{10}
\]
The threshold for the maximum is constant once $T'$ is fixed. Almost everywhere below it or on the threshold the derivative of $J^\sharp$ is zero. This avoids differentiating any choice of a normal.

Take $\eta=1/100$ in (3). For any $I\subset[t_0,T']$ of length at most $\tau=r^{3+3\eta/2}$ we have
\[
              \int_I\int_{B_{3r}(x)} |u|^2\le C_\eta A^2 \tau r^{1-3\eta}.
                                                                         \tag{11}
\]
Indeed split the Biot–Savart integral at kernel distance $\delta=r^2$. The shorter part costs at most $C\delta^2\int_I M^2\le C r^4$ in squared norm by Young's inequality. For sources in $B_{6r}(x)$ and distances at least $\delta$, the squared spatial $L^2$ norm at fixed time is at most
\[
 C\int_{B_{6r}(x)} f(y)\,dy\ \sup_{y\in B_{6r}(x)}
       \int_{B_{6r}(x)}\frac{f(z)}{\max(\delta,|z-y|)}\,dz
 \le C_\eta A^2 r^{1-\eta}\delta^{-\eta}.
\]
The integral of the product of two truncated $|\cdot|^{-2}$ kernels is bounded by $C/\delta$ by Cauchy–Schwarz and by $C/|z-y|$ by the untruncated convolution. The last bound follows from dyadic shells starting at $\delta$ and (4). The more distant part up to distance one has pointwise bound $C A r^{-1-\eta}$ by (4). For the remaining part take a smooth spatial cutoff in the source vanishing on $B_{1/2}(x)$ and equal to one outside $B_1(x)$, and integrate by parts using $w=\operatorname{curl}u$. The differentiated far kernel has bounded $L^2$ norm, giving $C\|u\|_2$ pointwise. These bounds prove (11).

For $s,t\in I$ the three terms of (10) are therefore bounded respectively by
\[
 C A\tau r^{-2-\eta},\qquad
 C A r^{-2}(\tau r^{1-3\eta})^{1/2},\qquad C\tau/r .
\]
For the middle term use Cauchy–Schwarz in space and time with (2) and (11), and for the last use global energy. The total is at most $C A r^{-3\eta/4}$. When $t\ge t_0+\tau$ take $I=[t-\tau,t]$ and choose $s\in I$ with $Z_H(s)\le C\tau^{-1/2}$ by (2). If (5) holds at $s$, apply (9). Otherwise $J^\sharp(s)$ equals the threshold. Thus
\[
 r^\eta J_e(x,r,t)
     \le \max\{A/4,\ 8^{-\eta} A\}+C A r^{\eta/4} .                \tag{12}
\]
Here $r^{3/2}\tau^{-1/2}=r^{-3\eta/4}$. If $t<t_0+\tau$, use (10) from $t_0$ with $J_e(x,r,t_0)\le C(t_0) r^2$. For small enough $r$, (12) and this early-time bound have a uniform upper bound $\theta A$ with $\theta<1$. Radii bounded below have $J_e$ uniformly bounded by (2). Taking suprema proves
\[
  \sup_{t_0\le t\le T',\,x}\int_{B_r(x)} f(t)\le C r^{1-\eta}
                 \qquad(0<r\le1,\ \eta=1/100).                   \tag{13}
\]

## 5. Local energy with a small power loss

We show that (13) with $\eta=1/100$ or $0$ implies
\[
 \begin{split}
 \sup_{t_0\le t\le T',\,x}\int_{B_r(x)} |u(t)|^2 &\le C r^{1-9\eta},\\
 \int_{Q_r(x,t)} |\nabla u|^2 &\le C r^{1-9\eta},\\
 \int_{Q_r(x,t)} (|u|^3+|p|^{3/2}) &\le C r^{2-9\eta} .
 \end{split}                                                       \tag{14}
\]
Here $Q_r(x,t)=B_r(x)\times[\max(t_0,t-r^2),t]$, $t_0\le t\le T'$, $0<r\le1$, and the pressure is fixed by the whole-space Riesz transform formula.

First at every time, with $q=9/5$, Biot–Savart gives
\[
                \|u\|_{L^q(B_r(x))}\le C r^{3/q-1-\eta}.           \tag{15}
\]
The far part from kernel distances above $r$ is bounded by $C r^{-1-\eta}$ pointwise as before. For any dyadic annulus of kernel distances $\ell/2$ to $\ell$ with $\ell\le r$, the $L^\infty$ bound is $C\ell^{-1-\eta}$ and the $L^1(B_r(x))$ bound is $C\ell r^{1-\eta}$ by Fubini and (13). Interpolation and summation give (15) since $2/q-1-\eta(1-1/q)>0$. For $r$ bounded below the same argument uses the entropy bound on finitely many unit balls and the smooth far cutoff.

For $0<h<1/16$ define
\[
 X=1+\sup_{x,t,\ h\le R\le1}\frac1R
   \left(\int_{B_R(x)}|u(t)|^2+\int_{Q_R(x,t)}|\nabla u|^2\right).
\]
It is finite by energy for each $h$. Interpolating (15) with spatial $L^6$ and using the scaled Sobolev inequality on a ball gives
\[
 \begin{split}
 \int_{Q_R}|u|^3
 &\le \sup_t\|u\|_{L^q(B_R)}^{9/7}
        \left(\int_{I_R}\|u\|_{L^6(B_R)}^2\right)^{6/7}
        |I_R|^{1/7}\\
 &\le C R^{2} h^{-9\eta/7} X^{6/7},\qquad h\le R\le1 .
 \end{split}           \tag{16}
\]
Here $I_R$ is the time interval of $Q_R$. The integrated squared $L^6$ norm is at most $C RX$, including the $R^{-2}$ lower-order Sobolev term. The bound in (16) also holds for $1\le R\le 8$ by global energy and Sobolev interpolation, with constants allowed to depend on $T$.

The same bound holds for $\int_{Q_R}|p|^{3/2}$. Sources inside $B_{2R}$ use the $L^{3/2}$ Calderón–Zygmund bound at each time. For a shell $s<|y-x|\le 2s$ with $s=2R,4R,\ldots$ and $s\le2$, the pressure term $p_s$ is bounded on $B_R$ by $Cs^{-3}\int_{B_{2s}(x)}|u|^2$. Thus
\[
   \int_{Q_R}|p_s|^{3/2}
     \le C R^3 s^{-3}\int_{Q_{2s}} |u|^3
     \le C R^2(R/s) h^{-9\eta/7} X^{6/7} .
\]
Sum the norms by the triangle inequality, using geometric decay, and bound the remaining distant term pointwise by $C\|u\|_2^2$.

For $h\le R\le 1/4$ test local energy with a cutoff equal to one in $Q_R$ supported spatially in $B_{2R}$ and vanishing before $t-4R^2$. Derivatives in time and of order two in space cost $C/R^2$ and first spatial derivatives cost $C/R$. When the initial slice $t_0$ is encountered its cost after dividing by $R$ is at most $C R^2\|u(t_0)\|_\infty^2$. We get
\[
 \begin{split}
 \frac1R\left(\int_{B_R}|u(t)|^2+\int_{Q_R}|\nabla u|^2\right)
 &\le C+C R^{-3}\int_{Q_{2R}}|u|^2
              +C R^{-2}\int_{Q_{2R}}(|u|^3+|p|^{3/2})\\
 &\le C+C h^{-9\eta/7}X^{6/7}.
 \end{split}
\]
We used Hölder for the quadratic term. Larger radii are bounded directly by energy. Hence $X\le C h^{-9\eta}$. Taking $h=r$ for small radii in this and (16) gives (14).

## 6. Critical mass and regularity

Now take $\eta=0$ in (3), (5) and (10). We use (14) from the first pass with $\nu=1/100$ as the exponent of the loss. Write $S=A_0$. On an interval of length at most $\tau=r^{5/2}$, ending at $t$, the right side of (10) is at most
\[
 C\left(\tau r^{-2-\nu}
     +r^{-2}(\tau r^{1-9\nu})^{1/2}(r^{1-9\nu})^{1/2}
     +\tau/r\right)
 \le C r^\alpha,\qquad \alpha=\tfrac14-9\nu>0 .                  \tag{17}
\]
The middle term uses the local velocity bound integrated over that interval and the local dissipation on $Q_{3r}(x,t)$, which contains it spatially and temporally. The additive $W$ in (10) is harmless. All constants in (17) are independent of $S$ because (13) has already been proved uniformly.

If $t\ge t_0+\tau$, choose $s\in[t-\tau,t]$ with $Z_H(s)\le C\tau^{-1/2}$. When $J_e(x,r,s)\ge S/4$, (9) and (17) imply
\[
              J_e(x,r,t)\le J_a(x,8r,s)+C r^\alpha,               \tag{18}
\]
since $r^{3/2}\tau^{-1/2}=r^{1/4}$. Otherwise $J_e(x,r,t)\le S/4+C r^\alpha$. If $t<t_0+\tau$, (10) from $t_0$ gives $J_e(x,r,t)\le S/4+C r^\alpha$ as well, after decreasing the fixed small-radius cutoff.

Iterate (18) until a threshold or initial-time alternative occurs or the radius reaches a fixed positive cutoff, where (2) bounds the flux by $C$. The sum of the errors is bounded by a geometric series, independently of the starting radius, the changing normal and the decreasing sequence of times. Consequently $J_e\le S/4+C$ for every test, giving $S\le C$ by (3). By (4) and (14) with zero loss we have proved
\[
  \int_{B_r(x)} f(t)\le C r,\qquad
 \frac1r\int_{B_r(x)} |u(t)|^2+
 \frac1r\int_{Q_r(x,t)}|\nabla u|^2+
 \frac1{r^2}\int_{Q_r(x,t)}(|u|^3+|p|^{3/2})\le C .                \tag{19}
\]

Suppose $T_*$ is a finite first breakdown time. A singular point $(x_*,T_*)$ must exist. Indeed global energy and Sobolev interpolation give $u\in L^3_{t,x}$ up to $T_*$ and the pressure formula gives $p\in L^{3/2}_{t,x}$. The tails of these integrals on fixed-radius backward cylinders outside a sufficiently large ball give a uniform velocity bound there near $T_*$ by interior epsilon regularity. If every remaining point of the terminal slice were regular, a finite covering would bound the velocity uniformly near $T_*$. The ordinary $H^1$ energy estimate with this $L^\infty_x$ bound would give continuation.

The solution on backward cylinders at $(x_*,T_*)$ is suitable, since it is smooth before the terminal time, has finite local energy and pressure norms and obeys the local energy identity there. Taking $T'\uparrow T_*$ in (19) gives the uniform Type I bounds in LRT, Definition 2.2, on every sufficiently small such cylinder and its subcylinders. Apply the compactness and persistence argument of LRT §3 around (3.18). For any sequence $r_k\downarrow0$ a subsequence of
\[
 u_k(y,s)=r_k u(x_*+r_k y,T_*+r_k^2 s),\qquad
 p_k(y,s)=r_k^2 p(x_*+r_k y,T_*+r_k^2 s)
\]
converges locally on backward cylinders, strongly in $L^3$ for velocity and weakly in $L^{3/2}$ for pressure, to an ancient suitable solution singular at the origin. As used in LRT at (3.18), the vorticities converge locally uniformly at regular points of this limit. These compactness and persistence statements depend only on the uniform bounds at this stage.

For any two regular points $(x,s),(y,s)$ in the unit backward cylinder with nonzero limiting vorticities, the corresponding rescaled magnitudes eventually exceed $r_k^2 W$ and $r_k|x-y|<\rho$. Thus (1) passes to this pair. The limiting sine is at most $10^{-6}$, strictly less than $1-\delta$ with $\delta=(1-10^{-6})/2$. LRT Corollary 1.6 gives regularity at the origin, a contradiction. This proves the theorem and in particular $\operatorname{curl}u\in L^\infty(0,T;L^2)$.

## 7. Relation to PC965

For any $\beta>0$, a bound by $K|x-y|^\beta$ for the sine when both magnitudes exceed a fixed threshold implies (1) on a sufficiently small fixed range. This answers the sub-half-exponent question affirmatively for every such exponent. The same reasoning works for an arbitrary uniform modulus vanishing at the origin. Only the absolute angle of two lines is involved, allowing antiparallel vorticity.

There are two distinct precedents. For all nonzero pairs, even without a rate of angular decay, the local regularity statement already follows from LRT Corollary 1.6. Immediately after that result the authors explain the restriction to nonzero vorticity throughout. Their Theorem 1.1 allows a magnitude threshold for directions controlled by a single space-time axis. The issue here is a condition only on intense pairs in each time slice. Titov's earlier PC965 contribution [2] handles intense pairs with a modulus $[r\log(e/r)]^{1/3}$ and supplies the low-magnitude estimate used in (2). The community review [5] also gives an iterated logarithm refinement. The present proof obtains (19) from (1) and uses LRT on the rescaled limit where the threshold has gone to zero. The constant in (1) is sufficient and no claim is made about its optimal value.


## References

[1] Zhen Lei, Xiao Ren and Gang Tian. [A geometric characterization of potential Navier–Stokes singularities](https://arxiv.org/abs/2501.08976v1). arXiv:2501.08976v1, 15 January 2025. See Theorem 1.1, Corollary 1.6, Definition 2.2 and the passage containing (3.18).

[2] Denis Titov. [Coherence of intense vorticity with a logarithmic loss at one third](https://github.com/DTitovAI/physics-commons-research/blob/0ff6629e16bc90a410290850f4801d78d2a22466/pc-965-intense-vorticity/proof.md). Physics Commons [PC965, issue 665](https://github.com/OpenRSI-Foundation/physics-commons/issues/665), 13 December 2026. See §1.

[3] Wojciech Rusin and Vladimír Šverák. Minimal initial data for potential Navier–Stokes singularities. Journal of Functional Analysis 260 (2011), 879–891. The persistence step in [1] uses Lemma 2.1.

[4] Gregory Seregin and Vladimir Šverák. Regularity criteria for Navier–Stokes solutions. In Handbook of Mathematical Analysis in Mechanics of Viscous Fluids, Springer, Cham, 2018. The compactness step in [1] uses Proposition 2.

[5] Xinglang Zhang and Zhiqing Cui. [Community review of solution 665](https://github.com/OpenRSI-Foundation/physics-commons/issues/2757). Physics Commons, 18 December 2026.
