**Theorem 1 — CORRECT**

- **(E) and conventions.** With the blocks of [CL, Thm 4.1], ρ_{k,l}⊗ℂ = π⊕π̄ with π(A)=D, π(B)=P, PDP⁻¹=D^r, P^d=ωI; the cycle-product derivation of (E) is right, and β≡0 for g=1 uses only that r−1 is a unit. I checked (E) against explicit matrices for every element in d=3 (m=91, n=9) and composite d=9 (m=19 and m=133, n=27, which exercises g=3).
- **Hypotheses.** gcd((r_i−1)n,m)=1, r_i^n≡1, and d | n/d give fixed-point-free Type I groups (Lemmas 2.1, 2.2). For the example, 16³≡9³≡1 (mod 91), gcd(15·9,91)=gcd(8·9,91)=1, and 29∉H₁∪H₂.
- **Bijection.** For g=1 the eigenvalues are the roots of z^d=ω^b, independent of r and k. For g=d they are ξ^{as}ω^{b'} over s∈⊎k_jH_i=K on both sides. Prop 4.3 then applies.
- **Non-isomorphism.** Prop 2.5 applies directly; the direct argument is also sound (⟨A⟩ is the unique subgroup of order m, and the conjugation image in the abelian U_m is H_i).
- **Independent numerics.** I built my own 18×18 real matrices and rounded eigenvalues to exact exponents mod 819. All 819 elements have identical eigenvalue multisets under φ, for l=1 and l=2, and no non-identity element has eigenvalue 1. Negative controls fail as they should: a single summand differs on 216 elements, and so does a non-transversal choice.
- **Existence and arithmetic.** The Dirichlet/CRT family and 2d²−1≡1 (mod 16) are fine.

**Theorem 2, Step 1 — CORRECT**

- **k=1 normalisation.** Legitimate: ρ_{k,l}∘ψ_{s,1,0}≅ρ_{sk,l} has the same image group, hence the same manifold. It is also unnecessary, since a↦ak permutes the A-terms.
- **B-type eigenvalues.** λ^L=ξ^xω^{±b'}, and ω^{b'}≠1 in both cases (g=d: 1≤b'<n/d; g<d: a prime p | d/g divides n/d but not b', by Lemma 2.2). Its order is >1 and coprime to m, so λ^m≠1. Numerically confirmed for d=3 and d=9: no B-type eigenvalue is an m-th root of unity.
- **Rational-function argument.** Sound: the pole sets are disjoint, so 𝒜₁−𝒜₂ is a polynomial vanishing at ∞, hence 0.

**Theorem 2, Step 2 — CORRECT, modulo the form of (*)**

- **Pole analysis.** Contributing a are ±kH, giving 2d/κ distinct residues (−1∉H mod e because |H| is odd and e>1 is odd). Each term has a pole of order exactly κ with the same leading coefficient C(k), so the total (2d/κ)C(k)≠0 and nothing cancels. Hence κ₁=κ₂ and C₁=C₂.
- **Numerical test.** With mpmath, (1−ξ^kz)^κ·𝒜(z) → (2d/κ)C(k) for m=133, d=9, r=23 at k=19 and 38 (e=7, κ=3), k=7, k=1, and for m=91, d=3 at k=13.
- **Non-injective and k≡0 cases.** Both sides vanish, and this correctly uses κ₁=κ₂.
- **Caveat on (*).** The MO 503314 statement is not in the files. The derivation yields Π_{u=1}^{d−1}(ξ^k−ξ^{kr₁^u})(ξ^k−ξ^{−kr₁^u}) = same for r₂, for all k. The authors should quote (*) verbatim so this match can be seen.
- **Caveat on Step 3.** The stated hypotheses (ord r_i=d, gcd(r_i−1,m)=1, gcd(m,d)=1, m and d odd) are met. However, the cited Lean repo is named "two-primes"; the authors must confirm the cited theorem covers arbitrary odd m and composite odd d (d=9 is needed for minimality), not only m=pq.

**Minimality of 17 — FIXABLE GAP (minor)**

- "D prime, so d=D, t=1" omits d=1 (cyclic groups, t=D), and likewise (d,t)=(1,9) in dimension 17. Fix: by Thm 1.7 both groups then have d=1 and the same order, so they are cyclic and isomorphic.
- For dimension 5, CL's table cites [Ik80b, Thm 3.9], not Thm 3.1; Theorem 2 covers d=3,5,7 anyway.
- The (9,1) exclusion depends on the external theorem at composite d=9.

**Question 5.3 / 5.4 remark — CORRECT**

- **Q5.3.** CL's own reformulation allows arbitrary 2q-dimensional fixed-point-free representations, so Theorem 1 answers it "yes" as posed. Theorem 2 is a complementary irreducible-case result, not the answer to Q5.3; the abstract's wording "yes in general, no for irreducible" is accurate.
- **Q5.4.** Thm 4.4 needs n=2d, which forces d to be a power of 2 and the order to be even. The example has order 819 with (d,n)=(3,9), and (d,m,n) are isomorphism invariants, so the negative answer is correct.

OVERALL: CORRECT (Theorem 1 unconditionally; Theorem 2 and minimality conditional on the cited MO 503314 theorem holding in the stated generality; one trivial omission in the minimality argument).
