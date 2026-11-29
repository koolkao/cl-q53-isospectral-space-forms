# Isospectral spherical space forms of dimension ≡ 1 (mod 4) with non-isomorphic fundamental groups: an answer to Colantonio–Lauret, Question 5.3 (preliminary)

Version 0.5.2 (preliminary, 29 November 2026). v0.5.2: literature update for Question 5.1 (the Documenta version, and an earlier computational preprint on the dimension-7 and dimension-11 Type I cases); see [CHANGELOG.md](CHANGELOG.md).

## The questions

M. Colantonio and E. A. Lauret, *The fundamental group of a spherical space form is not audible*, Documenta Math.
(2026), [doi:10.4171/dm/1102](https://doi.org/10.4171/dm/1102); [arXiv:2602.12939](https://arxiv.org/abs/2602.12939)
(v2, 13 Aug 2026; numbering below follows v2, and Questions 5.1, 5.3 and 5.4 are unchanged in the published
Documenta version, where Question 5.1 is on p. 21), ask:

- **Question 5.3.** Are there isospectral spherical space forms of dimension ≡ 1 (mod 4) with non-isomorphic
  fundamental groups?
- **Question 5.4.** Does their Theorem 4.4 explain all pairs of isospectral spherical space forms with
  non-isomorphic fundamental groups?

They also ask (**Question 5.1**) for the smallest dimension of such a pair; their table lists dimensions 7 and 11 as
unknown. Theorem 3 and Proposition 5 below concern the Type I part of that question.

**Prior computational work on Question 5.1.** An AI-generated preprint, *Isospectral spherical space forms with
non-isomorphic fundamental groups in dimensions 7 and 11: an exhaustive search over the groups of Type I*
(Korea Superintelligence Labs, 7 September 2026, <https://ideosphere.ai/papers/isospec-ssf-small>; not
peer-reviewed), reports computational exclusions for all three Type I cells: no isospectral pair with
non-isomorphic groups of order up to 100,000 for (d, t) = (4, 1) in dimension 7, up to 200,000 for (6, 1) in
dimension 11, and up to 10,000 for (3, 2) in dimension 11. It predates our work on the computational side, and we
had missed it in earlier versions. Our Theorem 3 and Proposition 5 give general proofs that remove the order bounds
for (4, 1) and (6, 1). The cell (3, 2) remains open; that preprint's order bound is the best known there, and our
own (3, 2) numerics (level m = pq in the generic stratum, pq ≤ 40,000) are complementary. We thank GitHub user
**555tery** for pointing us to this preprint (lefttosolve2/open-math-agents PR #89918). We could not re-run its
computations, since its code is not public, so its numbers are recorded as its claims.

## Results

| Result | Statement | Status |
|---|---|---|
| Theorem 1 | For every odd prime d there are **strongly isospectral** spherical space forms of dimension 2d² − 1 ≡ 1 (mod 4) whose (Type I) fundamental groups are not isomorphic. Smallest case: S¹⁷/Γ₃(91, 9, 16) and S¹⁷/Γ₃(91, 9, 9), groups of order 819. | paper proof; numerically checked (dimensions 17 and 49) |
| Answer to Q5.3 | **Yes.** | from Theorem 1 |
| Answer to Q5.4 | **No.** Their Theorem 4.4 assumes "n = 2d and r1r2 ≡ −1 (mod m)", so its groups have even order 2dm. Theorem 1 with n = d² gives groups of odd order md², which cannot arise from Theorem 4.4 under any presentation. | from Theorem 1 |
| Theorem 2 | For **irreducible** representations the answer is no for every odd d: isospectral (2d − 1)-dimensional space forms of this type have isomorphic fundamental groups. This extends the irreducible case of Ikeda's theorem for odd prime d (Osaka J. Math. 17 (1980), Thm 3.1; restated in J. Math. Soc. Japan 35 (1983), Thm 2, p. 443). With Ikeda 1983, Thm 1 (p. 442; isomorphic ⇒ isospectral) it gives "isospectral ⇔ isomorphic" for every odd d. | paper proof; Step 3 uses `theorem mo503314` (lean/Main.lean, mo503314-two-primes v1.0.0, commit 566defa) |
| Corollary | 17 is the smallest dimension ≡ 1 (mod 4) with such a pair. | paper proof; uses Theorem 1 and Ikeda's odd-prime results only (not the MO 503314 theorem) |
| Theorem 3 (new in v0.2.0) | **Dimension 7, Type I:** isospectral 7-dimensional spherical space forms with a Type I fundamental group have isomorphic fundamental groups. This settles the Type I part of the "dimension 7: unknown" entry in [CL, Question 5.1]; groups of Wolf types II–VI are not treated. | paper proof ([DIM7.md](DIM7.md)); referee Fable CORRECT; numerics: no d = 4 lens coincidence for m ≤ 6001 (`code/lensd.py`) |
| Proposition 5 (new in v0.3.0) | **Dimension 11, irreducible (d, t) = (6, 1):** isospectral S¹¹/ρ(Γ₆(m, n, rᵢ)) with ρ irreducible have isomorphic fundamental groups. The only remaining Type I case in dimension 11 is (d, t) = (3, 2) (reducible), which is **open**. | paper proof ([DIM11-D6.md](DIM11-D6.md)); referee Fable CORRECT; `code/cross6.py` (redundant check) |

The examples of Theorem 1 use **reducible** representations (sums over transversals of K = H₁H₂ ≤ (ℤ/m)ˣ). The key
fact is that for A^aB^b with gcd(b, d) = 1 the eigenvalues do not depend on r or k, so the map A^aB^b ↦ A^aB^b matches
eigenvalues element by element. Colantonio–Lauret's computer search covered irreducible representations only.

Theorem 2 reduces isospectrality to the identity (*) of MathOverflow 503314 and then applies our theorem on that
question: [koolkao/mo503314-two-primes](https://github.com/koolkao/mo503314-two-primes) (v1.0.0, full Lean proof
for odd d: `theorem mo503314` in `lean/Main.lean`, whose hypothesis is exactly (*); Proposition 5(d) uses the
absolute-value form, which rests on the refereed paper proof in that repository's NOTE.md).

**Main document (v0.4.1; v0.5.1 changes only Ikeda citations): [CONSOLIDATED.md](CONSOLIDATED.md)** — Theorems 1–3, Proposition 5, the open case (d, t) = (3, 2) in dimension 11 with its reduction and negative numerics; refereed as a whole by Fable (CORRECT) and Astra 6.2 (FIXABLE; all fixes applied). Earlier per-result write-ups: [NOTE.md](NOTE.md) (Theorems 1–2) [DIM7.md](DIM7.md) (Theorem 3) and [DIM11-D6.md](DIM11-D6.md) (Proposition 5). Numerical checks: [code/](code/); CONSOLIDATED.md §8 says exactly what each script checks (tolerances, what is
asserted and what is only printed, recorded outputs). None of them is part of a proof.

## Review status (honest scope)

- v0.4.0: the consolidated note was refereed as a whole from clean copies: Fable OVERALL CORRECT (conditional on the MO 503314 theorem, Lean-checked for odd d); Astra 6.2 OVERALL FIXABLE (Theorems 1–3 and the Corollary correct; Proposition 5 / Lemma 6 correct with the m₃ = 1 / m₆ = 1 qualification; one false sentence in the §7 reduction replaced by Astra's level-grouping argument). All fixes applied ([reviews/](reviews/)).

- v0.4.1: changes after an Astra 6.2 pre-publication review. It found Theorem 1, the Q5.3 answer and minimality
  CORRECT, and Q5.4 and Theorem 2 FIXABLE. Changes: CL's Theorem 4.4 hypothesis is quoted and the Q5.4 answer now
  uses the odd-order argument; Step 3 has a theorem-level reference into mo503314 v1.0.0; minimality is no longer
  said to depend on MO 503314; the scripts' scope is stated exactly (and a pole-sampling edge case fixed in the lens
  hashes); CL is cited at Documenta Math., with Wolf 2001 and Gilkey 1985.
- Independent referee (Fable, fresh context): **OVERALL CORRECT** (Theorem 1 unconditionally; Theorem 2 relies on
  the MO 503314 theorem, Lean-checked for odd d. The minimality corollary does not: it uses Theorem 1 and Ikeda's
  odd-prime results).
- Independent referee (Gemini 4 Neon): every step correct; **FIXABLE** presentation gaps (minimality bookkeeping,
  oddness of m, displaying (*) explicitly, quoting Q5.4). All were applied before this release.
- v0.5.1: Ikeda, J. Math. Soc. Japan 35 (1983) 437–444 (doi:10.2969/jmsj/03530437) read in full (all 8 pages).
  It treats only pairs with **isomorphic** groups: Thm 1 (p. 442) irreducible Type 1 forms with isomorphic noncyclic
  groups are isospectral; Thm 2 (p. 443) odd prime d, isospectral ⇔ isomorphic (the ⇒ part quoted from Osaka J.
  Math. 17 (1980)); Thms 3–4 (p. 444) isospectral non-isometric pairs with isomorphic groups. It does not contain
  Theorems 1–3, Proposition 5, the dimension-17 example or the answers to Q5.3/Q5.4, and it states (p. 437) that the
  author does not know of any topological difference between his noncyclic pairs. Our formula (E) is his (3.9)
  (p. 443), and the proof of our Theorem 1 uses his method (an explicit bijection of the groups matching
  characteristic polynomials, then his Cor 1.2, p. 439); what is new is applying it to two different subgroups
  ⟨r_1⟩ ≠ ⟨r_2⟩ with reducible representations.
- v0.5.2: cites the earlier computational preprint on the Type I cells of Question 5.1 (see "Prior computational
  work" above; pointer from 555tery) and Question 5.1's page in the Documenta version.
- Not yet done: a full novelty check beyond Ikeda 1983, [CL] and that preprint.
- **Lean (new in v0.5.0):** [lean/](lean/) machine-checks Theorem 1's eigenvalue matching. It proves, for every
  prime d and every commutative ring, that A₁^aB^b and A₂^aB^b have equal characteristic polynomials under the
  transversal condition, plus the dimension-17 instance (`Q53Check.general`, `Q53Check.dim17`, `lean/Check.lean`).
  Axioms: propext, Classical.choice and Quot.sound only. Fresh-clone build: [BUILD-LOG.txt](BUILD-LOG.txt). The
  geometric steps (strong isospectrality from almost conjugacy, freeness, non-isomorphism) are not formalized;
  see [lean/README-lean.md](lean/README-lean.md). Theorems 2 and 3 and Proposition 5 are not formalized.
- Recency check (28 Nov 2026): the only newer related paper we found, Colantonio
  [arXiv:2609.01920](https://arxiv.org/abs/2609.01920), treats d = 2 with isomorphic groups and does not address
  Q5.3 or Q5.4.

## Credits and disclosure

The questions, notation and the representation theory used (Wolf, *Spaces of Constant Curvature*, Thm 5.5.10,
used via [CL, Thm 4.1]) are due to the cited authors. The eigenvalue formula (E) is Ikeda's (3.9) (J. Math. Soc. Japan 35
(1983), p. 443, stated there for k = 1; checked against the original in v0.5.1); our derivation is self-contained.
The element-by-element matching in Theorem 1 follows Ikeda's proof of his Theorem 1 ([Ik83], (3.10)–(3.11), p. 443,
with Cor 1.2, p. 439), which he applied to isomorphic groups. Strong isospectrality from almost conjugacy: Wolf, Results Math. 40 (2001), Cor. 2.13
(doi:10.1007/BF03322715), via [CL, Prop 4.3]. Gilkey, Compositio Math. 56 (1985), proved Ikeda's 1983 examples
strongly isospectral. Bounded computational exclusions for the Type I cells (4, 1), (6, 1) and (3, 2) of Question 5.1
were reported first in the Korea Superintelligence Labs preprint of 7 September 2026 (ideosphere.ai, above); our
contribution there is the general proofs for (4, 1) and (6, 1). Thanks to 555tery for the pointer. Novelty: new as
far as we searched (29 Nov 2026).
The text and code were written by Claude Code agents directed by the author, who is responsible for the work.

License: Apache-2.0.
