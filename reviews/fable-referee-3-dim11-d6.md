**Referee report on dim11-d6.md (Proposition 5)**

**(a) Structure — CORRECT.** gcd(m,6) = 1, the order of r mod p^a equals its order mod p, and gcd(r²−1,m) = m_2, gcd(r³−1,m) = m_3 all hold. [CL, Thm 1.7] with c = 2, 3 fixes m_2, m_3, m_6. y³ ≡ −1 and y² − y + 1 ≡ 0 (mod m_6) are right.

**(b) Lens reduction — CORRECT.** Step 1 of q53.md nowhere uses the parity of d (ω^{b'} has order > 1 coprime to m), so it applies to d = 6.

**(c) Levels e | m_6 — CORRECT.**
- The double-pole structure holds: −1 = y³ ∈ H mod e, so there are 6 identical contributing terms, and R, R′ agree.
- The set {h−1} = {y−1, y−2, −2, −y−1, −y} is right and all are units.
- The odd-character step is sound: f is supported on units and every odd character has conductor > 1.
- I re-derived every coincidence. f(y_1−1) = 1: the cases y_2 = y_1+1 and y_2 = −y_1 each give y_2²−y_2+1 = 2y_1, a unit.
- 1−y_1 ∈ A(y_1) only if 2y ≡ 3, which forces m_6 | 7 directly. The "power of 7, a = 1" detour is unnecessary but harmless, and m_6 = 7 is cyclic.

**(d) Levels e | m_3 — CORRECT.** The kernel is {1, r³} and −1 ∉ ⟨x⟩ mod e. There are 6 contributing a, each with exactly 2 vanishing factors, and the leading coefficient is the stated square. Its absolute square root divided by |1 − ζ^{−2k_0}| is exactly Φ_{±⟨x⟩}(ζ), i.e. (**) of the MO file §0(d), for every ζ ∈ μ_{m_3}∖{1}. The hypotheses (d = 3 odd, gcd(m_3,3) = 1, order 3, x_i − 1 a unit) hold. I read through the MO proof: only Φ_G, which is defined with absolute values, enters (Lemma 2(a)–(c), §5).

**(e) Reduction — CORRECT.** The remaining pair (−1,x,y) versus (−1,x,y^{−1}) with m_3, m_6 > 1 really does generate different subgroups, so it must be excluded.

**(f) Cross level — CORRECT.** H_i mod pq is injective and −1 ∉ H_i since x^j ≢ −1, so κ = 1 and the 12-factor product identity follows. "Verbatim" is slightly loose, because q53 justified disjointness by odd order, but the needed fact is stated here. Non-unit factors are killed, T(χ) ≠ 0, and G = F + F∘(−1) is orthogonal to all primitive characters, giving G = α(u) + β(v).

**Lemma 6 — CORRECT.**
- S_1, S_2, R and the four points of row x−1 are verified, with pairwise distinct v-values.
- 1−x ∈ R only for (p,x) = (13,3) or (7,4). At (13,3) the row u = −2 of F cancels.
- The column y−1 for p = 7 and the condition 1−y ∈ V ⇒ q = 7 are verified.
- The counts |±R| ≤ 10 and |±V| ≤ 18 are valid.
- Optional simplification: V has only 5 distinct elements, {y−1, y−2, −y−1, −y, −2}, so |±V| ≤ 10. The column argument then already covers q ∈ {13, 19}, and the computer check becomes redundant. My exact run found a maximum of 10.

**Numerics (my own scripts, plus the supplied ones)**
- **cross6.py:** the criterion is correctly implemented (multiset S_i, symmetrisation, double-centring). It returns 0 undistinguished cases for p, q < 200.
- **Independent re-implementation:** exact rationals, with G built from actual CRT generators mod pq. 2400 cases (p, q < 260), 0 additive.
- **m = 91, r_1 = 30, r_2 = 23:** the invariants gcd(r^c−1, m) are equal, (1,1,7,91).
  - The lens functions differ, e.g. at z = 0.7: 1920.6 versus 571.6.
  - The full Ikeda sums over all 3276 elements (n = 36, explicit 6×6 monomial matrices) differ by at least 77.7 over all 12×12 choices of (l_1, l_2), at z = 0.3+0.4i.
  - Positive control r_1 → r_1^{−1}: difference 1e−13.
  - The level-91 product identity fails; the log-moduli differ by up to 10.3.
- **lensd.py, d = 6, odd m ≤ 3200:** no lens-isospectral pair with equal Thm 1.7 invariants.

**Cosmetic points**
- (c): replace "power of 7" by "m_6 | 7".
- (d): say the division by |1 − ζ^{−2k_0}| comes after taking the square root.
- Lemma 6: note |V| = 5.

OVERALL: CORRECT
