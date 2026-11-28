# Colantonio–Lauret Question 5.3: isospectral spherical space forms of dimension ≡ 1 (mod 4)

Reference: M. Colantonio, E. A. Lauret, *The fundamental group of a spherical space form is not audible*,
arXiv:2602.12939 v2 (13 Aug 2026), cited below as [CL]. Notation as there: Γ_d(m,n,r) = ⟨A, B | A^m = B^n = 1,
BAB^{-1} = A^r⟩ with gcd((r−1)n, m) = 1, r^n ≡ 1 (mod m), d = ord_m(r); ρ_{k,l} (gcd(k,m) = 1 = gcd(l,n)) the
real 2d-dimensional representations of [CL, Thm 4.1] = [Wolf, Thm 5.5.10]; ξ = e^{2πi/m}.

> **Question 5.3 [CL].** Are there isospectral spherical space forms of dimension ≡ 1 (mod 4) with non-isomorphic
> fundamental groups? (Such groups are of Type I with d odd.)

> **Question 5.4 [CL].** Does Theorem 4.4 explain all pairs of isospectral spherical space forms with non-isomorphic
> fundamental groups?

**Answer.** Yes in general (Theorem 1; smallest dimension 17), but **no** when the representations are irreducible
(Theorem 2, every odd d; Ikeda [Ik80b, Thm 3.1] = [Ik83, Thm 2, p. 443] did odd prime d). Theorem 1 also answers [CL, Question 5.4]
("Does Theorem 4.4 explain all pairs?") in the negative: Theorem 4.4 needs n = 2d (so d is a power of 2), while here
d is an odd prime and n = d².

## 0. Eigenvalues of ρ_{k,l}(A^a B^b)

Write θ = 1/(n/d) and ω = e^{2πi l θ}. All 2×2 blocks of ρ_{k,l}(A) and ρ_{k,l}(B) are rotations R(·) or I, and
all rotations share the eigenvectors v_± (R(φ) v_± = e^{±2πiφ} v_±). Hence ρ_{k,l} ⊗ ℂ = π ⊕ π̄ with
  π(A) = D := diag(ξ^{k r^u})_{u=0}^{d−1},  π(B) = P := the monomial matrix with P_{u,u+1} = 1 (0 ≤ u ≤ d−2),
  P_{d−1,0} = ω, all other entries 0
(up to replacing ω by ω̄ and ξ by ξ̄ simultaneously, which swaps π and π̄ and changes nothing below).
So Eig ρ_{k,l}(γ) = Eig π(γ) ∪ conj(Eig π(γ)).

Facts: P^d = ω I; P D P^{−1} = D^r (P shifts the diagonal by one: r^{u+1} = r·r^u).
For 0 ≤ b < n let g = gcd(b, d), L = d/g. M := D^a P^b is monomial with permutation u ↦ u + b (mod d), which has
g cycles {u ≡ u_0 (mod g)} of length L. For a monomial matrix the characteristic polynomial is the product over the
cycles C of (z^{|C|} − (product of the entries along C)), and the product along the cycle through u_0 is
(M^L)_{u_0 u_0}. Using P D = D^r P: M^L = D^{a β} P^{bL} with β = Σ_{h=0}^{L−1} r^{hb} ≡ Σ_{h=0}^{L−1} r^{hg}
(mod m) (as h runs over 0..L−1, hb runs over the multiples of g mod d, and r^d ≡ 1), and P^{bL} = P^{d·(b/g)} =
ω^{b/g} I. Therefore

  (E)  det(z − π(A^a B^b)) = Π_{u_0=0}^{g−1} ( z^L − ξ^{a k β r^{u_0}} ω^{b/g} ).

(This is Ikeda's formula [Ik83, (3.9), p. 443], stated there for k = 1, checked against the original in v0.5.1;
the derivation above is self-contained. Superseded by CONSOLIDATED.md.) Two special cases:
- g = 1: β = Σ_{h=0}^{d−1} r^h ≡ 0 (mod m), since (r − 1)β = r^d − 1 ≡ 0 and r − 1 is a unit mod m.
  So det(z − π(A^aB^b)) = z^d − ω^b, **independent of a, k and r**.
- g = d (b = d b'): π(A^aB^b) = diag(ξ^{a k r^u} ω^{b'})_u.

## 1. Theorem 1 (positive answer)

**Theorem 1.** Let d be an odd prime, m odd with gcd(m, d) = 1, and r_1, r_2 integers of multiplicative order d mod
m with gcd(r_i − 1, m) = 1 and H_1 := ⟨r_1⟩ ≠ H_2 := ⟨r_2⟩ in U_m = (ℤ/m)^×. Let n be a multiple of d² with
gcd(n, m) = 1 (e.g. n = d²). Put K = H_1H_2 (order d², as H_1 ∩ H_2 = 1), choose transversals k_1, …, k_d of K/H_1
and k'_1, …, k'_d of K/H_2, and fix l with gcd(l, n) = 1. Then

  M_1 = S^{2d²−1} / (⊕_{j=1}^d ρ^{(1)}_{k_j, l})(Γ_d(m,n,r_1)),  M_2 = S^{2d²−1} / (⊕_{j=1}^d ρ^{(2)}_{k'_j, l})(Γ_d(m,n,r_2))

are strongly isospectral spherical space forms of dimension 2d² − 1 ≡ 1 (mod 4) whose fundamental groups are not
isomorphic.

*Proof.* (i) Both Γ_i are fixed point free Type I groups: gcd((r_i − 1)n, m) = 1, r_i^n ≡ 1 as d | n, and n/d is
divisible by d (Lemma 2.1, Lemma 2.2 of [CL]); sums of ρ_{k,l} are fixed point free [CL, Thm 4.1]. (Direct check:
in case g = 1 an eigenvalue 1 would need ω^b = 1, i.e. (n/d) | b, impossible as d | n/d and d ∤ b; in case g = d,
ξ^{aks}ω^{b'} = 1 needs ξ^{aks} = ω^{b'} = 1 (coprime orders m and n/d), i.e. b ≡ 0 mod n and a ≡ 0 mod m.)

(ii) Almost conjugacy. Let φ: Γ_1 → Γ_2, A_1^aB_1^b ↦ A_2^aB_2^b (0 ≤ a < m, 0 ≤ b < n), a bijection [CL, Rem 2.3].
Since d is prime, g = gcd(b, d) ∈ {1, d}.
- g = 1: by (E) every one of the d summands on either side contributes the roots of z^d − ω^b and their conjugates,
  independently of r_i and k_j. Same multiset.
- g = d, b = d b': the π-eigenvalues on side i are {ξ^{a s} ω^{b'} : s ∈ ⊎_j k_j H_i} (multiset). Since
  ⊎_j k_j H_1 = K = ⊎_j k'_j H_2 as multisets, the multisets agree; so do their conjugates.
Hence Eig(ρ^{(1)}(γ)) = Eig(ρ^{(2)}(φ(γ))) for all γ, and [CL, Prop 4.3] ([Wolf01, Cor 2.13]; Sunada–DeTurck–Gordon;
Ikeda [Ik80a, Cor 2.3] for isospectrality) gives strong isospectrality.

(iii) Non-isomorphic. By [CL, Prop 2.5], Γ_d(m,n,r_1) ≅ Γ_d(m,n,r_2) iff ⟨r_1⟩ = ⟨r_2⟩. (Direct argument: the
elements of order dividing m form the characteristic subgroup ⟨A_i⟩ [CL, Rem 3.4]; the conjugation action of Γ_i on
⟨A_i⟩ ≅ ℤ/m has image H_i ≤ Aut(ℤ/m) = U_m; an isomorphism transports the action up to conjugation in the abelian
group U_m, so the images are equal.) Here H_1 ≠ H_2.

(iv) Dimension: 2d·d − 1 = 2d² − 1; d odd gives d² ≡ 1 (mod 8), so 2d² − 1 ≡ 1 (mod 16). ∎

**Existence for every odd prime d.** By Dirichlet take primes p ≠ q with p ≡ q ≡ 1 (mod d), m = pq, g ∈ U_p and
h ∈ U_q of order d, r_1 ≡ (g, h), r_2 ≡ (g, h²) by CRT. Then ord r_i = d, r_i − 1 is a unit (both coordinates ≠ 1),
and ⟨r_1⟩ ≠ ⟨r_2⟩ ((g,h)^c = (g,h²) would need c ≡ 1 and c ≡ 2 mod d). Taking t = d·s summands (each transversal
repeated s times, s odd) gives dimensions 2d²s − 1 ≡ 1 (mod 4) as well; hence infinitely many pairs and unbounded
dimension.

**Smallest example.** d = 3, m = 91 = 7·13, n = 9, r_1 = 16, r_2 = 9 (H_1 = {1, 16, 74}, H_2 = {1, 9, 81}),
K = {x ∈ U_91 : x³ = 1}, k_j = k'_j ∈ {1, 29, 29² = 22 (mod 91)} (29 ≡ 1 mod 7, ≡ 3 mod 13, so 29 ∉ H_1 ∪ H_2),
l = 1: S^17 / ρ(Γ_3(91, 9, 16)) and S^17 / ρ(Γ_3(91, 9, 9)), groups of order 819.

**17 is the smallest dimension ≡ 1 (mod 4) with such a pair.** In dimension 2D − 1 ≡ 1 (mod 4) every fundamental
group is of Type I [CL, §1] with d·t = D (t = number of irreducible summands, all of dimension 2d). Dimensions 5, 9,
13 (D = 3, 5, 7 prime, so d = D, t = 1, or d = 1): no such pair by Ikeda ([Ik80b, Thm 3.9] for dimension 5,
[Ik80b, Thm 3.1] for 9 and 13; [CL, Question 5.1 table]; also by Theorem 2). If d = 1 then m = 1 (gcd(r − 1, m) = 1
with r ≡ 1) and the group is cyclic of order n; by [CL, Thm 1.7] the partner also has d = 1, m = 1 and the same n,
so the groups are isomorphic. (Orders ≤ 2 are excluded by volume.)
Dimension 17 (D = 9): (d, t) = (3, 3) gives the example; (d, t) = (9, 1) is excluded by Theorem 2.

## 2. Theorem 2 (negative answer for irreducible representations)

**Theorem 2.** Let d ≥ 3 be odd and let M_1, M_2 be isospectral spherical space forms of dimension 2d − 1 with
π_1(M_1) ≅ Γ_d(m, n, r_1) of Type I (d = ord_m r_1). Then π_1(M_1) ≅ π_1(M_2).

*Proof.* By [CL, Thm 1.7], π_1(M_2) ≅ Γ_d(m, n, r_2) with the same d, m, n. Every fixed point free representation
is a sum of 2d-dimensional ρ_{k,l} [CL, Thm 4.1], so both are irreducible: M_i = S^{2d−1}/ρ^{(i)}_{k_i,l_i}(Γ_i), and
by [CL, Rem 4.2] (automorphism ψ_{k_i^{-1},1,0}) we may take k_1 = k_2 = 1.

Step 1 (only ⟨A⟩ matters). By Ikeda (4.6)–(4.7) of [CL], isospectrality means
F_i(z) := Σ_{γ ∈ Γ_i} 1/det(I − z ρ^{(i)}(γ)) are equal (|Γ_1| = |Γ_2| = mn; the factor (1 − z²) is common).
Split F_i = E + 𝒜_i + ℬ_i: E = (1 − z)^{−2d} (identity, same on both sides), 𝒜_i = Σ_{a=1}^{m−1} (terms A^a),
ℬ_i = Σ_{b ≠ 0} (terms A^aB^b). The poles of a term are the inverses of the eigenvalues of ρ(γ).
- Every eigenvalue λ of ρ(A^aB^b), b ≢ 0 (mod n), is **not** an m-th root of unity: by (E), λ^L = ξ^{x}ω^{±b/g}
  for some integer x (L = d/g, g = gcd(b,d), b = g b'). ω^{b'} = 1 would need (n/d) | b'. If g = d then 1 ≤ b' < n/d;
  if g < d, a prime p | d/g does not divide b' (gcd(b', d/g) = 1, as g = gcd(b, d)) but divides n/d [CL, Lem 2.2].
  So ω^{b'} ≠ 1 has order o > 1 dividing n, coprime to m, and λ^{Lm} = ω^{±b'm} ≠ 1.
- The eigenvalues of ρ(A^a), 1 ≤ a < m, are m-th roots of unity ≠ 1.
So 𝒜_1 − 𝒜_2 = ℬ_2 − ℬ_1 is a rational function whose left side has poles only at m-th roots of unity ζ ≠ 1 and
whose right side has none there; hence it has no poles, and as it vanishes at z = ∞ (each term has degree −2d) it
is 0: 𝒜_1 = 𝒜_2. This says exactly that the lens spaces L(m; 1, r_1, …, r_1^{d−1}) and L(m; 1, r_2, …, r_2^{d−1})
are isospectral (their generating functions are (1 − z²)/m · (E + 𝒜_i)).

Recall (*) of MO 503314: for all k ∈ ℤ,
  Π_{u=1}^{d−1} (ξ^k − ξ^{k r_1^u})(ξ^k − ξ^{−k r_1^u}) = Π_{u=1}^{d−1} (ξ^k − ξ^{k r_2^u})(ξ^k − ξ^{−k r_2^u}),
and (**) is the same with each factor ξ^k − ξ^{±k r^u} replaced by 1 − ξ^{k(±r^u − 1)} (equivalent: the factors differ
by the common unit ξ^k). Note m is odd: r_i and r_i − 1 are both units mod m, so 2 ∤ m.

Step 2 (pole analysis ⇒ (*) of MO 503314). Write H = H_i, 𝒜(z) = Σ_{a=1}^{m−1} Π_{s∈H} 1/((1 − ξ^{as}z)(1 − ξ^{−as}z)).
Fix k ≢ 0 (mod m), e = m/gcd(k, m) > 1, k = (m/e)k_0 with gcd(k_0, e) = 1, and examine z_0 = ξ^{−k}. A factor
(1 − ξ^{±as}z) vanishes at z_0 iff ±as ≡ k (mod m); so only a ∈ ±kH contribute (these are d/κ + d/κ distinct residues,
κ := |ker(H → U_e)|, the two halves disjoint because −1 ∉ H mod e: h ≡ −1 mod a prime p | e is impossible since h
has odd order). For a = εkh_0 (ε = ±1): εkh_0 s ≡ k ⇔ h_0 s ≡ ε (mod e), which has κ solutions s if ε = 1 and none
if ε = −1, and symmetrically for −as ≡ k. So each contributing term has a pole of order exactly κ, of the form
(1 − ξ^k z)^{−κ}·C(k) + (lower order), where, re-indexing s ↦ h = h_0 s (the multiset {±as} = {±kh}),
  C(k)^{−1} = Π_{h∈H, h ≢ 1 (e)} (1 − ξ^{k(h−1)}) · Π_{h∈H} (1 − ξ^{−k(h+1)})   (all factors ≠ 0),
the same for all 2d/κ contributing a. So 𝒜 has a pole of order exactly κ at z_0 with leading coefficient
(2d/κ)C(k) ≠ 0. From 𝒜_1 = 𝒜_2: κ_1(e) = κ_2(e) and C_1(k) = C_2(k).
- If κ = 1 (H_i → U_e injective): dividing C_i(k)^{−1} by the common nonzero factor (1 − ξ^{−2k}) (h = 1; e odd)
  gives Π_{h ∈ H_1∖1} (1 − ξ^{k(h−1)})(1 − ξ^{k(−h−1)}) = same for H_2, which is (**) and hence (*) of MO 503314 at k
  (multiply each factor by ξ^k; {r^u : 1 ≤ u ≤ d − 1} = H ∖ {1}).
- If κ > 1: some h ≠ 1 in H_i has h ≡ 1 (mod e), so both sides of (*) at k contain the factor ξ^k − ξ^{kh} = 0.
- k ≡ 0: both sides of (*) vanish (u ranges over 1..d−1 and ξ^0 − ξ^0 = 0).
So (*) holds for all k ∈ ℤ, with r_1, r_2 of order d mod m, gcd(r_i − 1, m) = 1, gcd(m, d) = 1 (d | n).

Step 3. By the MO 503314 theorem for odd d — for ALL m and ALL odd d ≥ 3 (composite d included), hypotheses:
gcd(m, d) = 1, ord_m r_i = d, gcd(r_i − 1, m) = 1, (*) for all k (work/open-hunt-A7/mo503314/pp/theorem-full.md;
Lean-checked; public repo github.com/koolkao/mo503314-two-primes v1.0.0, whose name is historical: v0.x covered
two primes, v1.0.0 the full odd-d theorem) — ⟨r_1⟩ = ⟨r_2⟩, so Γ_1 ≅ Γ_2 by [CL, Prop 2.5]. ∎

Remarks. (1) Theorem 2 extends Ikeda [Ik80b, Thm 3.1] (d odd prime) to every odd d, i.e. the fundamental group
is audible among (2d−1)-dimensional spherical space forms of Type I with this d. (2) Step 1 holds for any number t
of summands and any d: isospectrality of the Type I space forms implies isospectrality of the lens spaces
L(m; ⊎_j k_j H_1) and L(m; ⊎_j k'_j H_2) (Colantonio [2609.01920] uses the analogous reduction for d = 2). Theorem 1
is the case in which these two multisets coincide.

## Checks (numerical, independent of the proofs)
- work/open-hunt-A8/num/check17.py: explicit 18×18 real matrices for the dim-17 example; group relations, fixed
  point freeness, equal characteristic polynomials under φ for all 819 elements (l = 1, 2), and equal Ikeda
  generating functions (4.7) at random complex z (difference ≤ 5e−13).
- num/checkgen.py: eigenvalue multisets agree under φ for (d, m, n) = (3, 133, 9), (3, 91, 27, l = 2),
  (5, 341, 25), (5, 451, 25, l = 2) (dims 17, 17, 49, 49; 1197–11275 elements each).
- Consistency: [CL, Table 1] (irreducible, N ≤ 30000) has only d ∈ {8, 16}: no odd-d entry, as Theorem 2 predicts.

## Referees
- Fable fresh referee (claude-fable-5-2, scratchpad fabref1): OVERALL CORRECT (Thm 1 unconditionally, with its own
  exact eigenvalue check on all 819 elements and negative controls; Thm 2 Steps 1–2 incl. mpmath leading-coefficient
  tests at m = 133, d = 9 and m = 91, d = 3; minor gap d = 1 in minimality — fixed above; quote (*) — done).
- Gemini 4 Neon (no tools, gemref1): every step CORRECT; FIXABLE presentation items (m odd, quote (*), quote Q5.4,
  d = 1 / |Γ| ≤ 2 in minimality) — all fixed above.
