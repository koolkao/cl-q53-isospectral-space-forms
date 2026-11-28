import Thm1

/-!
# Independent restatement of Theorem 1's eigenvalue matching

The matrices are written out again from scratch here, without the definitions of `Thm1.lean`, and the
statements are proved from `Q53.charpoly_eq` and `Q53.example17`.

Model (complex form of Wolf's representations, Colantonio–Lauret Thm 4.1, summed over blocks `j : J`): the
basis is indexed by `J × ZMod d`.
- `A` is diagonal, with entry `ξ ^ val (k j * r ^ val u)` at `(j, u)`.
- `B = ω₀ • S`, where `S` is the permutation matrix of `(j, u) ↦ (j, u + 1)`.
With `ω₀ ^ d = ω` this is conjugate to Wolf's `π_{k,l}`, so it has the same characteristic polynomials.
-/

open Matrix

namespace Q53Check

variable {R : Type*} [CommRing R]

/-- `A` for coefficients `k`, multiplier `r`. -/
def A {m d : ℕ} {J : Type*} [DecidableEq J] (ξ : R) (k : J → ZMod m) (r : ZMod m) :
    Matrix (J × ZMod d) (J × ZMod d) R :=
  diagonal fun i => ξ ^ (k i.1 * r ^ i.2.val).val

/-- `B = ω₀ • S`. -/
def B {d : ℕ} {J : Type*} [DecidableEq J] [NeZero d] (ω₀ : R) : Matrix (J × ZMod d) (J × ZMod d) R :=
  ω₀ • Equiv.Perm.permMatrix R (Equiv.prodCongr (Equiv.refl J) (Equiv.addRight (1 : ZMod d)))

/-- **Theorem 1 (eigenvalue matching), general form.** Let `d` be prime, `ξ ^ m = 1`, let `r₁, r₂` satisfy
`r ^ d = 1` and `r - 1` a unit, and suppose the multisets `{k₁ j * r₁ ^ u}` and `{k₂ j * r₂ ^ u}` agree
(the transversal condition `⊎ k₁ⱼ H₁ = ⊎ k₂ⱼ H₂`). Then `A₁ ^ a * B ^ b` and `A₂ ^ a * B ^ b` have the same
characteristic polynomial for all `a b`. -/
theorem general {m d : ℕ} [NeZero m] [NeZero d] {J : Type*} [Fintype J] [DecidableEq J]
    {ξ ω₀ : R} (hξ : ξ ^ m = 1) (hd : d.Prime) {k₁ k₂ : J → ZMod m} {r₁ r₂ : ZMod m}
    (hr₁ : r₁ ^ d = 1) (hr₂ : r₂ ^ d = 1) (h₁ : IsUnit (r₁ - 1)) (h₂ : IsUnit (r₂ - 1))
    (hK : Multiset.map (fun i : J × ZMod d => k₁ i.1 * r₁ ^ i.2.val) Finset.univ.val =
      Multiset.map (fun i : J × ZMod d => k₂ i.1 * r₂ ^ i.2.val) Finset.univ.val)
    (a b : ℕ) :
    Matrix.charpoly ((A ξ k₁ r₁ : Matrix (J × ZMod d) _ R) ^ a * B ω₀ ^ b) =
      Matrix.charpoly ((A ξ k₂ r₂ : Matrix (J × ZMod d) _ R) ^ a * B ω₀ ^ b) := by
  have e₁ : (A ξ k₁ r₁ : Matrix (J × ZMod d) _ R) = Q53.Amat ξ (Q53.cf k₁ r₁) 1 := by
    simp [A, Q53.Amat, Q53.cf, Q53.ex]
  have e₂ : (A ξ k₂ r₂ : Matrix (J × ZMod d) _ R) = Q53.Amat ξ (Q53.cf k₂ r₂) 1 := by
    simp [A, Q53.Amat, Q53.cf, Q53.ex]
  have eB : (B ω₀ : Matrix (J × ZMod d) _ R) = Q53.Bmat ω₀ := rfl
  rw [e₁, e₂, eB]
  exact Q53.charpoly_eq hξ hd hr₁ hr₂ h₁ h₂ hK a b

/-- **The dimension-17 example.** `m = 91`, `d = 3`, `r₁ = 16`, `r₂ = 9` (distinct subgroups of order 3 in
`(ZMod 91)ˣ`), `k = (1, 29, 22)` on both sides (`29 ≡ 1 mod 7`, `29 ≡ 3 mod 13`): for every ring `R`, every `ξ`
with `ξ ^ 91 = 1`, every `ω₀`, and all `a b`, the elements `A₁ ^ a B ^ b` and `A₂ ^ a B ^ b` have equal
characteristic polynomials. -/
theorem dim17 {ξ ω₀ : R} (hξ : ξ ^ 91 = 1) (a b : ℕ) :
    Matrix.charpoly ((A ξ (![1, 29, 22] : Fin 3 → ZMod 91) 16 : Matrix (Fin 3 × ZMod 3) _ R) ^ a * B ω₀ ^ b) =
      Matrix.charpoly ((A ξ (![1, 29, 22] : Fin 3 → ZMod 91) 9 : Matrix (Fin 3 × ZMod 3) _ R) ^ a * B ω₀ ^ b) :=
  general hξ Nat.prime_three (by decide) (by decide)
    (IsUnit.of_mul_eq_one (85 : ZMod 91) (by decide)) (IsUnit.of_mul_eq_one (57 : ZMod 91) (by decide))
    (by decide) a b

/-- The two subgroups `⟨16⟩` and `⟨9⟩` of `(ZMod 91)ˣ` are different: `9` is not a power of `16`, so the groups
`Γ₃(91, 9, 16)` and `Γ₃(91, 9, 9)` are not isomorphic ([CL, Prop 2.5]). -/
theorem subgroups_differ : ∀ c : Fin 3, (16 : ZMod 91) ^ (c : ℕ) ≠ 9 := by decide

/-- The defining relation of `Γ_d(m, n, r)`: `B A = A ^ r B`, i.e. `B A B⁻¹ = A ^ r`. -/
theorem relation {m d : ℕ} [NeZero m] [NeZero d] {J : Type*} [Fintype J] [DecidableEq J]
    {ξ ω₀ : R} (hξ : ξ ^ m = 1) {k : J → ZMod m} {r : ZMod m} (hr : r ^ d = 1) :
    (B ω₀ : Matrix (J × ZMod d) (J × ZMod d) R) * (A ξ k r : Matrix (J × ZMod d) (J × ZMod d) R) =
      (A ξ k r : Matrix (J × ZMod d) (J × ZMod d) R) ^ r.val * (B ω₀ : Matrix (J × ZMod d) (J × ZMod d) R) := by
  have e : (A ξ k r : Matrix (J × ZMod d) _ R) = Q53.Amat ξ (Q53.cf k r) 1 := by
    simp [A, Q53.Amat, Q53.cf, Q53.ex]
  rw [e]
  exact Q53.relation hξ hr

end Q53Check

#print axioms Q53Check.general
#print axioms Q53Check.dim17
#print axioms Q53Check.subgroups_differ
#print axioms Q53Check.relation
