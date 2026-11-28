# Referee report on NOTE.md

I found no mathematical error in any claimed result. Every proof step was re-derived by hand; the [CL] statements were checked against the extracts, except the "(4.6)–(4.7)" equation numbers, which I did not look up. The issues are expository, plus some unsupported provenance and numerics claims.

## Issues

1. **GAP — §1 table / §3, "No to Q5.4".** The body never argues that the Theorem 1 pairs fall outside [CL, Thm 4.4]. Fix: add one sentence. Thm 4.4 needs n = 2d, which forces d and n to be powers of 2 [CL, Rem 4.5]; Theorem 1 has d odd and d² | n. Phrase the answer as "these pairs are not instances of Thm 4.4".

2. **GAP (non-claimed section) — §7.**
   - "The lens function depends only on levels e | rad(m)" is false as written: poles occur at every level e | m. What is true is that the level-e polar data depends only on S mod e.
   - "It suffices to rule out … m = pq" is asserted, not proved. Label it as a programme.
   - `num/lens11.py` and `num/lens32.py` are cited but not in `num/`.
   - The "searched range" is unspecified.
   - κ clashes with κ of §4.

3. **MINOR — §1, "[MO503314] … Lean-checked".** `theorem-full.md` contains no mention of Lean, only an AI referee and numerics. Drop the claim or cite the artefact precisely.

4. **MINOR — §8.**
   - "m = 91, r = 30 vs 23, 144 choices" has no script.
   - "None in [CL, Table 1]" is unsupported by anything supplied.

5. **MINOR — §6(d).** The MO theorem needs m ≥ 2. Add "if m_3 > 1 (otherwise nothing to prove)".

6. **MINOR — Corollary (§3).**
   - Dimension 1 (≡ 1 mod 4) is not mentioned; it is trivial.
   - The d = 1 paragraph is redundant: Ikeda's Thm 3.1, as quoted in [CL], already covers all space forms in dimensions 5, 9, 13.
   - "(Orders ≤ 2 are excluded by volume)" is cryptic. Say that Thm 4.1 needs |Γ| ≥ 3 and that the order is audible.
   - The last line, on dimension 17, is irrelevant to minimality.

7. **MINOR — Remark (1) after Theorem 2, "extends Ikeda".** For composite d, Ikeda's unrestricted statement ("dimension 2d − 1 ⇒ isomorphic") is false, by Theorem 1 itself (d = 9, dimension 17). Say explicitly that only the irreducible case extends.

8. **MINOR — §1 table, "Smallest: S¹⁷…".** This means the smallest dimension ≡ 1 (mod 4), not the smallest overall ([CL] has dimension 15) and not the smallest order. Say so.

9. **MINOR — Theorem 1 statement.** "m odd" is redundant, since it follows from the units r and r − 1. State that k_j ∈ K ⊂ U_m gives gcd(k_j, m) = 1 as Thm 4.1 requires.

10. **MINOR — Lemma 6.** The statement refers to G, which is defined only inside §6(f). Make it self-contained, with H_1 = ⟨(x,y)⟩, H_2 = ⟨(x,y⁻¹)⟩ and S_i, F, G defined in the lemma.

11. **MINOR — Q5.1.** The note correctly does not claim an answer. A sentence on what remains open would prevent over-reading: dimension 7 for non-Type-I groups; dimension 11 for (3,2) and non-Type-I groups.

## Verdicts

- **Theorem 1: correct.**
  - Formula (E) matches Ikeda's formula as quoted in [CL, proof of Thm 4.4].
  - The fixed-point-free check, the two cases g ∈ {1, d}, the coset-multiset argument, and the uses of Prop 4.3 and Prop 2.5 are all correct.
  - The Dirichlet existence argument and the arithmetic of the 91/9/16/9 example are correct.
  - Q5.3 "yes" is justified. Q5.4 "no" is true but needs issue 1.
- **Theorem 2: correct, conditional on [MO503314].**
  - Step 1 (pole separation) is valid for all d and t.
  - Step 2 is right: all 2d/κ contributing terms are the same function, so there is no cancellation, and κ_1 = κ_2 is legitimately derived.
  - The hypotheses of the MO theorem are all met: gcd(m,d) = 1, exact order d, r_i − 1 a unit, (*) for all k.
- **Corollary: correct**, with the cosmetic issue 6.
- **Theorem 3: correct, properly scoped to Type I.**
  - The reduction via Thm 1.7, Thm 4.1 and Prop 5.2 is right.
  - In Prop 4, the m_1/m_2 split, the double-pole log-derivative identity (B_e), the evaluation Φ(χ) = −τ(χ̄)B_{1,χ} ≠ 0, the induced-character step and the final parity contradiction all check.
- **Proposition 5 / Lemma 6: correct.**
  - (a)–(e) check, including the m_6 = 7 exception.
  - (d) uses only |(*)|, which the MO theorem explicitly permits.
  - In (f) and Lemma 6, I re-derived S_1, S_2, R, V, the row and column supports, and the exceptional cases p = 13 (x = 3), p = 7 and q = 7.
- **§7 scope:** honestly labelled open, but see issue 2. Nothing downstream depends on it.

## Numerics

- `check17.py`: 0 of 819 characteristic-polynomial mismatches; Ikeda functions agree to about 1e−13.
- `checkgen.py` (d = 5, m = 341, n = 25, dimension 49): 0 of 8525 mismatches.
- `cross6.py 200 200`: no undistinguished case.
- `lensd.py`: no hit for d = 4 with m ≤ 400, d = 6 with m ≤ 300, or d = 3 with m = 91. I did not rerun the note's m ≤ 6001 range.
- Positive control: `lensd.py` at d = 8, m = 85 does detect the known [CL] pair ⟨2⟩ vs ⟨42⟩, so the search is not vacuous.

**OVERALL: CORRECT** — conditional on the external [MO503314] theorem, and with the edits above; issues 1–4 should be fixed before circulation.
