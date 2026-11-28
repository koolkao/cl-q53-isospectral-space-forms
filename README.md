# Isospectral spherical space forms of dimension ≡ 1 (mod 4) with non-isomorphic fundamental groups: an answer to Colantonio–Lauret, Question 5.3 (preliminary)

Version 0.4.0 (preliminary, 28 November 2026).

## The questions

M. Colantonio and E. A. Lauret, *The fundamental group of a spherical space form is not audible*,
[arXiv:2602.12939](https://arxiv.org/abs/2602.12939) (v2, 13 Aug 2026), ask:

- **Question 5.3.** Are there isospectral spherical space forms of dimension ≡ 1 (mod 4) with non-isomorphic
  fundamental groups?
- **Question 5.4.** Does their Theorem 4.4 explain all pairs of isospectral spherical space forms with
  non-isomorphic fundamental groups?

## Results

| Result | Statement | Status |
|---|---|---|
| Theorem 1 | For every odd prime d there are **strongly isospectral** spherical space forms of dimension 2d² − 1 ≡ 1 (mod 4) whose (Type I) fundamental groups are not isomorphic. Smallest case: S¹⁷/Γ₃(91, 9, 16) and S¹⁷/Γ₃(91, 9, 9), groups of order 819. | paper proof; numerically checked (dimensions 17 and 49) |
| Answer to Q5.3 | **Yes.** | from Theorem 1 |
| Answer to Q5.4 | **No.** Their Theorem 4.4 needs n = 2d (so d is a power of 2); the pairs of Theorem 1 have d an odd prime and n = d². | from Theorem 1 |
| Theorem 2 | For **irreducible** representations the answer is no for every odd d: isospectral (2d − 1)-dimensional space forms of this type have isomorphic fundamental groups. This extends Ikeda's theorem for odd prime d (Osaka J. Math. 17 (1980)). | paper proof; uses our MO 503314 theorem (below) |
| Corollary | 17 is the smallest dimension ≡ 1 (mod 4) with such a pair. | paper proof |
| Theorem 3 (new in v0.2.0) | **Dimension 7, Type I:** isospectral 7-dimensional spherical space forms with a Type I fundamental group have isomorphic fundamental groups. This settles the Type I part of the "dimension 7: unknown" entry in [CL, Question 5.1]; groups of Wolf types II–VI are not treated. | paper proof ([DIM7.md](DIM7.md)); referee Fable CORRECT; numerics: no d = 4 lens coincidence for m ≤ 6001 (`code/lensd.py`) |
| Proposition 5 (new in v0.3.0) | **Dimension 11, irreducible (d, t) = (6, 1):** isospectral S¹¹/ρ(Γ₆(m, n, rᵢ)) with ρ irreducible have isomorphic fundamental groups. The only remaining Type I case in dimension 11 is (d, t) = (3, 2) (reducible), which is **open**. | paper proof ([DIM11-D6.md](DIM11-D6.md)); referee Fable CORRECT; `code/cross6.py` (redundant check) |

The examples of Theorem 1 use **reducible** representations (sums over transversals of K = H₁H₂ ≤ (ℤ/m)ˣ). The key
fact is that for A^aB^b with gcd(b, d) = 1 the eigenvalues do not depend on r or k, so the map A^aB^b ↦ A^aB^b matches
eigenvalues element by element. Colantonio–Lauret's computer search covered irreducible representations only.

Theorem 2 reduces isospectrality to the identity (*) of MathOverflow 503314 and then applies our theorem on that
question: [koolkao/mo503314-two-primes](https://github.com/koolkao/mo503314-two-primes) (v1.0.0, full Lean proof
for odd d).

**Main document (v0.4.0): [CONSOLIDATED.md](CONSOLIDATED.md)** — Theorems 1–3, Proposition 5, the open case (d, t) = (3, 2) in dimension 11 with its reduction and negative numerics; refereed as a whole by Fable (CORRECT) and Astra 6.2 (FIXABLE; all fixes applied). Earlier per-result write-ups: [NOTE.md](NOTE.md) (Theorems 1–2) [DIM7.md](DIM7.md) (Theorem 3) and [DIM11-D6.md](DIM11-D6.md) (Proposition 5). Numerical checks: [code/](code/) (`check17.py`, `checkgen.py`: equal
characteristic polynomials / eigenvalue multisets for every group element in the dimension-17 and dimension-49
examples; `lens11.py`: an exploratory search in dimension 11, inconclusive).

## Review status (honest scope)

- v0.4.0: the consolidated note was refereed as a whole from clean copies: Fable OVERALL CORRECT (conditional on the MO 503314 theorem, Lean-checked for odd d); Astra 6.2 OVERALL FIXABLE (Theorems 1–3 and the Corollary correct; Proposition 5 / Lemma 6 correct with the m₃ = 1 / m₆ = 1 qualification; one false sentence in the §7 reduction replaced by Astra's level-grouping argument). All fixes applied ([reviews/](reviews/)).

- Independent referee (Fable, fresh context): **OVERALL CORRECT** (Theorem 1 unconditionally; Theorem 2 and the
  minimality corollary rely on the MO 503314 theorem, which is Lean-checked for odd d).
- Independent referee (Gemini 4 Neon): every step correct; **FIXABLE** presentation gaps (minimality bookkeeping,
  oddness of m, displaying (*) explicitly, quoting Q5.4). All were applied before this release.
- Not yet done: an Astra review, a full novelty check, and reading Ikeda (J. Math. Soc. Japan 35 (1983)) in full
  (we hold only its first page). **No Lean formalization.**
- Recency check (28 Nov 2026): the only newer related paper we found, Colantonio
  [arXiv:2609.01920](https://arxiv.org/abs/2609.01920), treats d = 2 with isomorphic groups and does not address
  Q5.3 or Q5.4.

## Credits and disclosure

The questions, notation and the representation theory used (Wolf, *Spaces of Constant Curvature*, Thm 5.5.10;
[CL, Thm 4.1]) are due to the cited authors; the eigenvalue formula (E) is Ikeda's (1983, (3.9)), as quoted in [CL].
The text and code were written by Claude Code agents directed by the author, who is responsible for the work.

License: Apache-2.0.
