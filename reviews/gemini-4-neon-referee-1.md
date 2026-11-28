### Referee Report on `q53.md`

**1. Eigenvalue formula (E): CORRECT.**
In [CL, Thm 4.1], all $2\times 2$ blocks are rotations $R(\cdot)$ or $I_2$, sharing eigenvectors $v_\pm=(1,\pm i)^T$ with eigenvalues $e^{\pm 2\pi i\theta}$, giving $\rho_{k,l}\otimes\mathbb{C}\cong \pi\oplus\bar\pi$ with $PDP^{-1}=D^r$ and $P^d=\omega I$. For $M=D^aP^b$, $g=\gcd(b,d)$, $L=d/g$, the permutation $u\mapsto u+b\pmod d$ has $g$ cycles of length $L$ represented by $u_0=0,\dots,g-1$, with cycle product $(M^L)_{u_0u_0}=\xi^{ak\beta r^{u_0}}\omega^{b/g}$ where $\beta=\sum_{h=0}^{L-1}r^{hb}\equiv\sum_{h=0}^{L-1}r^{hg}\pmod m$ since $\gcd(b/g,L)=1$ and $r^d\equiv 1\pmod m$. The special cases $g=1$ ($\beta\equiv 0$ since $\gcd(r-1,m)=1$) and $g=d$ are exact.

**2. Theorem 1 & dim-17 example: CORRECT.**
Both $\Gamma_i$ satisfy [CL, Lem 2.1–2.2] ($d^2\mid n\implies d\mid n/d$), and the representations are faithful and fixed point free by [CL, Thm 4.1]. Distinct prime-order subgroups $H_1,H_2\le U_m$ satisfy $H_1\cap H_2=1$, so $|K|=d^2$ and $\bigsqcup_j k_jH_1 = K = \bigsqcup_j k'_jH_2$. Under $\varphi(A_1^aB_1^b)=A_2^aB_2^b$, eigenvalue multisets agree for $g=1$ (independent of $k_j,r_i$) and $g=d$ (both give $\{\xi^{as}\omega^{b'}:s\in K\}$ plus conjugates), yielding strong isospectrality by [CL, Prop 4.3], non-isomorphism by [CL, Prop 2.5], and $\dim = 2d^2-1\equiv 1\pmod{16}$. Existence via Dirichlet/CRT (and $t=ds$, $s$ odd) is valid. For the dim-17 example ($d=3,m=91,n=9$): $16\equiv(2,3)$, $9\equiv(2,9)$ mod $(7,13)$ both have order $3$ with $\gcd(r_i-1,91)=1$, $H_1=\{1,16,74\}\neq H_2=\{1,9,81\}$, and $29\equiv(1,3)$ generates $\{1,29,22\}$, a common transversal of $K/H_1$ and $K/H_2$.

**3. Minimality corollary (dim 17): FIXABLE GAP.**
For $D=3,5,7$ prime, the claim "$d=D, t=1$" omits $d=1, t=D$ (cyclic groups / lens spaces), $|\Gamma|\le 2$ (where [CL, Thm 4.1] requires $|\Gamma|\ge 3$), and $\dim 1$ ($D=1$).
*Fix:* Note that volume determines $|\Gamma|$ (ruling out $|\Gamma|\le 2$ and $\dim 1$), and for $d=1$ we have $m=1$ (as $\gcd(r_1-1,m)=1$), so $\Gamma_1\cong\mathbb{Z}/n$; by [CL, Thm 1.7] $\Gamma_2$ also has $d=1,m=1$ and the same $n$, hence $\Gamma_1\cong\Gamma_2$.

**4. Theorem 2, Step 1: CORRECT.**
Since $d\ge 3$, $|\Gamma_i|\ge 3$ and degree $2d$ forces irreducibility; [CL, Thm 1.7 and Rem 4.2] give same $(d,m,n)$ and $k_1=k_2=1$. For $b\not\equiv 0\pmod n$, $\omega$ has exact order $n/d$ (since $\gcd(l,n)=1$); both $g=d$ ($0<b'<n/d$) and $g<d$ (a prime $p\mid d/g$ divides $n/d$ by Lemma 2.2 but not $b'$) force $\omega^{\pm b'}\neq 1$ with order dividing $n$, coprime to $m$, so $\lambda^{Lm}=\omega^{\pm b'm}\neq 1$. Hence $\mathcal{B}_i$ has no poles at $m$-th roots of unity, whereas $\mathcal{A}_i$ has poles only there. Thus $\mathcal{A}_1-\mathcal{A}_2=\mathcal{B}_2-\mathcal{B}_1$ is an entire rational function vanishing at $\infty$, hence $0$.

**5. Theorem 2, Step 2: FIXABLE GAP.**
The pole analysis at $z_0=\xi^{-k}$ is algebraically sound: $kH$ and $-kH$ mod $m$ are disjoint of size $d/\kappa$ ($\kappa=|\ker(H\to U_e)|$), each contributing $a=\varepsilon kh_0$ gives the identical denominator $\prod_{h\in H}(1-\xi^{kh}z)(1-\xi^{-kh}z)$ with pole order $\kappa$ and nonzero leading coefficient $C(k)$ (so no cancellation across the $2d/\kappa$ terms), giving $\kappa_1(e)=\kappa_2(e)$ and $C_1(k)=C_2(k)$. Both injective ($\kappa=1$) and non-injective ($\kappa>1$, where both sides vanish via $h\in\ker\setminus\{1\}$) levels work.
*Fix:* (a) Add the one-line justification that $m$ (hence $e$ and any prime $p\mid e$) is odd, since $r_1\in U_m$ and $\gcd(r_1-1,m)=1$—needed both for $1-\xi^{-2k}\neq 0$ and for $-1\not\equiv 1\pmod p$. (b) Explicitly display equations `(*)` and `(**)` of MO 503314 instead of referencing a local file.

**6. Are Q5.3 / Q5.4 answered? Q5.3: CORRECT; Q5.4: FIXABLE GAP.**
Theorem 1 genuinely answers Q5.3 affirmatively in general, and Theorem 2 settles the irreducible case negatively. For Q5.4, Lemma 2.2 does imply $n=2d\implies d=2^a$, so Theorem 1 lies outside any $n=2d$ construction; however, [CL, Thm 4.4 and Q5.4] are not quoted—if Q5.4 concerns only *irreducible* pairs, Theorem 1 ($t=d\ge 3$) would not refute it. *Fix:* Quote [CL, Q5.4] verbatim to confirm it covers reducible pairs.

**OVERALL: FIXABLE**
