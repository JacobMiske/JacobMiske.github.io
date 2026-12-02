---
layout: page
title: FE General Questions
permalink: /general_fe_questions/
description: Original short multiple-choice warm-up questions on units and algebra for the FE exam, including a self-check answer box.
mathjax: true
---

Quick warm-up questions I wrote on units and algebra. All questions here are my own. For longer mechanical problems
see [FE Mechanical Practice Questions](/mechanical_fe_questions/).

### Units

**Question 1.** Which of these is a unit of force?

- A: slug
- B: lbm
- C: kip
- D: kg

<details markdown="1">
<summary>Answer</summary>

**C.** A kip is 1000 lbf. A slug, a pound-mass and a kilogram are all units of mass.
</details>

**Question 2.** A storage tank holds 3.5 tonnes of water. What is that mass in kg?

- A: 350 kg
- B: 3500 kg
- C: 7000 kg
- D: 35 kN

<details markdown="1">
<summary>Answer</summary>

**B.** A tonne (metric ton) is 1000 kg, so 3.5 t = 3500 kg. A US short ton (2000 lbm) would be about 3175 kg, and
D is a force, not a mass.
</details>

**Question 3.** Which SI unit is equivalent to $$\text{kg·m}^2/\text{s}^3$$?

- A: joule
- B: newton
- C: pascal
- D: watt

<details markdown="1">
<summary>Answer</summary>

**D.** A joule is kg·m²/s², and dividing by one more second gives energy per time: J/s = W.
</details>

**Question 4.** A pressure of 1 bar is closest to:

- A: 1 psi
- B: 14.5 psi
- C: 100 Pa
- D: 1 MPa

<details markdown="1">
<summary>Answer</summary>

**B.** 1 bar = 100 kPa = 14.5 psi, just under one standard atmosphere (101.325 kPa, 14.7 psi).
</details>

### Algebra

**Question 5.** What is $$\log_5 200$$?

- A: 0.30
- B: 2.30
- C: 3.29
- D: 40

<details markdown="1">
<summary>Answer</summary>

**C.** Change the base: $$\log_5 200 = \frac{\ln 200}{\ln 5} = \frac{5.298}{1.609} = 3.29$$. A quick check:
$$5^3 = 125$$ and $$5^4 = 625$$, so the answer must lie between 3 and 4.
</details>

**Question 6.** Solve $$e^{0.2t} = 5$$ for $$t$$.

- A: 1.0
- B: 3.2
- C: 8.0
- D: 25

<details markdown="1">
<summary>Answer</summary>

**C.** Take the natural log of both sides: $$0.2t = \ln 5 = 1.609$$, so $$t = 8.05$$.
</details>

### Try it: self-check

What is $$\log_5 200$$?

- A: 0.30
- B: 2.30
- C: 3.29
- D: 40

Type the letter of your answer and press Submit.

<input id="numb" maxlength="1" size="3" aria-label="Your answer (A to D)">
<button type="button" onclick="resultFunction('numb', 'C')">Submit</button>
<p id="demo"></p>
<script>
function resultFunction(inputId, correctAns) {
  let x, text;
  x = document.getElementById(inputId).value.trim().toUpperCase();
  if (x === correctAns) {
    text = "Correct";
  } else {
    text = "Incorrect";
  }
  document.getElementById("demo").innerHTML = text;
}
</script>

---

[← FE Resources](/fe_toc/)
