# Referee report: dim7.md (Theorem 3 / Proposition 4)

I found no error. Every step checks by hand, and the numerical tests below agree with it.

**Theorem 3 reduction — CORRECT.**
- [CL, Thm 1.7] says exactly what is quoted: G_2 is Type I with the same d, m, n, and gcd(r_1^c−1, m) = gcd(r_2^c−1, m) for c | d.
- The only (d, t) with 2dt = 8 are (1,4), (2,2), (4,1); [CL, §5] likewise lists only d = 2, 4 for non-cyclic groups.
- d = 1: m = 1 is forced, both groups are cyclic of order n.
- d = 2: [CL, Prop 5.2] applies (r ≡ −1 is forced).
- d = 4: t = 1 on both sides, so both representations are irreducible.
- Cosmetic: [CL, Thm 4.1] assumes |Γ| ≥ 3; orders ≤ 2 are trivial.

**(a) — CORRECT.**
- m is odd, and each p^a ‖ m divides exactly one of r+1, r²+1, since r−1 is a unit and gcd(r+1, r²+1) | 2.
- m_2 > 1 because otherwise ord r = 2, and gcd(r²−1, m) = m_1, so Thm 1.7 with c = 2 gives equal m_1, m_2.
- x_2 ≡ ±x_1 (mod m_2) gives r_2 ∈ {r_1, r_1³} by CRT.

**(b) — CORRECT.**
- Formula (E) in q53.md §0 is valid for every d, including even d; the matrices match [CL, Thm 4.1].
- For b ≢ 0 (mod n): ω^{b'} ≠ 1 in both cases (g = d by range, g < d by [CL, Lem 2.2]). Its order divides n/d and is coprime to m, so λ^m ≠ 1.
- The rational-function argument is sound: the pole sets are disjoint and the difference vanishes at ∞.
- k = 1 by [CL, Rem 4.2]; this is not even needed, since Σ_a is invariant under a ↦ ka.
- Numerics: I built explicit 8×8 matrices for Γ_4(m, n, r) with m ∈ {65, 85, 145} and n ∈ {8, 16, 24}. Relations and fixed-point freeness hold, and min |λ^m − 1| over B-type elements is ≥ 0.26.

**(c) — CORRECT.**
- H → U_e is injective with image {±1, ±x}, so −kH = kH has 4 distinct residues, and each contributing T_a equals Π_{c∈kH}(1 − ξ^c z)^{−2}.
- The pole is exactly double, with polar part 4(1 − ξ^k z)^{−2}R(z), R(z_0) ≠ 0. Equal polar parts give equal R(z_0) and R'(z_0), hence (B_e).
- The arguments x−1, −2, −x−1 are units mod e.
- Numerics (mpmath, 40 digits), m = 65, 85, 195, including m_1 > 1 and e ∈ {5, 13, 17, 65, 85}: 𝒜 − 4T stays bounded as z → z_0, and z_0R'/R matches the (B_e) expression to 1e−39.

**(d) — CORRECT.**
- I re-derived Σ_j j q^j = −e/(1−q), the Gauss-sum separation for primitive χ, and Φ(χ) = −τ(χ̄)B_{1,χ}.
- Both factors are nonzero for odd primitive χ (standard); the χ(−2) term cancels.
- Every odd χ mod m_2 has conductor e > 1 dividing m_2, with χ(u) = χ*(u mod e) on units, so ⟨f, χ⟩ = ⟨f_e, χ*⟩ = 0 and f is even.

**(e) — CORRECT.** f(x_1−1) = 1 and f(1−x_1) ≤ 0 under x_2 ≢ ±x_1, contradicting evenness. There is one typo: "x_1 − 1 ≡ ±x_2 − 1 would force x_2 ≡ x_1" should read "x_1 − 1 ≡ x_2 − 1".

**Numerical consistency.**
- (B_e): for all odd m < 700 there are 33 pairs H_1 ≠ H_2 with equal Thm 1.7 invariants. All have x_2 ≢ ±x_1 mod m_2, and all violate (B_e) for some e, k_0.
- lensd.py, d = 4, odd m ≤ 6001: no hits, reproducing the first remark's claim. I did not check the m ≤ 30001 run.
- Positive control: lensd.py with d = 8, m = 697 does report isospectral lens pairs, so the hash test detects equality.
- Full Ikeda functions for (65; 8, 18), (85; 13, 38), (145; 12, 17) differ by 0.014–0.21 at a test point, while the r ↦ r³ control agrees to 1e−12.

**Scope caveats (not errors).**
- The result rests on [CL, Thm 1.7, Thm 4.1, Lem 2.2, Prop 2.5], which I did not re-prove.
- It covers Type I only, as stated.

OVERALL: CORRECT
