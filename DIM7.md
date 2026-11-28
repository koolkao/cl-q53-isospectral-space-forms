# Dimension 7: the fundamental group of Type I is audible

Notation and references as in q53.md ([CL] = Colantonio–Lauret arXiv:2602.12939 v2). ξ_e = e^{2πi/e}.

**Theorem 3.** Let M_1, M_2 be isospectral 7-dimensional spherical space forms, with π_1(M_1) of Type I. Then
π_1(M_1) ≅ π_1(M_2). (This settles the Type I part of the "dim 7: Unknown" entry in [CL, Question 5.1]; groups of the
other Wolf types in dimension 7 are not treated.)

*Reduction.* By [CL, Thm 1.7], π_1(M_2) ≅ Γ_d(m, n, r_2) and π_1(M_1) ≅ Γ_d(m, n, r_1) with the same d, m, n, and
gcd(r_1^c − 1, m) = gcd(r_2^c − 1, m) for every c | d. Every fixed point free representation is a sum of t
representations ρ_{k,l} of dimension 2d [CL, Thm 4.1], so 2dt = 8.
- d = 1: then m = 1 (gcd(r − 1, m) = 1 and r ≡ 1), both groups are cyclic of order n. Isomorphic.
- d = 2: both groups are isomorphic by [CL, Prop 5.2].
- d = 4, t = 1: Proposition 4 below.

**Proposition 4.** Let d = 4 and let S^7/ρ^{(i)}(Γ_4(m,n,r_i)) (i = 1, 2) be isospectral, with ρ^{(i)} irreducible.
Then ⟨r_1⟩ = ⟨r_2⟩ in U_m, so the groups are isomorphic [CL, Prop 2.5].

## Proof of Proposition 4

**(a) Structure of r.** m is odd (r and r − 1 are units). For each prime power p^a ‖ m:
(r − 1)(r + 1)(r² + 1) ≡ 0, r − 1 is a unit, and gcd(r + 1, r² + 1) | 2, so p^a | r + 1 or p^a | r² + 1. Hence
m = m_1 m_2 with gcd(m_1, m_2) = 1, r ≡ −1 (mod m_1), r² ≡ −1 (mod m_2), and m_2 > 1 because ord r = 4. Then
gcd(r² − 1, m) = m_1, since r² − 1 ≡ −2 is a unit mod m_2. By [CL, Thm 1.7], r_1 and r_2 have the same m_1, m_2.
Write x_i ≡ r_i (mod m_2), so x_i² ≡ −1 (mod m_2).
If x_2 ≡ ±x_1 (mod m_2), then r_2 ≡ r_1 or r_2 ≡ r_1³ (mod m) (check: mod m_1 all are −1; mod m_2, r_1³ ≡ −x_1). So it
suffices to prove x_2 ≡ ±x_1 (mod m_2).

**(b) Lens reduction.** By [CL, Rem 4.2] we may take ρ^{(i)} = ρ_{1,l_i}. Step 1 of the proof of Theorem 2 (q53.md)
uses only [CL, Lem 2.2] and holds for every d. It gives equality of the lens parts
  𝒜_i(z) = Σ_{a=1}^{m−1} T_a^{(i)}(z),  T_a^{(i)}(z) = Π_{s ∈ H_i} 1/((1 − ξ_m^{as} z)(1 − ξ_m^{−as} z)),  H_i = ⟨r_i⟩.

**(c) Double poles at levels e | m_2.** Fix e | m_2 with e > 1 and k = (m/e)k_0 with k_0 ∈ U_e, and put z_0 = ξ_m^{−k}.
Reduction mod e is injective on H (r² ≡ −1 ≢ 1 mod e), and H mod e = {1, x, −1, −x} with x = x_i mod e, so
H ≡ −H (mod e). A factor of T_a vanishes at z_0 iff ±as ≡ k (mod m), so the contributing a are a ∈ kH (4 distinct
residues mod m, since kh mod m depends only on h mod e; −kH = kH). For a = kh_0, the multiset
{±as mod m : s ∈ H} equals kH taken twice. Hence every contributing term equals
  T(z) = Π_{c ∈ kH} (1 − ξ_m^{c} z)^{−2} = (1 − ξ_m^{k} z)^{−2} R(z),  R(z) = Π_{c ∈ kH, c ≠ k} (1 − ξ_m^{c} z)^{−2},
and R is holomorphic and nonzero at z_0. The other terms are holomorphic at z_0. Equal polar parts of 𝒜_1 and 𝒜_2
at z_0 give R_1(z_0) = R_2(z_0) and R_1'(z_0) = R_2'(z_0), so z_0 R_1'/R_1 = z_0 R_2'/R_2 at z_0:

  (B_e)  Σ_{c ∈ {x−1, −2, −x−1}} φ_e(k_0 c) is the same for x = x_1 and x = x_2, for every k_0 ∈ U_e,

where φ_e(c) := ξ_e^{c}/(1 − ξ_e^{c}). (Here z_0 R'/R = 2 Σ_{h ≠ 1} ξ_e^{k_0(h−1)}/(1 − ξ_e^{k_0(h−1)}) over
h ∈ H mod e, using ξ_m^{kh} z_0 = ξ_e^{k_0(h−1)}.) The arguments are units mod e: (x − 1)(x + 1) = x² − 1 = −2.

**(d) Characters.** Let χ be an odd primitive character mod e. For c ∈ U_e,
Σ_{k_0 ∈ U_e} χ̄(k_0) φ_e(k_0 c) = χ(c) Φ(χ), with Φ(χ) = Σ_k χ̄(k) φ_e(k). Using φ_e(k) = 1/(1 − ξ_e^k) − 1,
1/(1 − q) = −(1/e) Σ_{j=0}^{e−1} j q^j for q^e = 1, q ≠ 1, and Σ_k χ̄(k) ξ_e^{kj} = χ(j) τ(χ̄) (χ primitive, all j),
we get Φ(χ) = −τ(χ̄) B_{1,χ}, where B_{1,χ} = (1/e) Σ_j j χ(j) ≠ 0 for odd primitive χ (B_{1,χ} = −L(0, χ), and
L(0, χ) ≠ 0 by the functional equation and L(1, χ̄) ≠ 0), and τ(χ̄) ≠ 0. So (B_e) gives
  Σ_{c ∈ {x_1−1, −x_1−1}} χ(c) = Σ_{c ∈ {x_2−1, −x_2−1}} χ(c)  (the term c = −2 cancels).
Define on U_{m_2}: f = δ_{x_1−1} + δ_{−x_1−1} − δ_{x_2−1} − δ_{−x_2−1} (here x_i are taken mod m_2), and let f_e be its
pushforward to U_e. The pushforward of δ_c is δ_{c mod e}, so f_e is the same expression with x_i mod e. Thus
⟨f_e, χ⟩ = 0 for all odd primitive χ mod e, for every e | m_2 with e > 1.
Every odd character χ mod m_2 is induced from an odd primitive χ* modulo its conductor e | m_2 (e > 1), and
⟨f, χ⟩ = ⟨f_e, χ*⟩ = 0. The odd characters span the odd functions on U_{m_2}, so f is even: f(−u) = f(u).

**(e) Conclusion.** Suppose x_2 ≢ ±x_1 (mod m_2). Then f(x_1 − 1) = 1: x_1 − 1 ≢ −x_1 − 1 (2x_1 is a unit), and
x_1 − 1 ≡ x_2 − 1 would force x_2 ≡ x_1, while x_1 − 1 ≡ −x_2 − 1 would force x_2 ≡ −x_1. On the other hand, 1 − x_1
equals neither x_1 − 1 (that would give x_1 ≡ 1, contradicting x_1² ≡ −1) nor −x_1 − 1 (that would give 2 ≡ 0), so
f(1 − x_1) ≤ 0 ≠ f(x_1 − 1). This contradicts evenness. Hence x_2 ≡ ±x_1 (mod m_2), and ⟨r_1⟩ = ⟨r_2⟩. ∎

## Remarks and checks
- Only the lens parts at levels e | m_2 are used. The MO 503314 identity (*) holds for the d = 4 pairs (65; 8, 18)
  and (85; 13, 38) of the MO table, yet these are not isospectral: (*) is the leading-order condition, while (B_e) is
  the next Laurent coefficient at the double poles caused by −1 ∈ H mod e.
- Numerics (num/lensd.py): for d = 4 and every odd m ≤ 6001, no two distinct admissible ⟨r⟩ give isospectral lens
  spaces L(m; 1, r, r², r³) (hash of the Ikeda lens function at 2 random points mod a prime P ≡ 1 mod m). This is
  consistent with Proposition 4, and with [CL, Table 1], which has no d = 4 entry. The extended run to m ≤ 30001
  is in num/lens_d4b.out.

## Referee
- Fable fresh referee (referees/fable-ref2-dim7.md): OVERALL CORRECT. It ran its own mpmath tests of (B_e), 33 pairs
  with equal Thm 1.7 invariants (m < 700), full Ikeda generating functions for (65; 8, 18), (85; 13, 38) and
  (145; 12, 17), and a positive control (d = 8, m = 697). It found one typo, now fixed.
