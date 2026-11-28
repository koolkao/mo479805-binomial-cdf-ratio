# MathOverflow 479805: a ratio inequality for binomial distribution functions, with a Lean proof

**Status (v0.1.0, preliminary, 28 November 2026):** answer to MathOverflow 479805, proved on paper and in
Lean 4 / Mathlib. Referee: Fable (Anthropic) on the mathematics, verdict CORRECT, with one wrong side remark (the
case p ∈ {0, 1}) fixed (`reviews/math-fable-referee.md`). The Lean files have not yet been refereed. Further reviews
and a fuller literature check may lead to corrected versions. A Left to Solve statement for this question (PR #18265
on GuillaumeBAUD-coder/open-math-agents) is open and not yet merged.

## 1. The question and the result

MathOverflow [479805](https://mathoverflow.net/questions/479805) (Marcos Kiwi, 30 September 2024; no answers when
checked on 28 November 2026). Let F_Z be the distribution function of Z, X ~ Bin(n, p), Y ~ Bin(m, p), n > m. Does

    (1/(m−k)) · (F_Y(k) + F_Y(k+1)) / (F_Y(k−1) + F_Y(k))  ≥  (1/(n−k)) · (F_X(k) + F_X(k+1)) / (F_X(k−1) + F_X(k))   (1)

hold for every k ∈ {1, …, m−1}? (The asker can prove the one-term version with F(k)/F(k−1).)

**Answer: yes, strictly, for every p ∈ (0, 1).** Fix k ≥ 1 and put
h(n) = (F_n(k) + F_n(k+1)) / ((n−k)(F_n(k−1) + F_n(k))). Then h(n) > h(n+1) for every n ≥ k+1, which gives (1).
The proof writes F_n(k−1), F_n(k), F_n(k+1) as incomplete beta integrals, integrates by parts once, and reduces
h(n) > h(n+1) to Cauchy–Schwarz and monotonicity for the moments of a positive measure on [0, 1]. Details in
[`NOTE.md`](NOTE.md). Numerically the inequality is tight as p → 1.

## 2. How to check

Lean (Lean v4.33.1, Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`, the v4.33.1 release used by Left to Solve CI):

```sh
lake exe cache get   # downloads the prebuilt Mathlib
lake build           # builds MO479805.lean and Check.lean
```

The build prints `#print axioms` for the main theorems; each reports only `[propext, Classical.choice, Quot.sound]`.
Neither file contains `sorry`, `admit`, `axiom` or `native_decide`. `BUILD-LOG.txt` records a from-scratch build.

Scripts (Python 3 with mpmath and sympy): see `code/` and `NOTE.md`.

## 3. The Lean statements

- `MO479805.main (p) (0 < p) (p < 1) (n m) (m < n) (k) (1 ≤ k) (k ≤ m - 1)`: inequality (1), non-strict, with
  `cdf n p t = ∑_{i ≤ t} C(n, i) p^i (1 − p)^(n − i)`.
- `Check.lean`: `MO479805Check.as_asked` restates (1) with its own definition of the binomial distribution function
  and `k ∈ Icc 1 (m − 1)`.

Not formalized: strictness and the remarks.

## 4. Contents

| Path | What it is |
|---|---|
| `NOTE.md` | the answer: theorem, proof, remarks, the route of the Lean proof |
| `MO479805.lean`, `Check.lean` | the Lean proof and the restatement |
| `lakefile.toml`, `lake-manifest.json`, `lean-toolchain` | the Lake project, pinned to Mathlib v4.33.1 |
| `BUILD-LOG.txt` | a from-scratch build |
| `code/` | numerical and symbolic checks |
| `reviews/` | the Fable referee report |

## 5. Authorship, AI disclosure, license

- Ming-Chih Kao (Stanford University, GitHub @koolkao).
- The proof, the Lean code, the scripts and this text were written by Claude Code agents (Anthropic) directed by the
  author. Fable (Anthropic) refereed the mathematics.
- The author is responsible for the work.
- License: Apache-2.0 (`LICENSE`). The question is quoted from MathOverflow (CC BY-SA 4.0).
- Cite: see `CITATION.cff`.
