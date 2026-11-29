# Isospectral spherical space forms with Type I fundamental groups: answers to Questions 5.3 and 5.4 of Colantonio–Lauret, and dimensions 7 and 11

**Status:** preliminary (28 Nov 2026; literature update 29 Nov 2026, v0.5.2). Each theorem was checked by an independent fresh-context referee (Fable;
Gemini 4 Neon for §3–4). AI-assisted work; the human author is responsible for every claim.

## 1. Introduction and results

Notation follows [CL] (M. Colantonio, E. A. Lauret, *The fundamental group of a spherical space form is not audible*,
arXiv:2602.12939 v2). Γ_d(m,n,r) = ⟨A, B | A^m = B^n = 1, BAB^{−1} = A^r⟩ with gcd((r−1)n, m) = 1, r^n ≡ 1 (mod m)
and d = ord_m r. It is fixed point free iff every prime of d divides n/d [CL, Lem 2.2]. Its fixed point free real
representations are the sums of t representations ρ_{k,l} of degree 2d [CL, Thm 4.1], so the space forms are
S^{2dt−1}/ρ(Γ). Isospectrality is equality of Ikeda's function F(z) = (1−z²)/|Γ| Σ_γ det(I − zρ(γ))^{−1}. We write
ξ = ζ_m = e^{2πi/m}, ζ_e = e^{2πi/e}, U_e = (ℤ/e)^×, H = ⟨r⟩ ≤ U_m. [MO503314] is the theorem that, for odd d and all m,
the identity (*) of MathOverflow question 503314 forces ⟨r_1⟩ = ⟨r_2⟩. Its proof is written up and machine-checked in Lean 4 (Mathlib pinned at 0df444a; only the
standard axioms propext, Classical.choice and Quot.sound) at github.com/koolkao/mo503314-two-primes v1.0.0.
Only the absolute values of (*) are used.

> **[CL, Question 5.3].** Are there isospectral spherical space forms of dimension ≡ 1 (mod 4) with non-isomorphic
> fundamental groups? **[CL, Question 5.4].** Does [CL, Theorem 4.4] explain all pairs of isospectral spherical space
> forms with non-isomorphic fundamental groups? **[CL, Question 5.1]** asks for the smallest such dimension; the
> table there lists dimensions 7 and 11 as unknown (even for Type I groups). (Question 5.1 is on p. 21 of the
> published Documenta version, unchanged from arXiv v2.)

| Result | Statement |
|---|---|
| Theorem 1 (§3) | For every odd prime d there are strongly isospectral pairs in dimension 2d² − 1 ≡ 1 (mod 4) with non-isomorphic Type I groups (reducible ρ). Smallest such dimension: 17, realised by S¹⁷/Γ₃(91,9,16) vs S¹⁷/Γ₃(91,9,9). **Yes to Q5.3.** These pairs are not instances of [CL, Thm 4.4], so **No to Q5.4.** |
| Theorem 2 (§4) | d odd, ρ irreducible (dimension 2d − 1): isospectral ⇒ isomorphic groups. Extends Ikeda [Ik80b, Thm 3.1] = [Ik83, Thm 2, p. 443] (d prime). The converse is [Ik83, Thm 1, p. 442]. |
| Corollary (§3) | 17 is the smallest dimension ≡ 1 (mod 4) with such a pair. |
| Theorem 3 (§5) | Dimension 7: isospectral space forms with a Type I group have isomorphic groups. |
| Proposition 5 (§6) | Dimension 11, (d,t) = (6,1): isospectral ⇒ isomorphic. |
| Open (§7) | Dimension 11, (d,t) = (3,2). |

What remains open in [CL, Question 5.1]: dimension 7 for groups of Wolf types II–VI; dimension 11 for Type I with
(d,t) = (3,2) and for non-Type-I groups.

*Earlier computational work.* [KSL26], an AI-generated preprint of 7 September 2026, reports bounded computational
exclusions for all three Type I cells: no isospectral pair with non-isomorphic groups of order mn ≤ 100,000 for
(d,t) = (4,1) (dimension 7), mn ≤ 200,000 for (6,1) and mn ≤ 10,000 for (3,2) (dimension 11), certified by
evaluating Ikeda's generating function modulo primes. It predates our work on the computational side and describes
its results as bounded negatives. Theorem 3 and Proposition 5 remove the order bounds for (4,1) and (6,1); (3,2)
remains open, with [KSL26]'s bound the best known on group order and our §7 numerics complementary. We thank GitHub
user 555tery for the pointer (lefttosolve2/open-math-agents PR #89918). [KSL26]'s code is not public, so we could
not re-run it.

## 2. Eigenvalues of ρ_{k,l}(A^a B^b)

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

(This is Ikeda's formula [Ik83, (3.9), p. 443], checked against the original: there k = 1, his ρ_l is our π, his
ζ_{n'}^l is our ω, and his r(t) = Σ_{j=1}^{d/(d,t)} r^{(d,t)j} is our β mod m. The derivation above is
self-contained.) Two special cases:
- g = 1: β = Σ_{h=0}^{d−1} r^h ≡ 0 (mod m), since (r − 1)β = r^d − 1 ≡ 0 and r − 1 is a unit mod m.
  So det(z − π(A^aB^b)) = z^d − ω^b, **independent of a, k and r**.
- g = d (b = d b'): π(A^aB^b) = diag(ξ^{a k r^u} ω^{b'})_u.

## 3. Theorem 1: a positive answer to Question 5.3

**Theorem 1.** Let d be an odd prime, m with gcd(m, d) = 1 (m is then odd, since r and r − 1 are units), and r_1, r_2 integers of multiplicative order d mod
m with gcd(r_i − 1, m) = 1 and H_1 := ⟨r_1⟩ ≠ H_2 := ⟨r_2⟩ in U_m = (ℤ/m)^×. Let n be a multiple of d² with
gcd(n, m) = 1 (e.g. n = d²). Put K = H_1H_2 (order d², as H_1 ∩ H_2 = 1), choose transversals k_1, …, k_d of K/H_1
and k'_1, …, k'_d of K/H_2 (so k_j, k'_j ∈ K ⊂ U_m and gcd(k_j, m) = 1, as [CL, Thm 4.1] requires), and fix l
with gcd(l, n) = 1. Then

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
Ikeda [Ik80a, Cor 2.3] = [Ik83, Cor 1.2, p. 439] for isospectrality) gives strong isospectrality. This matching
argument is Ikeda's proof of [Ik83, Thm 1] ((3.10)–(3.11), p. 443), where it is applied to isomorphic groups
(same r, different l); here it is applied to different subgroups H_1 ≠ H_2.

(iii) Non-isomorphic. By [CL, Prop 2.5], Γ_d(m,n,r_1) ≅ Γ_d(m,n,r_2) iff ⟨r_1⟩ = ⟨r_2⟩. (Direct argument: the
elements of order dividing m form the characteristic subgroup ⟨A_i⟩ [CL, Rem 3.4]; the conjugation action of Γ_i on
⟨A_i⟩ ≅ ℤ/m has image H_i ≤ Aut(ℤ/m) = U_m; an isomorphism transports the action up to conjugation in the abelian
group U_m, so the images are equal.) Here H_1 ≠ H_2.

(iv) Dimension: 2d·d − 1 = 2d² − 1; d odd gives d² ≡ 1 (mod 8), so 2d² − 1 ≡ 1 (mod 16). ∎

*Question 5.4.* [CL, Theorem 4.4] reads (v2, §4.2): "Let Γ1 = Γd(m,n,r1) and Γ2 = Γd(m,n,r2) be non-cyclic fixed
point free Type I groups. If n = 2d and r1r2 ≡ −1 (mod m), then S^{2dp−1}/(ρ^{(1)}_{k1,l1} ⊕ ⋯ ⊕ ρ^{(1)}_{kp,lp})(Γ1)
and S^{2dp−1}/(ρ^{(2)}_{k1,l1} ⊕ ⋯ ⊕ ρ^{(2)}_{kp,lp})(Γ2) are strongly isospectral for all integers k1, l1, …, kp, lp
satisfying gcd(kj, m) = 1 = gcd(lj, n) for all j." So every pair it produces has group order mn = 2dm, which is
even. (By [CL, Lem 2.2] and [CL, Rem 4.5], d and n are then powers of 2, and the dimension 2dp − 1 is ≡ 3 (mod 4).)
Take n = d² in Theorem 1. The groups then have odd order md², so neither group is isomorphic to any group of even
order, whatever presentation is chosen. Hence the pairs of Theorem 1 are not explained by [CL, Thm 4.4].

**Existence for every odd prime d.** By Dirichlet take primes p ≠ q with p ≡ q ≡ 1 (mod d), m = pq, g ∈ U_p and
h ∈ U_q of order d, r_1 ≡ (g, h), r_2 ≡ (g, h²) by CRT. Then ord r_i = d, r_i − 1 is a unit (both coordinates ≠ 1),
and ⟨r_1⟩ ≠ ⟨r_2⟩ ((g,h)^c = (g,h²) would need c ≡ 1 and c ≡ 2 mod d). Taking t = d·s summands (each transversal
repeated s times, s odd) gives dimensions 2d²s − 1 ≡ 1 (mod 4) as well; hence infinitely many pairs and unbounded
dimension.

**Smallest example.** d = 3, m = 91 = 7·13, n = 9, r_1 = 16, r_2 = 9 (H_1 = {1, 16, 74}, H_2 = {1, 9, 81}),
K = {x ∈ U_91 : x³ = 1}, k_j = k'_j ∈ {1, 29, 29² = 22 (mod 91)} (29 ≡ 1 mod 7, ≡ 3 mod 13, so 29 ∉ H_1 ∪ H_2),
l = 1: S^17 / ρ(Γ_3(91, 9, 16)) and S^17 / ρ(Γ_3(91, 9, 9)), groups of order 819.

**17 is the smallest dimension ≡ 1 (mod 4) with such a pair.** In dimension 2D − 1 ≡ 1 (mod 4) every fundamental
group is of Type I ([CL, §1]: "the fundamental group of a spherical space form of dimension congruent to
1 (mod 4) is necessarily of Type I"; see [Wolf, Ch. 7]) with d·t = D (t = number of irreducible summands, all of dimension 2d). Dimension 1 is trivial (only circles). Dimensions 5, 9 and 13: no such pair, by Ikeda ([Ik80b, Thm 3.9] for
dimension 5 and [Ik80b, Thm 3.1] for 9 and 13, as quoted in the [CL, Question 5.1] table; restated in [Ik83,
Thm 2, p. 443] for noncyclic groups and odd prime d, and [Ik83, Remark 1, pp. 437–438] for dimension 5). Theorem 1 gives a pair in
dimension 17.

## 4. Theorem 2: irreducible representations, odd d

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
gcd(m, d) = 1, ord_m r_i = d, gcd(r_i − 1, m) = 1, (*) for all k [MO503314, Theorem; Lean: `theorem mo503314` in `lean/Main.lean` of release v1.0.0, commit
566defa, whose hypothesis `hstar` is exactly (*) for all k ∈ ℤ, with r_i ∈ ℤ, `orderOf (r_i : ZMod m) = d`,
`Int.gcd (r_i − 1) m = 1`, `Nat.Coprime m d` and `Odd d`] — ⟨r_1⟩ = ⟨r_2⟩, so Γ_1 ≅ Γ_2 by [CL, Prop 2.5]. ∎

Remarks. (1) Theorem 2 extends the *irreducible* part of Ikeda [Ik80b, Thm 3.1] = [Ik83, Thm 2, p. 443] (d odd
prime) to every odd d: the fundamental group is audible among (2d−1)-dimensional space forms whose Type I group has
this d (one irreducible summand). Together with [Ik83, Thm 1, p. 442] (irreducible, isomorphic noncyclic Type 1
groups ⇒ isospectral) this gives, for every odd d ≥ 3: isospectral ⇔ isomorphic groups, extending [Ik83, Thm 2]. For composite odd D the unrestricted statement "dimension 2D − 1 ⇒ isomorphic groups" is false, by
Theorem 1 (D = 9: groups with d = 3, three summands, dimension 17). (2) Step 1 holds for any number t
of summands and any d: isospectrality of the Type I space forms implies isospectrality of the lens spaces
L(m; ⊎_j k_j H_1) and L(m; ⊎_j k'_j H_2) (Colantonio [2609.01920] uses the analogous reduction for d = 2). Theorem 1
is the case in which these two multisets coincide.

## 5. Dimension 7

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

**(b) Lens reduction.** By [CL, Rem 4.2] we may take ρ^{(i)} = ρ_{1,l_i}. Step 1 of the proof of Theorem 2 (§4)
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

## 6. Dimension 11, d = 6

In dimension 11, (d,t) ∈ {(1,6), (2,3), (3,2), (6,1)}; d = 1, 2 are trivial as in §5.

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

**(b) Lens reduction.** As in §5 (b): we may take ρ^{(i)} = ρ_{1,l_i}, and the lens parts 𝒜_1 = 𝒜_2 agree
(Step 1 of §4, valid for every d). For a level e | m with e > 1 and k = (m/e)k_0 with k_0 ∈ U_e,
the poles of 𝒜 at z_0 = ζ_m^{−k} come exactly from the terms a ∈ ±kH.

**(c) Levels e | m_6 ⇒ y_2 ≡ y_1^{±1} (mod m_6).** For e | m_6 with e > 1, H mod e = ⟨y⟩ (y = y_i mod e) is injective
and contains −1 = y³. Exactly as in §5 (c), every contributing term equals Π_{c∈kH}(1 − ζ_m^c z)^{−2}, the pole is
double, and equality of the (1 − ζ_m^k z)^{−1} coefficients gives, for all k_0 ∈ U_e,
  Σ_{h ∈ ⟨y⟩∖1} φ_e(k_0(h − 1)) is the same for y_1 and y_2,  where φ_e(c) = ζ_e^c/(1 − ζ_e^c).
Using y² = y − 1, y³ = −1, y⁴ = −y and y⁵ = 1 − y, we get {h − 1 : h ≠ 1} = {y − 1, y − 2, −2, −y − 1, −y}. All of
these are units mod e: y ≢ 2, since 4 − 2 + 1 = 3 is a unit, and y ≢ −1, since 1 + 1 + 1 = 3 is a unit. The odd
primitive characters and the induced-character argument of §5 (d) then show that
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

**(d) Levels e | m_3 ⇒ ⟨x_2⟩ = ⟨x_1⟩ (mod m_3).** If m_3 = 1 there is nothing to prove. Otherwise, for
e | m_3 with e > 1, H mod e = ⟨x⟩ has order 3, so the kernel of
H → U_e is {1, r³} (κ = 2), and −1 ∉ ⟨x⟩. For a = εkh_0 (ε = ±1), exactly κ = 2 factors vanish at z_0, all of the
same type. So each of the 6 contributing terms has a double pole with the same leading coefficient R(z_0), where
  R(z_0)^{−1} = [ Π_{h∈⟨x⟩∖1} (1 − ζ_e^{k_0(h−1)}) · Π_{h∈⟨x⟩} (1 − ζ_e^{−k_0(h+1)}) ]².
Equality for i = 1, 2, after taking the absolute square root and then dividing by |1 − ζ_e^{−2k_0}| ≠ 0, is |(**)| of MO 503314 for
(m_3, d = 3, x_1, x_2) at k = (m_3/e)k_0. For k ≡ 0 (mod m_3) both sides vanish. The hypotheses of the MO 503314
theorem hold: ord_{m_3} x_i = 3, gcd(x_i − 1, m_3) = 1 and gcd(m_3, 3) = 1. That theorem uses only the absolute
values in (*) ([MO503314], NOTE.md, Statement and Part I: the proof uses Φ_G, defined with absolute values). It
gives ⟨x_1⟩ = ⟨x_2⟩. (This absolute-value form is the paper theorem; the Lean theorem `mo503314` assumes (*) itself,
so this step rests on the refereed paper proof, not on the Lean check.)

**(e) Reduction to the cross case.** Replacing r_2 by r_2^5 = r_2^{−1} (same subgroup) inverts x_2 and y_2 and keeps
r_2 ≡ −1 (mod m_2). So we may assume x_2 = x_1 =: x. If y_2 = y_1, then r_2 = r_1. If y_2 = y_1^{−1} and m_3 = 1, then
r_2 = r_1^{−1}; if m_6 = 1, then r_2 = r_1. In every one of these cases ⟨r_1⟩ = ⟨r_2⟩. It remains to exclude
m_3 > 1, m_6 > 1, H_1 = ⟨(−1, x, y)⟩, H_2 = ⟨(−1, x, y^{−1})⟩.

**(f) Cross level e = pq.** Choose primes p | m_3 and q | m_6, and put e = pq. H_i mod e = ⟨(x, y_i)⟩ has order 6
(injective), and −1 ∉ H_i mod e. So all poles of 𝒜 at primitive e-th roots are simple (κ = 1), and Step 2 of §4 applies
(with disjointness of kH and −kH coming from −1 ∉ H mod e rather than from odd order): for every k_0 ∈ U_e,
  Π_{g ∈ G_1∖1} (1 − ζ_e^{k_0(g−1)}) = Π_{g ∈ G_2∖1} (1 − ζ_e^{k_0(g−1)}),  G_i = ±H_i mod e (12 elements).
Take log|·| and apply Σ_{k_0} χ̄(k_0) for an even primitive χ mod e. A factor with g − 1 a non-unit mod e depends only on
k_0 mod e/p or e/q, and is killed. A unit c contributes χ(c)·T(χ) with T(χ) ≠ 0 ([MO503314, Lemma 2(c)]: T(χ) is, up
to a nonzero factor, τ(χ̄)L(1,χ)). So F := 1_{S_1} − 1_{S_2}, with S_i = {g − 1 : g ∈ G_i∖1, g − 1 ∈ U_e}, satisfies
⟨F, χ⟩ = 0 for every even primitive χ. Then G := F + F∘(−1) is even and orthogonal to every primitive character
χ = χ_pχ_q (χ_p, χ_q ≠ 1). Hence (I − P_p)(I − P_q)G = 0, i.e. G(u, v) = α(u) + β(v) on U_p × U_q.

**Lemma 6.** Let p ≡ 1 (mod 3) and q ≡ 1 (mod 6) be distinct primes, x of order 3 mod p, y of order 6 mod q,
H_1 = ⟨(x, y)⟩ and H_2 = ⟨(x, y^{−1})⟩ in U_p × U_q. Define S_i, F = 1_{S_1} − 1_{S_2} and G = F + F∘(−1) as in (f).
Then G is not of the form α(u) + β(v).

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
are {3, 2} against {1, 4}. Column y − 1 of F∘(−1) is u ↦ F(−u, 1 − y), and 1 − y ∈ V would need y ∈ {3, 3/2} with
y² − y + 1 ∈ {7, 7/4}, i.e. q = 7 = p. That is excluded. So G(·, y − 1) is nonconstant, a contradiction.
(q = 7 = p is excluded.) Independent computer check, not needed for the proof: for all p, q < 200 and all x, y the
double-centred G is nonzero (code/cross6.py; the referee's exact re-implementation ran to p, q < 260). ∎

So (f) and Lemma 6 contradict the cross case, and Proposition 5 follows. ∎

## 7. The open case: dimension 11, (d,t) = (3,2)

*Prior bound.* [KSL26, Thm 4.3] reports, by computation, that no pair of non-isomorphic non-cyclic Type I groups
with d = 3 and equal order at most 10,000 gives isospectral S^{11}/(ρ_1 ⊕ ρ_2)(Γ), for every choice of irreducible
summands. Our numerics below cover a different range (the reduced level m = pq in the generic stratum).

Here S_i = k_1H_i ⊎ k_2H_i, and we normalise k_1 = 1, k_2 = λ_i. By Step 1 of §4 (valid for any t), isospectrality
implies isospectrality of the lens spaces L(m; S_1) and L(m; S_2).

*Reduction to m = pq.* All weights s ∈ S_i are units, so the summand indexed by a has poles only at roots of unity of
exact order ord(ξ^a). Group the sum over a by this order. Equality of the full sums then forces equality level by
level: the pole sets are disjoint and every piece vanishes at ∞. Prime-power levels occur as well; for example
m = 49, r = 18, λ = 1 has double poles at primitive 49th roots of unity. Fix primes p ≠ q dividing m. Summing the
levels e | pq gives isospectrality of the order-pq lens spaces L(pq; S_1 mod pq) and L(pq; S_2 mod pq). Reduction
modulo rad(m) is injective on 3-torsion. Two distinct subgroups of order 3 project to the same subgroup C_p ≤ U_p
for each p, so they differ in the relative choice of generators on some pair p, q. It therefore suffices to rule
out lens isospectrality for m = pq with H_1 = ⟨(x,y)⟩, H_2 = ⟨(x,y²)⟩ and arbitrary λ_1, λ_2.
- *Strata.* λ_i ∈ ±H_i mod pq gives double poles at primitive pq-th roots, and otherwise the poles are simple. Pole
  orders must agree, so a double-pole side cannot be paired with a simple-pole side. (Sketch, not part of the
  claimed results:) if both sides are double, the leading coefficients give |c(H_1)| = |c(H_2)| at all primitive
  pq-th roots, since each denominator is squared and the number of contributing terms agrees. After removing the
  common g = −1 factor, and because H_1 and H_2 coincide modulo p and modulo q, the MO 503314 theorem
  (absolute-value form, modulus pq) gives H_1 = H_2, a contradiction.
- *Generic stratum.* The poles are simple, and by Galois symmetry the level-pq condition is the single identity
  (1/c(H_1))(1/D(H_1,λ_1) + 1/D(H_1,λ_1^{−1})) = (1/c(H_2))(1/D(H_2,λ_2) + 1/D(H_2,λ_2^{−1})),
  where c(H) = Π_{g∈±H∖1}(1 − ζ^{g−1}), D(H,λ) = Π_{h∈±H}(1 − ζ^{λh−1}) and ζ = ζ_{pq}.
  The character method does not handle a sum of two reciprocals. This stratum is OPEN.
- *Numerics, generic stratum.* code/res32.py works in double precision and flags pairs within relative distance
  1e−11; every flagged pair is rechecked with 50-digit mpmath. It found no candidate for any pq ≤ 40000 with
  p, q ≡ 1 (mod 3). Earlier runs with a looser tolerance produced near-misses at relative distance 4e−11 to 8e−8;
  these are genuine non-equalities. The prime-level analogue (code/prime32.py, q < 2000) has no coincidence. Full
  lens-function searches (code/lens11.py, all m ≤ 679 and all coset pairs; code/lens32.py, normalised, m ≤ 4001) found no
  coincidence.

## 8. Numerical checks (exactly what each script does; none is part of a proof)
- `code/check17.py [l]` (dimension-17 pair, one l per run; runs with l = 1, 2). It builds the 18×18 real matrices of
  ρ(A), ρ(B) for both groups. It asserts the relations A^m = B^n = 1 and BAB^{−1} = A^r, and asserts fixed point
  freeness (every non-identity element has all eigenvalues at distance > 1e−6 from 1). It prints booleans for
  H_1 ≠ H_2 and for "the cosets cover K on both sides". It counts the elements A^aB^b (all 819) whose
  characteristic-polynomial coefficients, rounded to 6 decimals, differ between the two sides. Recorded output: 0.
  It also prints |F_1(z) − F_2(z)| for Ikeda's function at 4 seeded random complex z. Recorded: ≤ 5e−13. There is
  no asserted threshold.
- `code/checkgen.py d p q c n l` (further pairs: (3, 133, 9), (3, 91, 27, l = 2), (5, 341, 25), (5, 451, 25,
  l = 2)). It asserts the group relations, but does not test freeness. For each element it compares the sorted
  eigen-angles of the two sides at tolerance 1e−7 and prints the mismatch count. Recorded: 0 for each run. The
  side-2 transversal is k^{2j+1} (j = 0..d−1), a reordering of the side-1 list k^j. An earlier, immediately
  overwritten assignment in the script is dead code.
- `code/lensd.py d lo hi` (Theorem 3 and Proposition 5 consistency). For each odd m in the range and each admissible
  ⟨r⟩ of order d, it hashes the lens function Σ_a Π_s ((1 − ξ^{as}z)(1 − ξ^{−as}z))^{−1} at 2 random points z mod a
  prime P ≡ 1 (mod m). It reports pairs with equal hashes and equal [CL, Thm 1.7] invariants
  (gcd(r^c − 1, m), c | d). Recorded: none for d = 4 and odd m ≤ 30001, and none for d = 6 and m ≤ 20001. Positive
  control: it finds the [CL] pair ⟨2⟩, ⟨42⟩ for d = 8, m = 85. Sample points with z^m ≡ 1 (mod P), where a term has
  a pole, are now excluded (v0.4.1; before, pow(0, P − 2, P) = 0 would have silently dropped such a term).
- `code/cross6.py P Q` (Lemma 6, redundant). For primes p ≡ 1 (mod 3) and q ≡ 1 (mod 6) below the bounds, and every
  x of order 3 and y of order 6, it tests whether the double-centred G is identically 0. Recorded: never, for
  p, q < 200.
- `code/lens11.py`, `code/lens32.py`, `code/res32.py`, `code/verify32.py`, `code/prime32.py` (open case (3,2),
  exploratory). They run lens-hash searches (all coset pairs for m ≤ 679; normalised for m ≤ 4001), the level-pq residue
  identity in double precision at relative tolerance 1e−11 with 50-digit mpmath rechecks of flagged pairs (none
  flagged, pq ≤ 40000), and the prime-level analogue (q < 2000). This is evidence only.
- [CL, Table 1] (their search, irreducible ρ_{1,1}, order ≤ 30000) lists only d ∈ {8, 16}.

## References
- [CL] M. Colantonio, E. A. Lauret, The fundamental group of a spherical space form is not audible, Documenta Math.
  (2026), doi:10.4171/dm/1102 (published 4 Nov 2026, per Crossref); arXiv:2602.12939 v2. Section, theorem and
  question numbers here refer to arXiv v2; Questions 5.1, 5.3 and 5.4 are unchanged in the Documenta version
  (Question 5.1 on p. 21).
- [Gi85] P. Gilkey, On spherical space forms with meta-cyclic fundamental group which are isospectral but not
  equivariant cobordant, Compositio Math. 56 (1985) 171–200 (as cited in [CL]; it proves that Ikeda's examples
  [Ik83] are strongly isospectral).
- [Ik80a] A. Ikeda, On the spectrum of a Riemannian manifold of positive constant curvature, Osaka J. Math. 17 (1980) 75–93.
- [Ik80b] A. Ikeda, On the spectrum of a Riemannian manifold of positive constant curvature II, Osaka J. Math. 17 (1980) 691–702, doi:10.18910/10475.
- [Ik83] A. Ikeda, On spherical space forms which are isospectral but not isometric, J. Math. Soc. Japan 35 (1983)
  437–444, doi:10.2969/jmsj/03530437 (read in full for v0.5.1). It treats only isomorphic groups (Thms 1, 3, 4) and
  restates the odd-prime case (Thm 2); it contains none of our Theorems 1–3, Proposition 5 or the answers to
  Q5.3/Q5.4.
- [Wolf] J. A. Wolf, Spaces of Constant Curvature, 6th ed., AMS Chelsea, 2011; [Wolf01] J. A. Wolf, Isospectrality for spherical space forms, Results Math. 40 (2001) 321–338,
  doi:10.1007/BF03322715 (Cor. 2.13: almost conjugate groups give strongly isospectral quotients, as cited in
  [CL, Prop 4.3]); the representation classification is used via [CL, Thm 4.1] (= [Wolf, Thm 5.5.10]).
- [KSL26] Korea Superintelligence Labs (AI-generated; generator "Machina Mathematica"; no human author named), *Isospectral spherical space forms with non-isomorphic fundamental groups in dimensions 7 and 11: an exhaustive search over the groups of Type I*, preprint, 7 September 2026, https://ideosphere.ai/papers/isospec-ssf-small (AI-reviewed only; not peer-reviewed; its code is not public). Theorems 4.1–4.3: bounded
  computational exclusions for the Type I cells (4,1), (6,1), (3,2) of [CL, Question 5.1]. Pointed out to us by
  555tery (lefttosolve2/open-math-agents PR #89918).
- [Col26] M. Colantonio, Isospectral and not strongly isospectral spherical space forms with non-cyclic fundamental group, arXiv:2609.01920.
- [MO503314] M.-C. Kao, MathOverflow 503314: the odd-d conjecture holds (2026), github.com/koolkao/mo503314-two-primes
  release v1.0.0 (commit 566defa). Paper theorem: NOTE.md, "Theorem" (Statement section) with proof in Part I. Lean:
  `theorem mo503314`, lean/Main.lean (independent restatement in lean/Check.lean). The MathOverflow question
  (mathoverflow.net/q/503314) has no posted answer; the theorem is our solution.

---
Revision note (28 Nov 2026): revised after two independent fresh-context reviews of the whole note (Fable; Astra
6.2, read-only). Both found the claimed results (Theorems 1–3, Corollary, Proposition 5 / Lemma 6) correct. Their
corrections are applied: the §7 reduction argument, the Q5.4 inference, scope wording, and m_3 = 1 / order ≤ 2
details.
