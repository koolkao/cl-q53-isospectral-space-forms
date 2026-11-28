# Dimension 11, case d = 6 (irreducible): the Type I fundamental group is audible

Notation as in q53.md and dim7.md ([CL] = Colantonio–Lauret arXiv:2602.12939 v2; ζ_e = e^{2πi/e}; U_e = (ℤ/e)^×).
In dimension 11, a Type I fundamental group Γ_d(m,n,r) carries t irreducible summands of dimension 2d with 2dt = 12,
so (d, t) ∈ {(1,6), (2,3), (3,2), (6,1)}. The cases d = 1 and d = 2 are trivial (dim7.md, Theorem 3 reduction). This
note proves the case (6,1). The case (3,2) is open (see the end).

**Proposition 5.** If S^{11}/ρ^{(i)}(Γ_6(m,n,r_i)) (i = 1, 2, ρ^{(i)} irreducible) are isospectral, then
⟨r_1⟩ = ⟨r_2⟩, so the groups are isomorphic.

## Proof

**(a) Structure.** gcd(m, 6) = 1 (d | n and gcd(m,n) = 1). For p^a ‖ m, r mod p^a has order 2, 3 or 6 (not 1,
since r − 1 is a unit), and this order equals the order mod p (the kernel of U_{p^a} → U_p is a p-group, p ∤ 6).
So m = m_2 m_3 m_6 (pairwise coprime) with r ≡ −1 (mod m_2), r of order 3 mod every prime of m_3, and r of order 6
mod every prime of m_6. Then gcd(r² − 1, m) = m_2 and gcd(r³ − 1, m) = m_3, because r² − 1 and r³ − 1 are units
mod the other primes (an element ≢ 1 mod p differs from 1 by a unit). By [CL, Thm 1.7], r_1 and r_2 have the same
m_2, m_3 and m_6. Write r_i ≡ (−1, x_i, y_i) in CRT coordinates for (m_2, m_3, m_6). Here x_i³ ≡ 1, and
y_i³ ≡ −1 with y_i² − y_i + 1 ≡ 0 (mod m_6): mod each p^a, y³ has order 2, so y³ ≡ −1, and y + 1 is a unit.

**(b) Lens reduction.** As in dim7.md (b): we may take ρ^{(i)} = ρ_{1,l_i}, and the lens parts 𝒜_1 = 𝒜_2 agree
(Step 1 of q53.md Theorem 2, valid for every d). For a level e | m with e > 1 and k = (m/e)k_0 with k_0 ∈ U_e,
the poles of 𝒜 at z_0 = ζ_m^{−k} come exactly from the terms a ∈ ±kH.

**(c) Levels e | m_6 ⇒ y_2 ≡ y_1^{±1} (mod m_6).** For e | m_6 with e > 1, H mod e = ⟨y⟩ (y = y_i mod e) is injective
and contains −1 = y³. Exactly as in dim7.md (c), every contributing term equals Π_{c∈kH}(1 − ζ_m^c z)^{−2}, the pole is
double, and equality of the (1 − ζ_m^k z)^{−1} coefficients gives, for all k_0 ∈ U_e,
  Σ_{h ∈ ⟨y⟩∖1} φ_e(k_0(h − 1)) is the same for y_1 and y_2,  where φ_e(c) = ζ_e^c/(1 − ζ_e^c).
Using y² = y − 1, y³ = −1, y⁴ = −y and y⁵ = 1 − y, we get {h − 1 : h ≠ 1} = {y − 1, y − 2, −2, −y − 1, −y}. All of
these are units mod e: y ≢ 2, since 4 − 2 + 1 = 3 is a unit, and y ≢ −1, since 1 + 1 + 1 = 3 is a unit. The odd
primitive characters and the induced-character argument of dim7.md (d) then show that
  f := Σ_{c ∈ A(y_1)} δ_c − Σ_{c ∈ A(y_2)} δ_c,  A(y) = {y − 1, y − 2, −y − 1, −y},
is even on U_{m_6} (the term −2 cancels).
Suppose y_2 ∉ {y_1, 1 − y_1 = y_1^{−1}}.
- f(y_1 − 1) = 1. Among A(y_1), only y_1 − 1 itself equals y_1 − 1: y − 2 ≠ y − 1; −y − 1 = y − 1 needs 2y = 0; and
  −y = y − 1 needs y = 1/2, but 1/4 − 1/2 + 1 = 3/4 is a unit. No element of A(y_2) equals y_1 − 1: y_2 − 1 needs
  y_2 = y_1. y_2 − 2 needs y_2 = y_1 + 1, and then y_2² − y_2 + 1 = 2y_1 is a unit, which is impossible. −y_2 − 1
  needs y_2 = −y_1, and then y_2² − y_2 + 1 = 2y_1 is again a unit, impossible. −y_2 needs y_2 = 1 − y_1, which is
  excluded.
- f(1 − y_1) ≤ 0, unless 1 − y_1 ∈ A(y_1). The equations 1 − y = y − 1, 1 − y = −y − 1 and 1 − y = −y are impossible.
  The equation 1 − y = y − 2 needs 2y ≡ 3 (mod m_6), and then 0 ≡ y² − y + 1 = 7/4, so m_6 | 7, i.e. m_6 = 7, where U_7 is cyclic and
  y_2 ∈ {y_1^{±1}} holds anyway.
So f(1 − y_1) ≠ f(y_1 − 1), contradicting evenness. Hence y_2 ≡ y_1^{±1} (mod m_6).

**(d) Levels e | m_3 ⇒ ⟨x_2⟩ = ⟨x_1⟩ (mod m_3).** For e | m_3 with e > 1, H mod e = ⟨x⟩ has order 3, so the kernel of
H → U_e is {1, r³} (κ = 2), and −1 ∉ ⟨x⟩. For a = εkh_0 (ε = ±1), exactly κ = 2 factors vanish at z_0, all of the
same type. So each of the 6 contributing terms has a double pole with the same leading coefficient R(z_0), where
  R(z_0)^{−1} = [ Π_{h∈⟨x⟩∖1} (1 − ζ_e^{k_0(h−1)}) · Π_{h∈⟨x⟩} (1 − ζ_e^{−k_0(h+1)}) ]².
Equality for i = 1, 2, after taking the absolute square root and then dividing by |1 − ζ_e^{−2k_0}| ≠ 0, is |(**)| of MO 503314 for
(m_3, d = 3, x_1, x_2) at k = (m_3/e)k_0. For k ≡ 0 (mod m_3) both sides vanish. The hypotheses of the MO 503314
theorem hold: ord_{m_3} x_i = 3, gcd(x_i − 1, m_3) = 1 and gcd(m_3, 3) = 1. That theorem uses only the absolute
values in (*) (theorem-full.md, statement). It gives ⟨x_1⟩ = ⟨x_2⟩.

**(e) Reduction to the cross case.** Replacing r_2 by r_2^5 = r_2^{−1} (same subgroup) inverts x_2 and y_2 and keeps
r_2 ≡ −1 (mod m_2). So we may assume x_2 = x_1 =: x. If y_2 = y_1, then r_2 = r_1. If y_2 = y_1^{−1} and m_3 = 1, then
r_2 = r_1^{−1}; if m_6 = 1, then r_2 = r_1. In every one of these cases ⟨r_1⟩ = ⟨r_2⟩. It remains to exclude
m_3 > 1, m_6 > 1, H_1 = ⟨(−1, x, y)⟩, H_2 = ⟨(−1, x, y^{−1})⟩.

**(f) Cross level e = pq.** Choose primes p | m_3 and q | m_6, and put e = pq. H_i mod e = ⟨(x, y_i)⟩ has order 6
(injective), and −1 ∉ H_i mod e. So all poles of 𝒜 at primitive e-th roots are simple (κ = 1), and Step 2 of q53.md applies
(with disjointness of kH and −kH coming from −1 ∉ H mod e rather than from odd order): for every k_0 ∈ U_e,
  Π_{g ∈ G_1∖1} (1 − ζ_e^{k_0(g−1)}) = Π_{g ∈ G_2∖1} (1 − ζ_e^{k_0(g−1)}),  G_i = ±H_i mod e (12 elements).
Take log|·| and apply Σ_{k_0} χ̄(k_0) for an even primitive χ mod e. A factor with g − 1 a non-unit mod e depends only on
k_0 mod e/p or e/q, and is killed. A unit c contributes χ(c)·T(χ) with T(χ) ≠ 0 (MO 503314, Lemma 2(c): T(χ) is, up
to a nonzero factor, τ(χ̄)L(1,χ)). So F := 1_{S_1} − 1_{S_2}, with S_i = {g − 1 : g ∈ G_i∖1, g − 1 ∈ U_e}, satisfies
⟨F, χ⟩ = 0 for every even primitive χ. Then G := F + F∘(−1) is even and orthogonal to every primitive character
χ = χ_pχ_q (χ_p, χ_q ≠ 1). Hence (I − P_p)(I − P_q)G = 0, i.e. G(u, v) = α(u) + β(v) on U_p × U_q.

**Lemma 6.** For primes p ≡ 1 (mod 3) and q ≡ 1 (mod 6), p ≠ q, x of order 3 mod p and y of order 6 mod q, the function
G is not of the form α(u) + β(v).

In coordinates (u, v) ∈ U_p × U_q,
  S_1 = {(x^j − 1, y^j − 1) : j ∈ {1, 2, 4, 5}} ⊎ {(−x^j − 1, −y^j − 1) : j ∈ {0, 1, 2, 4, 5}},
and S_2 is the same with y^j replaced by y^{−j}. (The point g = (x^j, y^j) gives a unit g − 1 iff x^j ≠ 1 and y^j ≠ 1;
the point g = −(x^j, y^j) gives a unit iff y^j ≠ −1, i.e. j ≠ 3.) The u-coordinates lie in
R = {x − 1, x² − 1, −2, −x − 1, −x² − 1}, and the v-coordinates in V = {y^j − 1 : j = 1,2,4,5} ∪ {−y^j − 1 : j ≠ 3},
with |±R| ≤ 10. In fact V = {y − 1, y − 2, −2, −y − 1, −y} has 5 elements
(−y^j − 1 for j = 0, 1, 2, 4, 5 gives −2, −y − 1, −y, y − 1, y − 2), so |±V| ≤ 10.

*Row u = x − 1 of F.* Exactly four points of S_1 ∪ S_2 have u ≡ x − 1. They come from x^j = x (j ≡ 1 mod 3); note
−x^j − 1 = x − 1 would need x^j = −x, impossible since x has odd order. The four points are:
- (x − 1, y − 1) and (x − 1, y⁴ − 1) = (x − 1, −y − 1) from S_1, each with weight +1;
- (x − 1, y^{−1} − 1) = (x − 1, −y) and (x − 1, y^{−4} − 1) = (x − 1, y − 2) from S_2, each with weight −1.
The four v-values y − 1, −y − 1, −y and y − 2 are pairwise distinct mod q. Every coincidence would force 2y ∈ {0, 1, 2},
and y = 1/2 gives y² − y + 1 = 3/4, a unit. So F(x − 1, ·) is nonconstant.
*Row u = x − 1 of F∘(−1)* is F(1 − x, −·). The only ways 1 − x can lie in R:
- 1 − x = −2, i.e. x = 3: this needs p | 13, so p = 13, x = 3;
- 1 − x = −x² − 1, i.e. x = 1/2: this needs p | 7, so p = 7, x = 4.
(The other equalities are impossible: 1 − x = x − 1 needs x = 1; 1 − x = x² − 1 gives x² + x − 2 = 0, which with
x² + x + 1 = 0 forces 3 = 0; 1 − x = −x − 1 forces 2 = 0.) For p = 13, x = 3, the only points with u = −2 are
(−2, −2) from j = 0 in both S_1 and S_2, and these cancel (one checks that x − 1, x² − 1, −x − 1, −x² − 1 ≢ −2 mod 13
for x = 3). So for p ≠ 7, G(x − 1, ·) = F(x − 1, ·) is nonconstant.

*Case p ≥ 13.* Then p − 1 > 10 ≥ |±R|, so some row u_0 carries no support. G(u_0, ·) = 0 forces β to be constant, so
G(x − 1, ·) is constant. This is a contradiction.
*Case p = 7, q ≥ 13.* Then q − 1 > 10 ≥ |±V|, so some column v_0 is empty, α is constant, and every column G(·, v)
is constant. Column v = y − 1 of F: from S_1, (x − 1, y − 1) (j = 1) and (−x − 1, y − 1) (from −y^j − 1 = y − 1,
i.e. y^j = −y = y⁴); from S_2, (x² − 1, y − 1) (y^{−j} = y, j = 5) and (−x² − 1, y − 1) (y^{−j} = y⁴, j = 2), with
weights +1, +1, −1, −1. The u-values are distinct mod 7: for x = 2 they are {1, 4} against {3, 2}, and for x = 4 they
are {3, 2} against {1, 4}. Column y − 1 of F∘(−1) is F(·, 1 − y), and 1 − y ∈ V would need y ∈ {3, 3/2} with
y² − y + 1 ∈ {7, 7/4}, i.e. q = 7 = p. That is excluded. So G(·, y − 1) is nonconstant, a contradiction.
(q = 7 = p is excluded.) Independent computer check, not needed for the proof: for all p, q < 200 and all x, y the
double-centred G is nonzero (num/cross6.py; the referee's exact re-implementation ran to p, q < 260). ∎

So (f) and Lemma 6 contradict the cross case, and Proposition 5 follows. ∎

## Status of dimension 11
- (d, t) = (6, 1): Proposition 5 (audible).
- (d, t) = (3, 2) (reducible, H_1 ≠ H_2 of order 3): OPEN. At a generic pole the residue is a sum of two different
  reciprocal products, 1/P(H ∪ aH) + 1/P(H ∪ a^{−1}H), which the character method does not handle directly.
  Numerics (num/lens11.py): no lens-level coincidence k_1H_1 ⊎ k_2H_1 ~ k'_1H_2 ⊎ k'_2H_2 for any admissible m ≤ 679.
- Numerics for d = 6 (num/lensd.py with the [CL, Thm 1.7] invariants as a filter): no lens-level coincidence for m up
  to the bound in num/lens_d6.out. Without the filter, the search found lens-isospectral pairs at m = 5257 and 5263
  with different gcd(r³ − 1, m), which [CL, Thm 1.7] excludes; this shows the filter is needed.

## Referee
- Fable fresh referee (referees/fable-ref3-dim11-d6.md): OVERALL CORRECT. Its own checks: an exact re-implementation
  of the Lemma 6 test (2400 cases, p, q < 260); for m = 91, r = 30 vs 23, the full Ikeda sums over all 3276 elements
  differ for all 144 choices of (l_1, l_2), with r ↦ r^{−1} as a positive control; lensd.py d = 6 for m ≤ 3200.
  Its cosmetic fixes are applied above (|V| = 5, so q ≥ 13 is covered by the column argument).
