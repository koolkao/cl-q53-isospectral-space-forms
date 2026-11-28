# Lean formalization of Theorem 1's eigenvalue matching (v0.5.0)

Lake project: Lean v4.33.1 and Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`, the pinned environment of
formal-conjectures. Build: `cd lean && lake exe cache get && lake build`. `../BUILD-LOG.txt` records a fresh-clone
build. Axioms: `propext`, `Classical.choice` and `Quot.sound` only (printed by `Check.lean`). No `sorry`, no
`native_decide`; `decide` is used only for finite facts in `ZMod 91` and `ZMod 3`.

## What is proved

The model is the complex form of Wolf's representations ([CL, Thm 4.1]), summed over blocks `j : J`. The basis is
indexed by `J × ZMod d`.
- `A` is diagonal, with entry `ξ ^ val (k j * r ^ val u)` at `(j, u)`.
- `B = ω₀ • S`, where `S` is the permutation matrix of `(j, u) ↦ (j, u + 1)`.
With `ω₀ ^ d = ω` this is conjugate to the complex part π_{k,l} of [CL]'s ρ_{k,l}, so it has the same
characteristic polynomials.

- `Q53Check.general` (`Check.lean`), via `Q53.charpoly_eq` (`Thm1.lean`). Take any commutative ring `R`, `ξ` with
  `ξ ^ m = 1`, `d` prime, `r_i ^ d = 1` with `r_i − 1` a unit in `ZMod m`, and coefficient maps `k_1, k_2` with equal
  multisets `{k_1 j · r_1 ^ u}` and `{k_2 j · r_2 ^ u}` (the transversal condition ⊎ k_j H_1 = ⊎ k'_j H_2). Then for
  all `a, b`, `charpoly (A_1 ^ a * B ^ b) = charpoly (A_2 ^ a * B ^ b)`.
  Proof: if d ∤ b, then `A^a B^b` is conjugate to `B^b` by the diagonal matrix `A^c` with `c = a (1 − r^b)⁻¹`,
  using `S A(x) = A(x r) S`. If d ∣ b, then `B^b` is a scalar, the matrix is diagonal, and the two diagonals agree
  as multisets.
- `Q53Check.dim17`: the instance m = 91, d = 3, r_1 = 16, r_2 = 9, k = (1, 29, 22) on both sides. The hypotheses are
  checked by `decide`.
- `Q53Check.subgroups_differ`: 9 is not a power of 16 in `ZMod 91`, so ⟨16⟩ ≠ ⟨9⟩.
- `Q53Check.relation`: `B A = A ^ r B`, the defining relation of Γ_d(m, n, r).

`Check.lean` restates these with its own definitions of `A` and `B`, written out from scratch, and identifies them
with those of `Thm1.lean`.

## What is not formalized

The following steps of Theorem 1 are on paper only (CONSOLIDATED.md §3):
- that the real representation ρ has eigenvalues Eig π ∪ conj(Eig π) (apply `general` with `ξ⁻¹, ω₀⁻¹` for the
  conjugate half);
- fixed point freeness;
- that Γ_d(m, n, r) is presented by A, B;
- the passage from per-element eigenvalue matching to strong isospectrality ([CL, Prop 4.3], Wolf 2001; Mathlib has
  no Laplace spectra of space forms);
- non-isomorphism beyond `subgroups_differ` ([CL, Prop 2.5]).
