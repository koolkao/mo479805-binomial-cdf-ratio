# MathOverflow 479805: a ratio inequality for binomial distribution functions

*Ming-Chih Kao. Preliminary version 0.1.0, 28 November 2026. Written by Claude Code agents (Anthropic) directed by the
author, who is responsible for the content; the mathematics was refereed by Fable (Anthropic), verdict CORRECT, report
in `reviews/`.*

MathOverflow [479805](https://mathoverflow.net/questions/479805) (Marcos Kiwi, 30 September 2024), "Inequalities concerning
cumulative distributions of binomials", had no answers or comments when checked on 28 November 2026.

**Credits and novelty.** The ingredients are standard: the beta-integral (incomplete beta) representation of the
binomial distribution function, integration by parts, and Cauchy–Schwarz for moments. We found no proof of
inequality (1) in print or online (MathOverflow, arXiv, Zenodo, GitHub searched on 28 November 2026); the literature
check is not exhaustive.

**Question.** F_Z is the cdf of Z. X ~ Bin(n,p) and Y ~ Bin(m,p) with n > m ≥ 0. Does
  (1/(m−k))·(F_Y(k) + F_Y(k+1))/(F_Y(k−1) + F_Y(k))  ≥  (1/(n−k))·(F_X(k) + F_X(k+1))/(F_X(k−1) + F_X(k))   (1)
hold for all k ∈ {1, …, m−1}? The OP can prove the one-term version (2), with F(k)/F(k−1) in place of the sums,
and asks for a proof of (1).

**Answer: YES, with strict inequality, for every p ∈ (0,1).** (At p = 0 every F equals 1 and (1) reads
1/(m−k) > 1/(n−k); at p = 1 the denominators vanish.)

Fix k ≥ 1 and p ∈ (0,1), and put x = 1 − p. For n ≥ k+1, with F_n the cdf of Bin(n,p), let
  h(n) = (F_n(k) + F_n(k+1)) / ((n−k)(F_n(k−1) + F_n(k))).
Then (1) says h(m) ≥ h(n) for k+1 ≤ m < n. So it suffices to prove:

**Theorem.** h(n) > h(n+1) for every n ≥ k+1.

## Proof
Write I_{α,β} = ∫_0^x s^α (1−s)^β ds. We use two standard facts.

* **Beta representation:** for 0 ≤ i ≤ n−1, F_n(i) = (n−i) C(n,i) I_{n−i−1, i}.
* **(IBP):** for α ≥ 1 and β ≥ 1, α I_{α−1,β} = x^α(1−x)^β + β I_{α,β−1}. This is integration by parts of
  d/ds [s^α(1−s)^β].

Let j = n − k and C = (n−k)C(n,k). Then

* F_n(k) = C I_{j−1,k};
* F_n(k+1) = C ((j−1)/(k+1)) I_{j−2,k+1} (for j ≥ 2);
* F_n(k−1) = C (k/j) I_{j,k−1}.

Hence

  (k+1) h(n) = [(k+1) I_{j−1,k} + (j−1) I_{j−2,k+1}] / [k I_{j,k−1} + j I_{j−1,k}].

**Step 1 (j ≥ 2).** Apply (IBP) with (α,β) = (j−1, k+1) to the numerator and with (α,β) = (j, k) to the
denominator:

  (k+1) h(n) = [x^{j−1}(1−x)^{k+1} + 2(k+1) I_{j−1,k}] / [2j I_{j−1,k} − x^j(1−x)^k].

Substitute s = xu and put ρ(u) = (1 − xu)/(1−x), which is ≥ 1 and decreasing on [0,1] with ρ(1) = 1. Let
K_i = ∫_0^1 u^i ρ(u)^{k−1} du for i ≥ 0. Then

* I_{j−1,k} = x^j(1−x)^k ∫u^{j−1}ρ^k du;
* ∫u^{j−1}ρ^k = (K_{j−1} − xK_j)/(1−x), since ρ^k = ρ^{k−1}(1 − xu)/(1−x);
* j ∫u^{j−1}ρ^k = 1 + (kx/(1−x)) K_j, by parts with ρ' = −x/(1−x).

After cancelling the common factor x^j(1−x)^{k−1},

  T_j := (k+1) h(k+j) = [c₀ + 2(k+1)(K_{j−1} − xK_j)] / [c₁ + 2kxK_j],  where c₀ = (1−x)²/x and c₁ = 1−x.

The denominators are positive. Write Δ_i = K_{i−1} − K_i = ∫u^{i−1}(1−u)ρ^{k−1} du. A direct expansion
(checked with sympy) gives

  N_j D_{j+1} − N_{j+1} D_j = −2k x c₀ Δ_{j+1} + 2(k+1) c₁ (Δ_j − xΔ_{j+1}) + 4k(k+1) x (K_{j−1}K_{j+1} − K_j²).

The K_i are the moments of the positive measure ρ^{k−1}du on [0,1]. This gives two facts:

1. K_{j−1}K_{j+1} > K_j², by Cauchy–Schwarz, strictly because the measure is not a point mass.
2. Δ_j ≥ Δ_{j+1} > 0, because u^{j−1} ≥ u^j. Hence Δ_j − xΔ_{j+1} ≥ (1−x)Δ_{j+1}.

Since x c₀ = (1−x)², the cross difference is

  ≥ [−2k + 2(k+1)] (1−x)² Δ_{j+1} + (positive) = 2(1−x)² Δ_{j+1} + (positive) > 0.

So T_j > T_{j+1}, i.e. h(n) > h(n+1), for n ≥ k+2.

**Step 2 (n = k+1, i.e. j = 1).** (Redundant, as the referee noted: the T_j formula also holds at j = 1, since then
F_n(k+1) = 1 and (k+1)/C = 1 = (1−x)^{k+1} + (k+1)I_{0,k}; Step 1 then runs with K₀, K₁, K₂. Kept as a cross-check.) Here F_{k+1}(k+1) = 1, F_{k+1}(k) = 1 − p^{k+1} and
F_{k+1}(k−1) = 1 − p^{k+1} − (k+1)p^k q, where q = 1 − p. So

  h(k+1) = (2 − p^{k+1}) / (2 − 2p^{k+1} − (k+1) p^k q),
  h(k+2) = A/B, with A = 2 − 2p^{k+2} − (k+2)p^{k+1}q and B = 2[2 − 2p^{k+2} − 2(k+2)p^{k+1}q − C(k+2,2)p^k q²].

These denominators are sums of F's, hence positive. With P := p^k, the polynomial identity (checked symbolically in
p, P and k by sympy, code/j1sym_479805.py)

  (2 − p^{k+1}) B − A (2 − 2p^{k+1} − (k+1)p^k q) = 2(1−p)³ [ Σ_{i=1}^{k+1} i p^{2k+1−i} + Σ_{i=1}^{k} i(i+1) p^{i−1} ]

has a right side > 0 on (0,1). So h(k+1) > h(k+2). ∎

## Remarks
* The same method gives the OP's (2) in one line: (1/(n−k)) F_n(k)/F_n(k−1) = (1/k) E[(1−s)/s], where s has
  density ∝ s^{n−k}(1−s)^{k−1} on [0, 1−p]. This expectation decreases in n by the monotone likelihood ratio.
* The inequality is tight as p → 1. Numerically, min over p ≤ 0.99, n ≤ 40 of LHS/RHS is 1.0000143
  (p = 0.99, n = 40, m = 39, k = 1; code/t479805.py).
* Checks: the formula for T_j matches direct evaluation (code/chk_formula_479805.py). The cross-multiplication
  identity and the j = 1 identity were verified with sympy.

## Machine-checked part

`MO479805.lean` (Lean v4.33.1, Mathlib `0df444a`; axioms `propext`, `Classical.choice`, `Quot.sound` only) proves
`MO479805.main`: inequality (1) (non-strict) for every 0 < p < 1, n > m and 1 ≤ k ≤ m − 1, with `cdf n p t` the
binomial distribution function. The route differs slightly from the paper proof above: integration by parts by the
fundamental theorem of calculus; the beta representation by induction; the moments A_t = ∫₀ˣ s^t (1 − s)^{k−1} ds
with three positivity facts proved by integrating non-negative quadratics (x·A_t ≥ A_{t+1};
x²A_t − 2xA_{t+1} + A_{t+2} ≥ 0; A_t(A_tA_{t+2} − A_{t+1}²) = ∫(A_{t+1} − A_t s)²(1 − s)^{k−1} ds ≥ 0, so
Cauchy–Schwarz needs no square roots); then (k+1)h(n) = N/D directly from F(k ± 1) = F(k) ± pmf, and a polynomial
identity for N_i D_{i+1} − N_{i+1} D_i. `Check.lean` restates (1) from the question text with its own definition of
the binomial distribution function. **Not formalized:** strictness, the remarks. The Lean files were not part of the
referee's review.

## Scripts (Python 3 with mpmath and sympy)

- `code/t479805.py`: minimum of LHS/RHS over a grid (p ≤ 0.99, n ≤ 40); `code/t479805b.py`: monotonicity of h near p = 1.
- `code/chk_formula_479805.py`: the formula for T_j against direct evaluation.
- `code/j1_479805.py`, `code/j1sym_479805.py`: the j = 1 identity, symbolically.
- `code/poly479805.py`: factorizations of h(n) − h(n+1) numerators for small k, n.
