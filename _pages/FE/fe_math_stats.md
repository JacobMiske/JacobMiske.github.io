---
layout: page
title: FE Mathematics and Statistics
permalink: /fe_math_stats/
description: My FE study notes on algebra, calculus, linear algebra, differential equations, numerical methods, probability distributions and regression.
mathjax: true
---

My notes on the **Mathematics** and **Probability and Statistics** knowledge areas. These
questions are usually quick, so they are where to bank time for the longer thermal-fluids and
design problems. The exam calculators (NCEES keeps a list of approved models) can do a lot of
this. Knowing your calculator's matrix, equation-solver and statistics modes well is worth as
much as memorizing formulas.

* TOC
{:toc}

## Algebra and geometry

- Quadratic roots: $$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$
- Change of log base: $$\log_b x = \frac{\ln x}{\ln b}$$
- Straight line: $$y = m x + b$$; perpendicular lines have slopes with $$m_1 m_2 = -1$$
- Distance between points: $$d = \sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$$
- Circle: $$(x-h)^2 + (y-k)^2 = r^2$$
- Complex numbers: $$a + bi = r e^{i\theta}$$ with $$r = \sqrt{a^2+b^2}$$, $$\theta = \tan^{-1}(b/a)$$ (check the quadrant)

## Calculus

- Derivative test: critical points where $$f'(x) = 0$$; $$f'' > 0$$ is a minimum, $$f'' < 0$$ a maximum.
- Product, quotient and chain rules: $$(uv)' = u'v + uv'$$, $$(u/v)' = (u'v - uv')/v^2$$, $$\frac{d}{dx}f(g(x)) = f'(g)\,g'$$.
- L'Hôpital's rule for 0/0 or ∞/∞ limits: differentiate top and bottom separately.
- Integration by parts: $$\int u\,dv = uv - \int v\,du$$.
- Taylor series about $$a$$: $$f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(a)}{n!}(x-a)^n$$.

## Linear algebra

- Matrix product $$AB$$ exists only if columns of $$A$$ = rows of $$B$$; in general $$AB \ne BA$$.
- 2×2 determinant: $$\det\begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc$$; 2×2 inverse:
  $$\frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$$.
- A square matrix is invertible only if its determinant is nonzero.
- **Cramer's rule:** $$x_k = \det(A_k)/\det(A)$$, where $$A_k$$ is $$A$$ with column $$k$$ replaced by $$b$$.
- Eigenvalues solve $$\det(A - \lambda I) = 0$$.
- Vectors: $$\vec{a}\cdot\vec{b} = \lvert a\rvert \lvert b\rvert \cos\theta$$; the cross product is perpendicular to both.

## Differential equations

**First-order linear, constant coefficient:** $$\tau\,\dot{y} + y = K u$$ has the step response
$$y(t) = K u\,(1 - e^{-t/\tau})$$ from rest.

**Second-order homogeneous:** $$a y'' + b y' + c y = 0$$. Solve the characteristic equation
$$a r^2 + b r + c = 0$$:

| Roots | General solution |
|---|---|
| Real, distinct (r₁, r₂) | y = C₁ exp(r₁t) + C₂ exp(r₂t) |
| Real, repeated (r) | y = (C₁ + C₂t) exp(rt) |
| Complex (α ± βi) | y = exp(αt) (C₁ cos βt + C₂ sin βt) |

**Laplace transforms** turn linear ODEs into algebra. Use the handbook's transform table;
remember $$\mathcal{L}\{y'\} = sY(s) - y(0)$$ and the final value theorem
$$\lim_{t\to\infty} y(t) = \lim_{s\to 0} sY(s)$$ (valid if the system is stable).

## Numerical methods

- **Newton's method** for roots: $$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$$.
- **Trapezoidal rule:** $$\int_a^b f\,dx \approx \frac{h}{2}\left[f_0 + 2f_1 + \dots + 2f_{n-1} + f_n\right]$$.
- **Simpson's 1/3 rule** (even number of intervals): $$\frac{h}{3}\left[f_0 + 4f_1 + 2f_2 + 4f_3 + \dots + f_n\right]$$.
- **Euler's method** for ODEs: $$y_{n+1} = y_n + h\,f(x_n, y_n)$$.

## Probability and statistics

### Descriptive statistics

$$ \bar{x} = \frac{1}{n}\sum x_i, \qquad s = \sqrt{\frac{\sum (x_i - \bar{x})^2}{n-1}}\ \ \text{(sample)}, \qquad \sigma = \sqrt{\frac{\sum (x_i - \mu)^2}{N}}\ \ \text{(population)} $$

Median is the middle value of the sorted data; mode is the most frequent value.

### Distributions

**Binomial** (n independent trials, success probability p):

$$ P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}, \qquad \mu = np, \qquad \sigma^2 = np(1-p) $$

**Normal:** standardize with $$z = \frac{x - \mu}{\sigma}$$ and use the unit normal table.
About 68%, 95% and 99.7% of values lie within 1, 2 and 3 standard deviations.

**Confidence interval** on a mean (σ known): $$\bar{x} \pm z_{\alpha/2}\,\frac{\sigma}{\sqrt{n}}$$.
Use the t-distribution with n − 1 degrees of freedom when σ is estimated from a small sample.

### Regression

Least-squares line $$y = m x + b$$:

$$ m = \frac{S_{xy}}{S_{xx}}, \qquad b = \bar{y} - m\bar{x}, \qquad S_{xy} = \sum (x_i - \bar{x})(y_i - \bar{y}), \qquad S_{xx} = \sum (x_i - \bar{x})^2 $$

The coefficient of determination $$R^2$$ is the fraction of the variance in y explained by the fit
(1 = perfect).

## Common traps

- Calculator in degree mode when the problem is in radians (or vice versa).
- Sample vs. population standard deviation ($$n - 1$$ vs. $$N$$). The exam usually tells you which.
- "At least one" probability problems: use $$1 - P(\text{none})$$.
- Complex roots: the real part gives the decay, the imaginary part gives the oscillation frequency.
- Simpson's rule requires an even number of intervals.

## Worked examples

### Example 1: Linear system (Cramer's rule)

Solve
$$2x + y - z = 1$$,
$$x + 3y + 2z = 13$$,
$$x + z = 4$$.

<details markdown="1">
<summary>Solution</summary>

$$ \det A = \begin{vmatrix} 2 & 1 & -1 \\ 1 & 3 & 2 \\ 1 & 0 & 1 \end{vmatrix} = 2(3 - 0) - 1(1 - 2) + (-1)(0 - 3) = 6 + 1 + 3 = 10 $$

Replace column 1 with the right-hand side:

$$ \det A_x = \begin{vmatrix} 1 & 1 & -1 \\ 13 & 3 & 2 \\ 4 & 0 & 1 \end{vmatrix} = 1(3) - 1(13 - 8) + (-1)(0 - 12) = 10 \;\Rightarrow\; x = 1 $$

Similarly $$y = 2$$ and $$z = 3$$. Check in equation 1: $$2 + 2 - 3 = 1$$. ✓

</details>

### Example 2: Second-order ODE

Solve $$y'' + 4y' + 13y = 0$$ with $$y(0) = 1$$ and $$y'(0) = 0$$.

<details markdown="1">
<summary>Solution</summary>

Characteristic equation $$r^2 + 4r + 13 = 0$$ gives $$r = -2 \pm 3i$$.

$$ y = e^{-2t}\left(C_1\cos 3t + C_2 \sin 3t\right) $$

$$y(0) = C_1 = 1$$. Differentiating, $$y'(0) = -2C_1 + 3C_2 = 0$$, so $$C_2 = 2/3$$.

$$ y(t) = e^{-2t}\left(\cos 3t + \tfrac{2}{3}\sin 3t\right) $$

This is an underdamped response with $$\omega_d = 3$$ rad/s.

</details>

### Example 3: Newton's method

Use two iterations of Newton's method from $$x_0 = 2$$ to find a root of $$f(x) = x^3 - 2x - 5$$.

<details markdown="1">
<summary>Solution</summary>

$$f'(x) = 3x^2 - 2$$.

$$ x_1 = 2 - \frac{8 - 4 - 5}{12 - 2} = 2 - \frac{-1}{10} = 2.1 $$

$$ x_2 = 2.1 - \frac{9.261 - 4.2 - 5}{13.23 - 2} = 2.1 - \frac{0.061}{11.23} = 2.0946 $$

The root is 2.09455, so two iterations already give four significant figures.

</details>

### Example 4: Probability

(a) A process makes parts with a 10% defect rate. In a sample of 10, what is the probability of
exactly 2 defects? Of at least one defect? (b) A shaft diameter is normally distributed with mean
50.00 mm and standard deviation 0.05 mm. What fraction exceeds 50.10 mm?

<details markdown="1">
<summary>Solution</summary>

(a)

$$ P(X = 2) = \binom{10}{2}(0.1)^2(0.9)^8 = 45(0.01)(0.4305) = 0.194 $$

$$ P(X \ge 1) = 1 - (0.9)^{10} = 1 - 0.349 = 0.651 $$

(b)

$$ z = \frac{50.10 - 50.00}{0.05} = 2.0, \qquad P(Z > 2) = 0.0228 $$

So about 2.3% of shafts are oversize.

</details>

### Example 5: Least-squares fit

Fit a line to the points (1, 2.1), (2, 3.9), (3, 6.2), (4, 7.8), (5, 10.1).

<details markdown="1">
<summary>Solution</summary>

$$\bar{x} = 3$$ and $$\bar{y} = 6.02$$.

$$ S_{xx} = 4 + 1 + 0 + 1 + 4 = 10 $$

$$ S_{xy} = (-2)(-3.92) + (-1)(-2.12) + 0 + (1)(1.78) + (2)(4.08) = 19.9 $$

$$ m = \frac{19.9}{10} = 1.99, \qquad b = 6.02 - 1.99(3) = 0.05 $$

So $$y = 1.99x + 0.05$$, with $$R^2 = 0.997$$.

</details>

---

[← FE Resources](/fe_toc/)
