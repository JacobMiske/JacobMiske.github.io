---
layout: page
title: FE Engineering Economics
permalink: /fe_econ/
description: My FE study notes on time value of money, interest factors, present worth, annual cost, rate of return, depreciation and break-even analysis.
mathjax: true
---

My notes on **Engineering Economics**. It is a small share of the FE Mechanical exam, but the
questions are formulaic and fast once the factor notation is second nature. The handbook has
the factor formulas and tables of factor values for common interest rates. Draw a
cash-flow diagram for every problem.

* TOC
{:toc}

## Notation

- $$P$$ = present amount (time 0)
- $$F$$ = future amount (end of period $$n$$)
- $$A$$ = uniform amount at the **end** of each period 1 through $$n$$
- $$G$$ = uniform gradient (amount increases by $$G$$ each period, starting at zero in period 1)
- $$i$$ = interest rate per period, $$n$$ = number of periods

Factor notation reads "find X given Y": $$(P/F, i, n)$$ converts a future amount to a present amount.

## Interest factors

$$ (F/P,i,n) = (1+i)^n, \qquad (P/F,i,n) = (1+i)^{-n} $$

$$ (P/A,i,n) = \frac{(1+i)^n - 1}{i(1+i)^n}, \qquad (A/P,i,n) = \frac{i(1+i)^n}{(1+i)^n - 1} $$

$$ (F/A,i,n) = \frac{(1+i)^n - 1}{i}, \qquad (A/F,i,n) = \frac{i}{(1+i)^n - 1} $$

Each pair is reciprocal. Also note $$(A/P) = (A/F) + i$$.

**Effective annual rate** for a nominal annual rate $$r$$ compounded $$m$$ times per year:

$$ i_{eff} = \left(1 + \frac{r}{m}\right)^m - 1, \qquad \text{continuous: } i_{eff} = e^{r} - 1 $$

## Comparing alternatives

- **Present worth (PW):** convert everything to time 0 at the minimum attractive rate of return
  (MARR). Alternatives must be compared over the **same** time span (use the least common
  multiple of lives, or a study period).
- **Equivalent uniform annual cost/worth (EUAC/EUAW):** convert everything to an annual
  amount. Comparison works directly with unequal lives (assuming repeatability).
- **Capitalized cost:** present worth of a perpetual series, $$P = A/i$$.
- **Rate of return (IRR):** the interest rate at which PW = 0. Accept if IRR ≥ MARR. When
  ranking mutually exclusive options, use **incremental** analysis, not the individual IRRs.
- **Benefit–cost ratio:** B/C = PW of benefits / PW of costs; accept if ≥ 1. Again use
  incremental B/C when comparing alternatives.
- **Payback period:** time until cumulative net cash flow reaches zero (usually ignores
  interest). Quick but crude.

## Depreciation and costs

**Straight line:**

$$ D_j = \frac{C - S_n}{n}, \qquad BV_j = C - j\,D_j $$

where $$C$$ is the initial cost, $$S_n$$ the salvage value, $$n$$ the recovery period and $$BV_j$$
the book value at the end of year $$j$$.

**MACRS:** the yearly deduction is the initial cost (salvage ignored) times a tabulated
percentage. The table is in the handbook.

**Break-even:** set total cost equal to total revenue. With fixed cost $$F_c$$, variable cost $$v$$
per unit and price $$p$$ per unit, the break-even quantity is $$Q = \frac{F_c}{p - v}$$.

Cost vocabulary: fixed vs. variable, sunk (already spent, ignore it in decisions), opportunity
cost, life-cycle cost.

## Common traps

- Using an annual rate with monthly periods. Match $$i$$ to the compounding period.
- Treating a sunk cost as relevant to a decision.
- Forgetting that salvage value is a positive cash flow (it reduces cost).
- Comparing present worths of alternatives with different lives over different spans.
- Annuity formulas assume end-of-period payments starting one period from now. A payment
  at time 0 has to be handled separately.
- Gradient series start at zero in period 1, not in period 0.

## Worked examples

### Example 1: Present worth of a future amount

How much must be invested today at 6% per year to have \\$10,000 in five years?

<details markdown="1">
<summary>Solution</summary>

$$ P = F(P/F, 6\%, 5) = \frac{10{,}000}{(1.06)^5} = \$7{,}473 $$

</details>

### Example 2: Loan payment

A \\$25,000 loan is repaid monthly over five years at 6% nominal annual interest, compounded
monthly. Find the monthly payment and the total interest paid.

<details markdown="1">
<summary>Solution</summary>

$$i = 0.06/12 = 0.005$$ per month and $$n = 60$$.

$$ A = P(A/P, 0.5\%, 60) = 25{,}000\,\frac{0.005(1.005)^{60}}{(1.005)^{60} - 1} = \$483.32 $$

Total paid: $$60 \times 483.32 = \$28{,}999$$, so total interest is about \\$3,999.

</details>

### Example 3: Unequal lives, annual cost

At a MARR of 8%, which machine is cheaper?

| | Machine A | Machine B |
|---|---|---|
| First cost | \\$50,000 | \\$70,000 |
| Annual operating cost | \\$8,000 | \\$5,000 |
| Salvage value | \\$5,000 | \\$10,000 |
| Life | 5 years | 8 years |

<details markdown="1">
<summary>Solution</summary>

The lives differ, so compare equivalent uniform annual cost.

$$ EUAC_A = 50{,}000(A/P,8\%,5) + 8{,}000 - 5{,}000(A/F,8\%,5) $$

$$ EUAC_A = 12{,}523 + 8{,}000 - 852 = \$19{,}671 $$

$$ EUAC_B = 70{,}000(A/P,8\%,8) + 5{,}000 - 10{,}000(A/F,8\%,8) $$

$$ EUAC_B = 12{,}181 + 5{,}000 - 940 = \$16{,}241 $$

Machine B is cheaper by about \\$3,400 per year.

</details>

### Example 4: Effective rate and depreciation

(a) What is the effective annual rate for 12% compounded monthly? (b) A \\$40,000 machine has a
six-year life and a \\$4,000 salvage value. What is its straight-line book value after three years?

<details markdown="1">
<summary>Solution</summary>

(a)

$$ i_{eff} = (1.01)^{12} - 1 = 12.68\% $$

(b)

$$ D = \frac{40{,}000 - 4{,}000}{6} = \$6{,}000/\text{yr}, \qquad BV_3 = 40{,}000 - 3(6{,}000) = \$22{,}000 $$

</details>

---

[← FE Resources](/fe_toc/)
